# Split extraction, a trial — Too Late to Prune: Generative AI, the Screen, and Team Creative Decisions (a2b5575a20df)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 898,892 input and 318,002 output tokens, about $5.61. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Product-design task | Three-person teams completed a product-design task combining two everyday objects into one or more products or services that were both creative and feasible. | 148 three-person teams of university students | p. 13 ✓ “Three-person teams completed a product-design task on a custom web platform. Each team received one of three object-combination prompts asking it to combine two everyday objects into one or more products or services that were both creative and feasible” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No-AI control | No AI assistance provided during the task. | 29 three-person teams | 29 | p. 37 ✓ “No-AI control (C4) None 29 87” | p. 14 ✓ “Under the no-AI control (C4), never [assistant available].” |
| C2 | T1 | yes | other_ai | Early-search access | AI assistant available during the first 15-minute search stage only. | 30 three-person teams | 30 | p. 37 ✓ “Early-search access (C1) Search (S1) 30 90” | p. 14 ✓ “Under early-search access (C1), the assistant was available during S1 only” |
| C3 | T1 | yes | other_ai | Later-selection access | AI assistant available during the second 15-minute selection stage only. | 30 three-person teams | 30 | p. 37 ✓ “Later-selection access (C2) Selection (S2) 30 90” | p. 14 ✓ “under later-selection access (C2), during S2 only” |
| C4 | T1 | yes | other_ai | Full-process access | AI assistant available throughout all stages of the session. | 30 three-person teams | 30 | p. 37 ✓ “Full-process access (C3) S1–S3 30 90” | p. 14 ✓ “under full-process access (C3), throughout the session” |
| C5 | T1 | yes | other_ai | Early-search + warning | AI assistant available during the search stage, with a persistent warning against overreliance. | 29 three-person teams | 29 | p. 37 ✓ “Early-search + warning (C5) Search (S1) 29 87” | p. 14 ✓ “Under early-search access with warning (C5), the assistant was available during S1 only, and every response was followed by a statement in bold italics” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Rated creativity composite | 1-7 score | up | performance | rating | productivity_quality | output | Scored by four blind expert raters on a rubric | p. 16 ✓ “The primary outcome is the team’s mean composite across the proposals in its submission, averaged over raters.” |
| O2 | Rated originality | 1-7 score | up | performance | rating | productivity_quality | output | Scored by four blind expert raters on a rubric | p. 16 ✓ “Each proposal was rated on originality quality, appropriateness, elaboration, and text quality (1–7 scales), together with a capped count of distinct valid features and a naming bonus.” |
| O3 | Rated appropriateness | 1-7 score | up | performance | rating | productivity_quality | output | Scored by four blind expert raters on a rubric | p. 16 ✓ “Each proposal was rated on originality quality, appropriateness, elaboration, and text quality (1–7 scales), together with a capped count of distinct valid features and a naming bonus.” |
| O4 | Rated elaboration | 1-7 score | up | performance | rating | productivity_quality | output | Scored by four blind expert raters on a rubric | p. 16 ✓ “Each proposal was rated on originality quality, appropriateness, elaboration, and text quality (1–7 scales), together with a capped count of distinct valid features and a naming bonus.” |
| O5 | Rated originality quality | 1-7 score | up | performance | rating | productivity_quality | output | Scored by four blind expert raters on a rubric | p. 16 ✓ “Each proposal was rated on originality quality, appropriateness, elaboration, and text quality (1–7 scales), together with a capped count of distinct valid features and a naming bonus.” |
| O6 | Rated text quality | 1-7 score | up | performance | rating | productivity_quality | output | Scored by four blind expert raters on a rubric | p. 16 ✓ “Each proposal was rated on originality quality, appropriateness, elaboration, and text quality (1–7 scales), together with a capped count of distinct valid features and a naming bonus.” |
| O7 | Pool at the gate (all distinct ideas) | ideas | up | performance | output_count | productivity_time | worker | Extracted and de-duplicated from members' personal drafts in the platform logs | p. 40 ✓ “The pool at the gate is the set of distinct ideas in the members’ last personal drafts of the search stage, split at list markers and de-duplicated within team” |
| O8 | Pool at the gate (team's own distinct ideas) | ideas | neutral | performance | output_count | productivity_time | worker | Extracted from members' personal drafts and identified as not matching AI output | p. 40 ✓ “an idea is AI-derived if it matches the team’s search-stage assistant output... and the team’s own otherwise.” |
| O9 | Pool at the gate (AI-derived distinct ideas) | ideas | neutral | performance | output_count | productivity_time | worker | Extracted from members' personal drafts and matched to AI output | p. 40 ✓ “an idea is AI-derived if it matches the team’s search-stage assistant output” |
| O10 | Pool ideas in submission | ideas | neutral | performance | output_count | productivity_time | output | Matched between personal drafts and final submission text | p. 40 ✓ “Pool ideas in submission are pool ideas that reappear in the final submission.” |
| O11 | Proposals per submission | proposals | neutral | performance | output_count | productivity_time | output | Counted by expert raters from the submission | p. 41 ✓ “Proposals per submission is the rater-coded number of distinct proposals” |
| O12 | Submission text from before the gate | share of sentences | neutral | behaviour |  | other | output | TF-IDF cosine similarity matching of submission sentences to pre-gate logs | p. 40 ✓ “Submission text from before the gate is the share of submission sentences that match the team’s search-stage drafts, chat or assistant output” |
| O13 | Submission length | characters | neutral | performance | output_count | productivity_time | output | Counted from the final submission text | p. 16 ✓ “submission length, and characters per proposal.” |
| O14 | Characters per proposal | characters | neutral | performance | output_count | productivity_time | output | Calculated from submission length and proposal count | p. 41 ✓ “characters per proposal is computed within team and then averaged” |
| O15 | Stage-1 chat volume | 1,000 characters | neutral | behaviour |  | other | worker | Character count of human chat during Stage 1 from platform logs | p. 16 ✓ “Search measures are the volume of team chat during S1 and the semantic dispersion of the submission” |
| O16 | Semantic dispersion | cosine distance | neutral | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Calculated using TF-IDF vectors of paragraph-level idea units | p. 41 ✓ “semantic dispersion is the mean pairwise TF–IDF cosine distance among paragraph-level idea units of the submission.” |
| O17 | Share of generation queries | share | neutral | behaviour |  | other | worker | Queries coded by a large language model applying a codebook | p. 41 ✓ “each of the 2,124 assistant queries was coded by a large language model applying a written codebook... into one of five request types (Generate new options” |
| O18 | Idea units entered the submission | percentage points | neutral | behaviour |  | adoption_usage | worker | TF-IDF similarity matching of assistant responses to final submissions | p. 42 ✓ “A unit entered the submission if one of its sentences has a TF–IDF (character 2–3-gram) cosine similarity of at least 0.35 with a sentence of the team’s final submission” |
| O19 | Idea units entered near-verbatim | percentage points | neutral | behaviour |  | adoption_usage | worker | TF-IDF similarity matching of assistant responses to final submissions | p. 42 ✓ “near-verbatim if the similarity is at least 0.70” |
| O20 | Idea units shared in team chat | percentage points | neutral | behaviour |  | adoption_usage | worker | TF-IDF similarity matching of assistant responses to team chat logs | p. 42 ✓ “shared if it reaches the same threshold with a team-chat message posted after the response arrived.” |
| O21 | Idea units entered without being shared | percentage points | neutral | behaviour |  | adoption_usage | worker | Computed from units that entered the submission but were not shared in chat | p. 42 ✓ “a unit that entered the submission without being shared never reached the team’s common channel.” |
| O22 | Best proposal score | 1-7 score | up | performance | rating | productivity_quality | output | Maximum of the creativity composite scores among a team's proposals | p. 74 ✓ “the creativity composite of a team’s proposals is averaged (column 1), maximized (column 2) or summed (column 3)” |
| O23 | Total score (sum) | score points | up | performance | rating | productivity_quality | output | Sum of the creativity composite scores among a team's proposals | p. 74 ✓ “the creativity composite of a team’s proposals is averaged (column 1), maximized (column 2) or summed (column 3)” |
| O24 | Rated creativity by AI panel | z-score | up | performance | rating | productivity_quality | output | Scored by a panel of ten frontier language models using the human rubric | p. 44 ✓ “AI scores are standardized within model, averaged over models, and then re-standardized.” |
| O25 | Difference between AI and human standardized team scores | standard deviations | neutral | performance |  | other | output | Difference between language-model panel z-scores and human panel z-scores | p. 44 ✓ “Column 4 is the difference between the AI and human z-scores, so it measures relative rather than absolute leniency.” |
| O26 | AI-derived share of submission sentences | share | neutral | behaviour |  | adoption_usage | output | TF-IDF matching of submission sentences to team's assistant outputs | p. 86 ✓ “each submission sentence is matched to its most similar assistant idea unit of the same team... it is AI-derived if the match reaches the threshold” |
| O27 | Assistant queries per team | queries | neutral | behaviour |  | adoption_usage | worker | Counted from platform logs within assigned windows | p. 37 ✓ “Assistant queries are logged requests to the integrated assistant” |
| O28 | Semantic proximity | cosine similarity | neutral | behaviour |  | adoption_usage | output | Cosine similarity of sentence embeddings between submission and assistant outputs | p. 87 ✓ “Semantic proximity is the similarity between a team’s final submission and the assistant outputs it received” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2, Table E.1, Table E.2, Table 7 | In T1, C1 versus C4 on Rated creativity composite. | p. 38 ✓ “Early-search access (C1) 0.486*** 0.486*** 0.441*** 0.486*** 0.488***” |
| E2 | T1 | C3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2, Table E.1, Table E.2, Table E.5, Table 7 | In T1, C2 versus C4 on Rated creativity composite. | p. 38 ✓ “Later-selection access (C2) 0.130 0.124 0.073 0.124 0.007” |
| E3 | T1 | C4 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2, Table E.1, Table E.2, Table E.5, Table 7 | In T1, C3 versus C4 on Rated creativity composite. | p. 38 ✓ “Full-process access (C3) 0.479*** 0.473*** 0.523*** 0.473*** 0.449***” |
| E4 | T1 | C5 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2, Table E.1, Table E.2, Table E.5 | In T1, C5 versus C4 on Rated creativity composite. | p. 38 ✓ “Early-search + warning (C5) 0.319* 0.313* 0.280 0.313* 0.204” |
| E5 | T1 | C2 vs C3 | O1 | full sample |  | ai_variant |  | Table 2, Table E.1, Table E.2, Table E.5, Table 7 | In T1, C1 versus C2 on Rated creativity composite. | p. 38 ✓ “C1 − C2 (timing contrast) 0.356** 0.361** 0.369** 0.361** 0.481***” |
| E6 | T1 | C4 vs C2 | O1 | full sample |  | ai_variant |  | Table 2, Table E.1, Table E.2 | In T1, C3 versus C1 on Rated creativity composite. | p. 38 ✓ “C3 − C1 −0.007 −0.012 0.081 −0.012 −0.039” |
| E7 | T1 | C5 vs C2 | O1 | full sample |  | ai_variant |  | Table 2, Table E.1, Table E.2 | In T1, C5 versus C1 on Rated creativity composite. | p. 38 ✓ “C5 − C1 −0.167 −0.172 −0.161 −0.172 −0.284*” |
| E8 | T1 | C2 vs C | O1 | Backpack + pet accessory task |  | ai_vs_no_ai |  | Table E.5 | In T1, C1 versus C4 on Rated creativity composite, for Backpack + pet accessory task. | p. 73 ✓ “Backpack + pet accessory 0.58 (1.22; 0.009)” |
| E9 | T1 | C3 vs C | O1 | Backpack + pet accessory task |  | ai_vs_no_ai |  | Table E.5 | In T1, C2 versus C4 on Rated creativity composite, for Backpack + pet accessory task. | p. 73 ✓ “Backpack + pet accessory 0.17 (0.24; 0” |
| E10 | T1 | C4 vs C | O1 | Backpack + pet accessory task |  | ai_vs_no_ai |  | Table E.5 | In T1, C3 versus C4 on Rated creativity composite, for Backpack + pet accessory task. | p. 73 ✓ “Backpack + pet accessory 0.65 (1.41; 0.004)” |
| E11 | T1 | C5 vs C | O1 | Backpack + pet accessory task |  | ai_vs_no_ai |  | Table E.5 | In T1, C5 versus C4 on Rated creativity composite, for Backpack + pet accessory task. | p. 73 ✓ “Backpack + pet accessory 0.17 (0.24; 0.594) 0.58 (1.22” |
| E12 | T1 | C2 vs C3 | O1 | Backpack + pet accessory task |  | ai_variant |  | Table E.5 | In T1, C1 versus C2 on Rated creativity composite, for Backpack + pet accessory task. | p. 73 ✓ “Backpack + pet accessory 0.17 (0.24; 0.594)” |
| E13 | T1 | C2 vs C | O1 | Refrigerator + calendar task |  | ai_vs_no_ai |  | Table E.5 | In T1, C1 versus C4 on Rated creativity composite, for Refrigerator + calendar task. | p. 57 ✓ “Refrigerator + calendar” |
| E14 | T1 | C3 vs C | O1 | Refrigerator + calendar task |  | ai_vs_no_ai |  | Table E.5 | In T1, C2 versus C4 on Rated creativity composite, for Refrigerator + calendar task. | p. 73 ✓ “Refrigerator + calendar 0.64 (1.20; 0.013) 0” |
| E15 | T1 | C4 vs C | O1 | Refrigerator + calendar task |  | ai_vs_no_ai |  | Table E.5 | In T1, C3 versus C4 on Rated creativity composite, for Refrigerator + calendar task. | p. 73 ✓ “Refrigerator + calendar 0.64 (1.20; 0.013) 0.20 (0” |
| E16 | T1 | C5 vs C | O1 | Refrigerator + calendar task |  | ai_vs_no_ai |  | Table E.5 | In T1, C5 versus C4 on Rated creativity composite, for Refrigerator + calendar task. | p. 57 ✓ “Refrigerator + calendar” |
| E17 | T1 | C2 vs C3 | O1 | Refrigerator + calendar task |  | ai_variant |  | Table E.5 | In T1, C1 versus C2 on Rated creativity composite, for Refrigerator + calendar task. | p. 73 ✓ “Refrigerator + calendar 0.64 (1.20; 0.013)” |
| E18 | T1 | C2 vs C | O1 | Shoes + map task |  | ai_vs_no_ai |  | Table E.5 | In T1, C1 versus C4 on Rated creativity composite, for Shoes + map task. | p. 73 ✓ “Shoes + map 0.65 (1.09; 0.022)” |
| E19 | T1 | C3 vs C | O1 | Shoes + map task |  | ai_vs_no_ai |  | Table E.5 | In T1, C2 versus C4 on Rated creativity composite, for Shoes + map task. | p. 73 ✓ “Shoes + map 0.37 (0.63; 0.161)” |
| E20 | T1 | C4 vs C | O1 | Shoes + map task |  | ai_vs_no_ai |  | Table E.5 | In T1, C3 versus C4 on Rated creativity composite, for Shoes + map task. | p. 73 ✓ “Shoes + map 0.67 (1.21; 0.013)” |
| E21 | T1 | C5 vs C | O1 | Shoes + map task |  | ai_vs_no_ai |  | Table E.5 | In T1, C5 versus C4 on Rated creativity composite, for Shoes + map task. | p. 73 ✓ “Shoes + map 0.33 (0.57; 0.200)” |
| E22 | T1 | C2 vs C3 | O1 | Shoes + map task |  | ai_variant |  | Table E.5 | In T1, C1 versus C2 on Rated creativity composite, for Shoes + map task. | p. 73 ✓ “Shoes + map 0.28 (0.57; 0.216)” |
| E23 | T1 | C2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C1 versus C4 on Rated originality. | p. 71 ✓ “Originality C1–C4 0.431 [0.093, 0.769]” |
| E24 | T1 | C3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C2 versus C4 on Rated originality. | p. 71 ✓ “Originality C2–C4 0.068 [ −0.308, 0.443]” |
| E25 | T1 | C4 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C3 versus C4 on Rated originality. | p. 71 ✓ “Originality C3–C4 0.461 [0.128, 0.793]” |
| E26 | T1 | C5 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C5 versus C4 on Rated originality. | p. 71 ✓ “Originality C5–C4 0.332 [ −0.036, 0.700]” |
| E27 | T1 | C2 vs C3 | O2 | full sample |  | ai_variant |  | Table 3 | In T1, C1 versus C2 on Rated originality. | p. 39 ✓ “C1 − C2 0.364** 0.342*** 0.369* 0.360** 0.319*” |
| E28 | T1 | C2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C1 versus C4 on Rated appropriateness. | p. 71 ✓ “Appropriateness C1–C4 0.530 [0.292, 0.768]” |
| E29 | T1 | C3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C2 versus C4 on Rated appropriateness. | p. 71 ✓ “Appropriateness C2–C4 0.188 [ −0.049, 0.425]” |
| E30 | T1 | C4 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C3 versus C4 on Rated appropriateness. | p. 71 ✓ “Appropriateness C3–C4 0.428 [0.182, 0.674]” |
| E31 | T1 | C5 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C5 versus C4 on Rated appropriateness. | p. 71 ✓ “Appropriateness C5–C4 0.203 [ −0.067, 0.472]” |
| E32 | T1 | C2 vs C3 | O3 | full sample |  | ai_variant |  | Table 3 | In T1, C1 versus C2 on Rated appropriateness. | p. 39 ✓ “C1 − C2 0.364** 0.342*** 0.369* 0.360** 0.319*” |
| E33 | T1 | C2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C1 versus C4 on Rated elaboration. | p. 71 ✓ “Elaboration C1–C4 0.695 [0.388, 1.002]” |
| E34 | T1 | C3 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C2 versus C4 on Rated elaboration. | p. 71 ✓ “Elaboration C2–C4 0.326 [ −0.023, 0.675]” |
| E35 | T1 | C4 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C3 versus C4 on Rated elaboration. | p. 71 ✓ “Elaboration C3–C4 0.579 [0.259, 0.898]” |
| E36 | T1 | C5 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C5 versus C4 on Rated elaboration. | p. 71 ✓ “Elaboration C5–C4 0.338 [0.012, 0.664]” |
| E37 | T1 | C2 vs C3 | O4 | full sample |  | ai_variant |  | Table 3 | In T1, C1 versus C2 on Rated elaboration. | p. 39 ✓ “C1 − C2 0.364** 0.342*** 0.369* 0.360** 0.319*” |
| E38 | T1 | C2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C1 versus C4 on Rated originality quality. | p. 71 ✓ “Originality quality C1–C4 0.483 [0.195, 0.772]” |
| E39 | T1 | C3 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C2 versus C4 on Rated originality quality. | p. 71 ✓ “Originality quality C2–C4 0.123 [ −0.176, 0.423]” |
| E40 | T1 | C4 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C3 versus C4 on Rated originality quality. | p. 71 ✓ “Originality quality C3–C4 0.442 [0.162, 0.723]” |
| E41 | T1 | C5 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C5 versus C4 on Rated originality quality. | p. 71 ✓ “Originality quality C5–C4 0.347 [0.036, 0.657]” |
| E42 | T1 | C2 vs C3 | O5 | full sample |  | ai_variant |  | Table 3 | In T1, C1 versus C2 on Rated originality quality. | p. 39 ✓ “C1 − C2 0.364** 0.342*** 0.369* 0.360** 0.319*” |
| E43 | T1 | C2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C1 versus C4 on Rated text quality. | p. 71 ✓ “Text quality C1–C4 0.502 [0.247, 0.758]” |
| E44 | T1 | C3 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C2 versus C4 on Rated text quality. | p. 71 ✓ “Text quality C2–C4 0.183 [ −0.081, 0.447]” |
| E45 | T1 | C4 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C3 versus C4 on Rated text quality. | p. 71 ✓ “Text quality C3–C4 0.408 [0.133, 0.683]” |
| E46 | T1 | C5 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 3, Table E.3 | In T1, C5 versus C4 on Rated text quality. | p. 71 ✓ “Text quality C5–C4 0.456 [0.221, 0.692]” |
| E47 | T1 | C2 vs C3 | O6 | full sample |  | ai_variant |  | Table 3 | In T1, C1 versus C2 on Rated text quality. | p. 39 ✓ “C1 − C2 0.364** 0.342*** 0.369* 0.360** 0.319*” |
| E48 | T1 | C2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 4, Table F.1, Figure 3 | In T1, C1 versus C4 on Pool at the gate (all distinct ideas). | p. 40 ✓ “Early-search−no AI +15 .9 (<0.001)−2.7 (<0.001)” |
| E49 | T1 | C2 vs C3 | O7 | full sample |  | ai_variant |  | Table 4, Table F.1, Figure 3 | In T1, C1 versus C2 on Pool at the gate (all distinct ideas). | p. 40 ✓ “Early-search−later-selection +16.0 (<0.001)−2.6 (<0.001)” |
| E50 | T1 | C3 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 4, Table F.1, Figure 3 | In T1, C2 versus C4 on Pool at the gate (all distinct ideas). | p. 40 ✓ “Later-selection−no AI −0.1 (0.870) −0.1 (0.870)” |
| E51 | T1 | C2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 3 | In T1, C1 versus C4 on Pool at the gate (team's own distinct ideas). | p. 40 ✓ “Early-search−no AI +15 .9 (<0.001)−2.7 (<0.001)” |
| E52 | T1 | C2 vs C3 | O8 | full sample |  | ai_variant |  | Table 4, Figure 3 | In T1, C1 versus C2 on Pool at the gate (team's own distinct ideas). | p. 40 ✓ “Early-search−later-selection +16.0 (<0.001)−2.6 (<0.001)” |
| E53 | T1 | C3 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 3 | In T1, C2 versus C4 on Pool at the gate (team's own distinct ideas). | p. 40 ✓ “Later-selection−no AI −0.1 (0.870) −0.1 (0.870)” |
| E54 | T1 | C2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 3 | In T1, C1 versus C4 on Pool at the gate (AI-derived distinct ideas). | p. 40 ✓ “Early-search−no AI +15 .9 (<0.001)−2.7 (<0.001) +18.6 (<0.001)” |
| E55 | T1 | C2 vs C3 | O9 | full sample |  | ai_variant |  | Table 4, Figure 3 | In T1, C1 versus C2 on Pool at the gate (AI-derived distinct ideas). | p. 40 ✓ “Early-search−later-selection +16.0 (<0.001)−2.6 (<0.001) +18.6 (<0.001)” |
| E56 | T1 | C2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 3 | In T1, C1 versus C4 on Pool ideas in submission. | p. 40 ✓ “Early-search−no AI +15 .9 (<0.001)−2.7 (<0.001) +18.6 (<0.001) +3.9 (<0.001)” |
| E57 | T1 | C2 vs C3 | O10 | full sample |  | ai_variant |  | Table 4, Figure 3 | In T1, C1 versus C2 on Pool ideas in submission. | p. 40 ✓ “Early-search−later-selection +16.0 (<0.001)−2.6 (<0.001) +18.6 (<0.001) +4.7 (<0.001)” |
| E58 | T1 | C3 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 3 | In T1, C2 versus C4 on Pool ideas in submission. | p. 40 ✓ “Later-selection−no AI −0.1 (0.870) −0.1 (0.870) – −0.8 (0.007)” |
| E59 | T1 | C2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5, Figure 4, Table E.6 | In T1, C1 versus C4 on Proposals per submission. | p. 40 ✓ “Early-search−no AI +15 .9 (<0.001)−2.7 (<0.001) +18.6 (<0.001) +3.9 (<0.001) +0.76 (0.077)” |
| E60 | T1 | C2 vs C3 | O11 | full sample |  | ai_variant |  | Table 4, Table 5, Table E.6 | In T1, C1 versus C2 on Proposals per submission. | p. 40 ✓ “Early-search−later-selection +16.0 (<0.001)−2.6 (<0.001) +18.6 (<0.001) +4.7 (<0.001)−0.77 (0.198)” |
| E61 | T1 | C3 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5, Figure 4, Table E.6 | In T1, C2 versus C4 on Proposals per submission. | p. 40 ✓ “Later-selection−no AI −0.1 (0.870) −0.1 (0.870) – −0.8 (0.007) +1.53 (0.006)” |
| E62 | T1 | C4 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C3 versus C4 on Proposals per submission. | p. 41 ✓ “Full-process access (C3) 0 .39 0 .58*** 262.9**” |
| E63 | T1 | C5 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C5 versus C4 on Proposals per submission. | p. 41 ✓ “Early-search + warning (C5) 0 .12 0 .34** 129.6*” |
| E64 | T1 | C3 vs C4 | O11 | full sample |  | ai_vs_ai |  | Table 5 | In T1, C2 versus C3 on Proposals per submission. | p. 41 ✓ “C2 − C3 1 .13* −0.25 48 .0 −105.0” |
| E65 | T1 | C4 vs C2 | O11 | full sample |  | ai_variant |  | Table E.6 | In T1, C3 versus C1 on Proposals per submission. | p. 74 ✓ “C3 − C1 −0.012 −0.105 −1.41 −0.35” |
| E66 | T1 | C2 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 4, Table F.1, Figure 3 | In T1, C1 versus C4 on Submission text from before the gate. | p. 40 ✓ “Early-search−no AI +15 .9 (<0.001)−2.7 (<0.001) +18.6 (<0.001) +3.9 (<0.001) +0.76 (0.077) +48 pp (<0.001)” |
| E67 | T1 | C2 vs C3 | O12 | full sample |  | ai_variant |  | Table 4, Table F.1, Figure 3 | In T1, C1 versus C2 on Submission text from before the gate. | p. 40 ✓ “Early-search−later-selection +16.0 (<0.001)−2.6 (<0.001) +18.6 (<0.001) +4.7 (<0.001)−0.77 (0.198) +65 pp (<0.001)” |
| E68 | T1 | C3 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 4, Table F.1, Figure 3 | In T1, C2 versus C4 on Submission text from before the gate. | p. 40 ✓ “Later-selection−no AI −0.1 (0.870) −0.1 (0.870) – −0.8 (0.007) +1.53 (0.006) −17 pp (<0.001)” |
| E69 | T1 | C2 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C1 versus C4 on Submission length. | p. 41 ✓ “Early-search access (C1) 0 .74* 0.70*** 220.5*** 28.6 1 .02*** 0.033***” |
| E70 | T1 | C3 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C2 versus C4 on Submission length. | p. 41 ✓ “Later-selection access (C2) 1 .53*** 0.33* 310.9*** 15.2 −0.02 0 .032***” |
| E71 | T1 | C4 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C3 versus C4 on Submission length. | p. 41 ✓ “Full-process access (C3) 0 .39 0 .58*** 262.9** 120.2 1 .04*** 0.037***” |
| E72 | T1 | C5 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C5 versus C4 on Submission length. | p. 41 ✓ “Early-search + warning (C5) 0 .12 0 .34** 129.6* 97.5* 1.14*** 0.030***” |
| E73 | T1 | C2 vs C3 | O13 | full sample |  | ai_variant |  | Table 5 | In T1, C1 versus C2 on Submission length. | p. 41 ✓ “C1 − C2 −0.78 0 .37* −90.5 13 .4 1 .04*** 0.002” |
| E74 | T1 | C3 vs C4 | O13 | full sample |  | ai_vs_ai |  | Table 5 | In T1, C2 versus C3 on Submission length. | p. 41 ✓ “C2 − C3 1 .13* −0.25 48 .0 −105.0 −1.06*** −0.005” |
| E75 | T1 | C2 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C1 versus C4 on Characters per proposal. | p. 41 ✓ “Early-search access (C1) 0 .74* 0.70*** 220.5*** 28.6 1 .02*** 0.033***” |
| E76 | T1 | C3 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C2 versus C4 on Characters per proposal. | p. 41 ✓ “Later-selection access (C2) 1 .53*** 0.33* 310.9*** 15.2 −0.02 0 .032***” |
| E77 | T1 | C4 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C3 versus C4 on Characters per proposal. | p. 41 ✓ “Full-process access (C3) 0 .39 0 .58*** 262.9** 120.2 1 .04*** 0.037***” |
| E78 | T1 | C5 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C5 versus C4 on Characters per proposal. | p. 41 ✓ “Early-search + warning (C5) 0 .12 0 .34** 129.6* 97.5* 1.14*** 0.030***” |
| E79 | T1 | C2 vs C3 | O14 | full sample |  | ai_variant |  | Table 5 | In T1, C1 versus C2 on Characters per proposal. | p. 41 ✓ “C1 − C2 −0.78 0 .37* −90.5 13 .4 1 .04*** 0.002” |
| E80 | T1 | C3 vs C4 | O14 | full sample |  | ai_vs_ai |  | Table 5 | In T1, C2 versus C3 on Characters per proposal. | p. 41 ✓ “C2 − C3 1 .13* −0.25 48 .0 −105.0 −1.06*** −0.005” |
| E81 | T1 | C2 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C1 versus C4 on Stage-1 chat volume. | p. 41 ✓ “Early-search access (C1) 0 .74* 0.70*** 220.5*** 28.6 1 .02*** 0.033***” |
| E82 | T1 | C3 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C2 versus C4 on Stage-1 chat volume. | p. 41 ✓ “Later-selection access (C2) 1 .53*** 0.33* 310.9*** 15.2 −0.02 0 .032***” |
| E83 | T1 | C4 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C3 versus C4 on Stage-1 chat volume. | p. 41 ✓ “Full-process access (C3) 0 .39 0 .58*** 262.9** 120.2 1 .04*** 0.037***” |
| E84 | T1 | C5 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C5 versus C4 on Stage-1 chat volume. | p. 41 ✓ “Early-search + warning (C5) 0 .12 0 .34** 129.6* 97.5* 1.14*** 0.030***” |
| E85 | T1 | C2 vs C3 | O15 | full sample |  | ai_variant |  | Table 5 | In T1, C1 versus C2 on Stage-1 chat volume. | p. 41 ✓ “C1 − C2 −0.78 0 .37* −90.5 13 .4 1 .04*** 0.002” |
| E86 | T1 | C3 vs C4 | O15 | full sample |  | ai_vs_ai |  | Table 5 | In T1, C2 versus C3 on Stage-1 chat volume. | p. 41 ✓ “C2 − C3 1 .13* −0.25 48 .0 −105.0 −1.06*** −0.005” |
| E87 | T1 | C2 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C1 versus C4 on Semantic dispersion. | p. 41 ✓ “Early-search access (C1) 0 .74* 0.70*** 220.5*** 28.6 1 .02*** 0.033***” |
| E88 | T1 | C3 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C2 versus C4 on Semantic dispersion. | p. 41 ✓ “Later-selection access (C2) 1 .53*** 0.33* 310.9*** 15.2 −0.02 0 .032***” |
| E89 | T1 | C4 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C3 versus C4 on Semantic dispersion. | p. 41 ✓ “Full-process access (C3) 0 .39 0 .58*** 262.9** 120.2 1 .04*** 0.037***” |
| E90 | T1 | C5 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C5 versus C4 on Semantic dispersion. | p. 41 ✓ “Early-search + warning (C5) 0 .12 0 .34** 129.6* 97.5* 1.14*** 0.030***” |
| E91 | T1 | C2 vs C3 | O16 | full sample |  | ai_variant |  | Table 5 | In T1, C1 versus C2 on Semantic dispersion. | p. 41 ✓ “C1 − C2 −0.78 0 .37* −90.5 13 .4 1 .04*** 0.002” |
| E92 | T1 | C3 vs C4 | O16 | full sample |  | ai_vs_ai |  | Table 5 | In T1, C2 versus C3 on Semantic dispersion. | p. 41 ✓ “C2 − C3 1 .13* −0.25 48 .0 −105.0 −1.06*** −0.005” |
| E93 | T1 | C3 vs C4 | O17 | full sample |  | ai_vs_ai |  | Table 5 | In T1, C2 versus C3 on Share of generation queries. | p. 41 ✓ “In the selection window, later-selection teams devoted a team-average 29.1% of queries to generating new options against 11.0% for full-process teams (difference 18.1 percentage points, p < 0.001)” |
| E94 | T1 | C3 vs C2 | O18 | full sample |  | ai_variant |  | Table 6, Table G.2 | In T1, C2 versus C1 on Idea units entered the submission. | p. 42 ✓ “Late vs. early options: C2 (S2) − C1 (S1) +8 .3*** +6 .1** −0.8 +5 .1***” |
| E95 | T1 | C3 vs C4 | O18 | full sample |  | ai_vs_ai |  | Table 6, Table G.2 | In T1, C2 versus C3 on Idea units entered the submission. | p. 42 ✓ “Same window: C2 (S2) − C3 (S2) +2 .7 +6 .6** +4 .2 −2.0” |
| E96 | T1 | C3 vs C2 | O19 | full sample |  | ai_variant |  | Table 6, Table G.2 | In T1, C2 versus C1 on Idea units entered near-verbatim. | p. 42 ✓ “Late vs. early options: C2 (S2) − C1 (S1) +8 .3*** +6 .1** −0.8 +5 .1***” |
| E97 | T1 | C3 vs C4 | O19 | full sample |  | ai_vs_ai |  | Table 6, Table G.2 | In T1, C2 versus C3 on Idea units entered near-verbatim. | p. 42 ✓ “Same window: C2 (S2) − C3 (S2) +2 .7 +6 .6** +4 .2 −2.0” |
| E98 | T1 | C3 vs C2 | O20 | full sample |  | ai_variant |  | Table 6, Table G.2 | In T1, C2 versus C1 on Idea units shared in team chat. | p. 42 ✓ “Late vs. early options: C2 (S2) − C1 (S1) +8 .3*** +6 .1** −0.8 +5 .1***” |
| E99 | T1 | C3 vs C4 | O20 | full sample |  | ai_vs_ai |  | Table 6, Table G.2 | In T1, C2 versus C3 on Idea units shared in team chat. | p. 42 ✓ “Same window: C2 (S2) − C3 (S2) +2 .7 +6 .6** +4 .2 −2.0” |
| E100 | T1 | C3 vs C2 | O21 | full sample |  | ai_variant |  | Table 6, Table G.2 | In T1, C2 versus C1 on Idea units entered without being shared. | p. 42 ✓ “Late vs. early options: C2 (S2) − C1 (S1) +8 .3*** +6 .1** −0.8 +5 .1***” |
| E101 | T1 | C3 vs C4 | O21 | full sample |  | ai_vs_ai |  | Table 6, Table G.2 | In T1, C2 versus C3 on Idea units entered without being shared. | p. 42 ✓ “Same window: C2 (S2) − C3 (S2) +2 .7 +6 .6** +4 .2 −2.0” |
| E102 | T1 | C2 vs C | O22 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C1 versus C4 on Best proposal score. | p. 74 ✓ “Early-search access (C1) 0 .486*** 0.646*** 4.25***” |
| E103 | T1 | C3 vs C | O22 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C2 versus C4 on Best proposal score. | p. 74 ✓ “Later-selection access (C2) 0 .124 0 .426*** 6.31***” |
| E104 | T1 | C4 vs C | O22 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C3 versus C4 on Best proposal score. | p. 74 ✓ “Full-process access (C3) 0 .473*** 0.541*** 2.85” |
| E105 | T1 | C5 vs C | O22 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C5 versus C4 on Best proposal score. | p. 74 ✓ “Early-search + warning (C5) 0 .313* 0.366*** 1.00” |
| E106 | T1 | C2 vs C3 | O22 | full sample |  | ai_variant |  | Table E.6 | In T1, C1 versus C2 on Best proposal score. | p. 74 ✓ “C1 − C2 0 .361** 0.221* −2.06” |
| E107 | T1 | C4 vs C2 | O22 | full sample |  | ai_variant |  | Table E.6 | In T1, C3 versus C1 on Best proposal score. | p. 74 ✓ “C3 − C1 −0.012 −0.105 −1.41” |
| E108 | T1 | C2 vs C | O23 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C1 versus C4 on Total score (sum). | p. 74 ✓ “Early-search access (C1) 0 .486*** 0.646*** 4.25***” |
| E109 | T1 | C3 vs C | O23 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C2 versus C4 on Total score (sum). | p. 74 ✓ “Later-selection access (C2) 0 .124 0 .426*** 6.31***” |
| E110 | T1 | C4 vs C | O23 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C3 versus C4 on Total score (sum). | p. 74 ✓ “Full-process access (C3) 0 .473*** 0.541*** 2.85” |
| E111 | T1 | C5 vs C | O23 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C5 versus C4 on Total score (sum). | p. 74 ✓ “Early-search + warning (C5) 0 .313* 0.366*** 1.00” |
| E112 | T1 | C2 vs C3 | O23 | full sample |  | ai_variant |  | Table E.6 | In T1, C1 versus C2 on Total score (sum). | p. 74 ✓ “C1 − C2 0 .361** 0.221* −2.06” |
| E113 | T1 | C4 vs C2 | O23 | full sample |  | ai_variant |  | Table E.6 | In T1, C3 versus C1 on Total score (sum). | p. 74 ✓ “C3 − C1 −0.012 −0.105 −1.41” |
| E114 | T1 | C2 vs C | O24 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C1 versus C4 on Rated creativity by AI panel. | p. 44 ✓ “Early-search access (C1) 0 .788*** 0.703*** 0.715***” |
| E115 | T1 | C3 vs C | O24 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C2 versus C4 on Rated creativity by AI panel. | p. 44 ✓ “Later-selection access (C2) 0 .202 0 .779*** 0.814***” |
| E116 | T1 | C4 vs C | O24 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C3 versus C4 on Rated creativity by AI panel. | p. 44 ✓ “Full-process access (C3) 0 .768*** 1.411*** 1.429***” |
| E117 | T1 | C5 vs C | O24 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C5 versus C4 on Rated creativity by AI panel. | p. 44 ✓ “Early-search + warning (C5) 0 .509* 0.577** 0.586**” |
| E118 | T1 | C2 vs C3 | O24 | full sample |  | ai_variant |  | Table 8, Table I.3 | In T1, C1 versus C2 on Rated creativity by AI panel. | p. 44 ✓ “C1 − C2 0 .586** −0.075 −0.100” |
| E119 | T1 | C2 vs C | O25 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C1 versus C4 on Difference between AI and human standardized team scores. | p. 44 ✓ “Early-search access (C1) 0 .788*** 0.703*** 0.715*** −0.085” |
| E120 | T1 | C3 vs C | O25 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C2 versus C4 on Difference between AI and human standardized team scores. | p. 44 ✓ “Later-selection access (C2) 0 .202 0 .779*** 0.814*** 0.577**” |
| E121 | T1 | C4 vs C | O25 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C3 versus C4 on Difference between AI and human standardized team scores. | p. 44 ✓ “Full-process access (C3) 0 .768*** 1.411*** 1.429*** 0.642***” |
| E122 | T1 | C5 vs C | O25 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C5 versus C4 on Difference between AI and human standardized team scores. | p. 44 ✓ “Early-search + warning (C5) 0 .509* 0.577** 0.586** 0.068” |
| E123 | T1 | C2 vs C3 | O25 | full sample |  | ai_variant |  | Table 8, Table I.3 | In T1, C1 versus C2 on Difference between AI and human standardized team scores. | p. 44 ✓ “C1 − C2 0 .586** −0.075 −0.100 −0.662***” |
| E124 | T1 | C3 vs C2 | O26 | full sample |  | ai_variant |  | Table G.4 | In T1, C2 versus C1 on AI-derived share of submission sentences. | p. 86 ✓ “AI-derived share of submission sentences +0 .167 (0.008)” |
| E125 | T1 | C3 vs C4 | O26 | full sample |  | ai_vs_ai |  | Table G.4 | In T1, C2 versus C3 on AI-derived share of submission sentences. | p. 86 ✓ “AI-derived share of submission sentences +0 .167 (0.008) −0.110 (0.009)” |
| E126 | T1 | C2 vs C | O26 | full sample |  | ai_vs_no_ai |  | Table G.4 | In T1, C1 versus C4 on AI-derived share of submission sentences. | p. 86 ✓ “AI-derived share of submission sentences +0 .167 (0.008) −0.110 (0.009) +0 .650 (< 0.001)” |
| E127 | T1 | C5 vs C2 | O26 | full sample |  | ai_variant |  | Table G.4 | In T1, C5 versus C1 on AI-derived share of submission sentences. | p. 86 ✓ “AI-derived share of submission sentences +0 .167 (0.008) −0.110 (0.009) +0 .650 (< 0.001) −0.182 (0.020)” |
| E128 | T1 | C5 vs C2 | O27 | full sample |  | ai_variant |  |  | In T1, C5 versus C1 on Assistant queries per team. | p. 25 ✓ “Warned teams issued 12.5 queries per team, against 14.9 without the warning (p = 0.09).” |
| E129 | T1 | C3 vs C2 | O28 | full sample |  | ai_variant |  | Table H.2 | In T1, C2 versus C1 on Semantic proximity. | p. 90 ✓ “C2 vs. C1 0.051 (0.017) [0.017, 0.084] 0.003” |
| E130 | T1 | C4 vs C2 | O28 | full sample |  | ai_variant |  | Table H.2 | In T1, C3 versus C1 on Semantic proximity. | p. 90 ✓ “C3 vs. C1 0.081 (0.016) [0.050, 0.113] < 0.001” |
| E131 | T1 | C5 vs C2 | O28 | full sample |  | ai_variant |  | Table H.2 | In T1, C5 versus C1 on Semantic proximity. | p. 90 ✓ “C5 vs. C1 −0.064 (0.023) [ −0.109, −0.020] 0.005” |

## b. The exhibits as printed

### Table 1 (p. 37) — Experimental conditions and observed assistant use. The 40-minute task comprised a 15-minute divergent-search stage (S1), a 15-minute convergent-selection stage (S2), and a 10-minute final-review stage (S3). Assistant queries are logged requests to the integrated assistant (DeepSeek V3.2, temperature 0.1), after correction of one group-name typo in the log. No query was logged outside an assigned window. In C5 every assistant response was followed by a persistent statement that AI output is only an initial reference and should be discussed with teammates. One C5 team issued no query.

Cells found on the page: 37/37 (table_cells).

| Condition | AI access window | Teams | Participants | Assistant queries (S1 / S2 / S3) | Queries per team (s.d.) | Teams with ≥ 1 query |
|---|---|---|---|---|---|---|
| Early-search access (C1) | Search (S1) | 30 | 90 | 448 / 0 / 0 | 14.9 (5.3) | 30 |
| Later-selection access (C2) | Selection (S2) | 30 | 90 | 0 / 413 / 0 | 13.8 (4.4) | 30 |
| Full-process access (C3) | S1–S3 | 30 | 90 | 438 / 319 / 144 | 30.0 (9.8) | 30 |
| Early-search + warning (C5) | Search (S1) | 29 | 87 | 362 / 0 / 0 | 12.5 (5.5) | 28 |
| No-AI control (C4) | None | 29 | 87 | 0 / 0 / 0 | – | 0 |
| Total |  | 148 | 444 | 1248 / 732 / 144 |  | 118 |

### Table 2 (p. 38) — Effects of the AI-access schedule on rated creativity. The dependent variable is the calibrated creativity composite from four blind expert raters, averaged over the proposals in a team’s submission (columns 1–3), the rater’s mean over a team’s proposals (column 4), or the rating of each proposal (column 5). Coefficients are differences from the no-AI control (C4). Columns 1–3 report HC3 heteroskedasticity-robust standard errors; columns 4–5 report standard errors clustered by team (148 clusters). Column 5 weights teams by their number of proposals and therefore estimates a proposal-weighted rather than a team-weighted contrast. Team covariates (column 3) are the ten pretreatment measures in Table C.2, mean-centered. Randomization inference re-randomizes condition labels between the two compared arms within task strata (10,000 draws); the Westfall–Young step-down procedure re-randomizes all five labels within task strata (10,000 draws) and controls the family-wise error rate across all eight condition contrasts. All eight contrasts with Welch, RI, BH, Holm and WYp values are reported in Online Appendix Table E.1. *p < 0.10, **p < 0.05, ***p < 0.01 (two-sided).

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Early-search access (C1) | 0.486*** | 0.486*** | 0.441*** | 0.486*** | 0.488*** |
| Early-search access (C1) (SE) | (0.154) | (0.147) | (0.168) | (0.141) | (0.163) |
| Later-selection access (C2) | 0.130 | 0.124 | 0.073 | 0.124 | 0.007 |
| Later-selection access (C2) (SE) | (0.165) | (0.165) | (0.195) | (0.159) | (0.182) |
| Full-process access (C3) | 0.479*** | 0.473*** | 0.523*** | 0.473*** | 0.449*** |
| Full-process access (C3) (SE) | (0.152) | (0.148) | (0.162) | (0.142) | (0.155) |
| Early-search + warning (C5) | 0.319* | 0.313* | 0.280 | 0.313* | 0.204 |
| Early-search + warning (C5) (SE) | (0.177) | (0.166) | (0.178) | (0.160) | (0.167) |
| C1 − C2 (timing contrast) | 0.356** | 0.361** | 0.369** | 0.361** | 0.481*** |
| C1 − C2 (timing contrast) (SE) | (0.148) | (0.153) | (0.168) | (0.148) | (0.171) |
| C3 − C1 | −0.007 | −0.012 | 0.081 | −0.012 | −0.039 |
| C3 − C1 (SE) | (0.134) | (0.135) | (0.146) | (0.130) | (0.144) |
| C5 − C1 | −0.167 | −0.172 | −0.161 | −0.172 | −0.284* |
| C5 − C1 (SE) | (0.161) | (0.155) | (0.161) | (0.149) | (0.149) |
| Inference for C1 − C2 across the family of eight condition contrasts (column 1 sample) |  |  |  |  |  |
| Randomization-inference p | 0.021 |  |  |  |  |
| Benjamini–Hochberg adjusted p | 0.048 |  |  |  |  |
| Westfall–Young adjusted p | 0.086 |  |  |  |  |
| Task fixed effects | No | Yes | Yes | Yes | Yes |
| Team covariates | No | No | Yes | No | No |
| Rater fixed effects | – | – | – | Yes | Yes |
| Unit of observation | Team | Team | Team | Rater × team | Rater × proposal |
| Observations | 148 | 148 | 148 | 592 | 1,573 |
| Adjusted R2 | 0.073 | 0.110 | 0.120 | 0.556 | 0.488 |
| Control (C4) mean | 4.392 |  |  |  |  |

### Table 3 (p. 39) — Effects by rated dimension. OLS with task fixed effects and HC3 standard errors; each dependent variable is the team mean of a rated dimension (1–7 scale; originality also includes the capped feature-count score and naming bonus). Originality, appropriateness and elaboration enter the composite with weights 0.70, 0.15 and 0.15; originality quality is the main component of originality; text quality is rated separately and does not enter the composite. WY p values adjust the C1–C2 contrast for the five dimensions by step-down max- |t| over 10,000 stratified re-randomizations, using the same task-fixed-effects HC3 t statistic as the table. *p < 0.10, **p < 0.05, ***p < 0.01 (two-sided).

Cells found on the page: 60/60 (table_cells).

|  | (1) Originality | (2) Appropriateness | (3) Elaboration | (4) Originality quality | (5) Text quality |
|---|---|---|---|---|---|
| Early-search access (C1) | 0.431** | 0.530*** | 0.695*** | 0.483*** | 0.502*** |
| Early-search access (C1) (SE) | (0.172) | (0.121) | (0.157) | (0.147) | (0.130) |
| Later-selection access (C2) | 0.068 | 0.188 | 0.326* | 0.123 | 0.183 |
| Later-selection access (C2) (SE) | (0.192) | (0.121) | (0.178) | (0.153) | (0.135) |
| Full-process access (C3) | 0.461*** | 0.428*** | 0.579*** | 0.442*** | 0.408*** |
| Full-process access (C3) (SE) | (0.170) | (0.126) | (0.163) | (0.143) | (0.140) |
| Early-search + warning (C5) | 0.332* | 0.203 | 0.338** | 0.347** | 0.456*** |
| Early-search + warning (C5) (SE) | (0.188) | (0.138) | (0.166) | (0.158) | (0.120) |
| C1 − C2 | 0.364** | 0.342*** | 0.369* | 0.360** | 0.319* |
| C1 − C2 (SE) | (0.173) | (0.111) | (0.197) | (0.142) | (0.167) |
| WY-adjusted p (5 dimensions) | 0.076 | 0.008 | 0.079 | 0.031 | 0.079 |
| Control (C4) mean | 4.466 | 4.570 | 3.867 | 4.075 | 3.978 |
| Adjusted R2 | 0.108 | 0.122 | 0.078 | 0.147 | 0.072 |
| Observations | 148 | 148 | 148 | 148 | 148 |

### Table 4 (p. 40) — The idea funnel: The pool at the gate, what survived, and where the submission came from. The pool at the gate is the set of distinct ideas in the members’ last personal drafts of the search stage, split at list markers and de-duplicated within team (TF–IDF cosine ≥ 0.5); an idea is AI-derived if it matches the team’s search-stage assistant output. Pool ideas in submission are pool ideas that reappear in the final submission. Submission text from before the gate is the share of submission sentences that match the team’s search-stage drafts, chat or assistant output (TF–IDF cosine ≥ 0.35); matched against other teams’ search-stage material in the same task, the same rule matches 0.8% of sentences. Online Appendix F reports alternative de-duplication rules, ideas that appeared in any search-stage draft, and paraphrase-robust sentence-embedding versions of both measures. Proposals submitted are rater-coded.

Cells found on the page: 52/52 (table_cells).

**Panel Panel A. Condition means**

**Panel A. Condition means**
|  | Pool at the gate (distinct ideas) All | Team’s own | AI-derived | Pool ideas in submission | Proposals submitted | Submission text from before the gate |
|---|---|---|---|---|---|---|
| Early-search (C1) | 19.8 | 1.3 | 18.6 | 5.1 | 2.87 | 71% |
| Early-search + warning (C5) | 13.6 | 1.3 | 12.3 | 3.7 | 2.24 | 51% |
| Full-process (C3) | 12.5 | 1.8 | 10.7 | 2.7 | 2.50 | 32% |
| Later-selection (C2) | 3.8 | 3.8 | 0.0 | 0.4 | 3.63 | 5% |
| No-AI control (C4) | 3.9 | 3.9 | 0.0 | 1.2 | 2.10 | 22% |

**Panel Panel B. Differences (Welch tests;p in parentheses)**

**Panel B. Differences (Welch tests;p in parentheses)**
|  | Pool at the gate (distinct ideas) All | Team’s own | AI-derived | Pool ideas in submission | Proposals submitted | Submission text from before the gate |
|---|---|---|---|---|---|---|
| Early-search−no AI | +15.9 (<0.001) | −2.7 (<0.001) | +18.6 (<0.001) | +3.9 (<0.001) | +0.76 (0.077) | +48 pp (<0.001) |
| Early-search−later-selection | +16.0 (<0.001) | −2.6 (<0.001) | +18.6 (<0.001) | +4.7 (<0.001) | −0.77 (0.198) | +65 pp (<0.001) |
| Later-selection−no AI | −0.1 (0.870) | −0.1 (0.870) | – | −0.8 (0.007) | +1.53 (0.006) | −17 pp (<0.001) |

### Table 5 (p. 41) — Submission composition, team process, and the use of assistant access. Panel A: OLS with task fixed effects and HC3 standard errors ( n = 148 teams); all outcomes are post-treatment. Proposals per submission is the rater-coded number of distinct proposals; characters per proposal is computed within team and then averaged; semantic dispersion is the mean pairwise TF–IDF cosine distance among paragraph-level idea units of the submission. Panel B: each of the 2,124 assistant queries was coded by a large language model applying a written codebook, blind to condition, stage and team, into one of five request types (Generate new options; Develop a specified option; Evaluate or select; Write or polish for submission; Other). Shares pool queries within the cell. A second, independent blind coding of 200 random queries agreed with the codes in 87.0% of cases (Cohen’s κ = 0.82; κ = 0.89 for generate versus other). In the selection window, later-selection teams devoted a team-average 29.1% of queries to generating new options against 11.0% for full-process teams (difference 18.1 percentage points, p < 0.001), and issued 4.07 versus 1.20 generation queries per team ( p < 0.001; Welch t-tests, 30 teams each). Because the selection window was later-selection teams’ first contact with the assistant, we also drop each team’s first three queries in the window: the shares become 21.1% and 8.9% ( p = 0 .011). *p < 0.10, **p < 0.05, ***p < 0.01 (two-sided).

Cells found on the page: 60/60 (table_cells).

**Panel Panel A. Submission and process measures**

**Panel A. Submission and process measures**
|  | (1) Proposals per submission | (2) Rated elaboration | (3) Submission length (chars) | (4) Characters per proposal | (5) Stage-1 chat (1,000 chars) | (6) Semantic dispersion |
|---|---|---|---|---|---|---|
| Early-search access (C1) | 0.74* | 0.70*** | 220.5*** | 28.6 | 1.02*** | 0.033*** |
| Early-search access (C1) (SE) | (0.43) | (0.16) | (72.7) | (27.9) | (0.23) | (0.008) |
| Later-selection access (C2) | 1.53*** | 0.33* | 310.9*** | 15.2 | −0.02 | 0.032*** |
| Later-selection access (C2) (SE) | (0.54) | (0.18) | (77.4) | (31.7) | (0.08) | (0.009) |
| Full-process access (C3) | 0.39 | 0.58*** | 262.9** | 120.2 | 1.04*** | 0.037*** |
| Full-process access (C3) (SE) | (0.46) | (0.16) | (107.8) | (77.6) | (0.19) | (0.008) |
| Early-search + warning (C5) | 0.12 | 0.34** | 129.6* | 97.5* | 1.14*** | 0.030*** |
| Early-search + warning (C5) (SE) | (0.40) | (0.17) | (71.0) | (58.4) | (0.25) | (0.009) |
| C1 − C2 | −0.78 | 0.37* | −90.5 | 13.4 | 1.04*** | 0.002 |
| C1 − C2 (SE) | (0.60) | (0.20) | (93.3) | (36.0) | (0.23) | (0.006) |
| C2 − C3 | 1.13* | −0.25 | 48.0 | −105.0 | −1.06*** | −0.005 |
| C2 − C3 (SE) | (0.62) | (0.20) | (122.9) | (81.7) | (0.19) | (0.006) |
| Control (C4) mean | 2.10 | 3.87 | 442.2 | 243.9 | 0.60 | 0.916 |

**Panel Panel B. Composition of assistant queries within the access window**

**Panel B. Composition of assistant queries within the access window**
| Condition, stage | Queries/team | Generate | Develop | Evaluate | Write | Other |
|---|---|---|---|---|---|---|
| C1, S1 | 14.9 | 55.1% | 27.0% | 4.5% | 8.3% | 5.1% |
| C5, S1 | 12.5 | 51.9% | 31.2% | 3.0% | 7.5% | 6.4% |
| C3, S1 | 14.6 | 58.4% | 26.0% | 5.5% | 3.9% | 6.2% |
| C2, S2 | 13.8 | 29.5% | 40.4% | 8.5% | 18.9% | 2.7% |
| C3, S2 | 10.6 | 11.3% | 51.7% | 7.5% | 20.1% | 9.4% |
| C3, S3 | 4.8 | 8.3% | 29.9% | 6.9% | 41.7% | 13.2% |

### Table 6 (p. 42) — The fate of assistant output: Adoption, verbatim use, and sharing with teammates. Each of the 2,124 assistant responses is split into idea units at list items and headings (8,603 units). A unit entered the submission if one of its sentences has a TF–IDF (character 2–3-gram) cosine similarity of at least 0.35 with a sentence of the team’s final submission, near-verbatim if the similarity is at least 0.70, and shared if it reaches the same threshold with a team-chat message posted after the response arrived. Assistant responses were visible only to the member who asked, so a unit that entered the submission without being shared never reached the team’s common channel. Applied to other teams’ submissions in the same task, the threshold matches 0.4% of unit–submission pairs (Online Appendix Table G.1). Panel B regresses unit indicators on the window contrast with task fixed effects (and, in the second row of each pair, fixed effects for the five request types); standard errors are clustered by team. Online Appendix G reports alternative thresholds, sentence-embedding similarity, generation requests only, and timing within the window. *p < 0.10, **p < 0.05, ***p < 0.01 (two-sided).

Cells found on the page: 60/60 (table_cells).

**Panel Panel A. Share of the assistant’s idea units, by access window (team means)**

**Panel A. Share of the assistant’s idea units, by access window (team means)**
|  | Idea units | Entered the submission | Entered near-verbatim | Shared in team chat | Entered without being shared |
|---|---|---|---|---|---|
| Early-search (C1), search window | 1,850 | 14.6% | 8.7% | 27.7% | 3.9% |
| Warning (C5), search window | 1,492 | 13.6% | 8.1% | 27.6% | 4.1% |
| Full-process (C3), search window | 1,798 | 6.1% | 3.2% | 22.2% | 2.5% |
| Later-selection (C2), selection window | 1,617 | 23.7% | 15.8% | 26.3% | 9.6% |
| Full-process (C3), selection window | 1,216 | 19.7% | 8.2% | 21.5% | 11.3% |
| Full-process (C3), review window | 630 | 50.1% | 32.6% | 23.9% | 29.3% |

**Panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.)**

**Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.)**
|  | Idea units | Entered the submission | Entered near-verbatim | Shared in team chat | Entered without being shared |
|---|---|---|---|---|---|
| Late vs. early options: C2 (S2) − C1 (S1) |  | +8.3*** | +6.1** | −0.8 | +5.1*** |
| Late vs. early options: C2 (S2) − C1 (S1) (SE) |  | (2.9) | (2.4) | (3.5) | (1.8) |
| holding request type fixed |  | +4.2 | +3.4 | −3.2 | +3.3** |
| holding request type fixed (SE) |  | (2.7) | (2.3) | (3.7) | (1.6) |
| Same window: C2 (S2) − C3 (S2) |  | +2.7 | +6.6** | +4.2 | −2.0 |
| Same window: C2 (S2) − C3 (S2) (SE) |  | (3.6) | (2.8) | (3.4) | (2.5) |
| holding request type fixed |  | +4.2 | +8.0*** | +4.0 | −1.2 |
| holding request type fixed (SE) |  | (3.6) | (2.9) | (3.4) | (2.6) |

### Table 7 (p. 43) — Robustness of the three primary contrasts. Entries are differences in creativity score points with 95% confidence intervals (team-level unless stated). † The interval includes zero. Raters are labeled A–D in order of increasing raw mean (severity), as in Online Appendix Table D.2; A and D are the two industry experts and B and C the two doctoral raters. Leave-one-out and subset scores average the remaining raters. Severity calibration does not change team scores, because every rater scored every submission and additive severity differences cancel in team means. Randomization inference re-randomizes condition labels between the two compared arms within tasks (10,000 draws). The crossed random-effects row is a REML linear mixed model of proposal-level ratings with task fixed effects and random intercepts for teams, proposals and raters (Online Appendix E.2). The proposal-level row weights each team by its number of proposals. The off-schedule row drops teams whose logged search or selection stage deviated from 15 minutes by more than 3 minutes (most often because a member joined late).

Cells found on the page: 57/57 (table_cells).

| Specification | Early-search vs. later-selection (C1–C2) | Early-search vs. no AI (C1–C4) | Full-process vs. no AI (C3–C4) |
|---|---|---|---|
| Baseline |  |  |  |
| Welch t-test, calibrated score | 0.356 [0.064, 0.648] | 0.486 [0.182, 0.790] | 0.479 [0.179, 0.779] |
| Specification |  |  |  |
| OLS, task FE | 0.361 [0.061, 0.662] | 0.486 [0.198, 0.773] | 0.473 [0.184, 0.763] |
| OLS, task FE + team covariates | 0.369 [0.040, 0.698] | 0.441 [0.112, 0.771] | 0.523 [0.206, 0.839] |
| Measurement |  |  |  |
| Industry-expert raters only (A, D) | 0.435 [0.056, 0.814] | 0.778 [0.342, 1.213] | 0.700 [0.264, 1.136] |
| Doctoral raters only (B, C) | 0.277 [0.005, 0.550] | 0.195 [ −0.066, 0.456]† | 0.258 [−0.012, 0.528]† |
| Leave out rater A | 0.298 [0.016, 0.580] | 0.358 [0.073, 0.643] | 0.459 [0.190, 0.727] |
| Leave out rater B | 0.420 [0.105, 0.736] | 0.623 [0.277, 0.970] | 0.572 [0.238, 0.907] |
| Leave out rater C | 0.344 [0.020, 0.669] | 0.544 [0.200, 0.887] | 0.533 [0.184, 0.882] |
| Leave out rater D | 0.362 [0.066, 0.657] | 0.420 [0.129, 0.711] | 0.352 [0.053, 0.651] |
| Level of analysis |  |  |  |
| Rater × team, rater + task FE | 0.361 [0.069, 0.653] | 0.486 [0.207, 0.765] | 0.473 [0.193, 0.754] |
| Proposal level (proposal-weighted) | 0.481 [0.144, 0.819] | 0.488 [0.165, 0.811] | 0.449 [0.143, 0.755] |
| Crossed random effects | 0.390 [0.109, 0.672] | 0.486 [0.190, 0.781] | 0.472 [0.173, 0.772] |
| Sample |  |  |  |
| Excl. 2 ambiguously unitized teams | 0.360 [0.062, 0.659] | 0.486 [0.182, 0.790] | 0.479 [0.179, 0.779] |
| Excl. 3 inconsistently unitized teams | 0.388 [0.091, 0.685] | 0.514 [0.212, 0.817] | 0.479 [0.179, 0.779] |
| Excl. 8 teams with off-schedule stages | 0.380 [0.075, 0.685] | 0.473 [0.155, 0.792] | 0.453 [0.145, 0.761] |
| Inference |  |  |  |
| Mann–Whitney (Hodges–Lehmann shift) | 0.357 ( p = 0.029) | 0.497 ( p = 0.003) | 0.489 ( p = 0.007) |
| Team bootstrap, percentile CI | 0.356 [0.070, 0.639] | 0.486 [0.201, 0.777] | 0.479 [0.197, 0.766] |
| Randomization inference | p = 0.021 | p = 0.002 | p = 0.002 |

### Table 8 (p. 44) — Human versus language-model evaluators. Panel A: OLS with task fixed effects and HC3 standard errors (n = 148). Each evaluator’s team score is standardized across teams (mean 0, s.d. 1); AI scores are standardized within model, averaged over models, and then re-standardized. Column 4 is the difference between the AI and human z-scores, so it measures relative rather than absolute leniency. The proposal-count row is from a separate model that adds the rater-coded proposal count to the condition and task indicators. Panel B stacks the raw human and pooled AI team scores (296 observations) and regresses them on proposal count, an AI indicator and their interaction, with condition and task fixed effects that are allowed to differ between the two scales, and team-clustered standard errors; brackets are 95% confidence intervals. The ten models are Claude Sonnet 4.6, Claude Opus 4.6 and 4.7, GPT-5.5 and GPT-5.5 Pro, Gemini 3.1 Flash and Pro, DeepSeek V3 and V4 Pro, and Kimi K2.6. The experimental assistant ran on DeepSeek V3.2; column 3 drops DeepSeek V3, and the last row of Panel B drops both DeepSeek models. *p < 0.10, **p < 0.05, ***p < 0.01 (two-sided).

Cells found on the page: 60/60 (table_cells).

**Panel Panel A. Condition effects by evaluator (standardized team scores)**

**Panel A. Condition effects by evaluator (standardized team scores)**
|  | (1) Human panel (4 raters) | (2) AI panel (10 models) | (3) AI panel excl. DeepSeek V3 | (4) AI minus human |
|---|---|---|---|---|
| Early-search access (C1) | 0.788*** | 0.703*** | 0.715*** | −0.085 |
| Early-search access (C1) (SE) | (0.238) | (0.230) | (0.228) | (0.230) |
| Later-selection access (C2) | 0.202 | 0.779*** | 0.814*** | 0.577** |
| Later-selection access (C2) (SE) | (0.267) | (0.255) | (0.248) | (0.225) |
| Full-process access (C3) | 0.768*** | 1.411*** | 1.429*** | 0.642*** |
| Full-process access (C3) (SE) | (0.240) | (0.224) | (0.221) | (0.218) |
| Early-search + warning (C5) | 0.509* | 0.577** | 0.586** | 0.068 |
| Early-search + warning (C5) (SE) | (0.269) | (0.235) | (0.231) | (0.232) |
| C1 − C2 | 0.586** | −0.075 | −0.100 | −0.662*** |
| C1 − C2 (SE) | (0.249) | (0.256) | (0.254) | (0.222) |
| Proposal count (added to model) | −0.290*** | −0.144*** | −0.136*** | 0.146*** |
| Proposal count (added to model) (SE) | (0.034) | (0.041) | (0.040) | (0.035) |

**Panel Panel B. Penalty per additional proposal on the original rating scale**

**Panel B. Penalty per additional proposal on the original rating scale**
|  | Human panel | AI panel | Difference (AI − human) |
|---|---|---|---|
| All 10 models | −0.179 [−0.217, −0.141] | −0.063 [−0.097, −0.030] | 0.116 [0.082, 0.150] *** |
| Excluding DeepSeek V3 | −0.179 [−0.217, −0.141] | −0.063 [−0.097, −0.028] | 0.116 [0.082, 0.151] *** |
| Excluding both DeepSeek models | −0.179 [−0.217, −0.141] | −0.059 [−0.094, −0.024] | 0.120 [0.085, 0.155] *** |

### Table A.1 (p. 52) — Numerical analysis of the search–selection model. Parameters: θ ∼ N (4.3, 0.62), n = a = 6, k = 2, B = 1, h(e) = 0 .8√e; 100,000 replications per cell. In every cell early access dominates late access in mean quality, the gap in the best proposal is positive and smaller, and the gap in total quality is negative, as Proposition A.1 states for ρ = 1.

Cells found on the page: 60/60 (table_cells).

| β | ρ | None | Early | Late | Mean | Best | Total | KL | Early | Late |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 1.0 | 5.439 | 5.691 | 4.726 | 0.965 | 0.284 | −26.43 | 8.00 | 0.500 | 0.125 |
| 0.0 | 0.6 | 5.437 | 5.690 | 4.860 | 0.831 | 0.291 | −15.71 | 5.60 | 0.500 | 0.189 |
| 0.3 | 1.0 | 5.438 | 5.689 | 4.767 | 0.922 | 0.242 | −26.76 | 8.00 | 0.500 | 0.163 |
| 0.3 | 0.6 | 5.437 | 5.688 | 4.911 | 0.778 | 0.240 | −15.98 | 5.60 | 0.500 | 0.245 |
| 0.6 | 1.0 | 5.438 | 5.689 | 4.801 | 0.888 | 0.208 | −27.03 | 8.00 | 0.500 | 0.200 |
| 0.6 | 0.6 | 5.438 | 5.689 | 4.952 | 0.738 | 0.201 | −16.24 | 5.60 | 0.500 | 0.302 |

### Table A.2 (p. 53) — Optimal retention of a late option (Lemma 1). Parameters as in Table A.1: θ ∼ N (4.3, 0.62), h(e) = 0.8√e, a portfolio of K = 2 proposals holding the two best of six own ideas, perceived quantity credit γT = 0.35, and comparison time τ = 0.10 (in units of the selection-stage development budget, B = 1). The benefit of comparing is E[(ˆθ − θ)+]/(K + 1); the cost is h(R/K) − h((R − τ)/K). ∆(µ, R) ≥ 0 means that an average option is worth keeping if it is not compared. Retention is 1 when the option is kept without comparison and 1 − F (ˆθ) when it is compared.

Cells found on the page: 48/48 (table_cells).

| Remaining time R | Cutoff ˆθ | ∆(µ, R) | Benefit of comparing | Cost of comparing | Decision | Retention ρ(R) |
|---|---|---|---|---|---|---|
| 0.15 | 3.94 | 0.119 | 0.0340 | 0.0926 | Keep without comparing | 1.00 |
| 0.20 | 3.96 | 0.113 | 0.0357 | 0.0741 | Keep without comparing | 1.00 |
| 0.30 | 3.99 | 0.103 | 0.0388 | 0.0569 | Keep without comparing | 1.00 |
| 0.40 | 4.02 | 0.094 | 0.0415 | 0.0479 | Keep without comparing | 1.00 |
| 0.50 | 4.04 | 0.086 | 0.0441 | 0.0422 | Compare | 0.67 |
| 0.60 | 4.06 | 0.079 | 0.0464 | 0.0382 | Compare | 0.65 |
| 0.80 | 4.10 | 0.067 | 0.0509 | 0.0327 | Compare | 0.63 |
| 1.00 | 4.13 | 0.056 | 0.0551 | 0.0290 | Compare | 0.61 |

*Notes:* Threshold R∗ for comparison time τ: τ = 0.05: 0.19; τ = 0.10: 0.48; τ = 0.15: 0.78; τ = 0.20: 1.09.

### Table C.1 (p. 57) — Realized allocation of teams to conditions and tasks. The allocation sequence contained ten slots for each of the 15 condition-by-task cells. Two recruited teams did not submit study data because of technical failures and were excluded before rating. Realized cell sizes range from 9 to 11; in C1 one team more than planned completed the backpack-and-pet task and one fewer the shoes-and-map task.

Cells found on the page: 35/35 (table_cells).

| Condition | Backpack + pet | Refrigerator + calendar | Shoes + map | Teams | Participants |
|---|---|---|---|---|---|
| C1 | 11 | 10 | 9 | 30 | 90 |
| C2 | 10 | 10 | 10 | 30 | 90 |
| C3 | 10 | 10 | 10 | 30 | 90 |
| C4 | 10 | 9 | 10 | 29 | 87 |
| C5 | 10 | 10 | 9 | 29 | 87 |
| Total | 51 | 49 | 48 | 148 | 444 |

### Table C.2 (p. 58) — Pretreatment balance across conditions (team means). Entries are means of team-level averages of the registration survey ( n = 148 teams; 444 participants). Ranges in parentheses refer to the summed scale (a single item for AI-use frequency). The p column reports a one-way ANOVA across the five conditions. Joint tests regress the treatment indicator on all ten covariates and task fixed effects within each pair of conditions (linear probability model, HC3 covariance) and test that all covariate coefficients are zero. The omnibus test sums the ten ANOVA F statistics and compares the sum with 2,000 re-randomizations of condition labels within task strata.

Cells found on the page: 60/60 (table_cells).

| Covariate | C1 | C2 | C3 | C5 | C4 | p |
|---|---|---|---|---|---|---|
| Age (years) | 21.41 | 21.50 | 21.46 | 21.60 | 21.97 | 0.783 |
| Share female | 0.711 | 0.744 | 0.800 | 0.667 | 0.759 | 0.339 |
| Generative-AI use frequency (1–5) | 4.12 | 4.17 | 4.09 | 4.14 | 4.08 | 0.901 |
| AI acceptance (7–35) | 25.14 | 24.98 | 25.02 | 25.41 | 24.86 | 0.751 |
| Need for cognition (18–90) | 58.04 | 58.07 | 56.83 | 57.52 | 56.07 | 0.654 |
| Openness (2–10) | 6.88 | 6.94 | 6.61 | 6.91 | 6.57 | 0.349 |
| Conscientiousness (2–10) | 6.84 | 6.92 | 6.59 | 6.90 | 6.72 | 0.586 |
| Extraversion (2–10) | 5.87 | 5.99 | 5.47 | 5.70 | 5.86 | 0.318 |
| Agreeableness (2–10) | 7.66 | 7.53 | 7.80 | 7.89 | 7.80 | 0.402 |
| Emotional stability (2–10) | 6.29 | 5.99 | 5.73 | 6.25 | 6.15 | 0.114 |

*Notes:* Joint orthogonality tests (all ten covariates)
C1 vs. C4: χ2(10) = 11.15 0.346
C2 vs. C4: χ2(10) = 8.81 0.550
C3 vs. C4: χ2(10) = 22.02 0.015
C5 vs. C4: χ2(10) = 6.81 0.743
C1 vs. C2: χ2(10) = 5.27 0.872
Omnibus permutation test, all five conditions 0.657

### Table C.3 (p. 59) — Participant-level pretreatment balance. n = 444 participants (age missing for two). Continuous variables: condition means, one-way ANOVA p, and the largest absolute standardized deviation of a condition mean from the sample mean. Categorical variables: shares, χ2 test p, and Cram´ er’sV . The Big Five dimensions are two-item sums; need for cognition and AI acceptance are summed scales.

Cells found on the page: 60/60 (table_cells).

| Covariate | C1 | C2 | C3 | C5 | C4 | p | Balance statistic |
|---|---|---|---|---|---|---|---|
| Age (years) | 21.41 | 21.51 | 21.46 | 21.60 | 21.97 | 0.649 | 0.144 |
| Generative-AI use frequency (1–5) | 4.12 | 4.17 | 4.09 | 4.14 | 4.08 | 0.915 | 0.070 |
| AI acceptance (7–35) | 25.14 | 24.98 | 25.02 | 25.41 | 24.86 | 0.793 | 0.110 |
| Need for cognition (18–90) | 58.04 | 58.07 | 56.83 | 57.52 | 56.07 | 0.658 | 0.121 |
| Openness (2–10) | 6.88 | 6.94 | 6.61 | 6.91 | 6.57 | 0.306 | 0.139 |
| Conscientiousness (2–10) | 6.84 | 6.92 | 6.59 | 6.90 | 6.72 | 0.585 | 0.133 |
| Extraversion (2–10) | 5.87 | 5.99 | 5.47 | 5.70 | 5.86 | 0.320 | 0.176 |
| Agreeableness (2–10) | 7.66 | 7.53 | 7.80 | 7.89 | 7.80 | 0.336 | 0.162 |
| Emotional stability (2–10) | 6.29 | 5.99 | 5.73 | 6.25 | 6.15 | 0.115 | 0.220 |
| Trust in AI (1–5) | 3.38 | 3.20 | 3.38 | 3.38 | 3.28 | 0.543 | 0.140 |
| AI optimism (1–5) | 3.96 | 3.99 | 3.92 | 4.10 | 3.93 | 0.383 | 0.184 |
| Unease about AI (1–5) | 3.19 | 3.12 | 3.36 | 3.38 | 3.29 | 0.353 | 0.146 |
| Female (share) | 0.711 | 0.744 | 0.800 | 0.667 | 0.759 | 0.330 | V = 0.102 |
| Study level |  |  |  |  |  | 0.087 | V = 0.125 |
| Doctoral | 0.089 | 0.144 | 0.122 | 0.115 | 0.149 |  |  |
| Master’s | 0.211 | 0.189 | 0.289 | 0.333 | 0.368 |  |  |
| Undergraduate | 0.700 | 0.667 | 0.589 | 0.552 | 0.483 |  |  |
| Discipline |  |  |  |  |  | 0.050 | V = 0.133 |
| Agricultural sciences | 0.089 | 0.044 | 0.111 | 0.080 | 0.115 |  |  |
| Engineering and technology | 0.233 | 0.322 | 0.144 | 0.207 | 0.184 |  |  |
| Humanities and arts | 0.156 | 0.089 | 0.167 | 0.161 | 0.161 |  |  |
| Medicine and health | 0.022 | 0.111 | 0.133 | 0.080 | 0.172 |  |  |
| Natural sciences | 0.122 | 0.056 | 0.100 | 0.092 | 0.023 |  |  |
| Social sciences | 0.378 | 0.378 | 0.344 | 0.379 | 0.345 |  |  |

### Table D.1 (p. 63) — Agreement among the four human raters. ICC(2,1) and ICC(2, k) are two-way random-effects, absolute-agreement intraclass correlations for one rater and for the mean of k = 4 raters, computed on units scored by all four raters. α is Krippendorff’s interval alpha using all available ratings. Team-level units are the rater’s mean over a team’s proposals; proposal-level units are individual proposals. Fewer complete units are available for originality quality and text quality because some raters left these items blank for some proposals.

Cells found on the page: 48/48 (table_cells).

| Measure | ICC(2,1) (Team) | ICC(2, k) (Team) | α (Team) | n (Team) | ICC(2,1) (Proposal) | ICC(2, k) (Proposal) | α (Proposal) | n (Proposal) |
|---|---|---|---|---|---|---|---|---|
| Creativity composite | 0.176 | 0.461 | 0.033 | 148 | 0.165 | 0.442 | 0.032 | 387 |
| Originality | 0.185 | 0.476 | 0.065 | 148 | 0.162 | 0.436 | 0.053 | 387 |
| Appropriateness | 0.070 | 0.232 | −0.105 | 148 | 0.081 | 0.260 | −0.077 | 387 |
| Elaboration | 0.183 | 0.473 | 0.044 | 148 | 0.216 | 0.525 | 0.092 | 387 |
| Originality quality | 0.095 | 0.296 | −0.070 | 148 | 0.091 | 0.285 | −0.055 | 387 |
| Text quality | 0.113 | 0.337 | −0.054 | 148 | 0.131 | 0.377 | −0.033 | 386 |

### Table D.2 (p. 64) — Rater characteristics, rater-specific effects, and inter-rater correlations. Raters are labeled in order of increasing mean (severity). Units are the proposals each rater scored (raters differed in how they segmented three submissions). Rater-specific effects are Welch contrasts on each rater’s team means. Correlations are Pearson correlations of team means across raters. All four raters rank early-search above later-selection submissions; rater B’s scores show little difference between AI and no-AI conditions.

Cells found on the page: 32/32 (table_cells).

| Rater | Type | Units | Mean (s.d.) | Hedges g C1–C2 | Hedges g C1–C4 | Hedges g C3–C4 | Correlation A | Correlation B | Correlation C | Correlation D |
|---|---|---|---|---|---|---|---|---|---|---|
| A | Industry expert | 396 | 3.05 (1.24) | 0.57 | 0.88 | 0.52 | – | 0.46 | 0.46 | 0.53 |
| B | Doctoral researcher | 387 | 4.19 (0.92) | 0.24 | 0.12 | 0.30 | 0.46 | – | 0.55 | 0.35 |
| C | Doctoral researcher | 394 | 5.10 (0.74) | 0.72 | 0.62 | 0.58 | 0.46 | 0.55 | – | 0.44 |
| D | Industry expert | 396 | 5.36 (0.97) | 0.40 | 0.72 | 1.01 | 0.53 | 0.35 | 0.44 | – |

### Table D.3 (p. 65) — Codebook for assistant requests. Decision rules: a query that proposes its own idea and also asks for more ideas is coded G; a query that pastes an existing idea and asks to refine it is coded D; naming a given product is D; a request dominated by a length or format instruction is W. Queries were shuffled and stripped of team, condition, stage and time stamps before coding.

Cells found on the page: 1/1 (table_cells).

| Code | Category | Definition | Example queries (translated) |
|---|---|---|---|
| G | Generate new options | Requests new ideas, concepts, directions or alternative products, including the task prompt pasted with a request for designs, “more” or “other” ideas, and new angles. | “What innovative ideas come from combining a refrigerator and a calendar?” “Any other directions? This one is good. Give me some other directions.” |
| D | Develop a specified option | Asks to elaborate, detail, extend, add features to, name, or plan the implementation of an idea already specified. | “Can the service be extended? How would it work?” “Help us define the core user group and the technical challenges.” |
| E | Evaluate or select | Asks to compare options, judge feasibility, cost or market potential, choose the best, or identify flaws. | “Compare the pros and cons of a built-in versus an external calendar screen on the fridge.” “Compared with a real pet, what are its advantages and disadvantages?” |
| W | Write or polish | Asks to rewrite into the submission format, shorten or expand to a length, polish wording, or merge options into one text. | “Expand it into a plan of about 250 characters.” “Write it as one paragraph, in the plainest language everyone can understand.” |
| I | Information or other | Factual or background questions, clarifications, conversational or empty input. | “What are the uses and characteristics of pets?” “Why do you know we are having a team discussion?” |

### Table D.4 (p. 66) — Assistant requests by condition, stage, and type. Counts of coded queries with row percentages. No query occurred outside an assigned window; C4 had no assistant.

Cells found on the page: 54/54 (table_cells).

| Condition | Stage | Generate | Develop | Evaluate | Write | Other | Total |
|---|---|---|---|---|---|---|---|
| Early-search (C1) | S1 | 247 (55.1%) | 121 (27.0%) | 20 (4.5%) | 37 (8.3%) | 23 (5.1%) | 448 |
| Later-selection (C2) | S2 | 122 (29.5%) | 167 (40.4%) | 35 (8.5%) | 78 (18.9%) | 11 (2.7%) | 413 |
| Full-process (C3) | S1 | 256 (58.4%) | 114 (26.0%) | 24 (5.5%) | 17 (3.9%) | 27 (6.2%) | 438 |
| Full-process (C3) | S2 | 36 (11.3%) | 165 (51.7%) | 24 (7.5%) | 64 (20.1%) | 30 (9.4%) | 319 |
| Full-process (C3) | S3 | 12 (8.3%) | 43 (29.9%) | 10 (6.9%) | 60 (41.7%) | 19 (13.2%) | 144 |
| Warning (C5) | S1 | 188 (51.9%) | 113 (31.2%) | 11 (3.0%) | 27 (7.5%) | 23 (6.4%) | 362 |
| All |  | 861 | 723 | 124 | 283 | 133 | 2124 |

### Table E.1 (p. 69) — Inference for the family of eight condition contrasts. The outcome is the calibrated team creativity score ( n = 148). RI is a randomization-inference p value from 10,000 re-randomizations of condition labels between the two compared arms within task strata (studentized difference in means). BH controls the false-discovery rate; Holm and Westfall–Young (WY) step-down max-|t| (10,000 re-randomizations of all five labels within task strata) control the family-wise error rate across all eight contrasts. The family combines confirmatory and exploratory contrasts, so the FWER adjustments are conservative for the focal C1–C2 test.

Cells found on the page: 60/60 (table_cells).

| Contrast | Difference (points) | Hedges g | Unadjusted p Welch | Unadjusted p RI | Adjusted p BH | Adjusted p Holm | Adjusted p WY |
|---|---|---|---|---|---|---|---|
| Early-search vs. no AI (C1–C4) | 0.486 | 0.83 | 0.002 | 0.002 | 0.009 | 0.018 | 0.012 |
| Later-selection vs. no AI (C2–C4) | 0.130 | 0.21 | 0.425 | 0.433 | 0.486 | 1.000 | 0.669 |
| Full-process vs. no AI (C3–C4) | 0.479 | 0.83 | 0.002 | 0.002 | 0.009 | 0.018 | 0.012 |
| Warning vs. no AI (C5–C4) | 0.319 | 0.48 | 0.071 | 0.049 | 0.142 | 0.354 | 0.251 |
| Early-search vs. later-selection (C1–C2) | 0.356 | 0.62 | 0.018 | 0.021 | 0.048 | 0.107 | 0.086 |
| Warning vs. early-search (C5–C1) | −0.167 | −0.27 | 0.297 | 0.271 | 0.417 | 1.000 | 0.669 |
| Full-process vs. early-search (C3–C1) | −0.007 | −0.01 | 0.957 | 0.956 | 0.957 | 1.000 | 0.958 |
| Full-process vs. warning (C3–C5) | 0.160 | 0.26 | 0.313 | 0.301 | 0.417 | 1.000 | 0.669 |

### Table E.2 (p. 70) — Pairwise condition contrasts on rated creativity. Outcome: calibrated team creativity score. Differences and p values from two-sided Welch t-tests; intervals for Hedges g are percentile intervals from 5,000 team-level bootstrap resamples (seed 20261003).

Cells found on the page: 56/56 (table_cells).

| Contrast | n (a/b) | Mean a (s.d.) | Mean b (s.d.) | Difference [95% CI] | Hedges g [95% CI] | p |
|---|---|---|---|---|---|---|
| Early-search vs. no AI (C1–C4) | 30/29 | 4.88 (0.52) | 4.39 (0.64) | 0.486 [0.182, 0.790] | 0.83 [0.33, 1.41] | 0.002 |
| Later-selection vs. no AI (C2–C4) | 30/29 | 4.52 (0.61) | 4.39 (0.64) | 0.130 [ −0.194, 0.455] | 0.21 [ −0.29, 0.73] | 0.425 |
| Full-process vs. no AI (C3–C4) | 30/29 | 4.87 (0.50) | 4.39 (0.64) | 0.479 [0.179, 0.779] | 0.83 [0.35, 1.37] | 0.002 |
| Warning vs. no AI (C5–C4) | 29/29 | 4.71 (0.68) | 4.39 (0.64) | 0.319 [ −0.028, 0.667] | 0.48 [ −0.02, 0.99] | 0.071 |
| Early-search vs. later-selection (C1–C2) | 30/30 | 4.88 (0.52) | 4.52 (0.61) | 0.356 [0.064, 0.648] | 0.62 [0.13, 1.20] | 0.018 |
| Warning vs. early-search (C5–C1) | 29/30 | 4.71 (0.68) | 4.88 (0.52) | −0.167 [−0.485, 0.151] | −0.27 [−0.84, 0.22] | 0.297 |
| Full-process vs. early-search (C3–C1) | 30/30 | 4.87 (0.50) | 4.88 (0.52) | −0.007 [−0.272, 0.257] | −0.01 [−0.55, 0.48] | 0.957 |
| Full-process vs. warning (C3–C5) | 30/29 | 4.87 (0.50) | 4.71 (0.68) | 0.160 [ −0.155, 0.475] | 0.26 [ −0.23, 0.83] | 0.313 |

### Table E.3 (p. 71) — Dimension-level contrasts with the no-AI control and multiplicity adjustment. Coefficients from OLS of each team-level dimension score on condition indicators and task fixed effects (HC3). The family comprises the 20 tests shown (four contrasts with the control × five dimensions); BH and Holm adjustments are applied across all 20.

Cells found on the page: 60/60 (table_cells).

| Dimension | Contrast | Coefficient [95% CI] | Hedges g | p | BH p | Holm p |
|---|---|---|---|---|---|---|
| Originality | C1–C4 | 0.431 [0.093, 0.769] | 0.62 | 0.012 | 0.023 | 0.124 |
| Originality | C2–C4 | 0.068 [ −0.308, 0.443] | 0.10 | 0.724 | 0.724 | 0.839 |
| Originality | C3–C4 | 0.461 [0.128, 0.793] | 0.70 | 0.007 | 0.013 | 0.073 |
| Originality | C5–C4 | 0.332 [ −0.036, 0.700] | 0.44 | 0.077 | 0.103 | 0.469 |
| Appropriateness | C1–C4 | 0.530 [0.292, 0.768] | 1.16 | < 0.001 | < 0.001 | < 0.001 |
| Appropriateness | C2–C4 | 0.188 [ −0.049, 0.425] | 0.42 | 0.120 | 0.150 | 0.602 |
| Appropriateness | C3–C4 | 0.428 [0.182, 0.674] | 0.89 | < 0.001 | 0.002 | 0.010 |
| Appropriateness | C5–C4 | 0.203 [ −0.067, 0.472] | 0.39 | 0.141 | 0.166 | 0.602 |
| Elaboration | C1–C4 | 0.695 [0.388, 1.002] | 1.17 | < 0.001 | < 0.001 | < 0.001 |
| Elaboration | C2–C4 | 0.326 [ −0.023, 0.675] | 0.49 | 0.067 | 0.096 | 0.469 |
| Elaboration | C3–C4 | 0.579 [0.259, 0.898] | 0.92 | < 0.001 | 0.002 | 0.006 |
| Elaboration | C5–C4 | 0.338 [0.012, 0.664] | 0.54 | 0.042 | 0.065 | 0.339 |
| Originality quality | C1–C4 | 0.483 [0.195, 0.772] | 0.80 | 0.001 | 0.003 | 0.014 |
| Originality quality | C2–C4 | 0.123 [ −0.176, 0.423] | 0.22 | 0.419 | 0.441 | 0.839 |
| Originality quality | C3–C4 | 0.442 [0.162, 0.723] | 0.82 | 0.002 | 0.005 | 0.026 |
| Originality quality | C5–C4 | 0.347 [0.036, 0.657] | 0.55 | 0.029 | 0.048 | 0.257 |
| Text quality | C1–C4 | 0.502 [0.247, 0.758] | 1.02 | < 0.001 | < 0.001 | 0.002 |
| Text quality | C2–C4 | 0.183 [ −0.081, 0.447] | 0.36 | 0.175 | 0.195 | 0.602 |
| Text quality | C3–C4 | 0.408 [0.133, 0.683] | 0.75 | 0.004 | 0.008 | 0.044 |
| Text quality | C5–C4 | 0.456 [0.221, 0.692] | 1.01 | < 0.001 | < 0.001 | 0.003 |

### Table E.4 (p. 72) — Leave-one-rater-out estimates under two aggregation rules. Left panel: Hedges g and Welch p from contrasts on the mean of the three remaining raters’ team scores (score-point estimates and intervals are in Table 7 of the main text). Right panel: Hedges g with 95% interval after re-estimating rater severity on the remaining three raters’ proposal-level ratings (REML linear mixed model with crossed random intercepts for proposals, raters, teams and tasks; severities are the centered predicted rater effects), averaging the adjusted ratings to teams and bootstrapping teams 5,000 times. Under both rules, every interval for the C1–C2 contrast excludes zero.

Cells found on the page: 24/24 (table_cells).

| Dropped rater | Mean of remaining raters C1–C2 | Mean of remaining raters C1–C4 | Mean of remaining raters C3–C4 | Severity-adjusted mixed model C1–C2 | Severity-adjusted mixed model C1–C4 | Severity-adjusted mixed model C3–C4 |
|---|---|---|---|---|---|---|
| A | 0.54 (0.039) | 0.65 (0.015) | 0.88 (0.001) | 0.550 [0.045, 1.080] | 0.633 [0.139, 1.183] | 0.882 [0.410, 1.418] |
| B | 0.68 (0.010) | 0.93 ( < 0.001) | 0.89 (0.001) | 0.692 [0.218, 1.280] | 0.931 [0.419, 1.546] | 0.887 [0.391, 1.483] |
| C | 0.54 (0.038) | 0.82 (0.003) | 0.79 (0.003) | 0.544 [0.030, 1.115] | 0.804 [0.304, 1.397] | 0.790 [0.316, 1.369] |
| D | 0.62 (0.017) | 0.74 (0.006) | 0.61 (0.022) | 0.590 [0.117, 1.172] | 0.706 [0.216, 1.283] | 0.608 [0.134, 1.101] |

### Table E.5 (p. 73) — Condition contrasts within each task. Entries are score-point differences, with Hedges g and Welch p in parentheses (9–11 teams per cell). The interaction test compares OLS models with and without task-by-condition interactions. The timing contrast is positive in all three tasks; cell-level estimates are imprecise by construction.

Cells found on the page: 15/15 (table_cells).

| Task | C1–C2 | C1–C4 | C2–C4 | C3–C4 | C5–C4 |
|---|---|---|---|---|---|
| Backpack + pet accessory | 0.17 (0.24; 0.594) | 0.58 (1.22; 0.009) | 0.41 (0.57; 0.207) | 0.65 (1.41; 0.004) | 0.31 (0.51; 0.250) |
| Refrigerator + calendar | 0.64 (1.20; 0.013) | 0.20 (0.31; 0.489) | −0.44 (−0.79; 0.101) | 0.07 (0.10; 0.815) | 0.27 (0.36; 0.417) |
| Shoes + map | 0.28 (0.57; 0.216) | 0.65 (1.09; 0.022) | 0.37 (0.63; 0.161) | 0.67 (1.21; 0.013) | 0.33 (0.57; 0.200) |

*Notes:* Task × condition interaction: F (8, 133) = 1.22, p = 0.289

### Table E.6 (p. 74) — The value of the submitted portfolio under alternative aggregations. OLS with task fixed effects and HC3 standard errors. For each rater, the creativity composite of a team’s proposals is averaged (column 1), maximized (column 2) or summed (column 3); the rater-level values are then averaged over the four raters. Column 1 reproduces the primary outcome. Column 4 is the rater-coded number of proposals. Columns 2–4 are implications of the search–selection framework (Section 2) rather than separate confirmatory outcomes. *p < 0.10, **p < 0.05, ***p < 0.01 (two-sided).

Cells found on the page: 60/60 (table_cells).

|  | (1) Mean proposal score (primary) | (2) Best proposal score | (3) Total score (sum) | (4) Number of proposals |
|---|---|---|---|---|
| Early-search access (C1) | 0.486*** | 0.646*** | 4.25*** | 0.74* |
| Early-search access (C1) (SE) | (0.147) | (0.129) | (1.63) | (0.43) |
| Later-selection access (C2) | 0.124 | 0.426*** | 6.31*** | 1.53*** |
| Later-selection access (C2) (SE) | (0.165) | (0.129) | (1.95) | (0.54) |
| Full-process access (C3) | 0.473*** | 0.541*** | 2.85 | 0.39 |
| Full-process access (C3) (SE) | (0.148) | (0.126) | (1.89) | (0.46) |
| Early-search + warning (C5) | 0.313* | 0.366*** | 1.00 | 0.12 |
| Early-search + warning (C5) (SE) | (0.166) | (0.138) | (1.52) | (0.40) |
| C1 − C2 | 0.361** | 0.221* | −2.06 | −0.78 |
| C1 − C2 (SE) | (0.153) | (0.115) | (2.20) | (0.60) |
| Hedges g, C1 vs. C2 | 0.62 | 0.50 | −0.23 | −0.33 |
| C3 − C1 | −0.012 | −0.105 | −1.41 | −0.35 |
| C3 − C1 (SE) | (0.135) | (0.111) | (2.13) | (0.52) |
| Control (C4) mean | 4.392 | 4.699 | 8.81 | 2.10 |
| Adjusted R2 | 0.110 | 0.195 | 0.062 | 0.049 |
| Observations | 148 | 148 | 148 | 148 |

### Table F.1 (p. 77) — Robustness of the funnel measures. Welch tests. Pool measures count distinct ideas in the members’ search-stage drafts under alternative rules; pre-gate text shares are the share of submission sentences matching the team’s search-stage drafts, chat or assistant output. Placebo match rates of the TF–IDF rule against other teams’ pre-gate material in the same task: 2.3% (0.25), 0.8% (0.35, main) and 0.2% (0.50). Embedding thresholds (0.836 and 0.885) are the cosine similarities exceeded by 5% and 1% of placebo matches; the embedding model is multilingual MiniLM, which recognizes paraphrase.

Cells found on the page: 55/55 (table_cells).

| Measure | C1 | C2 | C4 | C1 − C4 | C1 − C2 | C2 − C4 |
|---|---|---|---|---|---|---|
| Pool: ideas in any search-stage draft | 23.50 | 6.30 | 6.69 | +16.81 (< 0.001) | +17.20 (< 0.001) | −0.39 (0.659) |
| Pool: de-duplication at 0.40 | 19.57 | 3.77 | 3.76 | +15.81 (< 0.001) | +15.80 (< 0.001) | +0.01 (0.989) |
| Pool: de-duplication at 0.60 | 19.90 | 3.87 | 4.00 | +15.90 (< 0.001) | +16.03 (< 0.001) | −0.13 (0.820) |
| Pool: embedding de-duplication (0.85) | 18.53 | 3.37 | 3.69 | +14.84 (< 0.001) | +15.17 (< 0.001) | −0.32 (0.527) |
| Pre-gate text share: TF–IDF threshold 0.25 | 0.74 | 0.07 | 0.26 | +0.48 (< 0.001) | +0.67 (< 0.001) | −0.19 (< 0.001) |
| Pre-gate text share: TF–IDF threshold 0.50 | 0.65 | 0.03 | 0.16 | +0.49 (< 0.001) | +0.62 (< 0.001) | −0.12 (< 0.001) |
| Pre-gate text share: embeddings, 5% placebo rate | 0.63 | 0.07 | 0.23 | +0.40 (< 0.001) | +0.55 (< 0.001) | −0.16 (< 0.001) |
| Pre-gate text share: embeddings, 1% placebo rate | 0.54 | 0.04 | 0.11 | +0.42 (< 0.001) | +0.50 (< 0.001) | −0.08 (0.004) |

### Table F.2 (p. 78) — Proposal-level origin and within-condition associations. Each submission is segmented into the number of units the raters scored (353 units in 142 teams; 86% of teams segmented exactly by their own headers or as a single unit, the rest by length). Within multi-unit teams, unit length correlates 0.27 with the raters’ feature count and 0.37 with rated elaboration, which supports the alignment. A unit is of pre-gate origin if at least half of its sentences match the team’s pre-gate material. Panel A: OLS with team-clustered standard errors; the within-team model uses teams with units of both origins. All associations are descriptive.

Cells found on the page: 41/41 (table_cells).

**Panel Panel A. Pre-gate origin and proposal rating (creativity composite, rater mean)**

**Panel A. Pre-gate origin and proposal rating (creativity composite, rater mean)**
| Sample | Model | Estimate (s.e.) | p | Units (teams) |
|---|---|---|---|---|
| all units | condition + task FE | +0.022 (0.090) | 0.805 | 353 (142) |
| all units | within team | +0.027 (0.128) | 0.837 | 167 (42) |
| exact or single segmentation | condition + task FE | +0.058 (0.096) | 0.544 | 292 (127) |
| exact or single segmentation | within team | +0.089 (0.136) | 0.515 | 141 (37) |

**Panel Panel B. Share of proposals of pre-gate origin, by condition (all units)**

**Panel B. Share of proposals of pre-gate origin, by condition (all units)**
| C1 | C5 | C3 | C2 | C4 |
|---|---|---|---|---|
| 0.80 | 0.57 | 0.28 | 0.07 | 0.26 |

**Panel Panel C. Within-condition correlations (Pearson r, p)**

**Panel C. Within-condition correlations (Pearson r, p)**
| Condition | x | y | r (p) | n |
|---|---|---|---|---|
| C2 | late generation requests | share of pool kept | +0.08 (0.667) | 29 |
| C2 | late generation requests | pre-gate text share | +0.18 (0.331) | 30 |
| C2 | pool at the gate | share of pool kept | −0.03 (0.868) | 29 |
| C2 | pool at the gate | pre-gate text share | +0.15 (0.433) | 30 |
| C3 | late generation requests | share of pool kept | +0.05 (0.810) | 30 |
| C3 | late generation requests | pre-gate text share | +0.07 (0.733) | 30 |
| C3 | pool at the gate | share of pool kept | −0.18 (0.353) | 30 |
| C3 | pool at the gate | pre-gate text share | +0.31 (0.100) | 30 |

### Table F.3 (p. 79) — Screening premium implied by the measured pools. The implied premium is σθ[Mk(N) − Mk(N0)] for standard normal order statistics, where N and N0 are the mean pool sizes at the gate (rounded) in the condition and the control, k = 2 ideas are retained, and σθ is the standard deviation of the rater-mean proposal composite multiplied by the square root of its reliability (ICC(2,k) = 0.44). It assumes perfect screening and equal quality of AI and own ideas; it is a check on magnitudes, not an estimate.

Cells found on the page: 24/24 (table_cells).

| Condition | Pool | Control pool | k | σθ | Implied premium (perfect screen) | Observed vs. control | Ratio |
|---|---|---|---|---|---|---|---|
| C1 | 20 | 4 | 2 | 0.473 | 0.461 | 0.486 | 1.06 |
| C3 | 13 | 4 | 2 | 0.473 | 0.356 | 0.479 | 1.35 |
| C5 | 14 | 4 | 2 | 0.473 | 0.375 | 0.319 | 0.85 |

### Table G.1 (p. 83) — Calibration of the tracing rule. Each assistant idea unit is compared with its own team’s final submission and with the submission of every other team that worked on the same task. The placebo match rate is the share of unit–other-team pairs in which some sentence pair reaches the threshold; it is the false-positive rate of the rule. Embedding thresholds (multilingual MiniLM, cosine similarity of normalized sentence embeddings) are set so that their placebo match rates equal those of the TF–IDF thresholds named in parentheses.

Cells found on the page: 36/36 (table_cells).

| Similarity measure | Threshold | Placebo match rate (other teams’ submissions) | Match rate (own submission) |
|---|---|---|---|
| TF–IDF (character 2–3 grams) | 0.250 | 1.1% | 21.1% |
| TF–IDF (character 2–3 grams) | 0.300 | 0.6% | 18.3% |
| TF–IDF (character 2–3 grams) (main) | 0.350 | 0.4% | 16.4% |
| TF–IDF (character 2–3 grams) | 0.400 | 0.2% | 15.0% |
| TF–IDF (character 2–3 grams) | 0.500 | 0.1% | 12.8% |
| TF–IDF (character 2–3 grams) | 0.700 | 0.0% | 9.6% |
| Sentence embeddings (matched to TF–IDF 0.25) | 0.864 | 1.1% | 14.8% |
| Sentence embeddings (matched to TF–IDF 0.35) | 0.896 | 0.4% | 11.6% |
| Sentence embeddings (matched to TF–IDF 0.50) | 0.924 | 0.1% | 9.3% |

### Table G.2 (p. 84) — Robustness of the tracing results. Entries are differences in percentage points of idea units, from unit-level linear probability models with task fixed effects and team-clustered standard errors; “Type FE” adds fixed effects for the five request types. Near-verbatim uses a TF–IDF similarity of 0.70 (for embeddings, the threshold with the same placebo match rate). Generation rows restrict to units from requests for new options, so request-type fixed effects do not apply. *p < 0.10, **p < 0.05, ***p < 0.01.

Cells found on the page: 60/60 (table_cells).

| Contrast (window) | Raw Entered submission | Type FE Entered submission | Raw Near-verbatim | Type FE Near-verbatim | Raw Entered unshared | Type FE Entered unshared |
|---|---|---|---|---|---|---|
| TF–IDF, threshold 0.25 |  |  |  |  |  |  |
| C2 (S2) − C1 (S1) | +10.7*** | +6.3* | +6.1** | +3.4 | +4.5*** | +3.8** |
| C2 (S2) − C1 (S1), generation requests | +8.0** | – | +2.2 | – | +3.7** | – |
| C2 (S2) − C3 (S2) | +0.8 | +1.9 | +6.6** | +8.0*** | −5.1** | −4.9* |
| C3 (S2) − C3 (S1) | +17.3*** | +10.0*** | +4.9*** | +1.6 | +10.1*** | +8.8*** |
| TF–IDF, threshold 0.35 (main) |  |  |  |  |  |  |
| C2 (S2) − C1 (S1) | +8.3*** | +4.2 | +6.1** | +3.4 | +5.1*** | +3.3** |
| C2 (S2) − C1 (S1), generation requests | +4.1 | – | +2.2 | – | +2.3 | – |
| C2 (S2) − C3 (S2) | +2.7 | +4.2 | +6.6** | +8.0*** | −2.0 | −1.2 |
| C3 (S2) − C3 (S1) | +13.0*** | +7.0** | +4.9*** | +1.6 | +8.5*** | +5.9*** |
| TF–IDF, threshold 0.50 |  |  |  |  |  |  |
| C2 (S2) − C1 (S1) | +7.1*** | +3.7 | +6.1** | +3.4 | +6.7*** | +3.8* |
| C2 (S2) − C1 (S1), generation requests | +2.6 | – | +2.2 | – | +2.0 | – |
| C2 (S2) − C3 (S2) | +5.6* | +6.9** | +6.6** | +8.0*** | +3.5 | +4.8 |
| C3 (S2) − C3 (S1) | +7.8*** | +3.7 | +4.9*** | +1.6 | +6.4*** | +2.2 |
| Embeddings, placebo-matched to TF–IDF 0.25 |  |  |  |  |  |  |
| C2 (S2) − C1 (S1) | +7.6** | +4.4 | +6.2** | +3.8* | +6.5** | +3.5 |
| C2 (S2) − C1 (S1), generation requests | +5.1* | – | +2.3 | – | +3.6 | – |
| C2 (S2) − C3 (S2) | +2.8 | +3.6 | +6.4** | +7.5*** | +1.5 | +2.6 |
| C3 (S2) − C3 (S1) | +10.3*** | +4.5* | +3.6*** | +1.5 | +9.1*** | +3.5 |
| Embeddings, placebo-matched to TF–IDF 0.35 |  |  |  |  |  |  |
| C2 (S2) − C1 (S1) | +7.4** | +4.5* | +6.2** | +3.8* | +6.0** | +3.0 |
| C2 (S2) − C1 (S1), generation requests | +4.1* | – | +2.3 | – | +2.7 | – |
| C2 (S2) − C3 (S2) | +4.7 | +5.8 | +6.4** | +7.5*** | +3.7 | +4.9 |
| C3 (S2) − C3 (S1) | +7.6*** | +3.5 | +3.6*** | +1.5 | +6.7*** | +2.4 |
| Embeddings, placebo-matched to TF–IDF 0.50 |  |  |  |  |  |  |
| C2 (S2) − C1 (S1) | +6.8** | +4.4* | +6.2** | +3.8* | +6.2** | +3.6 |
| C2 (S2) − C1 (S1), generation requests | +3.7* | – | +2.3 | – | +2.8 | – |
| C2 (S2) − C3 (S2) | +5.6* | +6.4** | +6.4** | +7.5*** | +5.1* | +6.0** |
| C3 (S2) − C3 (S1) | +5.8*** | +3.0 | +3.6*** | +1.5 | +5.2*** | +2.4 |

### Table G.3 (p. 85) — Timing within the access window. Unit-level linear probability models of the outcome on minutes elapsed in the window, a selection-window indicator and its interaction with minutes, with team fixed effects and team-clustered standard errors ( p in parentheses). Units from the search windows of C1, C3 and C5 and the selection windows of C2 and C3. Lemma 1 implies a steeper slope in the selection window for options kept without comparison; the differences are small, all but one positive, and none is significant at the 5% level.

Cells found on the page: 18/18 (table_cells).

| Outcome | Units | Slope per minute, search window (pp) | Difference in slope, selection window (pp) | Units N |
|---|---|---|---|---|
| Entered submission | all units | +1.04 (< 0.001) | +0.39 (0.259) | 7,973 |
| Entered submission | generation requests only | +0.48 (0.010) | +0.55 (0.510) | 3,551 |
| Near-verbatim | all units | +0.70 (< 0.001) | +0.24 (0.413) | 7,973 |
| Near-verbatim | generation requests only | +0.37 (0.010) | −0.12 (0.794) | 3,551 |
| Entered unshared | all units | +0.38 (0.002) | +0.38 (0.088) | 7,973 |
| Entered unshared | generation requests only | +0.07 (0.361) | +0.93 (0.175) | 3,551 |

### Table G.4 (p. 86) — AI-derived content, its pricing by the two panels, and typicality. Panel A: each submission sentence is matched to its most similar assistant idea unit of the same team (TF–IDF, threshold 0.35); it is AI-derived if the match reaches the threshold and never shared if that unit did not reappear in the team chat; p values in parentheses. Matched against the assistant output of five other teams in the same task, the same rule classifies 1.4% of submission sentences as AI-derived (against 71.7% for the team’s own output). Panel B: OLS of standardized team scores on the three variables with condition and task fixed effects ( n = 148; HC3 standard errors in parentheses); because condition is held fixed, these are descriptive associations. Panel C: mean TF–IDF similarity of a submission to the other submissions in its task, and to the pooled assistant output received by other teams in its task; defined for every team, so the contrasts preserve randomization ( p in parentheses).

Cells found on the page: 27/27 (table_cells).

**Panel Panel A. Content shares (team means; Welch tests)**

**Panel A. Content shares (team means; Welch tests)**
|  | C2 − C1 | C2 − C3 | C1 − C4 | C5 − C1 |
|---|---|---|---|---|
| AI-derived share of submission sentences | +0.167 (0.008) | −0.110 (0.009) | +0.650 (< 0.001) | −0.182 (0.020) |
| of which never shared in chat | +0.062 (0.236) | −0.201 (0.005) | +0.133 (0.001) | −0.049 (0.260) |
| of which shared in chat | +0.104 (0.088) | +0.091 (0.187) | +0.517 (< 0.001) | −0.133 (0.058) |

**Panel Panel B. Association with standardized team scores within conditions**

**Panel B. Association with standardized team scores within conditions**
| Measure | Human panel | Language-model panel | AI − human |
|---|---|---|---|
| AI-derived, never shared | +1.392 (0.363) | +1.785 (0.367) | +0.393 (0.365) |
| AI-derived, shared | +1.115 (0.311) | +0.976 (0.352) | −0.140 (0.323) |
| Number of proposals | −0.290 (0.030) | −0.159 (0.038) | +0.131 (0.038) |

**Panel Panel C. Typicality (TF–IDF similarity; differences from the no-AI control, task fixed effects)**

**Panel C. Typicality (TF–IDF similarity; differences from the no-AI control, task fixed effects)**
|  | C1 | C2 | C2 − C1 |
|---|---|---|---|
| Similarity to other teams’ submissions | +0.0030 (0.120) | +0.0023 (0.232) | −0.0007 (0.754) |
| Similarity to other teams’ assistant output | +0.0297 (< 0.001) | +0.0325 (< 0.001) | +0.0028 (0.634) |

### Table H.1 (p. 89) — Exploratory decomposition of condition effects through process variables. The a path is the task-adjusted effect of the access indicator on the process variable (in the variable’s units); the b path is the adjusted association between the process variable and creativity; total and direct effects are the indicator’s coefficients without and with the process variable; indirect effects use percentile intervals from 5,000 team bootstraps. Stage-1 and Stage-2 indicators follow the saturated coding (C1, C3, C5 and C2, C3, respectively). All process variables are post-treatment, so these are descriptive decompositions rather than mediation estimates. Rows below the line show that total interaction volume carries no indirect association.

Cells found on the page: 60/60 (table_cells).

| Process variable | Indicator | n | a | p a | b | p b | Total | Direct | Indirect a × b [95% CI] |
|---|---|---|---|---|---|---|---|---|---|
| Semantic dispersion | Stage-1 AI | 148 | 0.033 | < 0.001 | 4.191 | 0.020 | 0.486 | 0.346 | 0.140 [0.019, 0.268] |
| Stage-1 chat (1,000 characters) | Stage-1 AI | 148 | 1.022 | < 0.001 | 0.115 | 0.031 | 0.486 | 0.368 | 0.117 [0.021, 0.247] |
| Rater-coded proposal count | Stage-2 AI | 148 | 1.526 | 0.005 | −0.179 | < 0.001 | 0.124 | 0.398 | −0.273 [−0.462, −0.097] |
| Chat messages, all stages | Stage-1 AI | 148 | −15.9 | 0.109 | 0.0009 | 0.468 | 0.486 | 0.501 | −0.015 [−0.072, 0.028] |
| Chat messages, all stages | Stage-2 AI | 148 | −13.3 | 0.242 | 0.0009 | 0.468 | 0.124 | 0.137 | −0.012 [−0.066, 0.030] |
| Chat characters, all stages (1,000) | Stage-1 AI | 148 | 2.037 | < 0.001 | 0.030 | 0.360 | 0.486 | 0.425 | 0.060 [ −0.041, 0.186] |
| Chat characters, all stages (1,000) | Stage-2 AI | 148 | 1.802 | < 0.001 | 0.030 | 0.360 | 0.124 | 0.071 | 0.053 [ −0.034, 0.182] |
| Assistant queries, all stages | Stage-1 AI | 148 | 15.0 | < 0.001 | 0.012 | 0.143 | 0.486 | 0.311 | 0.175 [ −0.061, 0.426] |
| Assistant queries, all stages | Stage-2 AI | 148 | 13.8 | < 0.001 | 0.012 | 0.143 | 0.124 | −0.036 | 0.161 [ −0.055, 0.399] |

### Table H.2 (p. 90) — Engagement with assistant outputs. Semantic proximity is the similarity between a team’s final submission and the assistant outputs it received (sentence embeddings, cosine similarity; robustness with TF–IDF vectors). Embedding- and TF–IDF-based team measures correlate at r = 0.91–0.92. All models use HC3 standard errors. Proximity is undefined for the no-AI control, so Panels B and C are observational comparisons among assistant users and do not preserve randomization; one assigned C5 team that never used the assistant is excluded.

Cells found on the page: 39/39 (table_cells).

**Panel Panel A. Share of submission sentences whose nearest source is an assistant output**

**Panel A. Share of submission sentences whose nearest source is an assistant output**
| Condition | Embedding | TF–IDF |
|---|---|---|
| Early-search (C1) | 0.130 [0.073, 0.187] | 0.116 [0.053, 0.179] |
| Later-selection (C2) | 0.258 [0.176, 0.340] | 0.260 [0.171, 0.350] |
| Full-process (C3) | 0.391 [0.296, 0.487] | 0.388 [0.265, 0.511] |
| Warning (C5) | 0.125 [0.069, 0.180] | 0.060 [0.027, 0.093] |

**Panel Panel B. Condition differences in semantic proximity among assistant users ( n = 118; reference C1)**

**Panel B. Condition differences in semantic proximity among assistant users ( n = 118; reference C1)**
| Contrast | Estimate (s.e.) | 95% CI | p |
|---|---|---|---|
| C2 vs. C1 | 0.051 (0.017) | [0.017, 0.084] | 0.003 |
| C3 vs. C1 | 0.081 (0.016) | [0.050, 0.113] | < 0.001 |
| C5 vs. C1 | −0.064 (0.023) | [ −0.109, −0.020] | 0.005 |

**Panel Panel C. Association of proximity with rated creativity (condition and task fixed effects)**

**Panel C. Association of proximity with rated creativity (condition and task fixed effects)**
| Measure | n | Estimate [95% CI] | p |
|---|---|---|---|
| Embedding proximity (standardized) | 118 | 0.349 [0.116, 0.583] | 0.003 |
| adding three interaction-volume controls | 118 | 0.431 [0.187, 0.676] | < 0.001 |
| TF–IDF proximity (score points per s.d.) | 118 | 0.198 [0.060, 0.336] | 0.005 |
| Maximum sentence proximity (score points per s.d.) | 118 | 0.182 [0.073, 0.292] | 0.001 |
| AI-derived sentence share, embedding | 148 | −0.059 [−0.168, 0.050] | 0.286 |

### Table I.1 (p. 92) — The language-model evaluator panel. Each model scored the 394 proposal units of the locked template once at temperature 0.1, using the human rubric, the full submission text, the expected number of proposals, and a JSON response schema. Mean and s.d. refer to the 1–7 composite; share ≥ 6 is the fraction of proposals scored 6 or higher. Agreement statistics compare each model with the mean human composite for the same proposal; mean difference is AI minus human. Because ICC(2, k) rises with the number of raters, the panel’s higher reliability is not evidence of validity.

Cells found on the page: 60/60 (table_cells).

| Model | Family | Mean | s.d. | Share ≥ 6 | Pearson r | Spearman ρ | Mean diff. |
|---|---|---|---|---|---|---|---|
| Claude Sonnet 4.6 | Claude | 4.53 | 0.80 | 0.010 | 0.483 | 0.427 | 0.11 |
| Claude Opus 4.6 | Claude | 4.72 | 0.76 | 0.028 | 0.395 | 0.325 | 0.30 |
| Claude Opus 4.7 | Claude | 5.42 | 0.75 | 0.208 | 0.516 | 0.430 | 0.99 |
| GPT-5.5 | GPT | 5.17 | 0.78 | 0.117 | 0.565 | 0.514 | 0.74 |
| GPT-5.5 Pro | GPT | 5.16 | 0.81 | 0.137 | 0.548 | 0.499 | 0.74 |
| Gemini 3.1 Flash | Gemini | 4.86 | 0.81 | 0.048 | 0.562 | 0.503 | 0.44 |
| Gemini 3.1 Pro | Gemini | 5.08 | 0.84 | 0.102 | 0.548 | 0.484 | 0.65 |
| DeepSeek V3 | DeepSeek | 6.14 | 0.88 | 0.635 | 0.442 | 0.399 | 1.72 |
| DeepSeek V4 Pro | DeepSeek | 5.62 | 0.82 | 0.299 | 0.508 | 0.437 | 1.20 |
| Kimi K2.6 | Kimi | 5.01 | 0.91 | 0.135 | 0.402 | 0.352 | 0.58 |

*Notes:* Mean cross-family correlation between models: r = 0.673 (39 pairs; range 0.384–0.799); within family: r = 0.755 (6 pairs). Reliability: AI panel ICC(2, k)= 0.913 (10 models), 0.939 excluding DeepSeek V3; human panel ICC(2, k)= 0.442 (4 raters). Measurement invariance across evaluator types (CFA): metric CFI = 0 .991, RMSEA = 0 .103; scalar CFI = 0 .985, RMSEA = 0 .093.

### Table I.2 (p. 93) — Evaluators that credit breadth. Upper panel: the human team score plus γ points per rater-coded proposal (Corollary 1). The timing gap vanishes at γ∗ = 0.46, the C1–C2 difference in the human score divided by the C2–C1 difference in proposals. Lower panel: originality = 0 .6×quality + 0.4× a score for the number of proposals (1 = 2, 2 = 4, 3 = 6, ≥ 4 = 7), and creativity is the unweighted mean of originality, appropriateness and elaboration, computed per rater and averaged. Welch tests.

Cells found on the page: 52/52 (table_cells).

**Panel Upper panel**

**Upper panel**
| Credit γ per proposal | C1 − C2 [95% CI] | p | Hedges g | C2 − C4 | p |
|---|---|---|---|---|---|
| 0.0 | 0.356 [0.064, 0.648] | 0.018 | 0.62 | 0.130 | 0.425 |
| 0.1 | 0.279 [0.047, 0.512] | 0.019 | 0.61 | 0.283 | 0.043 |
| 0.2 | 0.203 [ −0.022, 0.428] | 0.076 | 0.46 | 0.436 | 0.001 |
| 0.3 | 0.126 [ −0.147, 0.399] | 0.359 | 0.24 | 0.589 | < 0.001 |
| 0.4 | 0.049 [ −0.306, 0.405] | 0.782 | 0.07 | 0.742 | < 0.001 |
| 0.5 | −0.027 [−0.481, 0.427] | 0.905 | −0.03 | 0.895 | < 0.001 |

**Panel Equal-weight composite whose originality score credits the number of proposals**

**Equal-weight composite whose originality score credits the number of proposals**
| Contrast | Difference [95% CI] | p | Hedges g |
|---|---|---|---|
| C1–C2 | 0.231 [0.040, 0.423] | 0.019 | 0.62 |
| C1–C4 | 0.604 [0.433, 0.774] | < 0.001 | 1.82 |
| C2–C4 | 0.372 [0.185, 0.560] | < 0.001 | 1.02 |
| C3–C4 | 0.445 [0.265, 0.624] | < 0.001 | 1.27 |

### Table I.3 (p. 94) — Sources of the divergence between the human and language-model panels.Panel A: OLS with task fixed effects and HC3 standard errors ( n = 148); the dependent variable is the difference between the standardized model-panel and human-panel team scores (Table 8, column 4 of the main text). Proposal count is rater-coded; AI share is the share of submission sentences whose nearest source is an assistant output (sentence embeddings; zero without access); rated text quality is the human team mean, centered. Panel B: Welch contrasts of standardized team scores ( p in parentheses); model-panel dimension scores are standardized within model, averaged over models, and re-standardized; the last column is the correlation of the two panels’ team scores across all 148 teams. *p < 0.10, **p < 0.05, ***p < 0.01.

Cells found on the page: 44/44 (table_cells).

**Panel Panel A. AI-minus-human gap (standardized) regressed on condition and submission features**

**Panel A. AI-minus-human gap (standardized) regressed on condition and submission features**
| Specification | C1 − C2 | C2 | C3 | Added variables | Adj. R2 |
|---|---|---|---|---|---|
| Conditions only | −0.662*** | +0.577** | +0.642*** | – | 0.107 |
| + proposal count | −0.547** | +0.354 | +0.585*** | proposals +0.146*** | 0.207 |
| + AI-derived sentence share | −0.591*** | +0.434* | +0.426* | AI share +0.553 | 0.115 |
| + both | −0.527** | +0.312 | +0.514** | proposals +0.142***; AI share +0.187 | 0.203 |
| + both + rated text quality | −0.455** | +0.431* | +0.629** | proposals +0.086*; AI share +0.283; text quality −0.322** | 0.228 |

**Panel Panel B. Timing contrast C1 − C2 by dimension (standardized team scores)**

**Panel B. Timing contrast C1 − C2 by dimension (standardized team scores)**
| Dimension | Human panel | Model panel | AI − human | Correlation of panels |
|---|---|---|---|---|
| Originality quality | +0.60 (0.017) | +0.02 (0.947) | −0.58 (0.020) | 0.49 |
| Appropriateness | +0.69 (0.002) | −0.16 (0.472) | −0.84 (0.005) | 0.13 |
| Elaboration | +0.52 (0.053) | +0.13 (0.602) | −0.38 (0.060) | 0.64 |
| Text quality | +0.54 (0.048) | +0.18 (0.461) | −0.36 (0.260) | 0.12 |
| Composite | +0.58 (0.018) | −0.08 (0.741) | −0.66 (0.003) | 0.61 |

### Table J.1 (p. 96) — Exploratory moderator screen (eight smallest p values). Each row is a separate model that adds the moderator and its interactions with the Stage-1, Stage-2 and warning indicators to the saturated condition model with task fixed effects (HC3); the moderator is standardized, and cells give b (p). The screen covered all team means, standard deviations and ranges of the registration-survey scales. No adjustment for multiplicity is applied, and none of these interactions would survive one; we report them for transparency and do not interpret them.

Cells found on the page: 24/24 (table_cells).

| Team-level moderator | Stage-1 AI × moderator | Stage-2 AI × moderator | Warning × moderator |
|---|---|---|---|
| AI-use frequency, mean | −0.021 (0.844) | 0.332 (0.002) | 0.281 (0.105) |
| Conscientiousness, s.d. | 0.031 (0.795) | −0.141 (0.218) | −0.306 (0.013) |
| Conscientiousness, range | 0.032 (0.784) | −0.141 (0.208) | −0.311 (0.016) |
| AI optimism, mean | −0.052 (0.576) | 0.205 (0.026) | 0.197 (0.246) |
| Prefer AI interaction, mean | −0.062 (0.599) | −0.241 (0.029) | −0.220 (0.290) |
| Emotional stability, mean | −0.250 (0.034) | 0.017 (0.883) | 0.144 (0.291) |
| Openness, range | −0.017 (0.877) | 0.221 (0.036) | −0.064 (0.608) |
| AI better at work, mean | −0.264 (0.036) | 0.158 (0.199) | 0.252 (0.228) |

### Figure 1 (p. 33) — Experimental design. Teams worked for 40 minutes in three platform-enforced stages. Colored cells mark when the assistant was available. All conditions used the same model (DeepSeek V3.2, temperature 0.1) with the same stage-specific system prompts.

A flowchart representing stages without directly mapped numerical effect or arm values for extraction beyond condition labels.

### Figure 2 (p. 34) — Rated creativity by AI-access schedule. Points are teams (n = 148); diamonds are condition means with 95% confidence intervals. Brackets report Hedges g and two-sided Welch p values.

Shows mean rated creativity composites across 5 conditions with specified contrast statistics.

| label | value |
|---|---|
| No AI (C4) | 4.39 |
| Early-search (C1) | 4.88 |
| Later-selection (C2) | 4.52 |
| Full-process (C3) | 4.87 |
| Early-search + warning (C5) | 4.71 |
| Timing contrast: g = | 0.62 |
| Timing contrast p = | 0.018 |
| g = | 0.83 |
| p = | 0.002 |

Numbers found on the page: 9/9.

### Figure 3 (p. 35) — The idea funnel. (a) Distinct ideas in the members’ last personal drafts of the search stage (the pool at the gate); gray segments are the team’s own ideas and colored segments ideas derived from the assistant’s search-stage output; bars are means and lines 95% confidence intervals of the total. (b) Share of pool ideas that reappear in the final submission. (c) Share of submission sentences that match the team’s search-stage drafts, chat, or assistant output. Early: early-search access (C1); Warning: early-search access with warning (C5); Full: full-process access (C3); Late: later-selection access (C2). Points are condition means with 95% confidence intervals.

Bar and point charts showing idea funnel tracking metrics for each condition.

| label | value |
|---|---|
| Early (Distinct ideas at the gate) | 19.8 |
| Warning (Distinct ideas at the gate) | 13.6 |
| Full (Distinct ideas at the gate) | 12.5 |
| Late (Distinct ideas at the gate) | 3.8 |
| No AI (Distinct ideas at the gate) | 3.9 |
| Early (Share of pool ideas) | 32% |
| Warning (Share of pool ideas) | 35% |
| Full (Share of pool ideas) | 25% |
| Late (Share of pool ideas) | 11% |
| No AI (Share of pool ideas) | 32% |
| Early (Share of submission text) | 71% |
| Warning (Share of submission text) | 51% |
| Full (Share of submission text) | 32% |
| Late (Share of submission text) | 5% |
| No AI (Share of submission text) | 22% |

Numbers found on the page: 15/15.

### Figure 4 (p. 36) — How teams used access and what they submitted. (a) Composition of the 2,124 assistant queries within each access window, coded blind to condition, stage, and team; numbers at right are queries per team in the window. (b) Rater-coded proposals per submission; points are teams, diamonds are means with 95% confidence intervals. (c) Proposal count and rated creativity, both residualized on condition and task fixed effects; the line is the OLS fit.

Charts displaying query composition by access window, portfolio breadth by condition, and the regression slope of quality on breadth.

| label | value |
|---|---|
| Full-process (C3), S3 Generate | 8% |
| Full-process (C3), S3 Develop | 30% |
| Full-process (C3), S3 Queries/team | 4.8/team |
| Full-process (C3), S2 Generate | 11% |
| Full-process (C3), S2 Develop | 52% |
| Full-process (C3), S2 Queries/team | 10.6/team |
| Later-selection (C2), S2 Generate | 30% |
| Later-selection (C2), S2 Develop | 40% |
| Later-selection (C2), S2 Queries/team | 13.8/team |
| Full-process (C3), S1 Generate | 58% |
| Full-process (C3), S1 Develop | 26% |
| Full-process (C3), S1 Queries/team | 14.6/team |
| Warning (C5), S1 Generate | 52% |
| Warning (C5), S1 Develop | 31% |
| Warning (C5), S1 Queries/team | 12.5/team |
| Early-search (C1), S1 Generate | 55% |
| Early-search (C1), S1 Develop | 27% |
| Early-search (C1), S1 Queries/team | 14.9/team |
| C4 Proposals per submission | 2.10 |
| C1 Proposals per submission | 2.87 |
| C2 Proposals per submission | 3.63 |
| C3 Proposals per submission | 2.50 |
| C5 Proposals per submission | 2.24 |
| Breadth and rated quality slope | -0.179 per proposal |

Numbers found on the page: 24/24.

### Numbers stated in the text

- p. 3 ✓ “We randomly assigned 148 three-person teams (444 participants) to five schedules of access to the same language model during a 40-minute product-design task with a 15-minute search stage, a 15-minute selection stage, and a 10-minute review stage.” — Participant and schedule assignments.
- p. 3 ✓ “They used it at similar rates in the two conditions (14.9 and 13.8 queries per team).” — Assistant usage rates.
- p. 3 ✓ “Teams with early access produced submissions rated 0.36 points higher than those of teams with late access (Hedges’ g = 0.62, p = 0.018) and 0.49 points higher than those of teams without AI ( g = 0.83).” — Effect of early access on rated creativity.
- p. 4 ✓ “Early access enlarged the pool at the gate fivefold, from about 4 to about 20 distinct ideas, and teams pruned it to fewer than three proposals; a calibration of the model indicates that a pool of this size can account for the early-access gain.” — Idea pool sizes at gate.
- p. 4 ✓ “Only 5% of their submitted text existed before the gate, compared with 22% for teams without AI and 71% for teams with early access.” — Pre-gate text submission shares.
- p. 4 ✓ “In the same selection window and under the same system prompt, which directed the assistant toward refinement, teams with late access devoted 29% of their queries to generating new options, compared with 11% for teams with continuous access.” — Assistant query generation rates.
- p. 4 ✓ “Late access added breadth, not quality: these teams submitted 73% more proposals than did teams without AI, with no detectable gain in rated creativity.” — Late access proposal submission rate.
- p. 4 ✓ “adding as little as 0.1 points per proposal to each team’s score is enough for late access to outscore working without AI.” — Points per proposal needed to outscore control.
- p. 11 ✓ “In the numerical example of Online Appendix A, teams without early access make 4.8 late requests on average and teams with early access make 2.1, and the ordering holds in every simulated draw.” — Simulated requests without early access.
- p. 13 ✓ “In eight teams, the logged search or selection stage deviated from 15 minutes by more than three minutes, in most cases because a member joined late; excluding these teams does not change the results (see Section 5).” — Teams with off-schedule stages.
- p. 14 ✓ “The stage tasks did shape behavior: teams with full-process access devoted 58% of their search-stage queries but only 11% of their selection-stage queries to generating new options.” — Impact of stage tasks on behavior.
- p. 15 ✓ “We recruited 450 students at a large public university in China for 150 teams, preregistered as 30 teams per condition, which provides 80% power to detect a standardized difference of d ≈ 0.74 in a pairwise contrast at α = 0 .05.” — Sample recruitment and statistical power.
- p. 15 ✓ “Two teams did not submit study data because of technical failures and were excluded before rating, leaving 148 teams and 444 participants (29 or 30 teams per condition).” — Excluded teams and final sample size.
- p. 15 ✓ “Participants were 21.6 years old on average, and they came from a range of majors and from the undergraduate to the doctoral level, and they used generative AI frequently (median self-reported frequency of 4 on a five-point scale).” — Participant demographic details.
- p. 15 ✓ “Participants received a base payment of 45 RMB, and members of the ten highest-scoring teams received a bonus of up to 50 RMB each.” — Participant compensation values.
- p. 15 ✓ “None of the ten pretreatment covariates differs across conditions (p ≥ 0.114), and an omnibus permutation test across all five conditions yields p = 0.66.” — Pretreatment covariate balance.
- p. 15 ✓ “Joint orthogonality tests of each treatment against the control and of C1 against C2 do not reject in four of five comparisons ( p = 0.35–0.87).” — Joint orthogonality test values.
- p. 16 ✓ “For full-process access against the control, the joint test rejects ( p = 0 .015), mainly because full-process teams scored lower on emotional stability; adjusting for all ten covariates does not reduce the full-process effect (0.523 points, p = 0.001; Table 2, column 3).” — Joint test rejection and adjusted effect.
- p. 16 ✓ “The creativity composite weights originality (0.90 quality, 0.10 capped feature count, plus the naming bonus) by 0.70, appropriateness by 0.15, and elaboration by 0.15; text quality is analyzed separately.” — Creativity composite rating weights.
- p. 16 ✓ “Agreement among raters was modest (ICC(2,k) = 0.44 at the proposal level), as is common for expert creativity ratings.” — Rater agreement metric.
- p. 16 ✓ “The platform logged 13,324 chat messages, 2,124 assistant exchanges, and 4,776 personal drafts, from which we construct five classes of process measures:” — Logged data counts.
- p. 17 ✓ “A unit entered the submission if one of its sentences has a TF–IDF cosine similarity of at least 0.35 with a sentence of the team’s submission, computed on character bigrams and trigrams, which require no word segmentation of Chinese text.” — Text similarity inclusion threshold.
- p. 17 ✓ “It entered near-verbatim if the similarity is at least 0.70, and it was shared if it reached the first threshold with a later chat message.” — Near-verbatim similarity threshold.
- p. 17 ✓ “The threshold is conservative: applied to other teams’ submissions for the same task, it matches 0.4% of unit–submission pairs.” — Threshold test match rate.
- p. 18 ✓ “Teams used the assistant only within their assigned windows, and the two focal conditions used it with the same intensity (Table 1): 448 queries (14.9 per team) under early-search access and 413 (13.8 per team) under later-selection access.” — Assistant queries per team.
- p. 18 ✓ “Teams with continuous access issued twice as many (30.0 per team) and, without any instruction to do so, concentrated them in the search stage (438 in S1, 319 in S2, and 144 in S3).” — Continuous access query volume.
- p. 18 ✓ “Submissions from teams with early-search access received a mean rating of 4.88, compared with 4.52 for teams with later-selection access and 4.39 for teams without AI.” — Mean ratings across conditions.
- p. 18 ✓ “The timing contrast is 0.356 points (95% CI [0 .064, 0.648]; g = 0.62; Welch p = 0.018), which supports Hypothesis 2.” — Timing contrast statistics.
- p. 18 ✓ “Relative to the control, early-search access raised rated creativity by 0.486 points ( g = 0.83, p = 0.002), which supports Hypothesis 1, and continuous access raised it by 0.479 points ( g = 0.83, p = 0.002).” — Creativity effect sizes against control.
- p. 19 ✓ “Later-selection access, with the same model for the same 15 minutes, produced a gain of 0.130 points that is statistically indistinguishable from zero ( g = 0.21, p = 0.43).” — Later-selection access creativity effect.
- p. 19 ✓ “The timing contrast is stable across specifications: 0.361 (SE 0.153) with task fixed effects, 0.369 (SE 0.168) with the ten pretreatment covariates, 0.361 (SE 0.148) at the rater-by-team level with rater fixed effects, and 0.481 (SE 0.171) at the proposal level, which weights teams by the number of proposals they submitted.” — Timing contrast robustness.
- p. 19 ✓ “Continuous access performed as well as early-search access, and no better (difference −0.007; 95% CI [ −0.27, 0.26]).” — Continuous vs early access performance difference.
- p. 19 ✓ “Relative to later-selection access, early-search access was rated higher by 0.37 points on elaboration, 0.36 on originality and on originality quality, 0.34 on appropriateness, and 0.32 on text quality.” — Early-search dimensional rating advantages.
- p. 19 ✓ “The contrasts in originality, appropriateness, and originality quality are significant at the 5% level, and those in elaboration (p = 0.061) and text quality (p = 0.056) at the 10% level; after a permutation-based Westfall–Young adjustment across the five dimensions, the contrasts in appropriateness ( p = 0.008) and originality quality ( p = 0 .031) remain significant.” — Significance levels for rating dimensions.
- p. 19 ✓ “Relative to the control, early-search access raised every dimension, most on elaboration (0.695 points) and appropriateness (0.530) and least on originality (0.431).” — Early-search rating advantages relative to control.
- p. 20 ✓ “Early-search teams held 19.8 distinct ideas at the gate, compared with 3.9 for teams without AI (difference 15.9, p < 0.001, g = 1.23).” — Distinct ideas held at gate.
- p. 20 ✓ “Most of these ideas were AI-derived (18.6), and the teams’ own drafted ideas fell from 3.9 to 1.3 ( p < 0.001): the assistant replaced part of the team’s own ideation in the written pool while multiplying the pool’s size.” — Reduction in teams' own drafted ideas.
- p. 20 ✓ “About a third of the pooled ideas (32%) reappeared in the submission, the same share as without AI, and submissions contained 2.9 proposals.” — Pooled ideas in final submission.
- p. 20 ✓ “Warned and full-process teams show the same pattern with smaller pools (13.6 and 12.5 ideas).” — Idea pool sizes for warned and full-process.
- p. 20 ✓ “Under the model’s assumptions (ideas drawn from a common normal distribution whose spread equals the reliability-adjusted spread of proposal ratings, and a screen that retains the two best ideas), a pool of 20 rather than 4 ideas implies a screening premium of 0.46 points, close to the observed 0.49 (Online Appendix Table F.3).” — Model implied screening premium.
- p. 21 ✓ “Later-selection teams entered the gate with the same pool as teams without AI (3.8 ideas compared with 3.9, p = 0.87), as randomization implies, because neither had the assistant during search.” — Later-selection teams pool size at gate.
- p. 21 ✓ “Only 11% of their pre-gate ideas reappeared in the submission, compared with 32% without AI ( p = 0 .005), and only 5% of their submitted text matched anything that existed before the gate, compared with 22% without AI ( p < 0.001) and 71% under early-search access.” — Pre-gate idea survival rates.
- p. 21 ✓ “The comparison with full-process teams holds the window, the prompt, and the model fixed: full-process teams kept 25% of their pre-gate ideas ( p = 0 .031 for the difference), and 32% of their submitted text came from before the gate (p < 0.001).” — Full-process pre-gate text survival.
- p. 21 ✓ “Sentence-embedding similarity, which recognizes paraphrase, yields the same pattern (7% compared with 23% without AI and 36% under full-process access), so the low share does not reflect the assistant rewording pre-gate ideas (Online Appendix F).” — Sentence-embedding survival analysis shares.
- p. 22 ✓ “Generation requests accounted for 55% of queries under early-search access, 52% under the warning, and 58% under full-process access.” — Search-stage generation query percentages.
- p. 22 ✓ “Teams with later-selection access devoted 30% of their selection-stage queries to generating new options and 40% to developing a specified option.” — Selection-stage request types for late-access.
- p. 22 ✓ “Teams with full-process access, using the same assistant in the same window under the same system prompt, devoted 11% to generation and 52% to development.” — Full-process request percentages in selection.
- p. 22 ✓ “At the team level, the generation share was 29.1% compared with 11.0% (difference 18.1 percentage points, p < 0.001), and teams issued 4.07 compared with 1.20 generation requests ( p < 0.001; g = 1.15).” — Team level generation share comparisons.
- p. 22 ✓ “Because the selection window was the later-selection teams’ first contact with the assistant, part of the difference could reflect orientation, such as pasting the task prompt; setting aside each team’s first three queries in the window leaves generation shares of 21.1% and 8.9% ( p = 0.011).” — Adjusted generation shares ignoring early queries.
- p. 23 ✓ “Output from the selection window entered submissions more often than output from the search window: 23.7% of later-selection teams’ idea units, compared with 14.6% of early-search teams’ units (unit-level difference 8.3 percentage points, p = 0.005).” — Submission entry rates of assistant output.
- p. 23 ✓ “It entered near-verbatim more often (15.8% compared with 8.7%; 6.1 points, p = 0.014) and more often without ever having been shared with teammates (9.6% compared with 3.9%; 5.1 points, p = 0.006).” — Near-verbatim and unshared submission rates.
- p. 23 ✓ “The share of output shared in the chat did not differ (26% compared with 28%): late output was not discussed less, but more of it went into the deliverable without discussion.” — Output sharing rates in chat.
- p. 23 ✓ “Holding the request type fixed halves the differences in adoption and near-verbatim use, which are then no longer significant, whereas the difference in unshared adoption remains (3.3 points, p = 0 .046).” — Effects of controlling for request type.
- p. 23 ✓ “Full-process teams show the same pattern within team: 11.3% of their selection-window output entered the submission unshared, compared with 2.5% of their search-window output ( p < 0.001).” — Full-process unshared submission rate.
- p. 23 ✓ “In the selection window, later-selection teams used the assistant’s output near-verbatim about twice as often as full-process teams (15.8% compared with 8.2%; 6.6 points, p = 0.024; 8.0 points, p = 0.009, holding the request type fixed).” — Near-verbatim use comparing late vs full.
- p. 23 ✓ “the rate at which output entered the submission unshared rose over the selection window only slightly faster than over the search window (difference in slopes 0.4 percentage points per minute, p = 0.09; Online Appendix Table G.3).” — Unshared submission slopes over time.
- p. 23 ✓ “Later-selection access raised the number of proposals per submission by 1.53 relative to the control (SE 0.54, p = 0 .005).” — Effect of late access on proposals submitted.
- p. 24 ✓ “This is an increase of 73% over the control mean of 2.10 and twice the increase under early-search access (0.74, p = 0.081).” — Percentage increase in proposal numbers.
- p. 24 ✓ “The difference between the two windows, 0.78 proposals, has the predicted sign but is imprecisely estimated ( p = 0.19), and full-process teams, whose selection-stage access went mainly to development, submitted 2.50 proposals, 1.13 fewer than later-selection teams (p = 0.069).” — Proposal count differences across windows.
- p. 24 ✓ “The depth half of Hypothesis 3 is supported only against early access: early-search proposals were rated 0.37 points higher on elaboration ( p = 0.061), whereas later-selection proposals were not less elaborated than control proposals (they were rated 0.33 points higher, p = 0.067) and were about as long (15 more characters per proposal, p = 0 .63).” — Elaboration ratings relative to control.
- p. 24 ✓ “Across teams, each additional proposal was associated with a 0.179-point lower rating, conditional on condition and task (Figure 4(c)).” — Rating penalty per additional proposal.
- p. 24 ✓ “The semantic dispersion of submissions rose by the same amount under both single-window conditions (0.033 and 0.032 relative to the control; difference p = 0.78).” — Semantic dispersion similarity between windows.
- p. 24 ✓ “The early-search advantage over later-selection access is 0.361 points in the mean proposal, 0.221 points in the best proposal (g = 0.50, p = 0.055), and reverses in the total: later-selection submissions summed to 2.06 points more (g = −0.23, p = 0.35).” — Early-search vs late-selection best proposal gaps.
- p. 24 ✓ “Relative to no AI, later-selection access raised the best proposal by 0.426 points and the total by 6.31 points (both p = 0 .001).” — Late-selection best proposal lift over control.
- p. 25 ✓ “Warned teams issued 12.5 queries per team, against 14.9 without the warning (p = 0 .09).” — Query rates with and without warnings.
- p. 25 ✓ “The share of submission sentences that closely match the team’s own assistant output, a measure defined for every assigned team and therefore a randomized comparison, fell from 65% to 47% (difference −0.18; 95% CI [ −0.34, −0.03]; p = 0 .020; Online Appendix Table G.4).” — Warning effect on submission similarity.
- p. 25 ✓ “Rated creativity was statistically indistinguishable from that of unwarned teams ( −0.167; 95% CI [−0.49, 0.15]; p = 0.30), and so were the request profile (52% compared with 55% generation) and the fate of the output (Table 6).” — Impact of warning on creativity rating.
- p. 25 ✓ “It holds for the two industry experts alone (0.435) and for the two doctoral raters alone (0.277), and it ranges from 0.298 to 0.420 when any one rater is dropped.” — Contrast robustness across subsets of raters.
- p. 25 ✓ “It is essentially unchanged when we exclude the two submissions with ambiguous proposal boundaries (0.360), a third submission on which raters disagreed about the number of proposals (0.388), or the eight teams whose stages ran off schedule (0.380).” — Contrast robustness ignoring ambiguous groups.
- p. 25 ✓ “It is also robust to a rank-based test (Hodges–Lehmann shift 0.357, p = 0.029), a team bootstrap (95% CI [0 .070, 0.639]), randomization inference ( p = 0.021), and a crossed random-effects model of proposal-level ratings (0.390; 95% CI [0 .109, 0.672]).” — Statistical robustness tests of primary contrast.
- p. 26 ✓ “The effects of early-search and continuous access relative to the control survive every adjustment, including Westfall–Young (p = 0.012 for both).” — Multiplicity adjusted p values for effects.
- p. 26 ✓ “The timing contrast survives the preregistered Benjamini–Hochberg procedure (p = 0.048); under the most conservative family-wise procedures, which treat all eight preregistered and exploratory contrasts as a single family, its adjusted p values are 0.086 (Westfall–Young) and 0.107 (Holm).” — Adjusted significance of timing contrast.
- p. 26 ✓ “Adding a credit of γ points per proposal to each team’s human score (Online Appendix Table I.2) reduces the early-search advantage over later-selection access from 0.356 points at γ = 0 to 0.279 at γ = 0.1 (p = 0.019) and 0.203 at γ = 0.2 (p = 0.076), and the advantage vanishes at γ∗ = 0.46, the gap divided by the 0.78 additional proposals submitted by later-selection teams.” — Impact of proposal count credit.
- p. 26 ✓ “With a credit of only 0.1 points per proposal, later-selection access outscores the control (0.283 points, p = 0.043).” — Late-selection score with length credit.
- p. 26 ✓ “A conventional scoring rule that blends the number of proposals into originality and weights the three dimensions equally yields the same pattern: the timing contrast is unchanged in standardized terms (g = 0.62, p = 0.019), but later-selection access lies far above the control ( g = 1.02, p < 0.001).” — Timing contrast using equal weight dimensions.
- p. 26 ✓ “The model panel was internally consistent, its team scores correlate at 0.61 with those of the human panel, and it agreed with the human panel on the gross effect of AI access, placing early-search, later-selection, continuous, and warned access 0.58 to 1.41 standard deviations above the control.” — Model evaluator rating comparisons with human.
- p. 26 ✓ “The timing contrast is 0.59 standard deviations of the team score under human ratings ( p = 0.019) and −0.08 under the model panel (p = 0.77).” — Timing contrast gap across panel types.
- p. 26 ✓ “Excluding DeepSeek V3, the model closest to the DeepSeek V3.2 assistant, leaves the contrast at−0.10, and excluding both DeepSeek models leaves it at −0.08.” — Contrast without deepseek evaluators.
- p. 27 ✓ “On the original rating scales, human raters lowered their score by 0.179 points for each additional proposal in a submission, whereas the model panel lowered it by 0.063 points, a difference of 0.116 (95% CI [0 .082, 0.150]) that is essentially unchanged when one or both DeepSeek models are excluded.” — Breadth penalties from human vs model.
- p. 60 ✓ “In two submissions that numbered sections “1”, “2” and “3” without labeling them as separate proposals, some raters treated the sections as separate proposals and added rows, giving a union of 398 human-rated units; in a third submission, one rater treated a multi-proposal document as a single proposal.” — Submission proposal section counting variance.
- p. 61 ✓ “The ICC for the mean of the four raters is 0.44 for the composite at the proposal level and 0.46 at the team level; the corresponding single-rater ICCs are 0.17 and 0.18.” — Rater ICC values.
- p. 61 ✓ “A second, independent coder of the same type coded a random sample of 200 queries blind to the existing codes.” — Independent query coding sample.
- p. 61 ✓ “Agreement was 87.0% (Cohen’s κ = 0 .82; κ = 0 .89 for the binary distinction between generation and all other requests).” — Coding agreement percentage and kappas.

## c. The estimates mapped to the estimands

### E1 — In T1, C1 versus C4 on Rated creativity composite.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_TableE2_diff | main | Table E.2, col Difference [95% CI], row Early-search vs. no AI (C1–C4) | Welch t-test | 29 | 4.39 | 0.64 | 30 | 4.88 | 0.52 | 59 | 0.486 | 0.486 | mean_difference | score points |  | [0.182, 0.79] | 0.002 | 0.002 |  |  | p. 70 ✓ “0.486 [0.182, 0.790]” | p. 18 ✓ “Relative to the control, early-search access raised rated creativity by 0.486 points ( g = 0.83, p = 0.002)” |
| E1_TableE2_g | robustness | Table E.2, col Hedges g [95% CI], row Early-search vs. no AI (C1–C4) | Welch t-test, standardized | 29 | 4.39 | 0.64 | 30 | 4.88 | 0.52 | 59 | 0.83 | 0.83 | standardized_difference | SDs |  | [0.33, 1.41] | 0.002 | 0.002 |  |  | p. 70 ✓ “0.83 [0.33, 1.41]” | p. 18 ✓ “Relative to the control, early-search access raised rated creativity by 0.486 points ( g = 0.83, p = 0.002)” |
| E1_Table2_col1 | supporting | Table 2, col (1), row Early-search access (C1) | OLS with HC3 robust standard errors, no covariates |  | 4.392 |  |  |  |  | 148 | 0.486*** | 0.486 | mean_difference | score points | 0.154 |  |  | *** |  |  | p. 38 ✓ “0.486***” |  |
| E1_Table2_col3 | supporting | Table 2, col (3), row Early-search access (C1) | OLS with task FE and team covariates |  | 4.392 |  |  |  |  | 148 | 0.441*** | 0.441 | regression_coefficient | score points | 0.168 |  |  | *** |  |  | p. 38 ✓ “0.441***” |  |
| E1_Fig2 | supporting | Figure 2, row Early-search (C1) vs No AI (C4) | Welch t-test, standardized |  | 4.39 |  |  | 4.88 |  |  | 0.83 | 0.83 | standardized_difference | SDs |  |  | 0.002 | 0.002 |  |  | p. 34 ✓ “g = 0.83, p = 0.002” |  |

*Why E1_TableE2_diff is the main estimate:* The text quotes this Welch t-test as the primary result for this contrast.

### E2 — In T1, C2 versus C4 on Rated creativity composite.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_TableE2_diff | main | Table E.2, col Difference [95% CI], row Later-selection vs. no AI (C2–C4) | Welch t-test | 29 | 4.39 | 0.64 | 30 | 4.52 | 0.61 | 59 | 0.130 | 0.13 | mean_difference | score points |  | [-0.194, 0.455] | 0.425 | 0.425 |  |  | p. 70 ✓ “0.130 [ −0.194, 0.455]” | p. 19 ✓ “Later-selection access, with the same model for the same 15 minutes, produced a gain of 0.130 points that is statistically indistinguishable from zero ( g = 0.21, p = 0.43).” |
| E2_TableE2_g | robustness | Table E.2, col Hedges g [95% CI], row Later-selection vs. no AI (C2–C4) | Welch t-test, standardized | 29 | 4.39 | 0.64 | 30 | 4.52 | 0.61 | 59 | 0.21 | 0.21 | standardized_difference | SDs |  | [-0.29, 0.73] | 0.425 | 0.425 |  |  | p. 70 ✓ “0.21 [ −0.29, 0.73]” | p. 19 ✓ “Later-selection access, with the same model for the same 15 minutes, produced a gain of 0.130 points that is statistically indistinguishable from zero ( g = 0.21, p = 0.43).” |
| E2_Table2_col1 | supporting | Table 2, col (1), row Later-selection access (C2) | OLS with HC3 robust standard errors, no covariates |  | 4.392 |  |  |  |  | 148 | 0.130 | 0.13 | mean_difference | score points | 0.165 |  |  |  |  |  | p. 38 ✓ “0.130” |  |
| E2_Table2_col3 | supporting | Table 2, col (3), row Later-selection access (C2) | OLS with task FE and team covariates |  | 4.392 |  |  |  |  | 148 | 0.073 | 0.073 | regression_coefficient | score points | 0.195 |  |  |  |  |  | p. 38 ✓ “0.073” |  |
| E2_Fig2 | supporting | Figure 2, row Later-selection (C2) vs No AI (C4) | Means |  | 4.39 |  |  | 4.52 |  |  |  |  |  |  |  |  |  |  |  |  | p. 34 ✓ “4.52” |  |

*Why E2_TableE2_diff is the main estimate:* The text quotes this Welch t-test as the primary result for this contrast.

### E3 — In T1, C3 versus C4 on Rated creativity composite.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_TableE2_diff | main | Table E.2, col Difference [95% CI], row Full-process vs. no AI (C3–C4) | Welch t-test | 29 | 4.39 | 0.64 | 30 | 4.87 | 0.5 | 59 | 0.479 | 0.479 | mean_difference | score points |  | [0.179, 0.779] | 0.002 | 0.002 |  |  | p. 70 ✓ “0.479 [0.179, 0.779]” | p. 19 ✓ “and continuous access raised it by 0.479 points ( g = 0.83, p = 0.002).” |
| E3_TableE2_g | robustness | Table E.2, col Hedges g [95% CI], row Full-process vs. no AI (C3–C4) | Welch t-test, standardized | 29 | 4.39 | 0.64 | 30 | 4.87 | 0.5 | 59 | 0.83 | 0.83 | standardized_difference | SDs |  | [0.35, 1.37] | 0.002 | 0.002 |  |  | p. 70 ✓ “0.83 [0.35, 1.37]” | p. 19 ✓ “and continuous access raised it by 0.479 points ( g = 0.83, p = 0.002).” |
| E3_Table2_col1 | supporting | Table 2, col (1), row Full-process access (C3) | OLS with HC3 robust standard errors, no covariates |  | 4.392 |  |  |  |  | 148 | 0.479*** | 0.479 | mean_difference | score points | 0.152 |  |  | *** |  |  | p. 38 ✓ “0.479***” |  |
| E3_Table2_col3 | supporting | Table 2, col (3), row Full-process access (C3) | OLS with task FE and team covariates |  | 4.392 |  |  |  |  | 148 | 0.523*** | 0.523 | regression_coefficient | score points | 0.162 |  |  | *** |  |  | p. 38 ✓ “0.523***” |  |
| E3_Fig2 | supporting | Figure 2, row Full-process (C3) vs No AI (C4) | Welch t-test, standardized |  | 4.39 |  |  | 4.87 |  |  | 0.83 | 0.83 | standardized_difference | SDs |  |  | 0.002 | 0.002 |  |  | p. 34 ✓ “g = 0.83, p = 0.002” |  |

*Why E3_TableE2_diff is the main estimate:* The text quotes this Welch t-test as the primary result for this contrast.

### E4 — In T1, C5 versus C4 on Rated creativity composite.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_TableE2_diff | main | Table E.2, col Difference [95% CI], row Warning vs. no AI (C5–C4) | Welch t-test | 29 | 4.39 | 0.64 | 29 | 4.71 | 0.68 | 58 | 0.319 | 0.319 | mean_difference | score points |  | [-0.028, 0.667] | 0.071 | 0.071 |  |  | p. 70 ✓ “0.319 [ −0.028, 0.667]” |  |
| E4_TableE2_g | robustness | Table E.2, col Hedges g [95% CI], row Warning vs. no AI (C5–C4) | Welch t-test, standardized | 29 | 4.39 | 0.64 | 29 | 4.71 | 0.68 | 58 | 0.48 | 0.48 | standardized_difference | SDs |  | [-0.02, 0.99] | 0.071 | 0.071 |  |  | p. 70 ✓ “0.48 [ −0.02, 0.99]” |  |
| E4_Table2_col1 | supporting | Table 2, col (1), row Early-search + warning (C5) | OLS with HC3 robust standard errors, no covariates |  | 4.392 |  |  |  |  | 148 | 0.319* | 0.319 | mean_difference | score points | 0.177 |  |  | * |  |  | p. 38 ✓ “0.319*” |  |
| E4_Table2_col3 | supporting | Table 2, col (3), row Early-search + warning (C5) | OLS with task FE and team covariates |  | 4.392 |  |  |  |  | 148 | 0.280 | 0.28 | regression_coefficient | score points | 0.178 |  |  |  |  |  | p. 38 ✓ “0.280” |  |

*Why E4_TableE2_diff is the main estimate:* The text relies on Table E.2 for pairwise condition contrasts.

### E5 — In T1, C1 versus C2 on Rated creativity composite.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_TableE2_diff | main | Table E.2, col Difference [95% CI], row Early-search vs. later-selection (C1–C2) | Welch t-test | 30 | 4.52 | 0.61 | 30 | 4.88 | 0.52 | 60 | 0.356 | 0.356 | mean_difference | score points |  | [0.064, 0.648] | 0.018 | 0.018 |  |  | p. 70 ✓ “0.356 [0.064, 0.648]” | p. 18 ✓ “The timing contrast is 0.356 points (95% CI [0 .064, 0.648]; g = 0.62; Welch p = 0.018)” |
| E5_TableE2_g | robustness | Table E.2, col Hedges g [95% CI], row Early-search vs. later-selection (C1–C2) | Welch t-test, standardized | 30 | 4.52 | 0.61 | 30 | 4.88 | 0.52 | 60 | 0.62 | 0.62 | standardized_difference | SDs |  | [0.13, 1.2] | 0.018 | 0.018 |  |  | p. 70 ✓ “0.62 [0.13, 1.20]” | p. 18 ✓ “The timing contrast is 0.356 points (95% CI [0 .064, 0.648]; g = 0.62; Welch p = 0.018)” |
| E5_Table2_col1 | supporting | Table 2, col (1), row C1 − C2 (timing contrast) | OLS with HC3 robust standard errors, no covariates |  |  |  |  |  |  | 148 | 0.356** | 0.356 | mean_difference | score points | 0.148 |  |  | ** |  |  | p. 38 ✓ “0.356**” |  |
| E5_Table2_col3 | supporting | Table 2, col (3), row C1 − C2 (timing contrast) | OLS with task FE and team covariates |  |  |  |  |  |  | 148 | 0.369** | 0.369 | regression_coefficient | score points | 0.168 |  |  | ** |  |  | p. 38 ✓ “0.369**” | p. 19 ✓ “0.369 (SE 0.168) with the ten pretreatment covariates” |
| E5_Fig2 | supporting | Figure 2, row Timing contrast | Welch t-test, standardized |  | 4.52 |  |  | 4.88 |  |  | 0.62 | 0.62 | standardized_difference | SDs |  |  | 0.018 | 0.018 |  |  | p. 34 ✓ “g = 0.62, p = 0.018” |  |

*Why E5_TableE2_diff is the main estimate:* The text quotes this Welch t-test as the primary result for the timing contrast.

### E6 — In T1, C3 versus C1 on Rated creativity composite.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_TableE2_diff | main | Table E.2, col Difference [95% CI], row Full-process vs. early-search (C3–C1) | Welch t-test | 30 | 4.88 | 0.52 | 30 | 4.87 | 0.5 | 60 | -0.007 | -0.007 | mean_difference | score points |  | [-0.272, 0.257] | 0.957 | 0.957 |  |  | p. 70 ✓ “−0.007 [−0.272, 0.257]” | p. 19 ✓ “Continuous access performed as well as early-search access, and no better (difference −0.007; 95% CI [ −0.27, 0.26]).” |
| E6_TableE2_g | robustness | Table E.2, col Hedges g [95% CI], row Full-process vs. early-search (C3–C1) | Welch t-test, standardized | 30 | 4.88 | 0.52 | 30 | 4.87 | 0.5 | 60 | -0.01 | -0.01 | standardized_difference | SDs |  | [-0.55, 0.48] | 0.957 | 0.957 |  |  | p. 70 ✓ “−0.01 [−0.55, 0.48]” |  |
| E6_Table2_col1 | supporting | Table 2, col (1), row C3 − C1 | OLS with HC3 robust standard errors, no covariates |  |  |  |  |  |  | 148 | -0.007 | -0.007 | mean_difference | score points | 0.134 |  |  |  |  |  | p. 38 ✓ “−0.007” |  |

*Why E6_TableE2_diff is the main estimate:* The text relies on Table E.2 for pairwise condition contrasts.

### E7 — In T1, C5 versus C1 on Rated creativity composite.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_TableE2_diff | main | Table E.2, col Difference [95% CI], row Warning vs. early-search (C5–C1) | Welch t-test | 30 | 4.88 | 0.52 | 29 | 4.71 | 0.68 | 59 | -0.167 | -0.167 | mean_difference | score points |  | [-0.485, 0.151] | 0.297 | 0.297 |  |  | p. 70 ✓ “−0.167 [−0.485, 0.151]” | p. 25 ✓ “Rated creativity was statistically indistinguishable from that of unwarned teams ( −0.167; 95% CI [−0.49, 0.15]; p = 0.30)” |
| E7_TableE2_g | robustness | Table E.2, col Hedges g [95% CI], row Warning vs. early-search (C5–C1) | Welch t-test, standardized | 30 | 4.88 | 0.52 | 29 | 4.71 | 0.68 | 59 | -0.27 | -0.27 | standardized_difference | SDs |  | [-0.84, 0.22] | 0.297 | 0.297 |  |  | p. 70 ✓ “−0.27 [−0.84, 0.22]” |  |
| E7_Table2_col1 | supporting | Table 2, col (1), row C5 − C1 | OLS with HC3 robust standard errors, no covariates |  |  |  |  |  |  | 148 | -0.167 | -0.167 | mean_difference | score points | 0.161 |  |  |  |  |  | p. 38 ✓ “−0.167” |  |

*Why E7_TableE2_diff is the main estimate:* The text relies on Table E.2 for pairwise condition contrasts.

### E8 — In T1, C1 versus C4 on Rated creativity composite, for Backpack + pet accessory task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_TableE5_diff | main | Table E.5, col C1–C4, row Backpack + pet accessory | Welch t-test within task subgroup |  |  |  |  |  |  |  | 0.58 | 0.58 | mean_difference | score points |  |  | 0.009 | 0.009 |  |  | p. 73 ✓ “0.58 (1.22; 0.009)” |  |
| E8_TableE5_g | robustness | Table E.5, col C1–C4, row Backpack + pet accessory | Welch t-test, standardized |  |  |  |  |  |  |  | 1.22 | 1.22 | standardized_difference | SDs |  |  | 0.009 | 0.009 |  |  | p. 73 ✓ “0.58 (1.22; 0.009)” |  |

*Why E8_TableE5_diff is the main estimate:* Primary subgroup estimate.

### E9 — In T1, C2 versus C4 on Rated creativity composite, for Backpack + pet accessory task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_TableE5_diff | main | Table E.5, col C2–C4, row Backpack + pet accessory | Welch t-test within task subgroup |  |  |  |  |  |  |  | 0.41 | 0.41 | mean_difference | score points |  |  | 0.207 | 0.207 |  |  | p. 73 ✓ “0.41 (0.57; 0.207)” |  |
| E9_TableE5_g | robustness | Table E.5, col C2–C4, row Backpack + pet accessory | Welch t-test, standardized |  |  |  |  |  |  |  | 0.57 | 0.57 | standardized_difference | SDs |  |  | 0.207 | 0.207 |  |  | p. 73 ✓ “0.41 (0.57; 0.207)” |  |

*Why E9_TableE5_diff is the main estimate:* Primary subgroup estimate.

### E10 — In T1, C3 versus C4 on Rated creativity composite, for Backpack + pet accessory task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_TableE5_diff | main | Table E.5, col C3–C4, row Backpack + pet accessory | Welch t-test within task subgroup |  |  |  |  |  |  |  | 0.65 | 0.65 | mean_difference | score points |  |  | 0.004 | 0.004 |  |  | p. 73 ✓ “0.65 (1.41; 0.004)” |  |
| E10_TableE5_g | robustness | Table E.5, col C3–C4, row Backpack + pet accessory | Welch t-test, standardized |  |  |  |  |  |  |  | 1.41 | 1.41 | standardized_difference | SDs |  |  | 0.004 | 0.004 |  |  | p. 73 ✓ “0.65 (1.41; 0.004)” |  |

*Why E10_TableE5_diff is the main estimate:* Primary subgroup estimate.

### E11 — In T1, C5 versus C4 on Rated creativity composite, for Backpack + pet accessory task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_TableE5_diff | main | Table E.5, col C5–C4, row Backpack + pet accessory | Welch t-test within task subgroup |  |  |  |  |  |  |  | 0.31 | 0.31 | mean_difference | score points |  |  | 0.25 | 0.250 |  |  | p. 73 ✓ “0.31 (0.51; 0.250)” |  |
| E11_TableE5_g | robustness | Table E.5, col C5–C4, row Backpack + pet accessory | Welch t-test, standardized |  |  |  |  |  |  |  | 0.51 | 0.51 | standardized_difference | SDs |  |  | 0.25 | 0.250 |  |  | p. 73 ✓ “0.31 (0.51; 0.250)” |  |

*Why E11_TableE5_diff is the main estimate:* Primary subgroup estimate.

### E12 — In T1, C1 versus C2 on Rated creativity composite, for Backpack + pet accessory task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_TableE5_diff | main | Table E.5, col C1–C2, row Backpack + pet accessory | Welch t-test within task subgroup |  |  |  |  |  |  |  | 0.17 | 0.17 | mean_difference | score points |  |  | 0.594 | 0.594 |  |  | p. 73 ✓ “0.17 (0.24; 0.594)” |  |
| E12_TableE5_g | robustness | Table E.5, col C1–C2, row Backpack + pet accessory | Welch t-test, standardized |  |  |  |  |  |  |  | 0.24 | 0.24 | standardized_difference | SDs |  |  | 0.594 | 0.594 |  |  | p. 73 ✓ “0.17 (0.24; 0.594)” |  |

*Why E12_TableE5_diff is the main estimate:* Primary subgroup estimate.

### E13 — In T1, C1 versus C4 on Rated creativity composite, for Refrigerator + calendar task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_TableE5_diff | main | Table E.5, col C1–C4, row Refrigerator + calendar | Welch t-test within task subgroup |  |  |  |  |  |  |  | 0.20 | 0.2 | mean_difference | score points |  |  | 0.489 | 0.489 |  |  | p. 73 ✓ “0.20 (0.31; 0.489)” |  |
| E13_TableE5_g | robustness | Table E.5, col C1–C4, row Refrigerator + calendar | Welch t-test, standardized |  |  |  |  |  |  |  | 0.31 | 0.31 | standardized_difference | SDs |  |  | 0.489 | 0.489 |  |  | p. 73 ✓ “0.20 (0.31; 0.489)” |  |

*Why E13_TableE5_diff is the main estimate:* Primary subgroup estimate.

### E14 — In T1, C2 versus C4 on Rated creativity composite, for Refrigerator + calendar task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_TableE5_diff | main | Table E.5, col C2–C4, row Refrigerator + calendar | Welch t-test within task subgroup |  |  |  |  |  |  |  | -0.44 | -0.44 | mean_difference | score points |  |  | 0.101 | 0.101 |  |  | p. 73 ✓ “−0.44 (−0.79; 0.101)” |  |
| E14_TableE5_g | robustness | Table E.5, col C2–C4, row Refrigerator + calendar | Welch t-test, standardized |  |  |  |  |  |  |  | -0.79 | -0.79 | standardized_difference | SDs |  |  | 0.101 | 0.101 |  |  | p. 73 ✓ “−0.44 (−0.79; 0.101)” |  |

*Why E14_TableE5_diff is the main estimate:* Primary subgroup estimate.

### E15 — In T1, C3 versus C4 on Rated creativity composite, for Refrigerator + calendar task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_TableE5_diff | main | Table E.5, col C3–C4, row Refrigerator + calendar | Welch t-test within task subgroup |  |  |  |  |  |  |  | 0.07 | 0.07 | mean_difference | score points |  |  | 0.815 | 0.815 |  |  | p. 73 ✓ “0.07 (0.10; 0.815)” |  |
| E15_TableE5_g | robustness | Table E.5, col C3–C4, row Refrigerator + calendar | Welch t-test, standardized |  |  |  |  |  |  |  | 0.10 | 0.1 | standardized_difference | SDs |  |  | 0.815 | 0.815 |  |  | p. 73 ✓ “0.07 (0.10; 0.815)” |  |

*Why E15_TableE5_diff is the main estimate:* Primary subgroup estimate.

### E16 — In T1, C5 versus C4 on Rated creativity composite, for Refrigerator + calendar task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_TableE5_diff | main | Table E.5, col C5–C4, row Refrigerator + calendar | Welch t-test within task subgroup |  |  |  |  |  |  |  | 0.27 | 0.27 | mean_difference | score points |  |  | 0.417 | 0.417 |  |  | p. 73 ✓ “0.27 (0.36; 0.417)” |  |
| E16_TableE5_g | robustness | Table E.5, col C5–C4, row Refrigerator + calendar | Welch t-test, standardized |  |  |  |  |  |  |  | 0.36 | 0.36 | standardized_difference | SDs |  |  | 0.417 | 0.417 |  |  | p. 73 ✓ “0.27 (0.36; 0.417)” |  |

*Why E16_TableE5_diff is the main estimate:* Primary subgroup estimate.

### E17 — In T1, C1 versus C2 on Rated creativity composite, for Refrigerator + calendar task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_TableE5_diff | main | Table E.5, col C1–C2, row Refrigerator + calendar | Welch t-test within task subgroup |  |  |  |  |  |  |  | 0.64 | 0.64 | mean_difference | score points |  |  | 0.013 | 0.013 |  |  | p. 73 ✓ “0.64 (1.20; 0.013)” |  |
| E17_TableE5_g | robustness | Table E.5, col C1–C2, row Refrigerator + calendar | Welch t-test, standardized |  |  |  |  |  |  |  | 1.20 | 1.2 | standardized_difference | SDs |  |  | 0.013 | 0.013 |  |  | p. 73 ✓ “0.64 (1.20; 0.013)” |  |

*Why E17_TableE5_diff is the main estimate:* Primary subgroup estimate.

### E18 — In T1, C1 versus C4 on Rated creativity composite, for Shoes + map task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_TableE5_diff | main | Table E.5, col C1–C4, row Shoes + map | Welch t-test within task subgroup |  |  |  |  |  |  |  | 0.65 | 0.65 | mean_difference | score points |  |  | 0.022 | 0.022 |  |  | p. 73 ✓ “0.65 (1.09; 0.022)” |  |
| E18_TableE5_g | robustness | Table E.5, col C1–C4, row Shoes + map | Welch t-test, standardized |  |  |  |  |  |  |  | 1.09 | 1.09 | standardized_difference | SDs |  |  | 0.022 | 0.022 |  |  | p. 73 ✓ “0.65 (1.09; 0.022)” |  |

*Why E18_TableE5_diff is the main estimate:* Primary subgroup estimate.

### E19 — In T1, C2 versus C4 on Rated creativity composite, for Shoes + map task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_TableE5_diff | main | Table E.5, col C2–C4, row Shoes + map | Welch t-test within task subgroup |  |  |  |  |  |  |  | 0.37 | 0.37 | mean_difference | score points |  |  | 0.161 | 0.161 |  |  | p. 73 ✓ “0.37 (0.63; 0.161)” |  |
| E19_TableE5_g | robustness | Table E.5, col C2–C4, row Shoes + map | Welch t-test, standardized |  |  |  |  |  |  |  | 0.63 | 0.63 | standardized_difference | SDs |  |  | 0.161 | 0.161 |  |  | p. 73 ✓ “0.37 (0.63; 0.161)” |  |

*Why E19_TableE5_diff is the main estimate:* Primary subgroup estimate.

### E20 — In T1, C3 versus C4 on Rated creativity composite, for Shoes + map task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table E.5, col C3–C4, row Shoes + map | Welch t-test |  |  |  |  |  |  |  | 0.67 | 0.67 | mean_difference | score points |  |  | 0.013 | 0.013 |  |  | p. 73 ✓ “0.67 (1.21; 0.013)” |  |
| E20_g | robustness | Table E.5, col C3–C4, row Shoes + map | Hedges g |  |  |  |  |  |  |  | 1.21 | 1.21 | standardized_difference | SDs |  |  | 0.013 | 0.013 |  |  | p. 73 ✓ “0.67 (1.21; 0.013)” |  |

*Why E20_main is the main estimate:* The only table reporting the raw difference for this task subgroup.

### E21 — In T1, C5 versus C4 on Rated creativity composite, for Shoes + map task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table E.5, col C5–C4, row Shoes + map | Welch t-test |  |  |  |  |  |  |  | 0.33 | 0.33 | mean_difference | score points |  |  | 0.2 | 0.200 |  |  | p. 73 ✓ “0.33 (0.57; 0.200)” |  |
| E21_g | robustness | Table E.5, col C5–C4, row Shoes + map | Hedges g |  |  |  |  |  |  |  | 0.57 | 0.57 | standardized_difference | SDs |  |  | 0.2 | 0.200 |  |  | p. 73 ✓ “0.33 (0.57; 0.200)” |  |

*Why E21_main is the main estimate:* The only table reporting the raw difference for this task subgroup.

### E22 — In T1, C1 versus C2 on Rated creativity composite, for Shoes + map task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table E.5, col C1–C2, row Shoes + map | Welch t-test |  |  |  |  |  |  |  | 0.28 | 0.28 | mean_difference | score points |  |  | 0.216 | 0.216 |  |  | p. 73 ✓ “0.28 (0.57; 0.216)” |  |
| E22_g | robustness | Table E.5, col C1–C2, row Shoes + map | Hedges g |  |  |  |  |  |  |  | 0.57 | 0.57 | standardized_difference | SDs |  |  | 0.216 | 0.216 |  |  | p. 73 ✓ “0.28 (0.57; 0.216)” |  |

*Why E22_main is the main estimate:* The only table reporting the raw difference for this task subgroup.

### E23 — In T1, C1 versus C4 on Rated originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table 3, col (1) Originality, row Early-search access (C1) | OLS with task fixed effects |  | 4.466 |  |  |  |  | 148 | 0.431** | 0.431 | regression_coefficient | points | 0.172 |  |  | ** |  |  | p. 39 ✓ “0.431**” | p. 19 ✓ “Relative to the control, early-search access raised every dimension, most on elaboration (0.695 points) and appropriateness (0.530) and least on originality (0.431).” |
| E23_g | robustness | Table E.3, col Hedges g, row Originality, C1–C4 | Hedges g |  |  |  |  |  |  |  | 0.62 | 0.62 | standardized_difference | SDs |  |  | 0.012 | 0.012 |  |  | p. 71 ✓ “0.62” |  |

*Why E23_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E24 — In T1, C2 versus C4 on Rated originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table 3, col (1) Originality, row Later-selection access (C2) | OLS with task fixed effects |  | 4.466 |  |  |  |  | 148 | 0.068 | 0.068 | regression_coefficient | points | 0.192 |  |  |  |  |  | p. 39 ✓ “0.068” |  |
| E24_g | robustness | Table E.3, col Hedges g, row Originality, C2–C4 | Hedges g |  |  |  |  |  |  |  | 0.10 | 0.1 | standardized_difference | SDs |  |  | 0.724 | 0.724 |  |  | p. 71 ✓ “0.10” |  |

*Why E24_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E25 — In T1, C3 versus C4 on Rated originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table 3, col (1) Originality, row Full-process access (C3) | OLS with task fixed effects |  | 4.466 |  |  |  |  | 148 | 0.461*** | 0.461 | regression_coefficient | points | 0.17 |  |  | *** |  |  | p. 39 ✓ “0.461***” |  |
| E25_g | robustness | Table E.3, col Hedges g, row Originality, C3–C4 | Hedges g |  |  |  |  |  |  |  | 0.70 | 0.7 | standardized_difference | SDs |  |  | 0.007 | 0.007 |  |  | p. 71 ✓ “0.70” |  |

*Why E25_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E26 — In T1, C5 versus C4 on Rated originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table 3, col (1) Originality, row Early-search + warning (C5) | OLS with task fixed effects |  | 4.466 |  |  |  |  | 148 | 0.332* | 0.332 | regression_coefficient | points | 0.188 |  |  | * |  |  | p. 39 ✓ “0.332*” |  |
| E26_g | robustness | Table E.3, col Hedges g, row Originality, C5–C4 | Hedges g |  |  |  |  |  |  |  | 0.44 | 0.44 | standardized_difference | SDs |  |  | 0.077 | 0.077 |  |  | p. 71 ✓ “0.44” |  |

*Why E26_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E27 — In T1, C1 versus C2 on Rated originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table 3, col (1) Originality, row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | 0.364** | 0.364 | regression_coefficient | points | 0.173 |  |  | ** |  |  | p. 39 ✓ “0.364**” | p. 19 ✓ “Relative to later-selection access, early-search access was rated higher by 0.37 points on elaboration, 0.36 on originality and on originality quality, 0.34 on appropriateness, and 0.32 on text quality.” |
| E27_wy | robustness | Table 3, col (1) Originality, row WY-adjusted p (5 dimensions) | Westfall-Young adjusted p-value |  |  |  |  |  |  | 148 | 0.364 | 0.364 | regression_coefficient | points |  |  | 0.076 | 0.076 |  |  | p. 39 ✓ “0.076” |  |

*Why E27_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E28 — In T1, C1 versus C4 on Rated appropriateness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table 3, col (2) Appropriateness, row Early-search access (C1) | OLS with task fixed effects |  | 4.57 |  |  |  |  | 148 | 0.530*** | 0.53 | regression_coefficient | points | 0.121 |  |  | *** |  |  | p. 39 ✓ “0.530***” | p. 19 ✓ “Relative to the control, early-search access raised every dimension, most on elaboration (0.695 points) and appropriateness (0.530) and least on originality (0.431).” |
| E28_g | robustness | Table E.3, col Hedges g, row Appropriateness, C1–C4 | Hedges g |  |  |  |  |  |  |  | 1.16 | 1.16 | standardized_difference | SDs |  |  | 0.0001 | < 0.001 |  |  | p. 71 ✓ “1.16” |  |

*Why E28_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E29 — In T1, C2 versus C4 on Rated appropriateness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Table 3, col (2) Appropriateness, row Later-selection access (C2) | OLS with task fixed effects |  | 4.57 |  |  |  |  | 148 | 0.188 | 0.188 | regression_coefficient | points | 0.121 |  |  |  |  |  | p. 39 ✓ “0.188” |  |
| E29_g | robustness | Table E.3, col Hedges g, row Appropriateness, C2–C4 | Hedges g |  |  |  |  |  |  |  | 0.42 | 0.42 | standardized_difference | SDs |  |  | 0.12 | 0.120 |  |  | p. 71 ✓ “0.42” |  |

*Why E29_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E30 — In T1, C3 versus C4 on Rated appropriateness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table 3, col (2) Appropriateness, row Full-process access (C3) | OLS with task fixed effects |  | 4.57 |  |  |  |  | 148 | 0.428*** | 0.428 | regression_coefficient | points | 0.126 |  |  | *** |  |  | p. 39 ✓ “0.428***” |  |
| E30_g | robustness | Table E.3, col Hedges g, row Appropriateness, C3–C4 | Hedges g |  |  |  |  |  |  |  | 0.89 | 0.89 | standardized_difference | SDs |  |  | 0.0001 | < 0.001 |  |  | p. 71 ✓ “0.89” |  |

*Why E30_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E31 — In T1, C5 versus C4 on Rated appropriateness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | Table 3, col (2) Appropriateness, row Early-search + warning (C5) | OLS with task fixed effects |  | 4.57 |  |  |  |  | 148 | 0.203 | 0.203 | regression_coefficient | points | 0.138 |  |  |  |  |  | p. 39 ✓ “0.203” |  |
| E31_g | robustness | Table E.3, col Hedges g, row Appropriateness, C5–C4 | Hedges g |  |  |  |  |  |  |  | 0.39 | 0.39 | standardized_difference | SDs |  |  | 0.141 | 0.141 |  |  | p. 71 ✓ “0.39” |  |

*Why E31_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E32 — In T1, C1 versus C2 on Rated appropriateness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | Table 3, col (2) Appropriateness, row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | 0.342*** | 0.342 | regression_coefficient | points | 0.111 |  |  | *** |  |  | p. 39 ✓ “0.342***” | p. 19 ✓ “Relative to later-selection access, early-search access was rated higher by 0.37 points on elaboration, 0.36 on originality and on originality quality, 0.34 on appropriateness, and 0.32 on text quality.” |
| E32_wy | robustness | Table 3, col (2) Appropriateness, row WY-adjusted p (5 dimensions) | Westfall-Young adjusted p-value |  |  |  |  |  |  | 148 | 0.342 | 0.342 | regression_coefficient | points |  |  | 0.008 | 0.008 |  |  | p. 39 ✓ “0.008” |  |

*Why E32_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E33 — In T1, C1 versus C4 on Rated elaboration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | Table 3, col (3) Elaboration, row Early-search access (C1) | OLS with task fixed effects |  | 3.867 |  |  |  |  | 148 | 0.695*** | 0.695 | regression_coefficient | points | 0.157 |  |  | *** |  |  | p. 39 ✓ “0.695***” | p. 19 ✓ “Relative to the control, early-search access raised every dimension, most on elaboration (0.695 points) and appropriateness (0.530) and least on originality (0.431).” |
| E33_g | robustness | Table E.3, col Hedges g, row Elaboration, C1–C4 | Hedges g |  |  |  |  |  |  |  | 1.17 | 1.17 | standardized_difference | SDs |  |  | 0.0001 | < 0.001 |  |  | p. 71 ✓ “1.17” |  |

*Why E33_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E34 — In T1, C2 versus C4 on Rated elaboration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | Table 3, col (3) Elaboration, row Later-selection access (C2) | OLS with task fixed effects |  | 3.867 |  |  |  |  | 148 | 0.326* | 0.326 | regression_coefficient | points | 0.178 |  |  | * |  |  | p. 39 ✓ “0.326*” |  |
| E34_g | robustness | Table E.3, col Hedges g, row Elaboration, C2–C4 | Hedges g |  |  |  |  |  |  |  | 0.49 | 0.49 | standardized_difference | SDs |  |  | 0.067 | 0.067 |  |  | p. 71 ✓ “0.49” |  |

*Why E34_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E35 — In T1, C3 versus C4 on Rated elaboration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | Table 3, col (3) Elaboration, row Full-process access (C3) | OLS with task fixed effects |  | 3.867 |  |  |  |  | 148 | 0.579*** | 0.579 | regression_coefficient | points | 0.163 |  |  | *** |  |  | p. 39 ✓ “0.579***” |  |
| E35_g | robustness | Table E.3, col Hedges g, row Elaboration, C3–C4 | Hedges g |  |  |  |  |  |  |  | 0.92 | 0.92 | standardized_difference | SDs |  |  | 0.0001 | < 0.001 |  |  | p. 71 ✓ “0.92” |  |

*Why E35_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E36 — In T1, C5 versus C4 on Rated elaboration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | Table 3, col (3) Elaboration, row Early-search + warning (C5) | OLS with task fixed effects |  | 3.867 |  |  |  |  | 148 | 0.338** | 0.338 | regression_coefficient | points | 0.166 |  |  | ** |  |  | p. 39 ✓ “0.338**” |  |
| E36_g | robustness | Table E.3, col Hedges g, row Elaboration, C5–C4 | Hedges g |  |  |  |  |  |  |  | 0.54 | 0.54 | standardized_difference | SDs |  |  | 0.042 | 0.042 |  |  | p. 71 ✓ “0.54” |  |

*Why E36_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E37 — In T1, C1 versus C2 on Rated elaboration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_main | main | Table 3, col (3) Elaboration, row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | 0.369* | 0.369 | regression_coefficient | points | 0.197 |  |  | * |  |  | p. 39 ✓ “0.369*” | p. 19 ✓ “Relative to later-selection access, early-search access was rated higher by 0.37 points on elaboration, 0.36 on originality and on originality quality, 0.34 on appropriateness, and 0.32 on text quality.” |
| E37_wy | robustness | Table 3, col (3) Elaboration, row WY-adjusted p (5 dimensions) | Westfall-Young adjusted p-value |  |  |  |  |  |  | 148 | 0.369 | 0.369 | regression_coefficient | points |  |  | 0.079 | 0.079 |  |  | p. 39 ✓ “0.079” |  |

*Why E37_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E38 — In T1, C1 versus C4 on Rated originality quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_main | main | Table 3, col (4) Originality quality, row Early-search access (C1) | OLS with task fixed effects |  | 4.075 |  |  |  |  | 148 | 0.483*** | 0.483 | regression_coefficient | points | 0.147 |  |  | *** |  |  | p. 39 ✓ “0.483***” |  |
| E38_g | robustness | Table E.3, col Hedges g, row Originality quality, C1–C4 | Hedges g |  |  |  |  |  |  |  | 0.80 | 0.8 | standardized_difference | SDs |  |  | 0.001 | 0.001 |  |  | p. 71 ✓ “0.80” |  |

*Why E38_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E39 — In T1, C2 versus C4 on Rated originality quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_main | main | Table 3, col (4) Originality quality, row Later-selection access (C2) | OLS with task fixed effects |  | 4.075 |  |  |  |  | 148 | 0.123 | 0.123 | regression_coefficient | points | 0.153 |  |  |  |  |  | p. 39 ✓ “0.123” |  |
| E39_g | robustness | Table E.3, col Hedges g, row Originality quality, C2–C4 | Hedges g |  |  |  |  |  |  |  | 0.22 | 0.22 | standardized_difference | SDs |  |  | 0.419 | 0.419 |  |  | p. 71 ✓ “0.22” |  |

*Why E39_main is the main estimate:* Main text table reporting the primary dimension-level results.

### E40 — In T1, C3 versus C4 on Rated originality quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_1 | main | Table 3, col (4) Originality quality, row Full-process access (C3) | OLS with task fixed effects |  | 4.075 |  |  |  |  | 148 | 0.442*** | 0.442 | regression_coefficient | score points | 0.143 | [0.162, 0.723] | 0.002 | *** |  |  | p. 39 ✓ “Full-process access (C3) 0 .461∗∗∗ 0.428∗∗∗ 0” |  |
| E40_2 | robustness | Table E.3, col Hedges g, row C3–C4 | Standardized difference (Hedges g) |  |  |  |  |  |  | 148 | 0.82 | 0.82 | standardized_difference | SDs |  |  |  |  |  |  | p. 71 ✓ “Originality quality \| C3–C4 \| 0.442 [0.162, 0.723] \| 0.82 \| 0.002” |  |

*Why E40_1 is the main estimate:* Main text table reporting treatment effects on rated dimensions.

### E41 — In T1, C5 versus C4 on Rated originality quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_1 | main | Table 3, col (4) Originality quality, row Early-search + warning (C5) | OLS with task fixed effects |  | 4.075 |  |  |  |  | 148 | 0.347** | 0.347 | regression_coefficient | score points | 0.158 | [0.036, 0.657] | 0.029 | ** |  |  | p. 39 ✓ “Early-search + warning (C5) 0 .332∗ 0.203 0 .338” |  |
| E41_2 | robustness | Table E.3, col Hedges g, row C5–C4 | Standardized difference (Hedges g) |  |  |  |  |  |  | 148 | 0.55 | 0.55 | standardized_difference | SDs |  |  |  |  |  |  | p. 71 ✓ “Originality quality \| C5–C4 \| 0.347 [0.036, 0.657] \| 0.55 \| 0.029” |  |

*Why E41_1 is the main estimate:* Main text table reporting treatment effects on rated dimensions.

### E42 — In T1, C1 versus C2 on Rated originality quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | Table 3, col (4) Originality quality, row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | 0.360** | 0.36 | regression_coefficient | score points | 0.142 |  | 0.031 | ** |  |  | p. 39 ✓ “C1 − C2 \| 0.360** \| (0.142)” | p. 19 ✓ “Relative to later-selection access, early-search access was rated higher by 0.37 points on elaboration, 0.36 on originality and on originality quality” |
| E42_2 | robustness | Table I.3, panel Panel B. Timing contrast C1 − C2 by dimension (standardized team scores), col Human panel, row Originality quality | Standardized difference |  |  |  |  |  |  | 148 | +0.60 (0.017) | 0.6 | standardized_difference | SDs |  |  | 0.017 | (0.017) |  |  | p. 94 ✓ “Originality quality \| +0.60 (0.017)” |  |

*Why E42_1 is the main estimate:* Main text table reporting treatment effects on rated dimensions.

### E43 — In T1, C1 versus C4 on Rated text quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_1 | main | Table 3, col (5) Text quality, row Early-search access (C1) | OLS with task fixed effects |  | 3.978 |  |  |  |  | 148 | 0.502*** | 0.502 | regression_coefficient | score points | 0.13 | [0.247, 0.758] |  | *** |  |  | p. 14 ✓ “early-search access (C1” |  |
| E43_2 | robustness | Table E.3, col Hedges g, row C1–C4 | Standardized difference (Hedges g) |  |  |  |  |  |  | 148 | 1.02 | 1.02 | standardized_difference | SDs |  |  |  |  |  |  | p. 71 ✓ “Text quality \| C1–C4 \| 0.502 [0.247, 0.758] \| 1.02 \| < 0.001” |  |

*Why E43_1 is the main estimate:* Main text table reporting treatment effects on rated dimensions.

### E44 — In T1, C2 versus C4 on Rated text quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_1 | main | Table 3, col (5) Text quality, row Later-selection access (C2) | OLS with task fixed effects |  | 3.978 |  |  |  |  | 148 | 0.183 | 0.183 | regression_coefficient | score points | 0.135 | [-0.081, 0.447] | 0.175 | 0.175 |  |  | p. 39 ✓ “Later-selection access (C2) 0 .068 0 .188 0 .326∗ 0” |  |
| E44_2 | robustness | Table E.3, col Hedges g, row C2–C4 | Standardized difference (Hedges g) |  |  |  |  |  |  | 148 | 0.36 | 0.36 | standardized_difference | SDs |  |  |  |  |  |  | p. 71 ✓ “C2–C4 0.183 [ −0.081, 0.447] 0.36 0.175” |  |

*Why E44_1 is the main estimate:* Main text table reporting treatment effects on rated dimensions.

### E45 — In T1, C3 versus C4 on Rated text quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_1 | main | Table 3, col (5) Text quality, row Full-process access (C3) | OLS with task fixed effects |  | 3.978 |  |  |  |  | 148 | 0.408*** | 0.408 | regression_coefficient | score points | 0.14 | [0.133, 0.683] | 0.004 | *** |  |  | p. 39 ✓ “Full-process access (C3) 0 .461∗∗∗ 0.428∗∗∗ 0.579∗∗∗ 0” |  |
| E45_2 | robustness | Table E.3, col Hedges g, row C3–C4 | Standardized difference (Hedges g) |  |  |  |  |  |  | 148 | 0.75 | 0.75 | standardized_difference | SDs |  |  |  |  |  |  | p. 71 ✓ “C3–C4 0.408 [0.133, 0.683] 0.75 0.004” |  |

*Why E45_1 is the main estimate:* Main text table reporting treatment effects on rated dimensions.

### E46 — In T1, C5 versus C4 on Rated text quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_1 | main | Table 3, col (5) Text quality, row Early-search + warning (C5) | OLS with task fixed effects |  | 3.978 |  |  |  |  | 148 | 0.456*** | 0.456 | regression_coefficient | score points | 0.12 | [0.221, 0.692] |  | *** |  |  | p. 39 ✓ “Early-search + warning (C5) \| 0.456*** \| (0.120)” |  |
| E46_2 | robustness | Table E.3, col Hedges g, row C5–C4 | Standardized difference (Hedges g) |  |  |  |  |  |  | 148 | 1.01 | 1.01 | standardized_difference | SDs |  |  |  |  |  |  | p. 71 ✓ “C5–C4 0.456 [0.221, 0.692] 1.01 < 0.001” |  |

*Why E46_1 is the main estimate:* Main text table reporting treatment effects on rated dimensions.

### E47 — In T1, C1 versus C2 on Rated text quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_1 | main | Table 3, col (5) Text quality, row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | 0.319* | 0.319 | regression_coefficient | score points | 0.167 |  | 0.079 | * |  |  | p. 39 ✓ “C1 − C2 \| 0.319* \| (0.167)” | p. 19 ✓ “Relative to later-selection access, early-search access was rated higher by 0.37 points on elaboration, 0.36 on originality and on originality quality, 0.34 on appropriateness, and 0.32 on text quality.” |
| E47_2 | robustness | Table I.3, panel Panel B. Timing contrast C1 − C2 by dimension (standardized team scores), col Human panel, row Text quality | Standardized difference |  |  |  |  |  |  | 148 | +0.54 (0.048) | 0.54 | standardized_difference | SDs |  |  | 0.048 | (0.048) |  |  | p. 94 ✓ “Text quality \| +0.54 (0.048)” |  |

*Why E47_1 is the main estimate:* Main text table reporting treatment effects on rated dimensions.

### E48 — In T1, C1 versus C4 on Pool at the gate (all distinct ideas).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−no AI | Welch t-test |  | 3.9 |  |  | 19.8 |  |  | +15.9 (<0.001) | 15.9 | mean_difference | ideas |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−no AI \| +15.9 (<0.001)” | p. 20 ✓ “Early-search teams held 19.8 distinct ideas at the gate, compared with 3.9 for teams without AI (difference 15.9, p < 0.001, g = 1.23).” |
| E48_2 | supporting | text | Standardized difference (Hedges g) |  |  |  |  |  |  |  | 1.23 | 1.23 | standardized_difference | SDs |  |  |  |  |  |  | p. 20 ✓ “Early-search teams held 19.8 distinct ideas at the gate, compared with 3.9 for teams without AI (difference 15.9, p < 0.001, g = 1.23).” |  |
| E48_3 | robustness | Table F.1, col C1 − C4, row Pool: ideas in any search-stage draft | Alternative metric: ideas in any search-stage draft |  | 6.69 |  |  | 23.5 |  |  | +16.81 (< 0.001) | 16.81 | mean_difference | ideas |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: ideas in any search-stage draft \| 23.50 \| 6.30 \| 6.69 \| +16.81 (< 0.001)” |  |
| E48_4 | robustness | Table F.1, col C1 − C4, row Pool: de-duplication at 0.40 | Alternative metric: TF-IDF de-duplication at 0.40 |  | 3.76 |  |  | 19.57 |  |  | +15.81 (< 0.001) | 15.81 | mean_difference | ideas |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: de-duplication at 0.40 \| 19.57 \| 3.77 \| 3.76 \| +15.81 (< 0.001)” |  |
| E48_5 | robustness | Table F.1, col C1 − C4, row Pool: de-duplication at 0.60 | Alternative metric: TF-IDF de-duplication at 0.60 |  | 4.0 |  |  | 19.9 |  |  | +15.90 (< 0.001) | 15.9 | mean_difference | ideas |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: de-duplication at 0.60 \| 19.90 \| 3.87 \| 4.00 \| +15.90 (< 0.001)” |  |
| E48_6 | robustness | Table F.1, col C1 − C4, row Pool: embedding de-duplication (0.85) | Alternative metric: embedding de-duplication |  | 3.69 |  |  | 18.53 |  |  | +14.84 (< 0.001) | 14.84 | mean_difference | ideas |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: embedding de-duplication (0.85) \| 18.53 \| 3.37 \| 3.69 \| +14.84 (< 0.001)” |  |

*Why E48_1 is the main estimate:* Main table reporting process outcomes under primary definition.

### E49 — In T1, C1 versus C2 on Pool at the gate (all distinct ideas).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−later-selection | Welch t-test |  | 3.8 |  |  | 19.8 |  |  | +16.0 (<0.001) | 16.0 | mean_difference | ideas |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−later-selection \| +16.0 (<0.001)” |  |
| E49_2 | robustness | Table F.1, col C1 − C2, row Pool: ideas in any search-stage draft | Alternative metric: ideas in any search-stage draft |  | 6.3 |  |  | 23.5 |  |  | +17.20 (< 0.001) | 17.2 | mean_difference | ideas |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: ideas in any search-stage draft \| 23.50 \| 6.30 \| 6.69 \| +16.81 (< 0.001) \| +17.20 (< 0.001)” |  |
| E49_3 | robustness | Table F.1, col C1 − C2, row Pool: de-duplication at 0.40 | Alternative metric: TF-IDF de-duplication at 0.40 |  | 3.77 |  |  | 19.57 |  |  | +15.80 (< 0.001) | 15.8 | mean_difference | ideas |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: de-duplication at 0.40 \| 19.57 \| 3.77 \| 3.76 \| +15.81 (< 0.001) \| +15.80 (< 0.001)” |  |
| E49_4 | robustness | Table F.1, col C1 − C2, row Pool: de-duplication at 0.60 | Alternative metric: TF-IDF de-duplication at 0.60 |  | 3.87 |  |  | 19.9 |  |  | +16.03 (< 0.001) | 16.03 | mean_difference | ideas |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: de-duplication at 0.60 \| 19.90 \| 3.87 \| 4.00 \| +15.90 (< 0.001) \| +16.03 (< 0.001)” |  |
| E49_5 | robustness | Table F.1, col C1 − C2, row Pool: embedding de-duplication (0.85) | Alternative metric: embedding de-duplication |  | 3.37 |  |  | 18.53 |  |  | +15.17 (< 0.001) | 15.17 | mean_difference | ideas |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: embedding de-duplication (0.85) \| 18.53 \| 3.37 \| 3.69 \| +14.84 (< 0.001) \| +15.17 (< 0.001)” |  |

*Why E49_1 is the main estimate:* Main table reporting process outcomes under primary definition.

### E50 — In T1, C2 versus C4 on Pool at the gate (all distinct ideas).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Later-selection−no AI | Welch t-test |  | 3.9 |  |  | 3.8 |  |  | −0.1 (0.870) | -0.1 | mean_difference | ideas |  |  | 0.87 | (0.870) |  |  | p. 40 ✓ “Later-selection−no AI \| −0.1 (0.870)” | p. 21 ✓ “Later-selection teams entered the gate with the same pool as teams without AI (3.8 ideas compared with 3.9, p = 0.87)” |
| E50_2 | robustness | Table F.1, col C2 − C4, row Pool: ideas in any search-stage draft | Alternative metric: ideas in any search-stage draft |  | 6.69 |  |  | 6.3 |  |  | −0.39 (0.659) | -0.39 | mean_difference | ideas |  |  | 0.659 | (0.659) |  |  | p. 77 ✓ “Pool: ideas in any search-stage draft \| 23.50 \| 6.30 \| 6.69 \| +16.81 (< 0.001) \| +17.20 (< 0.001) \| −0.39 (0.659)” |  |
| E50_3 | robustness | Table F.1, col C2 − C4, row Pool: de-duplication at 0.40 | Alternative metric: TF-IDF de-duplication at 0.40 |  | 3.76 |  |  | 3.77 |  |  | +0.01 (0.989) | 0.01 | mean_difference | ideas |  |  | 0.989 | (0.989) |  |  | p. 77 ✓ “Pool: de-duplication at 0.40 \| 19.57 \| 3.77 \| 3.76 \| +15.81 (< 0.001) \| +15.80 (< 0.001) \| +0.01 (0.989)” |  |
| E50_4 | robustness | Table F.1, col C2 − C4, row Pool: de-duplication at 0.60 | Alternative metric: TF-IDF de-duplication at 0.60 |  | 4.0 |  |  | 3.87 |  |  | −0.13 (0.820) | -0.13 | mean_difference | ideas |  |  | 0.82 | (0.820) |  |  | p. 77 ✓ “Pool: de-duplication at 0.60 \| 19.90 \| 3.87 \| 4.00 \| +15.90 (< 0.001) \| +16.03 (< 0.001) \| −0.13 (0.820)” |  |
| E50_5 | robustness | Table F.1, col C2 − C4, row Pool: embedding de-duplication (0.85) | Alternative metric: embedding de-duplication |  | 3.69 |  |  | 3.37 |  |  | −0.32 (0.527) | -0.32 | mean_difference | ideas |  |  | 0.527 | (0.527) |  |  | p. 77 ✓ “Pool: embedding de-duplication (0.85) \| 18.53 \| 3.37 \| 3.69 \| +14.84 (< 0.001) \| +15.17 (< 0.001) \| −0.32 (0.527)” |  |

*Why E50_1 is the main estimate:* Main table reporting process outcomes under primary definition.

### E51 — In T1, C1 versus C4 on Pool at the gate (team's own distinct ideas).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−no AI | Welch t-test |  | 3.9 |  |  | 1.3 |  |  | −2.7 (<0.001) | -2.7 | mean_difference | ideas |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−no AI +15 .9 (<0.001)−2.7 (<0.001” | p. 20 ✓ “... the teams’ own drafted ideas fell from 3.9 to 1.3 ( p < 0.001)” |

*Why E51_1 is the main estimate:* Main table reporting process outcomes under primary definition.

### E52 — In T1, C1 versus C2 on Pool at the gate (team's own distinct ideas).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−later-selection | Welch t-test |  | 3.8 |  |  | 1.3 |  |  | −2.6 (<0.001) | -2.6 | mean_difference | ideas |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−later-selection +16.0 (<0.001)−2.6 (<0.001” |  |

*Why E52_1 is the main estimate:* Main table reporting process outcomes under primary definition.

### E53 — In T1, C2 versus C4 on Pool at the gate (team's own distinct ideas).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Later-selection−no AI | Welch t-test |  | 3.9 |  |  | 3.8 |  |  | −0.1 (0.870) | -0.1 | mean_difference | ideas |  |  | 0.87 | (0.870) |  |  | p. 40 ✓ “Later-selection−no AI \| −0.1 (0.870)” |  |

*Why E53_1 is the main estimate:* Main table reporting process outcomes under primary definition.

### E54 — In T1, C1 versus C4 on Pool at the gate (AI-derived distinct ideas).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−no AI | Welch t-test |  | 0.0 |  |  | 18.6 |  |  | +18.6 (<0.001) | 18.6 | mean_difference | ideas |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−no AI +15 .9 (<0.001” | p. 20 ✓ “Most of these ideas were AI-derived (18.6)” |

*Why E54_1 is the main estimate:* Main table reporting process outcomes under primary definition.

### E55 — In T1, C1 versus C2 on Pool at the gate (AI-derived distinct ideas).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−later-selection | Welch t-test |  | 0.0 |  |  | 18.6 |  |  | +18.6 (<0.001) | 18.6 | mean_difference | ideas |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−later-selection +16.0 (<0.001” |  |

*Why E55_1 is the main estimate:* Main table reporting process outcomes under primary definition.

### E56 — In T1, C1 versus C4 on Pool ideas in submission.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−no AI | Welch t-test |  | 1.2 |  |  | 5.1 |  |  | +3.9 (<0.001) | 3.9 | mean_difference | ideas |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−no AI \| +3.9 (<0.001)” |  |

*Why E56_1 is the main estimate:* Main table reporting process outcomes under primary definition.

### E57 — In T1, C1 versus C2 on Pool ideas in submission.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−later-selection | Welch t-test |  | 0.4 |  |  | 5.1 |  |  | +4.7 (<0.001) | 4.7 | mean_difference | ideas |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−later-selection \| +4.7 (<0.001)” |  |

*Why E57_1 is the main estimate:* Main table reporting process outcomes under primary definition.

### E58 — In T1, C2 versus C4 on Pool ideas in submission.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Later-selection−no AI | Welch t-test |  | 1.2 |  |  | 0.4 |  |  | −0.8 (0.007) | -0.8 | mean_difference | ideas |  |  | 0.007 | (0.007) |  |  | p. 40 ✓ “Later-selection−no AI −0.1 (0.870) −0.1 (0.870” |  |

*Why E58_1 is the main estimate:* Main table reporting process outcomes under primary definition.

### E59 — In T1, C1 versus C4 on Proposals per submission.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_1 | main | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Early-search access (C1) | OLS with task fixed effects |  | 2.1 |  |  |  |  | 148 | 0.74* | 0.74 | regression_coefficient | proposals | 0.43 |  |  |  |  | HC3 | p. 41 ✓ “Early-search access (C1) 0.74* 0.70*** 220.5*** 28.6 1.02*** 0.033***” | p. 24 ✓ “This is an increase of 73% over the control mean of 2.10 and twice the increase under early-search access (0.74, p = 0.081).” |
| E59_2 | supporting | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Proposals submitted, row Early-search−no AI | Welch tests |  | 2.1 |  |  | 2.87 |  |  | +0.76 | 0.76 | mean_difference | proposals |  |  | 0.077 | (0.077) |  |  | p. 40 ✓ “Early-search−no AI +15.9 (<0.001) −2.7 (<0.001) +18.6 (<0.001) +3.9 (<0.001) +0.76 (0.077) +48 pp (<0.001)” |  |

*Why E59_1 is the main estimate:* Main OLS regression with task fixed effects, quoted directly in the text.

### E60 — In T1, C1 versus C2 on Proposals per submission.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_1 | main | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C1 − C2 | OLS with task fixed effects |  | 3.63 |  |  |  |  | 148 | −0.78 | -0.78 | regression_coefficient | proposals | 0.6 |  |  |  |  | HC3 | p. 41 ✓ “C1 − C2 −0.78 0.37* −90.5 13.4 1.04*** 0.002” | p. 24 ✓ “The difference between the two windows, 0.78 proposals, has the predicted sign but is imprecisely estimated ( p = 0.19)” |
| E60_2 | supporting | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Proposals submitted, row Early-search−later-selection | Welch tests |  | 3.63 |  |  | 2.87 |  |  | −0.77 | -0.77 | mean_difference | proposals |  |  | 0.198 | (0.198) |  |  | p. 40 ✓ “Early-search−later-selection +16.0 (<0.001) −2.6 (<0.001) +18.6 (<0.001) +4.7 (<0.001) −0.77 (0.198) +65 pp (<0.001)” |  |

*Why E60_1 is the main estimate:* Main OLS model with task fixed effects.

### E61 — In T1, C2 versus C4 on Proposals per submission.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_1 | main | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Later-selection access (C2) | OLS with task fixed effects |  | 2.1 |  |  |  |  | 148 | 1.53*** | 1.53 | regression_coefficient | proposals | 0.54 |  |  |  |  | HC3 | p. 41 ✓ “Later-selection access (C2) 1.53*** 0.33* 310.9*** 15.2 −0.02 0.032***” | p. 23 ✓ “Later-selection access raised the number of proposals per submission by 1.53 relative to the control (SE 0.54, p = 0 .005).” |
| E61_2 | supporting | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Proposals submitted, row Later-selection−no AI | Welch tests |  | 2.1 |  |  | 3.63 |  |  | +1.53 | 1.53 | mean_difference | proposals |  |  | 0.006 | (0.006) |  |  | p. 40 ✓ “Later-selection−no AI −0.1 (0.870) −0.1 (0.870) – −0.8 (0.007) +1.53 (0.006) −17 pp (<0.001)” |  |

*Why E61_1 is the main estimate:* Main OLS regression with task fixed effects, quoted directly in the text.

### E62 — In T1, C3 versus C4 on Proposals per submission.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_1 | main | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Full-process access (C3) | OLS with task fixed effects |  | 2.1 |  |  |  |  | 148 | 0.39 | 0.39 | regression_coefficient | proposals | 0.46 |  |  |  |  | HC3 | p. 41 ✓ “Full-process access (C3) 0.39 0.58*** 262.9** 120.2 1.04*** 0.037***” |  |

*Why E62_1 is the main estimate:* Main OLS regression with task fixed effects.

### E63 — In T1, C5 versus C4 on Proposals per submission.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_1 | main | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Early-search + warning (C5) | OLS with task fixed effects |  | 2.1 |  |  |  |  | 148 | 0.12 | 0.12 | regression_coefficient | proposals | 0.4 |  |  |  |  | HC3 | p. 41 ✓ “Early-search + warning (C5) 0.12 0.34** 129.6* 97.5* 1.14*** 0.030***” |  |

*Why E63_1 is the main estimate:* Main OLS regression with task fixed effects.

### E64 — In T1, C2 versus C3 on Proposals per submission.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_1 | main | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C2 − C3 | OLS with task fixed effects |  | 2.5 |  |  |  |  | 148 | 1.13* | 1.13 | regression_coefficient | proposals | 0.62 |  |  |  |  | HC3 | p. 41 ✓ “C2 − C3 1.13* −0.25 48.0 −105.0 −1.06*** −0.005” | p. 24 ✓ “full-process teams, whose selection-stage access went mainly to development, submitted 2.50 proposals, 1.13 fewer than later-selection teams (p = 0.069).” |

*Why E64_1 is the main estimate:* Main OLS regression with task fixed effects.

### E65 — In T1, C3 versus C1 on Proposals per submission.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_1 | main | Table E.6, col (4) Number of proposals, row C3 − C1 | OLS with task fixed effects |  | 2.87 |  |  |  |  | 148 | −0.35 | -0.35 | regression_coefficient | proposals | 0.52 |  |  |  |  | HC3 | p. 74 ✓ “C3 − C1 −0.012 −0.105 −1.41 −0.35” |  |

*Why E65_1 is the main estimate:* Main OLS regression with task fixed effects for this contrast.

### E66 — In T1, C1 versus C4 on Submission text from before the gate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−no AI | Welch tests |  | 22 |  |  | 71 |  |  | +48 pp | 48 | mean_difference | percentage points |  |  | 0.001 | (<0.001) |  |  | p. 40 ✓ “Early-search−no AI +15.9 (<0.001) −2.7 (<0.001) +18.6 (<0.001) +3.9 (<0.001) +0.76 (0.077) +48 pp (<0.001)” | p. 21 ✓ “only 5% of their submitted text matched anything that existed before the gate, compared with 22% without AI ( p < 0.001) and 71% under early-search access.” |
| E66_2 | robustness | Table F.1, col C1 − C4, row Pre-gate text share: TF–IDF threshold 0.25 | Welch tests, TF-IDF threshold 0.25 |  | 0.26 |  |  | 0.74 |  |  | +0.48 | 0.48 | mean_difference | share of sentences |  |  | 0.001 | (< 0.001) |  |  | p. 77 ✓ “Pre-gate text share: TF–IDF threshold 0.25 0.74 0.07 0.26 +0.48 (< 0.001) +0.67 (< 0.001) −0.19 (< 0.001)” |  |

*Why E66_1 is the main estimate:* Main Welch test for this descriptive share outcome.

### E67 — In T1, C1 versus C2 on Submission text from before the gate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−later-selection | Welch tests |  | 5 |  |  | 71 |  |  | +65 pp | 65 | mean_difference | percentage points |  |  | 0.001 | (<0.001) |  |  | p. 40 ✓ “Early-search−later-selection +16.0 (<0.001) −2.6 (<0.001) +18.6 (<0.001) +4.7 (<0.001) −0.77 (0.198) +65 pp (<0.001)” | p. 21 ✓ “only 5% of their submitted text matched anything that existed before the gate, compared with 22% without AI ( p < 0.001) and 71% under early-search access.” |
| E67_2 | robustness | Table F.1, col C1 − C2, row Pre-gate text share: TF–IDF threshold 0.25 | Welch tests, TF-IDF threshold 0.25 |  | 0.07 |  |  | 0.74 |  |  | +0.67 | 0.67 | mean_difference | share of sentences |  |  | 0.001 | (< 0.001) |  |  | p. 77 ✓ “Pre-gate text share: TF–IDF threshold 0.25 0.74 0.07 0.26 +0.48 (< 0.001) +0.67 (< 0.001) −0.19 (< 0.001)” |  |

*Why E67_1 is the main estimate:* Main Welch test for this descriptive share outcome.

### E68 — In T1, C2 versus C4 on Submission text from before the gate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_1 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Later-selection−no AI | Welch tests |  | 22 |  |  | 5 |  |  | −17 pp | -17 | mean_difference | percentage points |  |  | 0.001 | (<0.001) |  |  | p. 40 ✓ “Later-selection−no AI −0.1 (0.870) −0.1 (0.870) – −0.8 (0.007) +1.53 (0.006) −17 pp (<0.001)” | p. 21 ✓ “only 5% of their submitted text matched anything that existed before the gate, compared with 22% without AI ( p < 0.001) and 71% under early-search access.” |
| E68_2 | robustness | Table F.1, col C2 − C4, row Pre-gate text share: TF–IDF threshold 0.25 | Welch tests, TF-IDF threshold 0.25 |  | 0.26 |  |  | 0.07 |  |  | −0.19 | -0.19 | mean_difference | share of sentences |  |  | 0.001 | (< 0.001) |  |  | p. 77 ✓ “Pre-gate text share: TF–IDF threshold 0.25 0.74 0.07 0.26 +0.48 (< 0.001) +0.67 (< 0.001) −0.19 (< 0.001)” |  |

*Why E68_1 is the main estimate:* Main Welch test for this descriptive share outcome.

### E69 — In T1, C1 versus C4 on Submission length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_1 | main | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search access (C1) | OLS with task fixed effects |  | 442.2 |  |  |  |  | 148 | 220.5*** | 220.5 | regression_coefficient | characters | 72.7 |  |  |  |  | HC3 | p. 41 ✓ “Early-search access (C1) 0.74* 0.70*** 220.5*** 28.6 1.02*** 0.033***” |  |

*Why E69_1 is the main estimate:* Main OLS regression with task fixed effects.

### E70 — In T1, C2 versus C4 on Submission length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_1 | main | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Later-selection access (C2) | OLS with task fixed effects |  | 442.2 |  |  |  |  | 148 | 310.9*** | 310.9 | regression_coefficient | characters | 77.4 |  |  |  |  | HC3 | p. 41 ✓ “Later-selection access (C2) 1.53*** 0.33* 310.9*** 15.2 −0.02 0.032***” |  |

*Why E70_1 is the main estimate:* Main OLS regression with task fixed effects.

### E71 — In T1, C3 versus C4 on Submission length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_1 | main | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Full-process access (C3) | OLS with task fixed effects |  | 442.2 |  |  |  |  | 148 | 262.9** | 262.9 | regression_coefficient | characters | 107.8 |  |  |  |  | HC3 | p. 41 ✓ “Full-process access (C3) 0.39 0.58*** 262.9** 120.2 1.04*** 0.037***” |  |

*Why E71_1 is the main estimate:* Main OLS regression with task fixed effects.

### E72 — In T1, C5 versus C4 on Submission length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_1 | main | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search + warning (C5) | OLS with task fixed effects |  | 442.2 |  |  |  |  | 148 | 129.6* | 129.6 | regression_coefficient | characters | 71.0 |  |  |  |  | HC3 | p. 41 ✓ “Early-search + warning (C5) 0.12 0.34** 129.6* 97.5* 1.14*** 0.030***” |  |

*Why E72_1 is the main estimate:* Main OLS regression with task fixed effects.

### E73 — In T1, C1 versus C2 on Submission length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E73_1 | main | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | −90.5 | -90.5 | regression_coefficient | characters | 93.3 |  |  |  |  | HC3 | p. 41 ✓ “C1 − C2 −0.78 0.37* −90.5 13.4 1.04*** 0.002” |  |

*Why E73_1 is the main estimate:* Main OLS regression with task fixed effects.

### E74 — In T1, C2 versus C3 on Submission length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E74_1 | main | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C2 − C3 | OLS with task fixed effects |  |  |  |  |  |  | 148 | 48.0 | 48.0 | regression_coefficient | characters | 122.9 |  |  |  |  | HC3 | p. 41 ✓ “C2 − C3 1.13* −0.25 48.0 −105.0 −1.06*** −0.005” |  |

*Why E74_1 is the main estimate:* Main OLS regression with task fixed effects.

### E75 — In T1, C1 versus C4 on Characters per proposal.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E75_1 | main | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search access (C1) | OLS with task fixed effects |  | 243.9 |  |  |  |  | 148 | 28.6 | 28.6 | regression_coefficient | characters | 27.9 |  |  |  |  | HC3 | p. 41 ✓ “Early-search access (C1) 0.74* 0.70*** 220.5*** 28.6 1.02*** 0.033***” |  |

*Why E75_1 is the main estimate:* Main OLS regression with task fixed effects.

### E76 — In T1, C2 versus C4 on Characters per proposal.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E76_1 | main | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Later-selection access (C2) | OLS with task fixed effects |  | 243.9 |  |  |  |  | 148 | 15.2 | 15.2 | regression_coefficient | characters | 31.7 |  |  |  |  | HC3 | p. 41 ✓ “Later-selection access (C2) 1.53*** 0.33* 310.9*** 15.2 −0.02 0.032***” | p. 24 ✓ “were about as long (15 more characters per proposal, p = 0 .63).” |

*Why E76_1 is the main estimate:* Main OLS regression with task fixed effects, quoted directly in the text.

### E77 — In T1, C3 versus C4 on Characters per proposal.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E77_1 | main | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Full-process access (C3) | OLS with task fixed effects |  | 243.9 |  |  |  |  | 148 | 120.2 | 120.2 | regression_coefficient | characters | 77.6 |  |  |  |  | HC3 | p. 41 ✓ “Full-process access (C3) 0.39 0.58*** 262.9** 120.2 1.04*** 0.037***” |  |

*Why E77_1 is the main estimate:* Main OLS regression with task fixed effects.

### E78 — In T1, C5 versus C4 on Characters per proposal.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E78_1 | main | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search + warning (C5) | OLS with task fixed effects |  | 243.9 |  |  |  |  | 148 | 97.5* | 97.5 | regression_coefficient | characters | 58.4 |  |  |  |  | HC3 | p. 41 ✓ “Early-search + warning (C5) 0.12 0.34** 129.6* 97.5* 1.14*** 0.030***” |  |

*Why E78_1 is the main estimate:* Main OLS regression with task fixed effects.

### E79 — In T1, C1 versus C2 on Characters per proposal.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E79_main | main | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | 13.4 | 13.4 | regression_coefficient | characters | 36.0 |  |  |  |  | HC3 | p. 41 ✓ “C1 − C2” |  |

*Why E79_main is the main estimate:* Main table for process and submission composition measures

### E80 — In T1, C2 versus C3 on Characters per proposal.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E80_main | main | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C2 − C3 | OLS with task fixed effects |  |  |  |  |  |  | 148 | −105.0 | -105.0 | regression_coefficient | characters | 81.7 |  |  |  |  | HC3 | p. 41 ✓ “C2 − C3” |  |

*Why E80_main is the main estimate:* Main table for process and submission composition measures

### E81 — In T1, C1 versus C4 on Stage-1 chat volume.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E81_main | main | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search access (C1) | OLS with task fixed effects |  | 0.6 |  |  |  |  | 148 | 1.02*** | 1.02 | regression_coefficient | 1,000 characters | 0.23 |  | 0.01 | *** |  | HC3 | p. 41 ✓ “Early-search access (C1)” |  |

*Why E81_main is the main estimate:* Main table for process measures

### E82 — In T1, C2 versus C4 on Stage-1 chat volume.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E82_main | main | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Later-selection access (C2) | OLS with task fixed effects |  | 0.6 |  |  |  |  | 148 | −0.02 | -0.02 | regression_coefficient | 1,000 characters | 0.08 |  |  |  |  | HC3 | p. 41 ✓ “Later-selection access (C2)” |  |

*Why E82_main is the main estimate:* Main table for process measures

### E83 — In T1, C3 versus C4 on Stage-1 chat volume.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E83_main | main | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Full-process access (C3) | OLS with task fixed effects |  | 0.6 |  |  |  |  | 148 | 1.04*** | 1.04 | regression_coefficient | 1,000 characters | 0.19 |  | 0.01 | *** |  | HC3 | p. 41 ✓ “Full-process access (C3)” |  |

*Why E83_main is the main estimate:* Main table for process measures

### E84 — In T1, C5 versus C4 on Stage-1 chat volume.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E84_main | main | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search + warning (C5) | OLS with task fixed effects |  | 0.6 |  |  |  |  | 148 | 1.14*** | 1.14 | regression_coefficient | 1,000 characters | 0.25 |  | 0.01 | *** |  | HC3 | p. 41 ✓ “Early-search + warning (C5)” |  |

*Why E84_main is the main estimate:* Main table for process measures

### E85 — In T1, C1 versus C2 on Stage-1 chat volume.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E85_main | main | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | 1.04*** | 1.04 | regression_coefficient | 1,000 characters | 0.23 |  | 0.01 | *** |  | HC3 | p. 41 ✓ “C1 − C2” |  |

*Why E85_main is the main estimate:* Main table for process measures

### E86 — In T1, C2 versus C3 on Stage-1 chat volume.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E86_main | main | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C2 − C3 | OLS with task fixed effects |  |  |  |  |  |  | 148 | −1.06*** | -1.06 | regression_coefficient | 1,000 characters | 0.19 |  | 0.01 | *** |  | HC3 | p. 41 ✓ “C2 − C3” |  |

*Why E86_main is the main estimate:* Main table for process measures

### E87 — In T1, C1 versus C4 on Semantic dispersion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E87_main | main | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Early-search access (C1) | OLS with task fixed effects |  | 0.916 |  |  |  |  | 148 | 0.033*** | 0.033 | regression_coefficient | cosine distance | 0.008 |  | 0.01 | *** |  | HC3 | p. 41 ✓ “Early-search access (C1)” |  |

*Why E87_main is the main estimate:* Main table for process measures

### E88 — In T1, C2 versus C4 on Semantic dispersion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E88_main | main | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Later-selection access (C2) | OLS with task fixed effects |  | 0.916 |  |  |  |  | 148 | 0.032*** | 0.032 | regression_coefficient | cosine distance | 0.009 |  | 0.01 | *** |  | HC3 | p. 41 ✓ “Later-selection access (C2)” |  |

*Why E88_main is the main estimate:* Main table for process measures

### E89 — In T1, C3 versus C4 on Semantic dispersion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E89_main | main | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Full-process access (C3) | OLS with task fixed effects |  | 0.916 |  |  |  |  | 148 | 0.037*** | 0.037 | regression_coefficient | cosine distance | 0.008 |  | 0.01 | *** |  | HC3 | p. 41 ✓ “Full-process access (C3)” |  |

*Why E89_main is the main estimate:* Main table for process measures

### E90 — In T1, C5 versus C4 on Semantic dispersion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E90_main | main | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Early-search + warning (C5) | OLS with task fixed effects |  | 0.916 |  |  |  |  | 148 | 0.030*** | 0.03 | regression_coefficient | cosine distance | 0.009 |  | 0.01 | *** |  | HC3 | p. 41 ✓ “Early-search + warning (C5)” |  |

*Why E90_main is the main estimate:* Main table for process measures

### E91 — In T1, C1 versus C2 on Semantic dispersion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E91_main | main | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | 0.002 | 0.002 | regression_coefficient | cosine distance | 0.006 |  |  |  |  | HC3 | p. 41 ✓ “C1 − C2” |  |

*Why E91_main is the main estimate:* Main table for process measures

### E92 — In T1, C2 versus C3 on Semantic dispersion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E92_main | main | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row C2 − C3 | OLS with task fixed effects |  |  |  |  |  |  | 148 | −0.005 | -0.005 | regression_coefficient | cosine distance | 0.006 |  |  |  |  | HC3 | p. 41 ✓ “C2 − C3” |  |

*Why E92_main is the main estimate:* Main table for process measures

### E93 — In T1, C2 versus C3 on Share of generation queries.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E93_main | main | Table 5, panel notes | Welch t-tests on team means | 30 | 11.0 |  | 30 | 29.1 |  | 60 | 18.1 percentage points | 18.1 | mean_difference | percentage points |  |  | 0.001 | < 0.001 |  |  | p. 41 ✓ “In the selection window, later-selection teams devoted a team-average 29.1% of queries to generating new options against 11.0% for full-process teams (difference 18.1 percentage points, p < 0.001)” | p. 22 ✓ “At the team level, the generation share was 29.1% compared with 11.0% (difference 18.1 percentage points, p < 0.001)” |
| E93_rob | robustness | Table 5, panel notes | Welch t-tests, dropping first 3 queries |  | 8.9 |  |  | 21.1 |  |  |  |  | mean_difference | percentage points |  |  | 0.011 | 0.011 |  |  | p. 41 ✓ “we also drop each team’s first three queries in the window: the shares become 21.1% and 8.9% ( p = 0 .011).” | p. 22 ✓ “setting aside each team’s first three queries in the window leaves generation shares of 21.1% and 8.9% ( p = 0.011).” |

*Why E93_main is the main estimate:* Text singles this out as the primary contrast for this outcome

### E94 — In T1, C2 versus C1 on Idea units entered the submission.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E94_main | main | Table 6, panel Panel B, col Entered the submission, row Late vs. early options: C2 (S2) − C1 (S1) | Unit-level LPM with task fixed effects |  | 14.6 |  |  | 23.7 |  |  | +8.3*** | 8.3 | regression_coefficient | percentage points | 2.9 |  | 0.01 | *** |  | team | p. 42 ✓ “Late vs. early options: C2 (S2) − C1 (S1)” | p. 23 ✓ “unit-level difference 8.3 percentage points, p = 0.005” |
| E94_supp | supporting | Table 6, panel Panel B, col Entered the submission, row holding request type fixed | Unit-level LPM with task FE and request type FE |  |  |  |  |  |  |  | +4.2 | 4.2 | regression_coefficient | percentage points | 2.7 |  |  |  |  | team | p. 42 ✓ “holding request type fixed \|  \| +4.2 \| +3.4 \| −3.2 \| +3.3** \|” |  |
| E94_rob1 | robustness | Table G.2, panel TF–IDF, threshold 0.25, col Raw Entered submission, row C2 (S2) − C1 (S1) | Unit-level LPM with task FE (threshold 0.25) |  |  |  |  |  |  |  | +10.7*** | 10.7 | regression_coefficient | percentage points |  |  | 0.01 | *** |  | team | p. 84 ✓ “C2 (S2) − C1 (S1)” |  |
| E94_rob2 | robustness | Table G.2, panel TF–IDF, threshold 0.25, col Type FE Entered submission, row C2 (S2) − C1 (S1) | Unit-level LPM with task FE and request type FE (threshold 0.25) |  |  |  |  |  |  |  | +6.3* | 6.3 | regression_coefficient | percentage points |  |  | 0.1 | * |  | team | p. 84 ✓ “C2 (S2) − C1 (S1)” |  |
| E94_rob3 | robustness | Table G.2, panel TF–IDF, threshold 0.25, col Raw Entered submission, row C2 (S2) − C1 (S1), generation requests | Unit-level LPM with task FE (threshold 0.25) restricted to generation requests |  |  |  |  |  |  |  | +8.0** | 8.0 | regression_coefficient | percentage points |  |  | 0.05 | ** |  | team | p. 84 ✓ “C2 (S2) − C1 (S1), generation requests” |  |

*Why E94_main is the main estimate:* Main text table for output tracing

### E95 — In T1, C2 versus C3 on Idea units entered the submission.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E95_main | main | Table 6, panel Panel B, col Entered the submission, row Same window: C2 (S2) − C3 (S2) | Unit-level LPM with task fixed effects |  | 19.7 |  |  | 23.7 |  |  | +2.7 | 2.7 | regression_coefficient | percentage points | 3.6 |  |  |  |  | team | p. 42 ✓ “Same window: C2 (S2) − C3 (S2)” |  |
| E95_supp | supporting | Table 6, panel Panel B, col Entered the submission, row holding request type fixed | Unit-level LPM with task FE and request type FE |  |  |  |  |  |  |  | +4.2 | 4.2 | regression_coefficient | percentage points | 3.6 |  |  |  |  | team | p. 42 ✓ “holding request type fixed \|  \| +4.2 \| +3.4 \| −3.2 \| +3.3** \|” |  |

*Why E95_main is the main estimate:* Main text table for output tracing

### E96 — In T1, C2 versus C1 on Idea units entered near-verbatim.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E96_main | main | Table 6, panel Panel B, col Entered near-verbatim, row Late vs. early options: C2 (S2) − C1 (S1) | Unit-level LPM with task fixed effects |  | 8.7 |  |  | 15.8 |  |  | +6.1** | 6.1 | regression_coefficient | percentage points | 2.4 |  | 0.05 | ** |  | team | p. 42 ✓ “Late vs. early options: C2 (S2) − C1 (S1)” | p. 23 ✓ “It entered near-verbatim more often (15.8% compared with 8.7%; 6.1 points, p = 0.014)” |
| E96_supp | supporting | Table 6, panel Panel B, col Entered near-verbatim, row holding request type fixed | Unit-level LPM with task FE and request type FE |  |  |  |  |  |  |  | +3.4 | 3.4 | regression_coefficient | percentage points | 2.3 |  |  |  |  | team | p. 42 ✓ “holding request type fixed \|  \| +4.2 \| +3.4 \| −3.2 \| +3.3** \|” |  |

*Why E96_main is the main estimate:* Main text table for output tracing

### E97 — In T1, C2 versus C3 on Idea units entered near-verbatim.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E97_main | main | Table 6, panel Panel B, col Entered near-verbatim, row Same window: C2 (S2) − C3 (S2) | Unit-level LPM with task fixed effects |  | 8.2 |  |  | 15.8 |  |  | +6.6** | 6.6 | regression_coefficient | percentage points | 2.8 |  | 0.05 | ** |  | team | p. 42 ✓ “Same window: C2 (S2) − C3 (S2)” |  |
| E97_supp | supporting | Table 6, panel Panel B, col Entered near-verbatim, row holding request type fixed | Unit-level LPM with task FE and request type FE |  |  |  |  |  |  |  | +8.0*** | 8.0 | regression_coefficient | percentage points | 2.9 |  | 0.01 | *** |  | team | p. 42 ✓ “holding request type fixed \|  \| +4.2 \| +3.4 \| −3.2 \| +3.3** \|” |  |

*Why E97_main is the main estimate:* Main text table for output tracing

### E98 — In T1, C2 versus C1 on Idea units shared in team chat.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E98_main | main | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Shared in team chat, row Late vs. early options: C2 (S2) − C1 (S1) | Unit-level linear probability model with task fixed effects | 1850 | 27.7 |  | 1617 | 26.3 |  |  | −0.8 | -0.8 | regression_coefficient | percentage points | 3.5 |  |  |  |  | team | p. 42 ✓ “−0.8” |  |
| E98_rob1 | robustness | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Shared in team chat, row holding request type fixed | Unit-level linear probability model with task and request-type fixed effects | 1850 | 27.7 |  | 1617 | 26.3 |  |  | −3.2 | -3.2 | regression_coefficient | percentage points | 3.7 |  |  |  |  | team | p. 42 ✓ “−3.2” |  |

*Why E98_main is the main estimate:* This is the primary specification reported in the main table for this contrast.

### E99 — In T1, C2 versus C3 on Idea units shared in team chat.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E99_main | main | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Shared in team chat, row Same window: C2 (S2) − C3 (S2) | Unit-level linear probability model with task fixed effects | 1216 | 21.5 |  | 1617 | 26.3 |  |  | +4.2 | 4.2 | regression_coefficient | percentage points | 3.4 |  |  |  |  | team | p. 42 ✓ “+4.2” |  |
| E99_rob1 | robustness | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Shared in team chat, row holding request type fixed | Unit-level linear probability model with task and request-type fixed effects | 1216 | 21.5 |  | 1617 | 26.3 |  |  | +4.0 | 4.0 | regression_coefficient | percentage points | 3.4 |  |  |  |  | team | p. 42 ✓ “+4.0” |  |

*Why E99_main is the main estimate:* This is the primary specification reported in the main table for this contrast.

### E100 — In T1, C2 versus C1 on Idea units entered without being shared.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E100_main | main | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Entered without being shared, row Late vs. early options: C2 (S2) − C1 (S1) | Unit-level linear probability model with task fixed effects | 1850 | 3.9 |  | 1617 | 9.6 |  |  | +5.1*** | 5.1 | regression_coefficient | percentage points | 1.8 |  |  | *** |  | team | p. 42 ✓ “+5.1***” | p. 23 ✓ “It entered near-verbatim more often (15.8% compared with 8.7%; 6.1 points, p = 0.014) and more often without ever having been shared with teammates (9.6% compared with 3.9%; 5.1 points, p = 0.006).” |
| E100_rob1 | robustness | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Entered without being shared, row holding request type fixed | Unit-level linear probability model with task and request-type fixed effects | 1850 | 3.9 |  | 1617 | 9.6 |  |  | +3.3** | 3.3 | regression_coefficient | percentage points | 1.6 |  |  | ** |  | team | p. 42 ✓ “+3.3**” | p. 23 ✓ “Holding the request type fixed halves the differences in adoption and near-verbatim use, which are then no longer significant, whereas the difference in unshared adoption remains (3.3 points, p = 0 .046).” |
| E100_rob2 | robustness | Table G.2, panel TF–IDF, threshold 0.25, col Raw Entered unshared, row C2 (S2) − C1 (S1) | Unit-level linear probability model with task fixed effects, TF-IDF threshold 0.25 |  | 3.9 |  |  |  |  |  | +4.5*** | 4.5 | regression_coefficient | percentage points |  |  |  | *** |  | team | p. 84 ✓ “+4.5***” |  |
| E100_rob3 | robustness | Table G.2, panel TF–IDF, threshold 0.25, col Type FE Entered unshared, row C2 (S2) − C1 (S1) | Unit-level linear probability model with task and request-type fixed effects, TF-IDF threshold 0.25 |  | 3.9 |  |  |  |  |  | +3.8** | 3.8 | regression_coefficient | percentage points |  |  |  | ** |  | team | p. 84 ✓ “+3.8**” |  |
| E100_rob4 | robustness | Table G.2, panel TF–IDF, threshold 0.25, col Raw Entered unshared, row C2 (S2) − C1 (S1), generation requests | Unit-level linear probability model with task fixed effects, TF-IDF threshold 0.25, generation requests only |  | 3.9 |  |  |  |  |  | +3.7** | 3.7 | regression_coefficient | percentage points |  |  |  | ** |  | team | p. 84 ✓ “+3.7**” |  |
| E100_rob5 | robustness | Table G.2, panel TF–IDF, threshold 0.35 (main), col Raw Entered unshared, row C2 (S2) − C1 (S1), generation requests | Unit-level linear probability model with task fixed effects, TF-IDF threshold 0.35, generation requests only |  | 3.9 |  |  |  |  |  | +2.3 | 2.3 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+2.3” |  |
| E100_rob6 | robustness | Table G.2, panel TF–IDF, threshold 0.50, col Raw Entered unshared, row C2 (S2) − C1 (S1) | Unit-level linear probability model with task fixed effects, TF-IDF threshold 0.50 |  | 3.9 |  |  |  |  |  | +6.7*** | 6.7 | regression_coefficient | percentage points |  |  |  | *** |  | team | p. 84 ✓ “+6.7***” |  |
| E100_rob7 | robustness | Table G.2, panel TF–IDF, threshold 0.50, col Type FE Entered unshared, row C2 (S2) − C1 (S1) | Unit-level linear probability model with task and request-type fixed effects, TF-IDF threshold 0.50 |  | 3.9 |  |  |  |  |  | +3.8* | 3.8 | regression_coefficient | percentage points |  |  |  | * |  | team | p. 84 ✓ “+3.8*” |  |
| E100_rob8 | robustness | Table G.2, panel TF–IDF, threshold 0.50, col Raw Entered unshared, row C2 (S2) − C1 (S1), generation requests | Unit-level linear probability model with task fixed effects, TF-IDF threshold 0.50, generation requests only |  | 3.9 |  |  |  |  |  | +2.0 | 2.0 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+2.0” |  |
| E100_rob9 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.25, col Raw Entered unshared, row C2 (S2) − C1 (S1) | Unit-level linear probability model with task fixed effects, sentence embeddings threshold matched to TF-IDF 0.25 |  | 3.9 |  |  |  |  |  | +6.5** | 6.5 | regression_coefficient | percentage points |  |  |  | ** |  | team | p. 84 ✓ “+6.5**” |  |
| E100_rob10 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.25, col Type FE Entered unshared, row C2 (S2) − C1 (S1) | Unit-level linear probability model with task and request-type fixed effects, sentence embeddings threshold matched to TF-IDF 0.25 |  | 3.9 |  |  |  |  |  | +3.5 | 3.5 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+3.5” |  |
| E100_rob11 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.25, col Raw Entered unshared, row C2 (S2) − C1 (S1), generation requests | Unit-level linear probability model with task fixed effects, sentence embeddings threshold matched to TF-IDF 0.25, generation requests only |  | 3.9 |  |  |  |  |  | +3.6 | 3.6 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+3.6” |  |
| E100_rob12 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.35, col Raw Entered unshared, row C2 (S2) − C1 (S1) | Unit-level linear probability model with task fixed effects, sentence embeddings threshold matched to TF-IDF 0.35 |  | 3.9 |  |  |  |  |  | +6.0** | 6.0 | regression_coefficient | percentage points |  |  |  | ** |  | team | p. 84 ✓ “+6.0**” |  |
| E100_rob13 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.35, col Type FE Entered unshared, row C2 (S2) − C1 (S1) | Unit-level linear probability model with task and request-type fixed effects, sentence embeddings threshold matched to TF-IDF 0.35 |  | 3.9 |  |  |  |  |  | +3.0 | 3.0 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+3.0” |  |
| E100_rob14 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.35, col Raw Entered unshared, row C2 (S2) − C1 (S1), generation requests | Unit-level linear probability model with task fixed effects, sentence embeddings threshold matched to TF-IDF 0.35, generation requests only |  | 3.9 |  |  |  |  |  | +2.7 | 2.7 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+2.7” |  |
| E100_rob15 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.50, col Raw Entered unshared, row C2 (S2) − C1 (S1) | Unit-level linear probability model with task fixed effects, sentence embeddings threshold matched to TF-IDF 0.50 |  | 3.9 |  |  |  |  |  | +6.2** | 6.2 | regression_coefficient | percentage points |  |  |  | ** |  | team | p. 84 ✓ “+6.2**” |  |
| E100_rob16 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.50, col Type FE Entered unshared, row C2 (S2) − C1 (S1) | Unit-level linear probability model with task and request-type fixed effects, sentence embeddings threshold matched to TF-IDF 0.50 |  | 3.9 |  |  |  |  |  | +3.6 | 3.6 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+3.6” |  |
| E100_rob17 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.50, col Raw Entered unshared, row C2 (S2) − C1 (S1), generation requests | Unit-level linear probability model with task fixed effects, sentence embeddings threshold matched to TF-IDF 0.50, generation requests only |  | 3.9 |  |  |  |  |  | +2.8 | 2.8 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+2.8” |  |

*Why E100_main is the main estimate:* This is the primary specification reported in the main table for this contrast.

### E101 — In T1, C2 versus C3 on Idea units entered without being shared.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E101_main | main | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Entered without being shared, row Same window: C2 (S2) − C3 (S2) | Unit-level linear probability model with task fixed effects | 1216 | 11.3 |  | 1617 | 9.6 |  |  | −2.0 | -2.0 | regression_coefficient | percentage points | 2.5 |  |  |  |  | team | p. 42 ✓ “−2.0” |  |
| E101_rob1 | robustness | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Entered without being shared, row holding request type fixed | Unit-level linear probability model with task and request-type fixed effects | 1216 | 11.3 |  | 1617 | 9.6 |  |  | −1.2 | -1.2 | regression_coefficient | percentage points | 2.6 |  |  |  |  | team | p. 42 ✓ “−1.2” |  |
| E101_rob2 | robustness | Table G.2, panel TF–IDF, threshold 0.25, col Raw Entered unshared, row C2 (S2) − C3 (S2) | Unit-level linear probability model with task fixed effects, TF-IDF threshold 0.25 |  | 11.3 |  |  |  |  |  | −5.1** | -5.1 | regression_coefficient | percentage points |  |  |  | ** |  | team | p. 84 ✓ “−5.1**” |  |
| E101_rob3 | robustness | Table G.2, panel TF–IDF, threshold 0.25, col Type FE Entered unshared, row C2 (S2) − C3 (S2) | Unit-level linear probability model with task and request-type fixed effects, TF-IDF threshold 0.25 |  | 11.3 |  |  |  |  |  | −4.9* | -4.9 | regression_coefficient | percentage points |  |  |  | * |  | team | p. 84 ✓ “−4.9*” |  |
| E101_rob4 | robustness | Table G.2, panel TF–IDF, threshold 0.50, col Raw Entered unshared, row C2 (S2) − C3 (S2) | Unit-level linear probability model with task fixed effects, TF-IDF threshold 0.50 |  | 11.3 |  |  |  |  |  | +3.5 | 3.5 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+3.5” |  |
| E101_rob5 | robustness | Table G.2, panel TF–IDF, threshold 0.50, col Type FE Entered unshared, row C2 (S2) − C3 (S2) | Unit-level linear probability model with task and request-type fixed effects, TF-IDF threshold 0.50 |  | 11.3 |  |  |  |  |  | +4.8 | 4.8 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+4.8” |  |
| E101_rob6 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.25, col Raw Entered unshared, row C2 (S2) − C3 (S2) | Unit-level linear probability model with task fixed effects, sentence embeddings threshold matched to TF-IDF 0.25 |  | 11.3 |  |  |  |  |  | +1.5 | 1.5 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+1.5” |  |
| E101_rob7 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.25, col Type FE Entered unshared, row C2 (S2) − C3 (S2) | Unit-level linear probability model with task and request-type fixed effects, sentence embeddings threshold matched to TF-IDF 0.25 |  | 11.3 |  |  |  |  |  | +2.6 | 2.6 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+2.6” |  |
| E101_rob8 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.35, col Raw Entered unshared, row C2 (S2) − C3 (S2) | Unit-level linear probability model with task fixed effects, sentence embeddings threshold matched to TF-IDF 0.35 |  | 11.3 |  |  |  |  |  | +3.7 | 3.7 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+3.7” |  |
| E101_rob9 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.35, col Type FE Entered unshared, row C2 (S2) − C3 (S2) | Unit-level linear probability model with task and request-type fixed effects, sentence embeddings threshold matched to TF-IDF 0.35 |  | 11.3 |  |  |  |  |  | +4.9 | 4.9 | regression_coefficient | percentage points |  |  |  |  |  | team | p. 84 ✓ “+4.9” |  |
| E101_rob10 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.50, col Raw Entered unshared, row C2 (S2) − C3 (S2) | Unit-level linear probability model with task fixed effects, sentence embeddings threshold matched to TF-IDF 0.50 |  | 11.3 |  |  |  |  |  | +5.1* | 5.1 | regression_coefficient | percentage points |  |  |  | * |  | team | p. 84 ✓ “+5.1*” |  |
| E101_rob11 | robustness | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.50, col Type FE Entered unshared, row C2 (S2) − C3 (S2) | Unit-level linear probability model with task and request-type fixed effects, sentence embeddings threshold matched to TF-IDF 0.50 |  | 11.3 |  |  |  |  |  | +6.0** | 6.0 | regression_coefficient | percentage points |  |  |  | ** |  | team | p. 84 ✓ “+6.0**” |  |

*Why E101_main is the main estimate:* This is the primary specification reported in the main table for this contrast.

### E102 — In T1, C1 versus C4 on Best proposal score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E102_main | main | Table E.6, col (2) Best proposal score, row Early-search access (C1) | OLS with task fixed effects |  | 4.699 |  |  |  |  | 148 | 0.646*** | 0.646 | regression_coefficient | score points | 0.129 |  |  | *** |  |  | p. 74 ✓ “0.646***” |  |

*Why E102_main is the main estimate:* This is the primary specification reported in the main table for this outcome.

### E103 — In T1, C2 versus C4 on Best proposal score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E103_main | main | Table E.6, col (2) Best proposal score, row Later-selection access (C2) | OLS with task fixed effects |  | 4.699 |  |  |  |  | 148 | 0.426*** | 0.426 | regression_coefficient | score points | 0.129 |  |  | *** |  |  | p. 74 ✓ “0.426***” | p. 24 ✓ “Relative to no AI, later-selection access raised the best proposal by 0.426 points and the total by 6.31 points (both p = 0 .001).” |

*Why E103_main is the main estimate:* This is the primary specification reported in the main table for this outcome.

### E104 — In T1, C3 versus C4 on Best proposal score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E104_main | main | Table E.6, col (2) Best proposal score, row Full-process access (C3) | OLS with task fixed effects |  | 4.699 |  |  |  |  | 148 | 0.541*** | 0.541 | regression_coefficient | score points | 0.126 |  |  | *** |  |  | p. 74 ✓ “0.541***” |  |

*Why E104_main is the main estimate:* This is the primary specification reported in the main table for this outcome.

### E105 — In T1, C5 versus C4 on Best proposal score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E105_main | main | Table E.6, col (2) Best proposal score, row Early-search + warning (C5) | OLS with task fixed effects |  | 4.699 |  |  |  |  | 148 | 0.366*** | 0.366 | regression_coefficient | score points | 0.138 |  |  | *** |  |  | p. 74 ✓ “0.366***” |  |

*Why E105_main is the main estimate:* This is the primary specification reported in the main table for this outcome.

### E106 — In T1, C1 versus C2 on Best proposal score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E106_main | main | Table E.6, col (2) Best proposal score, row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | 0.221* | 0.221 | regression_coefficient | score points | 0.115 |  |  | * |  |  | p. 74 ✓ “0.221*” | p. 24 ✓ “The early-search advantage over later-selection access is 0.361 points in the mean proposal, 0.221 points in the best proposal (g = 0.50, p = 0.055), and reverses in the total: later-selection submissions summed to 2.06 points more (g = −0.23, p = 0.35).” |
| E106_rob1 | robustness | Table E.6, col (2) Best proposal score, row Hedges g, C1 vs. C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | 0.50 | 0.5 | standardized_difference | SDs |  |  |  |  |  |  | p. 74 ✓ “0.50” | p. 24 ✓ “The early-search advantage over later-selection access is 0.361 points in the mean proposal, 0.221 points in the best proposal (g = 0.50, p = 0.055), and reverses in the total: later-selection submissions summed to 2.06 points more (g = −0.23, p = 0.35).” |

*Why E106_main is the main estimate:* This is the primary specification reported in the main table for this contrast.

### E107 — In T1, C3 versus C1 on Best proposal score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E107_main | main | Table E.6, col (2) Best proposal score, row C3 − C1 | OLS with task fixed effects |  |  |  |  |  |  | 148 | −0.105 | -0.105 | regression_coefficient | score points | 0.111 |  |  |  |  |  | p. 74 ✓ “−0.105” |  |

*Why E107_main is the main estimate:* This is the primary specification reported in the main table for this contrast.

### E108 — In T1, C1 versus C4 on Total score (sum).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E108_main | main | Table E.6, col (3) Total score (sum), row Early-search access (C1) | OLS with task fixed effects |  | 8.81 |  |  |  |  | 148 | 4.25*** | 4.25 | regression_coefficient | score points | 1.63 |  |  | *** |  |  | p. 74 ✓ “4.25***” |  |

*Why E108_main is the main estimate:* This is the primary specification reported in the main table for this outcome.

### E109 — In T1, C2 versus C4 on Total score (sum).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E109_main | main | Table E.6, col (3) Total score (sum), row Later-selection access (C2) | OLS with task fixed effects |  | 8.81 |  |  |  |  | 148 | 6.31*** | 6.31 | regression_coefficient | score points | 1.95 |  |  | *** |  |  | p. 74 ✓ “6.31***” | p. 24 ✓ “Relative to no AI, later-selection access raised the best proposal by 0.426 points and the total by 6.31 points (both p = 0 .001).” |

*Why E109_main is the main estimate:* This is the primary specification reported in the main table for this outcome.

### E110 — In T1, C3 versus C4 on Total score (sum).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E110_main | main | Table E.6, col (3) Total score (sum), row Full-process access (C3) | OLS with task fixed effects |  | 8.81 |  |  |  |  | 148 | 2.85 | 2.85 | regression_coefficient | score points | 1.89 |  |  |  |  |  | p. 74 ✓ “2.85” |  |

*Why E110_main is the main estimate:* This is the primary specification reported in the main table for this outcome.

### E111 — In T1, C5 versus C4 on Total score (sum).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E111_main | main | Table E.6, col (3) Total score (sum), row Early-search + warning (C5) | OLS with task fixed effects |  | 8.81 |  |  |  |  | 148 | 1.00 | 1.0 | regression_coefficient | score points | 1.52 |  |  |  |  |  | p. 74 ✓ “1.00” |  |

*Why E111_main is the main estimate:* This is the primary specification reported in the main table for this outcome.

### E112 — In T1, C1 versus C2 on Total score (sum).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E112_main | main | Table E.6, col (3) Total score (sum), row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | −2.06 | -2.06 | regression_coefficient | score points | 2.2 |  |  |  |  |  | p. 74 ✓ “−2.06” | p. 24 ✓ “The early-search advantage over later-selection access is 0.361 points in the mean proposal, 0.221 points in the best proposal (g = 0.50, p = 0.055), and reverses in the total: later-selection submissions summed to 2.06 points more (g = −0.23, p = 0.35).” |
| E112_rob1 | robustness | Table E.6, col (3) Total score (sum), row Hedges g, C1 vs. C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | −0.23 | -0.23 | standardized_difference | SDs |  |  |  |  |  |  | p. 74 ✓ “−0.23” | p. 24 ✓ “The early-search advantage over later-selection access is 0.361 points in the mean proposal, 0.221 points in the best proposal (g = 0.50, p = 0.055), and reverses in the total: later-selection submissions summed to 2.06 points more (g = −0.23, p = 0.35).” |

*Why E112_main is the main estimate:* This is the primary specification reported in the main table for this contrast.

### E113 — In T1, C3 versus C1 on Total score (sum).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E113_main | main | Table E.6, col (3) Total score (sum), row C3 − C1 | OLS with task fixed effects |  |  |  |  |  |  | 148 | −1.41 | -1.41 | regression_coefficient | score points | 2.13 |  |  |  |  |  | p. 74 ✓ “−1.41” |  |

*Why E113_main is the main estimate:* This is the primary specification reported in the main table for this contrast.

### E114 — In T1, C1 versus C4 on Rated creativity by AI panel.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E114_main | main | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (2) AI panel (10 models), row Early-search access (C1) | OLS with task fixed effects, standardized team scores |  |  |  |  |  |  | 148 | 0.703*** | 0.703 | regression_coefficient | SDs | 0.23 |  |  | *** |  |  | p. 44 ✓ “0.703***” |  |
| E114_rob1 | robustness | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (3) AI panel excl. DeepSeek V3, row Early-search access (C1) | OLS with task fixed effects, standardized team scores, excluding DeepSeek V3 |  |  |  |  |  |  | 148 | 0.715*** | 0.715 | regression_coefficient | SDs | 0.228 |  |  | *** |  |  | p. 44 ✓ “0.715***” |  |

*Why E114_main is the main estimate:* Primary estimate using the full AI panel.

### E115 — In T1, C2 versus C4 on Rated creativity by AI panel.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E115_main | main | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (2) AI panel (10 models), row Later-selection access (C2) | OLS with task fixed effects, standardized team scores |  |  |  |  |  |  | 148 | 0.779*** | 0.779 | regression_coefficient | SDs | 0.255 |  |  | *** |  |  | p. 44 ✓ “0.779***” |  |
| E115_rob1 | robustness | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (3) AI panel excl. DeepSeek V3, row Later-selection access (C2) | OLS with task fixed effects, standardized team scores, excluding DeepSeek V3 |  |  |  |  |  |  | 148 | 0.814*** | 0.814 | regression_coefficient | SDs | 0.248 |  |  | *** |  |  | p. 44 ✓ “0.814***” |  |

*Why E115_main is the main estimate:* Primary estimate using the full AI panel.

### E116 — In T1, C3 versus C4 on Rated creativity by AI panel.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E116_main | main | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (2) AI panel (10 models), row Full-process access (C3) | OLS with task fixed effects, standardized team scores |  |  |  |  |  |  | 148 | 1.411*** | 1.411 | regression_coefficient | SDs | 0.224 |  |  | *** |  |  | p. 44 ✓ “1.411***” |  |
| E116_rob1 | robustness | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (3) AI panel excl. DeepSeek V3, row Full-process access (C3) | OLS with task fixed effects, standardized team scores, excluding DeepSeek V3 |  |  |  |  |  |  | 148 | 1.429*** | 1.429 | regression_coefficient | SDs | 0.221 |  |  | *** |  |  | p. 44 ✓ “1.429***” |  |

*Why E116_main is the main estimate:* Primary estimate using the full AI panel.

### E117 — In T1, C5 versus C4 on Rated creativity by AI panel.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E117_main | main | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (2) AI panel (10 models), row Early-search + warning (C5) | OLS with task fixed effects, standardized team scores |  |  |  |  |  |  | 148 | 0.577** | 0.577 | regression_coefficient | SDs | 0.235 |  |  | ** |  |  | p. 44 ✓ “0.577**” |  |
| E117_rob1 | robustness | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (3) AI panel excl. DeepSeek V3, row Early-search + warning (C5) | OLS with task fixed effects, standardized team scores, excluding DeepSeek V3 |  |  |  |  |  |  | 148 | 0.586** | 0.586 | regression_coefficient | SDs | 0.231 |  |  | ** |  |  | p. 44 ✓ “0.586**” |  |

*Why E117_main is the main estimate:* Primary estimate using the full AI panel.

### E118 — In T1, C1 versus C2 on Rated creativity by AI panel.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E118_main | main | Table 8, panel Panel A, col (2) AI panel (10 models), row C1 − C2 | OLS with task fixed effects |  | 0.0 |  |  |  |  | 148 | −0.075 | -0.075 | regression_coefficient | SDs | 0.256 |  |  |  |  |  | p. 44 ✓ “−0.075” |  |
| E118_rob1 | robustness | Table 8, panel Panel A, col (3) AI panel excl. DeepSeek V3, row C1 − C2 | OLS with task fixed effects, restricted evaluator panel |  | 0.0 |  |  |  |  | 148 | −0.100 | -0.1 | regression_coefficient | SDs | 0.254 |  |  |  |  |  | p. 44 ✓ “−0.100” |  |
| E118_rob2 | robustness | Table I.3, panel Panel B, col Model panel, row Composite | Welch contrasts of standardized team scores |  | 0.0 |  |  |  |  | 148 | −0.08 (0.741) | -0.08 | mean_difference | SDs |  |  | 0.741 | 0.741 |  |  | p. 94 ✓ “−0.08 (0.741)” |  |

*Why E118_main is the main estimate:* Main table reporting AI panel scores.

### E119 — In T1, C1 versus C4 on Difference between AI and human standardized team scores.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E119_main | main | Table 8, panel Panel A, col (4) AI minus human, row Early-search access (C1) | OLS with task fixed effects |  | 0.0 |  |  |  |  | 148 | −0.085 | -0.085 | regression_coefficient | SDs | 0.23 |  |  |  |  |  | p. 44 ✓ “−0.085” |  |

*Why E119_main is the main estimate:* Main table reporting AI minus human standardized score gap.

### E120 — In T1, C2 versus C4 on Difference between AI and human standardized team scores.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E120_main | main | Table 8, panel Panel A, col (4) AI minus human, row Later-selection access (C2) | OLS with task fixed effects |  | 0.0 |  |  |  |  | 148 | 0.577** | 0.577 | regression_coefficient | SDs | 0.225 |  |  | ** |  |  | p. 44 ✓ “0.577**” |  |

*Why E120_main is the main estimate:* Main table reporting AI minus human standardized score gap.

### E121 — In T1, C3 versus C4 on Difference between AI and human standardized team scores.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E121_main | main | Table 8, panel Panel A, col (4) AI minus human, row Full-process access (C3) | OLS with task fixed effects |  | 0.0 |  |  |  |  | 148 | 0.642*** | 0.642 | regression_coefficient | SDs | 0.218 |  |  | *** |  |  | p. 44 ✓ “0.642***” |  |

*Why E121_main is the main estimate:* Main table reporting AI minus human standardized score gap.

### E122 — In T1, C5 versus C4 on Difference between AI and human standardized team scores.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E122_main | main | Table 8, panel Panel A, col (4) AI minus human, row Early-search + warning (C5) | OLS with task fixed effects |  | 0.0 |  |  |  |  | 148 | 0.068 | 0.068 | regression_coefficient | SDs | 0.232 |  |  |  |  |  | p. 44 ✓ “0.068” |  |

*Why E122_main is the main estimate:* Main table reporting AI minus human standardized score gap.

### E123 — In T1, C1 versus C2 on Difference between AI and human standardized team scores.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E123_main | main | Table 8, panel Panel A, col (4) AI minus human, row C1 − C2 | OLS with task fixed effects |  | 0.0 |  |  |  |  | 148 | −0.662*** | -0.662 | regression_coefficient | SDs | 0.222 |  |  | *** |  |  | p. 44 ✓ “−0.662***” |  |
| E123_rob1 | robustness | Table I.3, panel Panel A, col C1 − C2, row + proposal count | OLS with task FE and proposal count |  | 0.0 |  |  |  |  | 148 | −0.547** | -0.547 | regression_coefficient | SDs |  |  |  | ** |  |  | p. 94 ✓ “−0.547**” |  |
| E123_rob2 | robustness | Table I.3, panel Panel A, col C1 − C2, row + AI-derived sentence share | OLS with task FE and AI-derived sentence share |  | 0.0 |  |  |  |  | 148 | −0.591*** | -0.591 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 94 ✓ “−0.591***” |  |
| E123_rob3 | robustness | Table I.3, panel Panel A, col C1 − C2, row + both | OLS with task FE, proposal count, and AI-derived share |  | 0.0 |  |  |  |  | 148 | −0.527** | -0.527 | regression_coefficient | SDs |  |  |  | ** |  |  | p. 94 ✓ “−0.527**” |  |
| E123_rob4 | robustness | Table I.3, panel Panel A, col C1 − C2, row + both + rated text quality | OLS with task FE and added controls |  | 0.0 |  |  |  |  | 148 | −0.455** | -0.455 | regression_coefficient | SDs |  |  |  | ** |  |  | p. 94 ✓ “−0.455**” |  |
| E123_rob5 | robustness | Table I.3, panel Panel B, col AI − human, row Composite | Welch contrasts of standardized team scores |  | 0.0 |  |  |  |  | 148 | −0.66 (0.003) | -0.66 | mean_difference | SDs |  |  | 0.003 | 0.003 |  |  | p. 94 ✓ “−0.66 (0.003)” |  |

*Why E123_main is the main estimate:* Main table reporting AI minus human standardized score gap.

### E124 — In T1, C2 versus C1 on AI-derived share of submission sentences.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E124_main | main | Table G.4, panel Panel A, col C2 − C1, row AI-derived share of submission sentences | Welch tests |  | 0.65 |  |  |  |  |  | +0.167 (0.008) | 0.167 | mean_difference | share |  |  | 0.008 | 0.008 |  |  | p. 86 ✓ “+0.167 (0.008)” |  |

*Why E124_main is the main estimate:* Main table reporting AI-derived content shares.

### E125 — In T1, C2 versus C3 on AI-derived share of submission sentences.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E125_main | main | Table G.4, panel Panel A, col C2 − C3, row AI-derived share of submission sentences | Welch tests |  |  |  |  |  |  |  | −0.110 (0.009) | -0.11 | mean_difference | share |  |  | 0.009 | 0.009 |  |  | p. 86 ✓ “−0.110 (0.009)” |  |

*Why E125_main is the main estimate:* Main table reporting AI-derived content shares.

### E126 — In T1, C1 versus C4 on AI-derived share of submission sentences.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E126_main | main | Table G.4, panel Panel A, col C1 − C4, row AI-derived share of submission sentences | Welch tests |  | 0.0 |  |  |  |  |  | +0.650 (< 0.001) | 0.65 | mean_difference | share |  |  |  | < 0.001 |  |  | p. 86 ✓ “+0.650 (< 0.001)” |  |

*Why E126_main is the main estimate:* Main table reporting AI-derived content shares.

### E127 — In T1, C5 versus C1 on AI-derived share of submission sentences.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E127_main | main | Table G.4, panel Panel A, col C5 − C1, row AI-derived share of submission sentences | Welch tests |  | 0.65 |  |  |  |  |  | −0.182 (0.020) | -0.182 | mean_difference | share |  |  | 0.02 | 0.020 |  |  | p. 86 ✓ “−0.182 (0.020)” |  |

*Why E127_main is the main estimate:* Main table reporting AI-derived content shares.

### E128 — In T1, C5 versus C1 on Assistant queries per team.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E128_main | main | text | Welch test |  | 14.9 |  |  | 12.5 |  |  |  |  | mean_difference | queries |  |  | 0.09 | 0.09 |  |  | p. 25 ✓ “Warned teams issued 12.5 queries per team, against 14.9 without the warning (p = 0.09).” |  |

*Why E128_main is the main estimate:* Reported in text as main measure of query volume.

### E129 — In T1, C2 versus C1 on Semantic proximity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E129_main | main | Table H.2, panel Panel B, col Estimate (s.e.), row C2 vs. C1 | OLS with HC3 standard errors (observational comparison among assistant users) |  | 0.13 |  |  |  |  | 118 | 0.051 | 0.051 | mean_difference | cosine similarity | 0.017 | [0.017, 0.084] | 0.003 | 0.003 |  |  | p. 90 ✓ “0.051 (0.017)” |  |

*Why E129_main is the main estimate:* Main table reporting semantic proximity condition differences.

### E130 — In T1, C3 versus C1 on Semantic proximity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E130_main | main | Table H.2, panel Panel B, col Estimate (s.e.), row C3 vs. C1 | OLS with HC3 standard errors (observational comparison among assistant users) |  | 0.13 |  |  |  |  | 118 | 0.081 | 0.081 | mean_difference | cosine similarity | 0.016 | [0.05, 0.113] |  | < 0.001 |  |  | p. 90 ✓ “0.081 (0.016)” |  |

*Why E130_main is the main estimate:* Main table reporting semantic proximity condition differences.

### E131 — In T1, C5 versus C1 on Semantic proximity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E131_main | main | Table H.2, panel Panel B, col Estimate (s.e.), row C5 vs. C1 | OLS with HC3 standard errors (observational comparison among assistant users) |  | 0.13 |  |  |  |  | 118 | −0.064 | -0.064 | mean_difference | cosine similarity | 0.023 | [-0.109, -0.02] | 0.005 | 0.005 |  |  | p. 90 ✓ “−0.064 (0.023)” |  |

*Why E131_main is the main estimate:* Main table reporting semantic proximity condition differences.

*Pass c was asked in 7 request(s) of 19, 20, 19, 20, 19, 20, 14 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "lab_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "team" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2026 (p. 15 ✓) |
| period_start_month | 2 |
| period_end_year | 2026 (p. 15 ✓) |
| period_end_month | 3 |
| sample_size | 444 (p. 15 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 15 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "product-design task combining two everyday objects" |
| task_label | "thinking_creatively" (p. 10 ✓) |
| soc_major_group | "27" (p. 10 ✓) |
| task_structure | "open_ended" (p. 15 ✓) |
| task_embodiment | "remote" (p. 13 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No-AI control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "students at a large public university in China" (p. 15 ✓) |
| sample_population_type | "students" (p. 15 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["China"] (p. 15 ✓) |
| n_arm | 29 (p. 37 ✓) |
| arm_description | "No AI assistance provided during the task." (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Early-search access" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "students at a large public university in China" (p. 15 ✓) |
| sample_population_type | "students" (p. 15 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["China"] (p. 15 ✓) |
| n_arm | 30 (p. 37 ✓) |
| arm_description | "AI assistant available during the first 15-minute search stage only." (p. 14 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2, accessed through the provider’s API at temperature 0.1" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| ai_use_required | "optional" (p. 10 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Later-selection access" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "students at a large public university in China" (p. 15 ✓) |
| sample_population_type | "students" (p. 15 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["China"] (p. 15 ✓) |
| n_arm | 30 (p. 37 ✓) |
| arm_description | "AI assistant available during the second 15-minute selection stage only." (p. 14 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2, accessed through the provider’s API at temperature 0.1" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| ai_use_required | "optional" (p. 10 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Full-process access" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "students at a large public university in China" (p. 15 ✓) |
| sample_population_type | "students" (p. 15 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["China"] (p. 15 ✓) |
| n_arm | 30 (p. 37 ✓) |
| arm_description | "AI assistant available throughout all stages of the session." (p. 14 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2, accessed through the provider’s API at temperature 0.1" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| ai_use_required | "optional" (p. 10 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Early-search + warning" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "students at a large public university in China" (p. 15 ✓) |
| sample_population_type | "students" (p. 15 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["China"] (p. 15 ✓) |
| n_arm | 29 (p. 37 ✓) |
| arm_description | "AI assistant available during the search stage, with a persistent warning against overreliance." (p. 14 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2, accessed through the provider’s API at temperature 0.1" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| ai_use_required | "optional" (p. 10 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 5 arm(s), 333 result row(s) (69 reference-arm rows, 200 marked main). Quotes found: 679/679.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Rated creativity composite | full sample |  | reference | ✓ | 29 | 4.39 | 0.64 |  |  |  | Table E.2, col Difference [95% CI], row Early-search vs. no AI (C1–C4) |
| T1 | C2 | C | Rated creativity composite | full sample |  | main | ✓ | 30 | 4.88 | 0.52 | 0.486 |  | 0.002 | Table E.2, col Difference [95% CI], row Early-search vs. no AI (C1–C4) |
| T1 | C2 | C | Rated creativity composite | full sample |  | robustness |  | 30 | 4.88 | 0.52 | 0.83 |  | 0.002 | Table E.2, col Hedges g [95% CI], row Early-search vs. no AI (C1–C4) |
| T1 | C2 | C | Rated creativity composite | full sample |  | supporting |  |  |  |  | 0.486*** | 0.154 | *** | Table 2, col (1), row Early-search access (C1) |
| T1 | C2 | C | Rated creativity composite | full sample |  | supporting |  |  |  |  | 0.441*** | 0.168 | *** | Table 2, col (3), row Early-search access (C1) |
| T1 | C2 | C | Rated creativity composite | full sample |  | supporting |  |  | 4.88 |  | 0.83 |  | 0.002 | Figure 2, row Early-search (C1) vs No AI (C4) |
| T1 | C3 | C | Rated creativity composite | full sample |  | main | ✓ | 30 | 4.52 | 0.61 | 0.130 |  | 0.425 | Table E.2, col Difference [95% CI], row Later-selection vs. no AI (C2–C4) |
| T1 | C3 | C | Rated creativity composite | full sample |  | robustness |  | 30 | 4.52 | 0.61 | 0.21 |  | 0.425 | Table E.2, col Hedges g [95% CI], row Later-selection vs. no AI (C2–C4) |
| T1 | C3 | C | Rated creativity composite | full sample |  | supporting |  |  |  |  | 0.130 | 0.165 |  | Table 2, col (1), row Later-selection access (C2) |
| T1 | C3 | C | Rated creativity composite | full sample |  | supporting |  |  |  |  | 0.073 | 0.195 |  | Table 2, col (3), row Later-selection access (C2) |
| T1 | C3 | C | Rated creativity composite | full sample |  | supporting |  |  | 4.52 |  |  |  |  | Figure 2, row Later-selection (C2) vs No AI (C4) |
| T1 | C4 | C | Rated creativity composite | full sample |  | main | ✓ | 30 | 4.87 | 0.5 | 0.479 |  | 0.002 | Table E.2, col Difference [95% CI], row Full-process vs. no AI (C3–C4) |
| T1 | C4 | C | Rated creativity composite | full sample |  | robustness |  | 30 | 4.87 | 0.5 | 0.83 |  | 0.002 | Table E.2, col Hedges g [95% CI], row Full-process vs. no AI (C3–C4) |
| T1 | C4 | C | Rated creativity composite | full sample |  | supporting |  |  |  |  | 0.479*** | 0.152 | *** | Table 2, col (1), row Full-process access (C3) |
| T1 | C4 | C | Rated creativity composite | full sample |  | supporting |  |  |  |  | 0.523*** | 0.162 | *** | Table 2, col (3), row Full-process access (C3) |
| T1 | C4 | C | Rated creativity composite | full sample |  | supporting |  |  | 4.87 |  | 0.83 |  | 0.002 | Figure 2, row Full-process (C3) vs No AI (C4) |
| T1 | C5 | C | Rated creativity composite | full sample |  | main | ✓ | 29 | 4.71 | 0.68 | 0.319 |  | 0.071 | Table E.2, col Difference [95% CI], row Warning vs. no AI (C5–C4) |
| T1 | C5 | C | Rated creativity composite | full sample |  | robustness |  | 29 | 4.71 | 0.68 | 0.48 |  | 0.071 | Table E.2, col Hedges g [95% CI], row Warning vs. no AI (C5–C4) |
| T1 | C5 | C | Rated creativity composite | full sample |  | supporting |  |  |  |  | 0.319* | 0.177 | * | Table 2, col (1), row Early-search + warning (C5) |
| T1 | C5 | C | Rated creativity composite | full sample |  | supporting |  |  |  |  | 0.280 | 0.178 |  | Table 2, col (3), row Early-search + warning (C5) |
| T1 | C3 |  | Rated creativity composite | full sample |  | reference | ✓ | 30 | 4.52 | 0.61 |  |  |  | Table E.2, col Difference [95% CI], row Early-search vs. later-selection (C1–C2) |
| T1 | C2 | C3 | Rated creativity composite | full sample |  | main | ✓ | 30 | 4.88 | 0.52 | 0.356 |  | 0.018 | Table E.2, col Difference [95% CI], row Early-search vs. later-selection (C1–C2) |
| T1 | C2 | C3 | Rated creativity composite | full sample |  | robustness |  | 30 | 4.88 | 0.52 | 0.62 |  | 0.018 | Table E.2, col Hedges g [95% CI], row Early-search vs. later-selection (C1–C2) |
| T1 | C2 | C3 | Rated creativity composite | full sample |  | supporting |  |  |  |  | 0.356** | 0.148 | ** | Table 2, col (1), row C1 − C2 (timing contrast) |
| T1 | C2 | C3 | Rated creativity composite | full sample |  | supporting |  |  |  |  | 0.369** | 0.168 | ** | Table 2, col (3), row C1 − C2 (timing contrast) |
| T1 | C2 | C3 | Rated creativity composite | full sample |  | supporting |  |  | 4.88 |  | 0.62 |  | 0.018 | Figure 2, row Timing contrast |
| T1 | C2 |  | Rated creativity composite | full sample |  | reference | ✓ | 30 | 4.88 | 0.52 |  |  |  | Table E.2, col Difference [95% CI], row Full-process vs. early-search (C3–C1) |
| T1 | C4 | C2 | Rated creativity composite | full sample |  | main | ✓ | 30 | 4.87 | 0.5 | -0.007 |  | 0.957 | Table E.2, col Difference [95% CI], row Full-process vs. early-search (C3–C1) |
| T1 | C4 | C2 | Rated creativity composite | full sample |  | robustness |  | 30 | 4.87 | 0.5 | -0.01 |  | 0.957 | Table E.2, col Hedges g [95% CI], row Full-process vs. early-search (C3–C1) |
| T1 | C4 | C2 | Rated creativity composite | full sample |  | supporting |  |  |  |  | -0.007 | 0.134 |  | Table 2, col (1), row C3 − C1 |
| T1 | C5 | C2 | Rated creativity composite | full sample |  | main | ✓ | 29 | 4.71 | 0.68 | -0.167 |  | 0.297 | Table E.2, col Difference [95% CI], row Warning vs. early-search (C5–C1) |
| T1 | C5 | C2 | Rated creativity composite | full sample |  | robustness |  | 29 | 4.71 | 0.68 | -0.27 |  | 0.297 | Table E.2, col Hedges g [95% CI], row Warning vs. early-search (C5–C1) |
| T1 | C5 | C2 | Rated creativity composite | full sample |  | supporting |  |  |  |  | -0.167 | 0.161 |  | Table 2, col (1), row C5 − C1 |
| T1 | C |  | Rated creativity composite | Backpack + pet accessory task |  | reference | ✓ |  |  |  |  |  |  | Table E.5, col C1–C4, row Backpack + pet accessory |
| T1 | C2 | C | Rated creativity composite | Backpack + pet accessory task |  | main | ✓ |  |  |  | 0.58 |  | 0.009 | Table E.5, col C1–C4, row Backpack + pet accessory |
| T1 | C2 | C | Rated creativity composite | Backpack + pet accessory task |  | robustness |  |  |  |  | 1.22 |  | 0.009 | Table E.5, col C1–C4, row Backpack + pet accessory |
| T1 | C3 | C | Rated creativity composite | Backpack + pet accessory task |  | main | ✓ |  |  |  | 0.41 |  | 0.207 | Table E.5, col C2–C4, row Backpack + pet accessory |
| T1 | C3 | C | Rated creativity composite | Backpack + pet accessory task |  | robustness |  |  |  |  | 0.57 |  | 0.207 | Table E.5, col C2–C4, row Backpack + pet accessory |
| T1 | C4 | C | Rated creativity composite | Backpack + pet accessory task |  | main | ✓ |  |  |  | 0.65 |  | 0.004 | Table E.5, col C3–C4, row Backpack + pet accessory |
| T1 | C4 | C | Rated creativity composite | Backpack + pet accessory task |  | robustness |  |  |  |  | 1.41 |  | 0.004 | Table E.5, col C3–C4, row Backpack + pet accessory |
| T1 | C5 | C | Rated creativity composite | Backpack + pet accessory task |  | main | ✓ |  |  |  | 0.31 |  | 0.25 | Table E.5, col C5–C4, row Backpack + pet accessory |
| T1 | C5 | C | Rated creativity composite | Backpack + pet accessory task |  | robustness |  |  |  |  | 0.51 |  | 0.25 | Table E.5, col C5–C4, row Backpack + pet accessory |
| T1 | C3 |  | Rated creativity composite | Backpack + pet accessory task |  | reference | ✓ |  |  |  |  |  |  | Table E.5, col C1–C2, row Backpack + pet accessory |
| T1 | C2 | C3 | Rated creativity composite | Backpack + pet accessory task |  | main | ✓ |  |  |  | 0.17 |  | 0.594 | Table E.5, col C1–C2, row Backpack + pet accessory |
| T1 | C2 | C3 | Rated creativity composite | Backpack + pet accessory task |  | robustness |  |  |  |  | 0.24 |  | 0.594 | Table E.5, col C1–C2, row Backpack + pet accessory |
| T1 | C |  | Rated creativity composite | Refrigerator + calendar task |  | reference | ✓ |  |  |  |  |  |  | Table E.5, col C1–C4, row Refrigerator + calendar |
| T1 | C2 | C | Rated creativity composite | Refrigerator + calendar task |  | main | ✓ |  |  |  | 0.20 |  | 0.489 | Table E.5, col C1–C4, row Refrigerator + calendar |
| T1 | C2 | C | Rated creativity composite | Refrigerator + calendar task |  | robustness |  |  |  |  | 0.31 |  | 0.489 | Table E.5, col C1–C4, row Refrigerator + calendar |
| T1 | C3 | C | Rated creativity composite | Refrigerator + calendar task |  | main | ✓ |  |  |  | -0.44 |  | 0.101 | Table E.5, col C2–C4, row Refrigerator + calendar |
| T1 | C3 | C | Rated creativity composite | Refrigerator + calendar task |  | robustness |  |  |  |  | -0.79 |  | 0.101 | Table E.5, col C2–C4, row Refrigerator + calendar |
| T1 | C4 | C | Rated creativity composite | Refrigerator + calendar task |  | main | ✓ |  |  |  | 0.07 |  | 0.815 | Table E.5, col C3–C4, row Refrigerator + calendar |
| T1 | C4 | C | Rated creativity composite | Refrigerator + calendar task |  | robustness |  |  |  |  | 0.10 |  | 0.815 | Table E.5, col C3–C4, row Refrigerator + calendar |
| T1 | C5 | C | Rated creativity composite | Refrigerator + calendar task |  | main | ✓ |  |  |  | 0.27 |  | 0.417 | Table E.5, col C5–C4, row Refrigerator + calendar |
| T1 | C5 | C | Rated creativity composite | Refrigerator + calendar task |  | robustness |  |  |  |  | 0.36 |  | 0.417 | Table E.5, col C5–C4, row Refrigerator + calendar |
| T1 | C3 |  | Rated creativity composite | Refrigerator + calendar task |  | reference | ✓ |  |  |  |  |  |  | Table E.5, col C1–C2, row Refrigerator + calendar |
| T1 | C2 | C3 | Rated creativity composite | Refrigerator + calendar task |  | main | ✓ |  |  |  | 0.64 |  | 0.013 | Table E.5, col C1–C2, row Refrigerator + calendar |
| T1 | C2 | C3 | Rated creativity composite | Refrigerator + calendar task |  | robustness |  |  |  |  | 1.20 |  | 0.013 | Table E.5, col C1–C2, row Refrigerator + calendar |
| T1 | C |  | Rated creativity composite | Shoes + map task |  | reference | ✓ |  |  |  |  |  |  | Table E.5, col C1–C4, row Shoes + map |
| T1 | C2 | C | Rated creativity composite | Shoes + map task |  | main | ✓ |  |  |  | 0.65 |  | 0.022 | Table E.5, col C1–C4, row Shoes + map |
| T1 | C2 | C | Rated creativity composite | Shoes + map task |  | robustness |  |  |  |  | 1.09 |  | 0.022 | Table E.5, col C1–C4, row Shoes + map |
| T1 | C3 | C | Rated creativity composite | Shoes + map task |  | main | ✓ |  |  |  | 0.37 |  | 0.161 | Table E.5, col C2–C4, row Shoes + map |
| T1 | C3 | C | Rated creativity composite | Shoes + map task |  | robustness |  |  |  |  | 0.63 |  | 0.161 | Table E.5, col C2–C4, row Shoes + map |
| T1 | C4 | C | Rated creativity composite | Shoes + map task |  | main | ✓ |  |  |  | 0.67 |  | 0.013 | Table E.5, col C3–C4, row Shoes + map |
| T1 | C4 | C | Rated creativity composite | Shoes + map task |  | robustness |  |  |  |  | 1.21 |  | 0.013 | Table E.5, col C3–C4, row Shoes + map |
| T1 | C5 | C | Rated creativity composite | Shoes + map task |  | main | ✓ |  |  |  | 0.33 |  | 0.2 | Table E.5, col C5–C4, row Shoes + map |
| T1 | C5 | C | Rated creativity composite | Shoes + map task |  | robustness |  |  |  |  | 0.57 |  | 0.2 | Table E.5, col C5–C4, row Shoes + map |
| T1 | C3 |  | Rated creativity composite | Shoes + map task |  | reference | ✓ |  |  |  |  |  |  | Table E.5, col C1–C2, row Shoes + map |
| T1 | C2 | C3 | Rated creativity composite | Shoes + map task |  | main | ✓ |  |  |  | 0.28 |  | 0.216 | Table E.5, col C1–C2, row Shoes + map |
| T1 | C2 | C3 | Rated creativity composite | Shoes + map task |  | robustness |  |  |  |  | 0.57 |  | 0.216 | Table E.5, col C1–C2, row Shoes + map |
| T1 | C |  | Rated originality | full sample |  | reference | ✓ |  | 4.466 |  |  |  |  | Table 3, col (1) Originality, row Early-search access (C1) |
| T1 | C2 | C | Rated originality | full sample |  | main | ✓ |  |  |  | 0.431** | 0.172 | ** | Table 3, col (1) Originality, row Early-search access (C1) |
| T1 | C2 | C | Rated originality | full sample |  | robustness |  |  |  |  | 0.62 |  | 0.012 | Table E.3, col Hedges g, row Originality, C1–C4 |
| T1 | C3 | C | Rated originality | full sample |  | main | ✓ |  |  |  | 0.068 | 0.192 |  | Table 3, col (1) Originality, row Later-selection access (C2) |
| T1 | C3 | C | Rated originality | full sample |  | robustness |  |  |  |  | 0.10 |  | 0.724 | Table E.3, col Hedges g, row Originality, C2–C4 |
| T1 | C4 | C | Rated originality | full sample |  | main | ✓ |  |  |  | 0.461*** | 0.17 | *** | Table 3, col (1) Originality, row Full-process access (C3) |
| T1 | C4 | C | Rated originality | full sample |  | robustness |  |  |  |  | 0.70 |  | 0.007 | Table E.3, col Hedges g, row Originality, C3–C4 |
| T1 | C5 | C | Rated originality | full sample |  | main | ✓ |  |  |  | 0.332* | 0.188 | * | Table 3, col (1) Originality, row Early-search + warning (C5) |
| T1 | C5 | C | Rated originality | full sample |  | robustness |  |  |  |  | 0.44 |  | 0.077 | Table E.3, col Hedges g, row Originality, C5–C4 |
| T1 | C3 |  | Rated originality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (1) Originality, row C1 − C2 |
| T1 | C2 | C3 | Rated originality | full sample |  | main | ✓ |  |  |  | 0.364** | 0.173 | ** | Table 3, col (1) Originality, row C1 − C2 |
| T1 | C2 | C3 | Rated originality | full sample |  | robustness |  |  |  |  | 0.364 |  | 0.076 | Table 3, col (1) Originality, row WY-adjusted p (5 dimensions) |
| T1 | C |  | Rated appropriateness | full sample |  | reference | ✓ |  | 4.57 |  |  |  |  | Table 3, col (2) Appropriateness, row Early-search access (C1) |
| T1 | C2 | C | Rated appropriateness | full sample |  | main | ✓ |  |  |  | 0.530*** | 0.121 | *** | Table 3, col (2) Appropriateness, row Early-search access (C1) |
| T1 | C2 | C | Rated appropriateness | full sample |  | robustness |  |  |  |  | 1.16 |  | < 0.001 | Table E.3, col Hedges g, row Appropriateness, C1–C4 |
| T1 | C3 | C | Rated appropriateness | full sample |  | main | ✓ |  |  |  | 0.188 | 0.121 |  | Table 3, col (2) Appropriateness, row Later-selection access (C2) |
| T1 | C3 | C | Rated appropriateness | full sample |  | robustness |  |  |  |  | 0.42 |  | 0.12 | Table E.3, col Hedges g, row Appropriateness, C2–C4 |
| T1 | C4 | C | Rated appropriateness | full sample |  | main | ✓ |  |  |  | 0.428*** | 0.126 | *** | Table 3, col (2) Appropriateness, row Full-process access (C3) |
| T1 | C4 | C | Rated appropriateness | full sample |  | robustness |  |  |  |  | 0.89 |  | < 0.001 | Table E.3, col Hedges g, row Appropriateness, C3–C4 |
| T1 | C5 | C | Rated appropriateness | full sample |  | main | ✓ |  |  |  | 0.203 | 0.138 |  | Table 3, col (2) Appropriateness, row Early-search + warning (C5) |
| T1 | C5 | C | Rated appropriateness | full sample |  | robustness |  |  |  |  | 0.39 |  | 0.141 | Table E.3, col Hedges g, row Appropriateness, C5–C4 |
| T1 | C3 |  | Rated appropriateness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (2) Appropriateness, row C1 − C2 |
| T1 | C2 | C3 | Rated appropriateness | full sample |  | main | ✓ |  |  |  | 0.342*** | 0.111 | *** | Table 3, col (2) Appropriateness, row C1 − C2 |
| T1 | C2 | C3 | Rated appropriateness | full sample |  | robustness |  |  |  |  | 0.342 |  | 0.008 | Table 3, col (2) Appropriateness, row WY-adjusted p (5 dimensions) |
| T1 | C |  | Rated elaboration | full sample |  | reference | ✓ |  | 3.867 |  |  |  |  | Table 3, col (3) Elaboration, row Early-search access (C1) |
| T1 | C2 | C | Rated elaboration | full sample |  | main | ✓ |  |  |  | 0.695*** | 0.157 | *** | Table 3, col (3) Elaboration, row Early-search access (C1) |
| T1 | C2 | C | Rated elaboration | full sample |  | robustness |  |  |  |  | 1.17 |  | < 0.001 | Table E.3, col Hedges g, row Elaboration, C1–C4 |
| T1 | C3 | C | Rated elaboration | full sample |  | main | ✓ |  |  |  | 0.326* | 0.178 | * | Table 3, col (3) Elaboration, row Later-selection access (C2) |
| T1 | C3 | C | Rated elaboration | full sample |  | robustness |  |  |  |  | 0.49 |  | 0.067 | Table E.3, col Hedges g, row Elaboration, C2–C4 |
| T1 | C4 | C | Rated elaboration | full sample |  | main | ✓ |  |  |  | 0.579*** | 0.163 | *** | Table 3, col (3) Elaboration, row Full-process access (C3) |
| T1 | C4 | C | Rated elaboration | full sample |  | robustness |  |  |  |  | 0.92 |  | < 0.001 | Table E.3, col Hedges g, row Elaboration, C3–C4 |
| T1 | C5 | C | Rated elaboration | full sample |  | main | ✓ |  |  |  | 0.338** | 0.166 | ** | Table 3, col (3) Elaboration, row Early-search + warning (C5) |
| T1 | C5 | C | Rated elaboration | full sample |  | robustness |  |  |  |  | 0.54 |  | 0.042 | Table E.3, col Hedges g, row Elaboration, C5–C4 |
| T1 | C3 |  | Rated elaboration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (3) Elaboration, row C1 − C2 |
| T1 | C2 | C3 | Rated elaboration | full sample |  | main | ✓ |  |  |  | 0.369* | 0.197 | * | Table 3, col (3) Elaboration, row C1 − C2 |
| T1 | C2 | C3 | Rated elaboration | full sample |  | robustness |  |  |  |  | 0.369 |  | 0.079 | Table 3, col (3) Elaboration, row WY-adjusted p (5 dimensions) |
| T1 | C |  | Rated originality quality | full sample |  | reference | ✓ |  | 4.075 |  |  |  |  | Table 3, col (4) Originality quality, row Early-search access (C1) |
| T1 | C2 | C | Rated originality quality | full sample |  | main | ✓ |  |  |  | 0.483*** | 0.147 | *** | Table 3, col (4) Originality quality, row Early-search access (C1) |
| T1 | C2 | C | Rated originality quality | full sample |  | robustness |  |  |  |  | 0.80 |  | 0.001 | Table E.3, col Hedges g, row Originality quality, C1–C4 |
| T1 | C3 | C | Rated originality quality | full sample |  | main | ✓ |  |  |  | 0.123 | 0.153 |  | Table 3, col (4) Originality quality, row Later-selection access (C2) |
| T1 | C3 | C | Rated originality quality | full sample |  | robustness |  |  |  |  | 0.22 |  | 0.419 | Table E.3, col Hedges g, row Originality quality, C2–C4 |
| T1 | C4 | C | Rated originality quality | full sample |  | main | ✓ |  |  |  | 0.442*** | 0.143 | *** | Table 3, col (4) Originality quality, row Full-process access (C3) |
| T1 | C4 | C | Rated originality quality | full sample |  | robustness |  |  |  |  | 0.82 |  |  | Table E.3, col Hedges g, row C3–C4 |
| T1 | C5 | C | Rated originality quality | full sample |  | main | ✓ |  |  |  | 0.347** | 0.158 | ** | Table 3, col (4) Originality quality, row Early-search + warning (C5) |
| T1 | C5 | C | Rated originality quality | full sample |  | robustness |  |  |  |  | 0.55 |  |  | Table E.3, col Hedges g, row C5–C4 |
| T1 | C3 |  | Rated originality quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (4) Originality quality, row C1 − C2 |
| T1 | C2 | C3 | Rated originality quality | full sample |  | main | ✓ |  |  |  | 0.360** | 0.142 | ** | Table 3, col (4) Originality quality, row C1 − C2 |
| T1 | C2 | C3 | Rated originality quality | full sample |  | robustness |  |  |  |  | +0.60 (0.017) |  | 0.017 | Table I.3, panel Panel B. Timing contrast C1 − C2 by dimension (standardized team scores), col Human panel, row Originality quality |
| T1 | C |  | Rated text quality | full sample |  | reference | ✓ |  | 3.978 |  |  |  |  | Table 3, col (5) Text quality, row Early-search access (C1) |
| T1 | C2 | C | Rated text quality | full sample |  | main | ✓ |  |  |  | 0.502*** | 0.13 | *** | Table 3, col (5) Text quality, row Early-search access (C1) |
| T1 | C2 | C | Rated text quality | full sample |  | robustness |  |  |  |  | 1.02 |  |  | Table E.3, col Hedges g, row C1–C4 |
| T1 | C3 | C | Rated text quality | full sample |  | main | ✓ |  |  |  | 0.183 | 0.135 | 0.175 | Table 3, col (5) Text quality, row Later-selection access (C2) |
| T1 | C3 | C | Rated text quality | full sample |  | robustness |  |  |  |  | 0.36 |  |  | Table E.3, col Hedges g, row C2–C4 |
| T1 | C4 | C | Rated text quality | full sample |  | main | ✓ |  |  |  | 0.408*** | 0.14 | *** | Table 3, col (5) Text quality, row Full-process access (C3) |
| T1 | C4 | C | Rated text quality | full sample |  | robustness |  |  |  |  | 0.75 |  |  | Table E.3, col Hedges g, row C3–C4 |
| T1 | C5 | C | Rated text quality | full sample |  | main | ✓ |  |  |  | 0.456*** | 0.12 | *** | Table 3, col (5) Text quality, row Early-search + warning (C5) |
| T1 | C5 | C | Rated text quality | full sample |  | robustness |  |  |  |  | 1.01 |  |  | Table E.3, col Hedges g, row C5–C4 |
| T1 | C3 |  | Rated text quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (5) Text quality, row C1 − C2 |
| T1 | C2 | C3 | Rated text quality | full sample |  | main | ✓ |  |  |  | 0.319* | 0.167 | * | Table 3, col (5) Text quality, row C1 − C2 |
| T1 | C2 | C3 | Rated text quality | full sample |  | robustness |  |  |  |  | +0.54 (0.048) |  | 0.048 | Table I.3, panel Panel B. Timing contrast C1 − C2 by dimension (standardized team scores), col Human panel, row Text quality |
| T1 | C |  | Pool at the gate (all distinct ideas) | full sample |  | reference | ✓ |  | 3.9 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−no AI |
| T1 | C2 | C | Pool at the gate (all distinct ideas) | full sample |  | main | ✓ |  | 19.8 |  | +15.9 (<0.001) |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−no AI |
| T1 | C2 | C | Pool at the gate (all distinct ideas) | full sample |  | supporting |  |  |  |  | 1.23 |  |  | text |
| T1 | C2 | C | Pool at the gate (all distinct ideas) | full sample |  | robustness |  |  | 23.5 |  | +16.81 (< 0.001) |  | < 0.001 | Table F.1, col C1 − C4, row Pool: ideas in any search-stage draft |
| T1 | C2 | C | Pool at the gate (all distinct ideas) | full sample |  | robustness |  |  | 19.57 |  | +15.81 (< 0.001) |  | < 0.001 | Table F.1, col C1 − C4, row Pool: de-duplication at 0.40 |
| T1 | C2 | C | Pool at the gate (all distinct ideas) | full sample |  | robustness |  |  | 19.9 |  | +15.90 (< 0.001) |  | < 0.001 | Table F.1, col C1 − C4, row Pool: de-duplication at 0.60 |
| T1 | C2 | C | Pool at the gate (all distinct ideas) | full sample |  | robustness |  |  | 18.53 |  | +14.84 (< 0.001) |  | < 0.001 | Table F.1, col C1 − C4, row Pool: embedding de-duplication (0.85) |
| T1 | C3 |  | Pool at the gate (all distinct ideas) | full sample |  | reference | ✓ |  | 3.8 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−later-selection |
| T1 | C2 | C3 | Pool at the gate (all distinct ideas) | full sample |  | main | ✓ |  | 19.8 |  | +16.0 (<0.001) |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−later-selection |
| T1 | C2 | C3 | Pool at the gate (all distinct ideas) | full sample |  | robustness |  |  | 23.5 |  | +17.20 (< 0.001) |  | < 0.001 | Table F.1, col C1 − C2, row Pool: ideas in any search-stage draft |
| T1 | C2 | C3 | Pool at the gate (all distinct ideas) | full sample |  | robustness |  |  | 19.57 |  | +15.80 (< 0.001) |  | < 0.001 | Table F.1, col C1 − C2, row Pool: de-duplication at 0.40 |
| T1 | C2 | C3 | Pool at the gate (all distinct ideas) | full sample |  | robustness |  |  | 19.9 |  | +16.03 (< 0.001) |  | < 0.001 | Table F.1, col C1 − C2, row Pool: de-duplication at 0.60 |
| T1 | C2 | C3 | Pool at the gate (all distinct ideas) | full sample |  | robustness |  |  | 18.53 |  | +15.17 (< 0.001) |  | < 0.001 | Table F.1, col C1 − C2, row Pool: embedding de-duplication (0.85) |
| T1 | C3 | C | Pool at the gate (all distinct ideas) | full sample |  | main | ✓ |  | 3.8 |  | −0.1 (0.870) |  | 0.87 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Later-selection−no AI |
| T1 | C3 | C | Pool at the gate (all distinct ideas) | full sample |  | robustness |  |  | 6.3 |  | −0.39 (0.659) |  | 0.659 | Table F.1, col C2 − C4, row Pool: ideas in any search-stage draft |
| T1 | C3 | C | Pool at the gate (all distinct ideas) | full sample |  | robustness |  |  | 3.77 |  | +0.01 (0.989) |  | 0.989 | Table F.1, col C2 − C4, row Pool: de-duplication at 0.40 |
| T1 | C3 | C | Pool at the gate (all distinct ideas) | full sample |  | robustness |  |  | 3.87 |  | −0.13 (0.820) |  | 0.82 | Table F.1, col C2 − C4, row Pool: de-duplication at 0.60 |
| T1 | C3 | C | Pool at the gate (all distinct ideas) | full sample |  | robustness |  |  | 3.37 |  | −0.32 (0.527) |  | 0.527 | Table F.1, col C2 − C4, row Pool: embedding de-duplication (0.85) |
| T1 | C |  | Pool at the gate (team's own distinct ideas) | full sample |  | reference | ✓ |  | 3.9 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−no AI |
| T1 | C2 | C | Pool at the gate (team's own distinct ideas) | full sample |  | main | ✓ |  | 1.3 |  | −2.7 (<0.001) |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−no AI |
| T1 | C3 |  | Pool at the gate (team's own distinct ideas) | full sample |  | reference | ✓ |  | 3.8 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−later-selection |
| T1 | C2 | C3 | Pool at the gate (team's own distinct ideas) | full sample |  | main | ✓ |  | 1.3 |  | −2.6 (<0.001) |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−later-selection |
| T1 | C3 | C | Pool at the gate (team's own distinct ideas) | full sample |  | main | ✓ |  | 3.8 |  | −0.1 (0.870) |  | 0.87 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Later-selection−no AI |
| T1 | C |  | Pool at the gate (AI-derived distinct ideas) | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−no AI |
| T1 | C2 | C | Pool at the gate (AI-derived distinct ideas) | full sample |  | main | ✓ |  | 18.6 |  | +18.6 (<0.001) |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−no AI |
| T1 | C3 |  | Pool at the gate (AI-derived distinct ideas) | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−later-selection |
| T1 | C2 | C3 | Pool at the gate (AI-derived distinct ideas) | full sample |  | main | ✓ |  | 18.6 |  | +18.6 (<0.001) |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−later-selection |
| T1 | C |  | Pool ideas in submission | full sample |  | reference | ✓ |  | 1.2 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−no AI |
| T1 | C2 | C | Pool ideas in submission | full sample |  | main | ✓ |  | 5.1 |  | +3.9 (<0.001) |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−no AI |
| T1 | C3 |  | Pool ideas in submission | full sample |  | reference | ✓ |  | 0.4 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−later-selection |
| T1 | C2 | C3 | Pool ideas in submission | full sample |  | main | ✓ |  | 5.1 |  | +4.7 (<0.001) |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−later-selection |
| T1 | C3 | C | Pool ideas in submission | full sample |  | main | ✓ |  | 0.4 |  | −0.8 (0.007) |  | 0.007 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Later-selection−no AI |
| T1 | C |  | Proposals per submission | full sample |  | reference | ✓ |  | 2.1 |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Early-search access (C1) |
| T1 | C2 | C | Proposals per submission | full sample |  | main | ✓ |  |  |  | 0.74* | 0.43 |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Early-search access (C1) |
| T1 | C2 | C | Proposals per submission | full sample |  | supporting |  |  | 2.87 |  | +0.76 |  | 0.077 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Proposals submitted, row Early-search−no AI |
| T1 | C3 |  | Proposals per submission | full sample |  | reference | ✓ |  | 3.63 |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C1 − C2 |
| T1 | C2 | C3 | Proposals per submission | full sample |  | main | ✓ |  |  |  | −0.78 | 0.6 |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C1 − C2 |
| T1 | C2 | C3 | Proposals per submission | full sample |  | supporting |  |  | 2.87 |  | −0.77 |  | 0.198 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Proposals submitted, row Early-search−later-selection |
| T1 | C3 | C | Proposals per submission | full sample |  | main | ✓ |  |  |  | 1.53*** | 0.54 |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Later-selection access (C2) |
| T1 | C3 | C | Proposals per submission | full sample |  | supporting |  |  | 3.63 |  | +1.53 |  | 0.006 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Proposals submitted, row Later-selection−no AI |
| T1 | C4 | C | Proposals per submission | full sample |  | main | ✓ |  |  |  | 0.39 | 0.46 |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Full-process access (C3) |
| T1 | C5 | C | Proposals per submission | full sample |  | main | ✓ |  |  |  | 0.12 | 0.4 |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Early-search + warning (C5) |
| T1 | C4 |  | Proposals per submission | full sample |  | reference | ✓ |  | 2.5 |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C2 − C3 |
| T1 | C3 | C4 | Proposals per submission | full sample |  | main | ✓ |  |  |  | 1.13* | 0.62 |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C2 − C3 |
| T1 | C2 |  | Proposals per submission | full sample |  | reference | ✓ |  | 2.87 |  |  |  |  | Table E.6, col (4) Number of proposals, row C3 − C1 |
| T1 | C4 | C2 | Proposals per submission | full sample |  | main | ✓ |  |  |  | −0.35 | 0.52 |  | Table E.6, col (4) Number of proposals, row C3 − C1 |
| T1 | C |  | Submission text from before the gate | full sample |  | reference | ✓ |  | 22 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−no AI |
| T1 | C2 | C | Submission text from before the gate | full sample |  | main | ✓ |  | 71 |  | +48 pp |  | (<0.001) | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−no AI |
| T1 | C2 | C | Submission text from before the gate | full sample |  | robustness |  |  | 0.74 |  | +0.48 |  | (< 0.001) | Table F.1, col C1 − C4, row Pre-gate text share: TF–IDF threshold 0.25 |
| T1 | C3 |  | Submission text from before the gate | full sample |  | reference | ✓ |  | 5 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−later-selection |
| T1 | C2 | C3 | Submission text from before the gate | full sample |  | main | ✓ |  | 71 |  | +65 pp |  | (<0.001) | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−later-selection |
| T1 | C2 | C3 | Submission text from before the gate | full sample |  | robustness |  |  | 0.74 |  | +0.67 |  | (< 0.001) | Table F.1, col C1 − C2, row Pre-gate text share: TF–IDF threshold 0.25 |
| T1 | C3 | C | Submission text from before the gate | full sample |  | main | ✓ |  | 5 |  | −17 pp |  | (<0.001) | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Later-selection−no AI |
| T1 | C3 | C | Submission text from before the gate | full sample |  | robustness |  |  | 0.07 |  | −0.19 |  | (< 0.001) | Table F.1, col C2 − C4, row Pre-gate text share: TF–IDF threshold 0.25 |
| T1 | C |  | Submission length | full sample |  | reference | ✓ |  | 442.2 |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search access (C1) |
| T1 | C2 | C | Submission length | full sample |  | main | ✓ |  |  |  | 220.5*** | 72.7 |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search access (C1) |
| T1 | C3 | C | Submission length | full sample |  | main | ✓ |  |  |  | 310.9*** | 77.4 |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Later-selection access (C2) |
| T1 | C4 | C | Submission length | full sample |  | main | ✓ |  |  |  | 262.9** | 107.8 |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Full-process access (C3) |
| T1 | C5 | C | Submission length | full sample |  | main | ✓ |  |  |  | 129.6* | 71.0 |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search + warning (C5) |
| T1 | C3 |  | Submission length | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C1 − C2 |
| T1 | C2 | C3 | Submission length | full sample |  | main | ✓ |  |  |  | −90.5 | 93.3 |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C1 − C2 |
| T1 | C4 |  | Submission length | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C2 − C3 |
| T1 | C3 | C4 | Submission length | full sample |  | main | ✓ |  |  |  | 48.0 | 122.9 |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C2 − C3 |
| T1 | C |  | Characters per proposal | full sample |  | reference | ✓ |  | 243.9 |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search access (C1) |
| T1 | C2 | C | Characters per proposal | full sample |  | main | ✓ |  |  |  | 28.6 | 27.9 |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search access (C1) |
| T1 | C3 | C | Characters per proposal | full sample |  | main | ✓ |  |  |  | 15.2 | 31.7 |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Later-selection access (C2) |
| T1 | C4 | C | Characters per proposal | full sample |  | main | ✓ |  |  |  | 120.2 | 77.6 |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Full-process access (C3) |
| T1 | C5 | C | Characters per proposal | full sample |  | main | ✓ |  |  |  | 97.5* | 58.4 |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search + warning (C5) |
| T1 | C3 |  | Characters per proposal | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C1 − C2 |
| T1 | C2 | C3 | Characters per proposal | full sample |  | main | ✓ |  |  |  | 13.4 | 36.0 |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C1 − C2 |
| T1 | C4 |  | Characters per proposal | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C2 − C3 |
| T1 | C3 | C4 | Characters per proposal | full sample |  | main | ✓ |  |  |  | −105.0 | 81.7 |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C2 − C3 |
| T1 | C |  | Stage-1 chat volume | full sample |  | reference | ✓ |  | 0.6 |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search access (C1) |
| T1 | C2 | C | Stage-1 chat volume | full sample |  | main | ✓ |  |  |  | 1.02*** | 0.23 | *** | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search access (C1) |
| T1 | C3 | C | Stage-1 chat volume | full sample |  | main | ✓ |  |  |  | −0.02 | 0.08 |  | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Later-selection access (C2) |
| T1 | C4 | C | Stage-1 chat volume | full sample |  | main | ✓ |  |  |  | 1.04*** | 0.19 | *** | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Full-process access (C3) |
| T1 | C5 | C | Stage-1 chat volume | full sample |  | main | ✓ |  |  |  | 1.14*** | 0.25 | *** | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search + warning (C5) |
| T1 | C3 |  | Stage-1 chat volume | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C1 − C2 |
| T1 | C2 | C3 | Stage-1 chat volume | full sample |  | main | ✓ |  |  |  | 1.04*** | 0.23 | *** | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C1 − C2 |
| T1 | C4 |  | Stage-1 chat volume | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C2 − C3 |
| T1 | C3 | C4 | Stage-1 chat volume | full sample |  | main | ✓ |  |  |  | −1.06*** | 0.19 | *** | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C2 − C3 |
| T1 | C |  | Semantic dispersion | full sample |  | reference | ✓ |  | 0.916 |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Early-search access (C1) |
| T1 | C2 | C | Semantic dispersion | full sample |  | main | ✓ |  |  |  | 0.033*** | 0.008 | *** | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Early-search access (C1) |
| T1 | C3 | C | Semantic dispersion | full sample |  | main | ✓ |  |  |  | 0.032*** | 0.009 | *** | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Later-selection access (C2) |
| T1 | C4 | C | Semantic dispersion | full sample |  | main | ✓ |  |  |  | 0.037*** | 0.008 | *** | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Full-process access (C3) |
| T1 | C5 | C | Semantic dispersion | full sample |  | main | ✓ |  |  |  | 0.030*** | 0.009 | *** | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Early-search + warning (C5) |
| T1 | C3 |  | Semantic dispersion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row C1 − C2 |
| T1 | C2 | C3 | Semantic dispersion | full sample |  | main | ✓ |  |  |  | 0.002 | 0.006 |  | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row C1 − C2 |
| T1 | C4 |  | Semantic dispersion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row C2 − C3 |
| T1 | C3 | C4 | Semantic dispersion | full sample |  | main | ✓ |  |  |  | −0.005 | 0.006 |  | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row C2 − C3 |
| T1 | C4 |  | Share of generation queries | full sample |  | reference | ✓ | 30 | 11.0 |  |  |  |  | Table 5, panel notes |
| T1 | C3 | C4 | Share of generation queries | full sample |  | main | ✓ | 30 | 29.1 |  | 18.1 percentage points |  | < 0.001 | Table 5, panel notes |
| T1 | C3 | C4 | Share of generation queries | full sample |  | robustness |  |  | 21.1 |  |  |  | 0.011 | Table 5, panel notes |
| T1 | C2 |  | Idea units entered the submission | full sample |  | reference | ✓ |  | 14.6 |  |  |  |  | Table 6, panel Panel B, col Entered the submission, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered the submission | full sample |  | main | ✓ |  | 23.7 |  | +8.3*** | 2.9 | *** | Table 6, panel Panel B, col Entered the submission, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered the submission | full sample |  | supporting |  |  |  |  | +4.2 | 2.7 |  | Table 6, panel Panel B, col Entered the submission, row holding request type fixed |
| T1 | C3 | C2 | Idea units entered the submission | full sample |  | robustness |  |  |  |  | +10.7*** |  | *** | Table G.2, panel TF–IDF, threshold 0.25, col Raw Entered submission, row C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered the submission | full sample |  | robustness |  |  |  |  | +6.3* |  | * | Table G.2, panel TF–IDF, threshold 0.25, col Type FE Entered submission, row C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered the submission | full sample |  | robustness |  |  |  |  | +8.0** |  | ** | Table G.2, panel TF–IDF, threshold 0.25, col Raw Entered submission, row C2 (S2) − C1 (S1), generation requests |
| T1 | C4 |  | Idea units entered the submission | full sample |  | reference | ✓ |  | 19.7 |  |  |  |  | Table 6, panel Panel B, col Entered the submission, row Same window: C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered the submission | full sample |  | main | ✓ |  | 23.7 |  | +2.7 | 3.6 |  | Table 6, panel Panel B, col Entered the submission, row Same window: C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered the submission | full sample |  | supporting |  |  |  |  | +4.2 | 3.6 |  | Table 6, panel Panel B, col Entered the submission, row holding request type fixed |
| T1 | C2 |  | Idea units entered near-verbatim | full sample |  | reference | ✓ |  | 8.7 |  |  |  |  | Table 6, panel Panel B, col Entered near-verbatim, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered near-verbatim | full sample |  | main | ✓ |  | 15.8 |  | +6.1** | 2.4 | ** | Table 6, panel Panel B, col Entered near-verbatim, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered near-verbatim | full sample |  | supporting |  |  |  |  | +3.4 | 2.3 |  | Table 6, panel Panel B, col Entered near-verbatim, row holding request type fixed |
| T1 | C4 |  | Idea units entered near-verbatim | full sample |  | reference | ✓ |  | 8.2 |  |  |  |  | Table 6, panel Panel B, col Entered near-verbatim, row Same window: C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered near-verbatim | full sample |  | main | ✓ |  | 15.8 |  | +6.6** | 2.8 | ** | Table 6, panel Panel B, col Entered near-verbatim, row Same window: C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered near-verbatim | full sample |  | supporting |  |  |  |  | +8.0*** | 2.9 | *** | Table 6, panel Panel B, col Entered near-verbatim, row holding request type fixed |
| T1 | C2 |  | Idea units shared in team chat | full sample |  | reference | ✓ | 1850 | 27.7 |  |  |  |  | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Shared in team chat, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units shared in team chat | full sample |  | main | ✓ | 1617 | 26.3 |  | −0.8 | 3.5 |  | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Shared in team chat, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units shared in team chat | full sample |  | robustness |  | 1617 | 26.3 |  | −3.2 | 3.7 |  | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Shared in team chat, row holding request type fixed |
| T1 | C4 |  | Idea units shared in team chat | full sample |  | reference | ✓ | 1216 | 21.5 |  |  |  |  | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Shared in team chat, row Same window: C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units shared in team chat | full sample |  | main | ✓ | 1617 | 26.3 |  | +4.2 | 3.4 |  | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Shared in team chat, row Same window: C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units shared in team chat | full sample |  | robustness |  | 1617 | 26.3 |  | +4.0 | 3.4 |  | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Shared in team chat, row holding request type fixed |
| T1 | C2 |  | Idea units entered without being shared | full sample |  | reference | ✓ | 1850 | 3.9 |  |  |  |  | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Entered without being shared, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | main | ✓ | 1617 | 9.6 |  | +5.1*** | 1.8 | *** | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Entered without being shared, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  | 1617 | 9.6 |  | +3.3** | 1.6 | ** | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Entered without being shared, row holding request type fixed |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +4.5*** |  | *** | Table G.2, panel TF–IDF, threshold 0.25, col Raw Entered unshared, row C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +3.8** |  | ** | Table G.2, panel TF–IDF, threshold 0.25, col Type FE Entered unshared, row C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +3.7** |  | ** | Table G.2, panel TF–IDF, threshold 0.25, col Raw Entered unshared, row C2 (S2) − C1 (S1), generation requests |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +2.3 |  |  | Table G.2, panel TF–IDF, threshold 0.35 (main), col Raw Entered unshared, row C2 (S2) − C1 (S1), generation requests |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +6.7*** |  | *** | Table G.2, panel TF–IDF, threshold 0.50, col Raw Entered unshared, row C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +3.8* |  | * | Table G.2, panel TF–IDF, threshold 0.50, col Type FE Entered unshared, row C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +2.0 |  |  | Table G.2, panel TF–IDF, threshold 0.50, col Raw Entered unshared, row C2 (S2) − C1 (S1), generation requests |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +6.5** |  | ** | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.25, col Raw Entered unshared, row C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +3.5 |  |  | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.25, col Type FE Entered unshared, row C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +3.6 |  |  | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.25, col Raw Entered unshared, row C2 (S2) − C1 (S1), generation requests |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +6.0** |  | ** | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.35, col Raw Entered unshared, row C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +3.0 |  |  | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.35, col Type FE Entered unshared, row C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +2.7 |  |  | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.35, col Raw Entered unshared, row C2 (S2) − C1 (S1), generation requests |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +6.2** |  | ** | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.50, col Raw Entered unshared, row C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +3.6 |  |  | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.50, col Type FE Entered unshared, row C2 (S2) − C1 (S1) |
| T1 | C3 | C2 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +2.8 |  |  | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.50, col Raw Entered unshared, row C2 (S2) − C1 (S1), generation requests |
| T1 | C4 |  | Idea units entered without being shared | full sample |  | reference | ✓ | 1216 | 11.3 |  |  |  |  | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Entered without being shared, row Same window: C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered without being shared | full sample |  | main | ✓ | 1617 | 9.6 |  | −2.0 | 2.5 |  | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Entered without being shared, row Same window: C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered without being shared | full sample |  | robustness |  | 1617 | 9.6 |  | −1.2 | 2.6 |  | Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Entered without being shared, row holding request type fixed |
| T1 | C3 | C4 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | −5.1** |  | ** | Table G.2, panel TF–IDF, threshold 0.25, col Raw Entered unshared, row C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | −4.9* |  | * | Table G.2, panel TF–IDF, threshold 0.25, col Type FE Entered unshared, row C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +3.5 |  |  | Table G.2, panel TF–IDF, threshold 0.50, col Raw Entered unshared, row C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +4.8 |  |  | Table G.2, panel TF–IDF, threshold 0.50, col Type FE Entered unshared, row C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +1.5 |  |  | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.25, col Raw Entered unshared, row C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +2.6 |  |  | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.25, col Type FE Entered unshared, row C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +3.7 |  |  | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.35, col Raw Entered unshared, row C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +4.9 |  |  | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.35, col Type FE Entered unshared, row C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +5.1* |  | * | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.50, col Raw Entered unshared, row C2 (S2) − C3 (S2) |
| T1 | C3 | C4 | Idea units entered without being shared | full sample |  | robustness |  |  |  |  | +6.0** |  | ** | Table G.2, panel Embeddings, placebo-matched to TF–IDF 0.50, col Type FE Entered unshared, row C2 (S2) − C3 (S2) |
| T1 | C |  | Best proposal score | full sample |  | reference | ✓ |  | 4.699 |  |  |  |  | Table E.6, col (2) Best proposal score, row Early-search access (C1) |
| T1 | C2 | C | Best proposal score | full sample |  | main | ✓ |  |  |  | 0.646*** | 0.129 | *** | Table E.6, col (2) Best proposal score, row Early-search access (C1) |
| T1 | C3 | C | Best proposal score | full sample |  | main | ✓ |  |  |  | 0.426*** | 0.129 | *** | Table E.6, col (2) Best proposal score, row Later-selection access (C2) |
| T1 | C4 | C | Best proposal score | full sample |  | main | ✓ |  |  |  | 0.541*** | 0.126 | *** | Table E.6, col (2) Best proposal score, row Full-process access (C3) |
| T1 | C5 | C | Best proposal score | full sample |  | main | ✓ |  |  |  | 0.366*** | 0.138 | *** | Table E.6, col (2) Best proposal score, row Early-search + warning (C5) |
| T1 | C3 |  | Best proposal score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.6, col (2) Best proposal score, row C1 − C2 |
| T1 | C2 | C3 | Best proposal score | full sample |  | main | ✓ |  |  |  | 0.221* | 0.115 | * | Table E.6, col (2) Best proposal score, row C1 − C2 |
| T1 | C2 | C3 | Best proposal score | full sample |  | robustness |  |  |  |  | 0.50 |  |  | Table E.6, col (2) Best proposal score, row Hedges g, C1 vs. C2 |
| T1 | C2 |  | Best proposal score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.6, col (2) Best proposal score, row C3 − C1 |
| T1 | C4 | C2 | Best proposal score | full sample |  | main | ✓ |  |  |  | −0.105 | 0.111 |  | Table E.6, col (2) Best proposal score, row C3 − C1 |
| T1 | C |  | Total score (sum) | full sample |  | reference | ✓ |  | 8.81 |  |  |  |  | Table E.6, col (3) Total score (sum), row Early-search access (C1) |
| T1 | C2 | C | Total score (sum) | full sample |  | main | ✓ |  |  |  | 4.25*** | 1.63 | *** | Table E.6, col (3) Total score (sum), row Early-search access (C1) |
| T1 | C3 | C | Total score (sum) | full sample |  | main | ✓ |  |  |  | 6.31*** | 1.95 | *** | Table E.6, col (3) Total score (sum), row Later-selection access (C2) |
| T1 | C4 | C | Total score (sum) | full sample |  | main | ✓ |  |  |  | 2.85 | 1.89 |  | Table E.6, col (3) Total score (sum), row Full-process access (C3) |
| T1 | C5 | C | Total score (sum) | full sample |  | main | ✓ |  |  |  | 1.00 | 1.52 |  | Table E.6, col (3) Total score (sum), row Early-search + warning (C5) |
| T1 | C3 |  | Total score (sum) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.6, col (3) Total score (sum), row C1 − C2 |
| T1 | C2 | C3 | Total score (sum) | full sample |  | main | ✓ |  |  |  | −2.06 | 2.2 |  | Table E.6, col (3) Total score (sum), row C1 − C2 |
| T1 | C2 | C3 | Total score (sum) | full sample |  | robustness |  |  |  |  | −0.23 |  |  | Table E.6, col (3) Total score (sum), row Hedges g, C1 vs. C2 |
| T1 | C2 |  | Total score (sum) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.6, col (3) Total score (sum), row C3 − C1 |
| T1 | C4 | C2 | Total score (sum) | full sample |  | main | ✓ |  |  |  | −1.41 | 2.13 |  | Table E.6, col (3) Total score (sum), row C3 − C1 |
| T1 | C |  | Rated creativity by AI panel | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (2) AI panel (10 models), row Early-search access (C1) |
| T1 | C2 | C | Rated creativity by AI panel | full sample |  | main | ✓ |  |  |  | 0.703*** | 0.23 | *** | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (2) AI panel (10 models), row Early-search access (C1) |
| T1 | C2 | C | Rated creativity by AI panel | full sample |  | robustness |  |  |  |  | 0.715*** | 0.228 | *** | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (3) AI panel excl. DeepSeek V3, row Early-search access (C1) |
| T1 | C3 | C | Rated creativity by AI panel | full sample |  | main | ✓ |  |  |  | 0.779*** | 0.255 | *** | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (2) AI panel (10 models), row Later-selection access (C2) |
| T1 | C3 | C | Rated creativity by AI panel | full sample |  | robustness |  |  |  |  | 0.814*** | 0.248 | *** | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (3) AI panel excl. DeepSeek V3, row Later-selection access (C2) |
| T1 | C4 | C | Rated creativity by AI panel | full sample |  | main | ✓ |  |  |  | 1.411*** | 0.224 | *** | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (2) AI panel (10 models), row Full-process access (C3) |
| T1 | C4 | C | Rated creativity by AI panel | full sample |  | robustness |  |  |  |  | 1.429*** | 0.221 | *** | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (3) AI panel excl. DeepSeek V3, row Full-process access (C3) |
| T1 | C5 | C | Rated creativity by AI panel | full sample |  | main | ✓ |  |  |  | 0.577** | 0.235 | ** | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (2) AI panel (10 models), row Early-search + warning (C5) |
| T1 | C5 | C | Rated creativity by AI panel | full sample |  | robustness |  |  |  |  | 0.586** | 0.231 | ** | Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (3) AI panel excl. DeepSeek V3, row Early-search + warning (C5) |
| T1 | C3 |  | Rated creativity by AI panel | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A, col (2) AI panel (10 models), row C1 − C2 |
| T1 | C2 | C3 | Rated creativity by AI panel | full sample |  | main | ✓ |  |  |  | −0.075 | 0.256 |  | Table 8, panel Panel A, col (2) AI panel (10 models), row C1 − C2 |
| T1 | C2 | C3 | Rated creativity by AI panel | full sample |  | robustness |  |  |  |  | −0.100 | 0.254 |  | Table 8, panel Panel A, col (3) AI panel excl. DeepSeek V3, row C1 − C2 |
| T1 | C2 | C3 | Rated creativity by AI panel | full sample |  | robustness |  |  |  |  | −0.08 (0.741) |  | 0.741 | Table I.3, panel Panel B, col Model panel, row Composite |
| T1 | C |  | Difference between AI and human standardized team scores | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A, col (4) AI minus human, row Early-search access (C1) |
| T1 | C2 | C | Difference between AI and human standardized team scores | full sample |  | main | ✓ |  |  |  | −0.085 | 0.23 |  | Table 8, panel Panel A, col (4) AI minus human, row Early-search access (C1) |
| T1 | C3 | C | Difference between AI and human standardized team scores | full sample |  | main | ✓ |  |  |  | 0.577** | 0.225 | ** | Table 8, panel Panel A, col (4) AI minus human, row Later-selection access (C2) |
| T1 | C4 | C | Difference between AI and human standardized team scores | full sample |  | main | ✓ |  |  |  | 0.642*** | 0.218 | *** | Table 8, panel Panel A, col (4) AI minus human, row Full-process access (C3) |
| T1 | C5 | C | Difference between AI and human standardized team scores | full sample |  | main | ✓ |  |  |  | 0.068 | 0.232 |  | Table 8, panel Panel A, col (4) AI minus human, row Early-search + warning (C5) |
| T1 | C3 |  | Difference between AI and human standardized team scores | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A, col (4) AI minus human, row C1 − C2 |
| T1 | C2 | C3 | Difference between AI and human standardized team scores | full sample |  | main | ✓ |  |  |  | −0.662*** | 0.222 | *** | Table 8, panel Panel A, col (4) AI minus human, row C1 − C2 |
| T1 | C2 | C3 | Difference between AI and human standardized team scores | full sample |  | robustness |  |  |  |  | −0.547** |  | ** | Table I.3, panel Panel A, col C1 − C2, row + proposal count |
| T1 | C2 | C3 | Difference between AI and human standardized team scores | full sample |  | robustness |  |  |  |  | −0.591*** |  | *** | Table I.3, panel Panel A, col C1 − C2, row + AI-derived sentence share |
| T1 | C2 | C3 | Difference between AI and human standardized team scores | full sample |  | robustness |  |  |  |  | −0.527** |  | ** | Table I.3, panel Panel A, col C1 − C2, row + both |
| T1 | C2 | C3 | Difference between AI and human standardized team scores | full sample |  | robustness |  |  |  |  | −0.455** |  | ** | Table I.3, panel Panel A, col C1 − C2, row + both + rated text quality |
| T1 | C2 | C3 | Difference between AI and human standardized team scores | full sample |  | robustness |  |  |  |  | −0.66 (0.003) |  | 0.003 | Table I.3, panel Panel B, col AI − human, row Composite |
| T1 | C2 |  | AI-derived share of submission sentences | full sample |  | reference | ✓ |  | 0.65 |  |  |  |  | Table G.4, panel Panel A, col C2 − C1, row AI-derived share of submission sentences |
| T1 | C3 | C2 | AI-derived share of submission sentences | full sample |  | main | ✓ |  |  |  | +0.167 (0.008) |  | 0.008 | Table G.4, panel Panel A, col C2 − C1, row AI-derived share of submission sentences |
| T1 | C4 |  | AI-derived share of submission sentences | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4, panel Panel A, col C2 − C3, row AI-derived share of submission sentences |
| T1 | C3 | C4 | AI-derived share of submission sentences | full sample |  | main | ✓ |  |  |  | −0.110 (0.009) |  | 0.009 | Table G.4, panel Panel A, col C2 − C3, row AI-derived share of submission sentences |
| T1 | C |  | AI-derived share of submission sentences | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table G.4, panel Panel A, col C1 − C4, row AI-derived share of submission sentences |
| T1 | C2 | C | AI-derived share of submission sentences | full sample |  | main | ✓ |  |  |  | +0.650 (< 0.001) |  | < 0.001 | Table G.4, panel Panel A, col C1 − C4, row AI-derived share of submission sentences |
| T1 | C5 | C2 | AI-derived share of submission sentences | full sample |  | main | ✓ |  |  |  | −0.182 (0.020) |  | 0.02 | Table G.4, panel Panel A, col C5 − C1, row AI-derived share of submission sentences |
| T1 | C2 |  | Assistant queries per team | full sample |  | reference | ✓ |  | 14.9 |  |  |  |  | text |
| T1 | C5 | C2 | Assistant queries per team | full sample |  | main | ✓ |  | 12.5 |  |  |  | 0.09 | text |
| T1 | C2 |  | Semantic proximity | full sample |  | reference | ✓ |  | 0.13 |  |  |  |  | Table H.2, panel Panel B, col Estimate (s.e.), row C2 vs. C1 |
| T1 | C3 | C2 | Semantic proximity | full sample |  | main | ✓ |  |  |  | 0.051 | 0.017 | 0.003 | Table H.2, panel Panel B, col Estimate (s.e.), row C2 vs. C1 |
| T1 | C4 | C2 | Semantic proximity | full sample |  | main | ✓ |  |  |  | 0.081 | 0.016 | < 0.001 | Table H.2, panel Panel B, col Estimate (s.e.), row C3 vs. C1 |
| T1 | C5 | C2 | Semantic proximity | full sample |  | main | ✓ |  |  |  | −0.064 | 0.023 | 0.005 | Table H.2, panel Panel B, col Estimate (s.e.), row C5 vs. C1 |

### Checks: 178 failing, 702 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 4.39 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 0.64 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 4.88 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 0.52 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 4.88 does not appear in its quote
- **fail** `tasks[0].results[2].stats:sd` number_not_in_quote: sd = 0.52 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 4.52 does not appear in its quote
- **fail** `tasks[0].results[6].stats:sd` number_not_in_quote: sd = 0.61 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 4.52 does not appear in its quote
- **fail** `tasks[0].results[7].stats:sd` number_not_in_quote: sd = 0.61 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 4.87 does not appear in its quote
- **fail** `tasks[0].results[11].stats:sd` number_not_in_quote: sd = 0.5 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 4.87 does not appear in its quote
- **fail** `tasks[0].results[12].stats:sd` number_not_in_quote: sd = 0.5 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 4.71 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 0.68 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 4.71 does not appear in its quote
- **fail** `tasks[0].results[17].stats:sd` number_not_in_quote: sd = 0.68 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 4.52 does not appear in its quote
- **fail** `tasks[0].results[20].stats:sd` number_not_in_quote: sd = 0.61 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 4.88 does not appear in its quote
- **fail** `tasks[0].results[21].stats:sd` number_not_in_quote: sd = 0.52 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 4.88 does not appear in its quote
- **fail** `tasks[0].results[22].stats:sd` number_not_in_quote: sd = 0.52 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 4.88 does not appear in its quote
- **fail** `tasks[0].results[26].stats:sd` number_not_in_quote: sd = 0.52 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 4.87 does not appear in its quote
- **fail** `tasks[0].results[27].stats:sd` number_not_in_quote: sd = 0.5 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 4.87 does not appear in its quote
- **fail** `tasks[0].results[28].stats:sd` number_not_in_quote: sd = 0.5 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 4.71 does not appear in its quote
- **fail** `tasks[0].results[30].stats:sd` number_not_in_quote: sd = 0.68 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 4.71 does not appear in its quote
- **fail** `tasks[0].results[31].stats:sd` number_not_in_quote: sd = 0.68 does not appear in its quote
- **fail** `tasks[0].results[69].stats:mean` number_not_in_quote: mean = 4.466 does not appear in its quote
- **fail** `tasks[0].results[80].effect:effect_value` number_not_in_quote: effect_value = 0.364 does not appear in its quote
- **fail** `tasks[0].results[81].stats:mean` number_not_in_quote: mean = 4.57 does not appear in its quote
- **fail** `tasks[0].results[92].effect:effect_value` number_not_in_quote: effect_value = 0.342 does not appear in its quote
- **fail** `tasks[0].results[93].stats:mean` number_not_in_quote: mean = 3.867 does not appear in its quote
- **fail** `tasks[0].results[104].effect:effect_value` number_not_in_quote: effect_value = 0.369 does not appear in its quote
- **fail** `tasks[0].results[105].stats:mean` number_not_in_quote: mean = 4.075 does not appear in its quote
- **fail** `tasks[0].results[110].effect:effect_value` number_not_in_quote: effect_value = 0.442 does not appear in its quote
- **fail** `tasks[0].results[110].effect:ci_high` number_not_in_quote: ci_high = 0.723 does not appear in its quote
- **fail** `tasks[0].results[112].effect:effect_value` number_not_in_quote: effect_value = 0.347 does not appear in its quote
- **fail** `tasks[0].results[112].effect:ci_low` number_not_in_quote: ci_low = 0.036 does not appear in its quote
- **fail** `tasks[0].results[112].effect:ci_high` number_not_in_quote: ci_high = 0.657 does not appear in its quote
- **fail** `tasks[0].results[117].stats:mean` number_not_in_quote: mean = 3.978 does not appear in its quote
- **fail** `tasks[0].results[118].effect:effect_value` number_not_in_quote: effect_value = 0.502 does not appear in its quote
- **fail** `tasks[0].results[118].effect:ci_low` number_not_in_quote: ci_low = 0.247 does not appear in its quote
- **fail** `tasks[0].results[118].effect:ci_high` number_not_in_quote: ci_high = 0.758 does not appear in its quote
- **fail** `tasks[0].results[120].effect:effect_value` number_not_in_quote: effect_value = 0.183 does not appear in its quote
- **fail** `tasks[0].results[120].effect:ci_high` number_not_in_quote: ci_high = 0.447 does not appear in its quote
- **fail** `tasks[0].results[120].effect:p_value` number_not_in_quote: p_value = 0.175 does not appear in its quote
- **fail** `tasks[0].results[122].effect:effect_value` number_not_in_quote: effect_value = 0.408 does not appear in its quote
- **fail** `tasks[0].results[122].effect:ci_low` number_not_in_quote: ci_low = 0.133 does not appear in its quote
- **fail** `tasks[0].results[122].effect:ci_high` number_not_in_quote: ci_high = 0.683 does not appear in its quote
- **fail** `tasks[0].results[124].effect:ci_low` number_not_in_quote: ci_low = 0.221 does not appear in its quote
- **fail** `tasks[0].results[124].effect:ci_high` number_not_in_quote: ci_high = 0.692 does not appear in its quote
- **fail** `tasks[0].results[137].stats:mean` number_not_in_quote: mean = 19.8 does not appear in its quote
- **fail** `tasks[0].results[150].stats:mean` number_not_in_quote: mean = 1.3 does not appear in its quote
- **fail** `tasks[0].results[151].stats:mean` number_not_in_quote: mean = 3.8 does not appear in its quote
- **fail** `tasks[0].results[155].stats:mean` number_not_in_quote: mean = 18.6 does not appear in its quote
- **fail** `tasks[0].results[155].effect:effect_value` number_not_in_quote: effect_value = 18.6 does not appear in its quote
- **fail** `tasks[0].results[157].stats:mean` number_not_in_quote: mean = 5.1 does not appear in its quote
- **fail** `tasks[0].results[159].stats:mean` number_not_in_quote: mean = 5.1 does not appear in its quote
- **fail** `tasks[0].results[160].stats:mean` number_not_in_quote: mean = 0.4 does not appear in its quote
- **fail** `tasks[0].results[160].effect:effect_value` number_not_in_quote: effect_value = -0.8 does not appear in its quote
- **fail** `tasks[0].results[163].stats:mean` number_not_in_quote: mean = 2.87 does not appear in its quote
- **fail** `tasks[0].results[166].stats:mean` number_not_in_quote: mean = 2.87 does not appear in its quote
- **fail** `tasks[0].results[168].stats:mean` number_not_in_quote: mean = 3.63 does not appear in its quote
- **fail** `tasks[0].results[172].effect:se` number_not_in_quote: se = 0.62 does not appear in its quote
- **fail** `tasks[0].results[183].stats:mean` number_not_in_quote: mean = 442.2 does not appear in its quote
- **fail** `tasks[0].results[184].effect:se` number_not_in_quote: se = 72.7 does not appear in its quote
- **fail** `tasks[0].results[185].effect:se` number_not_in_quote: se = 77.4 does not appear in its quote
- **fail** `tasks[0].results[186].effect:se` number_not_in_quote: se = 107.8 does not appear in its quote
- **fail** `tasks[0].results[189].effect:se` number_not_in_quote: se = 93.3 does not appear in its quote
- **fail** `tasks[0].results[191].effect:se` number_not_in_quote: se = 122.9 does not appear in its quote
- **fail** `tasks[0].results[192].stats:mean` number_not_in_quote: mean = 243.9 does not appear in its quote
- **fail** `tasks[0].results[193].effect:se` number_not_in_quote: se = 27.9 does not appear in its quote
- **fail** `tasks[0].results[194].effect:se` number_not_in_quote: se = 31.7 does not appear in its quote
- **fail** `tasks[0].results[195].effect:se` number_not_in_quote: se = 77.6 does not appear in its quote
- **fail** `tasks[0].results[198].effect:effect_value` number_not_in_quote: effect_value = 13.4 does not appear in its quote
- **fail** `tasks[0].results[200].effect:effect_value` number_not_in_quote: effect_value = -105.0 does not appear in its quote
- **fail** `tasks[0].results[200].effect:se` number_not_in_quote: se = 81.7 does not appear in its quote
- **fail** `tasks[0].results[201].stats:mean` number_not_in_quote: mean = 0.6 does not appear in its quote
- **fail** `tasks[0].results[202].effect:effect_value` number_not_in_quote: effect_value = 1.02 does not appear in its quote
- **fail** `tasks[0].results[204].effect:effect_value` number_not_in_quote: effect_value = 1.04 does not appear in its quote
- **fail** `tasks[0].results[205].effect:effect_value` number_not_in_quote: effect_value = 1.14 does not appear in its quote
- **fail** `tasks[0].results[207].effect:effect_value` number_not_in_quote: effect_value = 1.04 does not appear in its quote
- **fail** `tasks[0].results[209].effect:effect_value` number_not_in_quote: effect_value = -1.06 does not appear in its quote
- **fail** `tasks[0].results[210].stats:mean` number_not_in_quote: mean = 0.916 does not appear in its quote
- **fail** `tasks[0].results[211].effect:effect_value` number_not_in_quote: effect_value = 0.033 does not appear in its quote
- **fail** `tasks[0].results[212].effect:effect_value` number_not_in_quote: effect_value = 0.032 does not appear in its quote
- **fail** `tasks[0].results[213].effect:effect_value` number_not_in_quote: effect_value = 0.037 does not appear in its quote
- **fail** `tasks[0].results[214].effect:effect_value` number_not_in_quote: effect_value = 0.03 does not appear in its quote
- **fail** `tasks[0].results[216].effect:effect_value` number_not_in_quote: effect_value = 0.002 does not appear in its quote
- **fail** `tasks[0].results[218].effect:effect_value` number_not_in_quote: effect_value = -0.005 does not appear in its quote
- **fail** `tasks[0].results[223].stats:mean` number_not_in_quote: mean = 23.7 does not appear in its quote
- **fail** `tasks[0].results[225].effect:effect_value` number_not_in_quote: effect_value = 10.7 does not appear in its quote
- **fail** `tasks[0].results[226].effect:effect_value` number_not_in_quote: effect_value = 6.3 does not appear in its quote
- **fail** `tasks[0].results[227].effect:effect_value` number_not_in_quote: effect_value = 8.0 does not appear in its quote
- **fail** `tasks[0].results[229].stats:mean` number_not_in_quote: mean = 23.7 does not appear in its quote
- **fail** `tasks[0].results[229].effect:effect_value` number_not_in_quote: effect_value = 2.7 does not appear in its quote
- **fail** `tasks[0].results[233].effect:se` number_not_in_quote: se = 2.3 does not appear in its quote
- **fail** `tasks[0].results[235].stats:mean` number_not_in_quote: mean = 15.8 does not appear in its quote
- **fail** `tasks[0].results[235].effect:effect_value` number_not_in_quote: effect_value = 6.6 does not appear in its quote
- **fail** `tasks[0].results[235].effect:se` number_not_in_quote: se = 2.8 does not appear in its quote
- **fail** `tasks[0].results[236].effect:effect_value` number_not_in_quote: effect_value = 8.0 does not appear in its quote
- **fail** `tasks[0].results[238].stats:mean` number_not_in_quote: mean = 26.3 does not appear in its quote
- **fail** `tasks[0].results[238].effect:se` number_not_in_quote: se = 3.5 does not appear in its quote
- **fail** `tasks[0].results[239].stats:mean` number_not_in_quote: mean = 26.3 does not appear in its quote
- **fail** `tasks[0].results[241].stats:mean` number_not_in_quote: mean = 26.3 does not appear in its quote
- **fail** `tasks[0].results[241].effect:se` number_not_in_quote: se = 3.4 does not appear in its quote
- **fail** `tasks[0].results[242].stats:mean` number_not_in_quote: mean = 26.3 does not appear in its quote
- **fail** `tasks[0].results[242].effect:se` number_not_in_quote: se = 3.4 does not appear in its quote
- **fail** `tasks[0].results[244].effect:se` number_not_in_quote: se = 1.8 does not appear in its quote
- **fail** `tasks[0].results[245].stats:mean` number_not_in_quote: mean = 9.6 does not appear in its quote
- **fail** `tasks[0].results[263].stats:mean` number_not_in_quote: mean = 9.6 does not appear in its quote
- **fail** `tasks[0].results[264].stats:mean` number_not_in_quote: mean = 9.6 does not appear in its quote
- **fail** `tasks[0].results[264].effect:se` number_not_in_quote: se = 2.6 does not appear in its quote
- **fail** `tasks[0].results[275].stats:mean` number_not_in_quote: mean = 4.699 does not appear in its quote
- **fail** `tasks[0].results[285].stats:mean` number_not_in_quote: mean = 8.81 does not appear in its quote
- **fail** `tasks[0].results[286].effect:se` number_not_in_quote: se = 1.63 does not appear in its quote
- **fail** `tasks[0].results[287].effect:se` number_not_in_quote: se = 1.95 does not appear in its quote
- **fail** `tasks[0].results[288].effect:se` number_not_in_quote: se = 1.89 does not appear in its quote
- **fail** `tasks[0].results[289].effect:se` number_not_in_quote: se = 1.52 does not appear in its quote
- **fail** `tasks[0].results[294].effect:se` number_not_in_quote: se = 2.13 does not appear in its quote
- **fail** `tasks[0].results[324].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[143]` sign_disagrees: effect_value -0.39 has the opposite sign of mean difference 2.4
- **fail** `tasks[0].results[144]` sign_disagrees: effect_value 0.01 has the opposite sign of mean difference -0.13
- **fail** `tasks[0].results[177]` sign_disagrees: effect_value 0.48 has the opposite sign of mean difference -21.26
- **fail** `tasks[0].results[180]` sign_disagrees: effect_value 0.67 has the opposite sign of mean difference -4.26
- **fail** `estimates[E24_g]` source_cell_mismatch: effect 0.1 is not printed in the cited cell “0.62” (Table E.3, row “Originality”, column “Hedges g”)
- **fail** `estimates[E25_g]` source_cell_mismatch: effect 0.7 is not printed in the cited cell “0.62” (Table E.3, row “Originality”, column “Hedges g”)
- **fail** `estimates[E26_g]` source_cell_mismatch: effect 0.44 is not printed in the cited cell “0.62” (Table E.3, row “Originality”, column “Hedges g”)
- **fail** `estimates[E27_wy]` source_cell_mismatch: effect 0.364 is not printed in the cited cell “0.076” (Table 3, row “WY-adjusted p (5 dimensions)”, column “(1) Originality”)
- **fail** `estimates[E29_g]` source_cell_mismatch: effect 0.42 is not printed in the cited cell “1.16” (Table E.3, row “Appropriateness”, column “Hedges g”)
- **fail** `estimates[E30_g]` source_cell_mismatch: effect 0.89 is not printed in the cited cell “1.16” (Table E.3, row “Appropriateness”, column “Hedges g”)
- **fail** `estimates[E31_g]` source_cell_mismatch: effect 0.39 is not printed in the cited cell “1.16” (Table E.3, row “Appropriateness”, column “Hedges g”)
- **fail** `estimates[E32_wy]` source_cell_mismatch: effect 0.342 is not printed in the cited cell “0.008” (Table 3, row “WY-adjusted p (5 dimensions)”, column “(2) Appropriateness”)
- **fail** `estimates[E34_g]` source_cell_mismatch: effect 0.49 is not printed in the cited cell “1.17” (Table E.3, row “Elaboration”, column “Hedges g”)
- **fail** `estimates[E35_g]` source_cell_mismatch: effect 0.92 is not printed in the cited cell “1.17” (Table E.3, row “Elaboration”, column “Hedges g”)
- **fail** `estimates[E36_g]` source_cell_mismatch: effect 0.54 is not printed in the cited cell “1.17” (Table E.3, row “Elaboration”, column “Hedges g”)
- **fail** `estimates[E37_wy]` source_cell_mismatch: effect 0.369 is not printed in the cited cell “0.079” (Table 3, row “WY-adjusted p (5 dimensions)”, column “(3) Elaboration”)
- **fail** `estimates[E38_g]` source_cell_mismatch: effect 0.8 is not printed in the cited cell “0.62” (Table E.3, row “Originality”, column “Hedges g”)
- **fail** `estimates[E39_g]` source_cell_mismatch: effect 0.22 is not printed in the cited cell “0.62” (Table E.3, row “Originality”, column “Hedges g”)
- **fail** `estimates[E97_supp]` source_cell_mismatch: effect 8.0 is not printed in the cited cell “+3.4” (Table 6, row “holding request type fixed”, column “Entered near-verbatim”)
- **fail** `estimates[E99_rob1]` source_cell_mismatch: effect 4.0 is not printed in the cited cell “−3.2” (Table 6, row “holding request type fixed”, column “Shared in team chat”)
- **fail** `estimates[E100_rob5]` source_cell_mismatch: effect 2.3 is not printed in the cited cell “+3.7**” (Table G.2, row “C2 (S2) − C1 (S1), generation requests”, column “Raw Entered unshared”)
- **fail** `estimates[E100_rob6]` source_cell_mismatch: effect 6.7 is not printed in the cited cell “+4.5***” (Table G.2, row “C2 (S2) − C1 (S1)”, column “Raw Entered unshared”)
- **fail** `estimates[E100_rob8]` source_cell_mismatch: effect 2.0 is not printed in the cited cell “+3.7**” (Table G.2, row “C2 (S2) − C1 (S1), generation requests”, column “Raw Entered unshared”)
- **fail** `estimates[E100_rob9]` source_cell_mismatch: effect 6.5 is not printed in the cited cell “+4.5***” (Table G.2, row “C2 (S2) − C1 (S1)”, column “Raw Entered unshared”)
- **fail** `estimates[E100_rob10]` source_cell_mismatch: effect 3.5 is not printed in the cited cell “+3.8**” (Table G.2, row “C2 (S2) − C1 (S1)”, column “Type FE Entered unshared”)
- **fail** `estimates[E100_rob11]` source_cell_mismatch: effect 3.6 is not printed in the cited cell “+3.7**” (Table G.2, row “C2 (S2) − C1 (S1), generation requests”, column “Raw Entered unshared”)
- **fail** `estimates[E100_rob12]` source_cell_mismatch: effect 6.0 is not printed in the cited cell “+4.5***” (Table G.2, row “C2 (S2) − C1 (S1)”, column “Raw Entered unshared”)
- **fail** `estimates[E100_rob13]` source_cell_mismatch: effect 3.0 is not printed in the cited cell “+3.8**” (Table G.2, row “C2 (S2) − C1 (S1)”, column “Type FE Entered unshared”)
- **fail** `estimates[E100_rob14]` source_cell_mismatch: effect 2.7 is not printed in the cited cell “+3.7**” (Table G.2, row “C2 (S2) − C1 (S1), generation requests”, column “Raw Entered unshared”)
- **fail** `estimates[E100_rob15]` source_cell_mismatch: effect 6.2 is not printed in the cited cell “+4.5***” (Table G.2, row “C2 (S2) − C1 (S1)”, column “Raw Entered unshared”)
- **fail** `estimates[E100_rob16]` source_cell_mismatch: effect 3.6 is not printed in the cited cell “+3.8**” (Table G.2, row “C2 (S2) − C1 (S1)”, column “Type FE Entered unshared”)
- **fail** `estimates[E100_rob17]` source_cell_mismatch: effect 2.8 is not printed in the cited cell “+3.7**” (Table G.2, row “C2 (S2) − C1 (S1), generation requests”, column “Raw Entered unshared”)
- **fail** `estimates[E101_rob1]` source_cell_mismatch: effect -1.2 is not printed in the cited cell “+3.3**” (Table 6, row “holding request type fixed”, column “Entered without being shared”)
- **fail** `estimates[E101_rob4]` source_cell_mismatch: effect 3.5 is not printed in the cited cell “−5.1**” (Table G.2, row “C2 (S2) − C3 (S2)”, column “Raw Entered unshared”)
- **fail** `estimates[E101_rob5]` source_cell_mismatch: effect 4.8 is not printed in the cited cell “−4.9*” (Table G.2, row “C2 (S2) − C3 (S2)”, column “Type FE Entered unshared”)
- **fail** `estimates[E101_rob6]` source_cell_mismatch: effect 1.5 is not printed in the cited cell “−5.1**” (Table G.2, row “C2 (S2) − C3 (S2)”, column “Raw Entered unshared”)
- **fail** `estimates[E101_rob7]` source_cell_mismatch: effect 2.6 is not printed in the cited cell “−4.9*” (Table G.2, row “C2 (S2) − C3 (S2)”, column “Type FE Entered unshared”)
- **fail** `estimates[E101_rob8]` source_cell_mismatch: effect 3.7 is not printed in the cited cell “−5.1**” (Table G.2, row “C2 (S2) − C3 (S2)”, column “Raw Entered unshared”)
- **fail** `estimates[E101_rob11]` source_cell_mismatch: effect 6.0 is not printed in the cited cell “−4.9*” (Table G.2, row “C2 (S2) − C3 (S2)”, column “Type FE Entered unshared”)
- **fail** `estimates[E23_g]` duplicate_source_cell: 6 estimates cite the same cell (Table E.3, row 0, column 3): E23_g, E24_g, E25_g, E26_g, E38_g, E39_g
- **fail** `estimates[E28_g]` duplicate_source_cell: 4 estimates cite the same cell (Table E.3, row 4, column 3): E28_g, E29_g, E30_g, E31_g
- **fail** `estimates[E33_g]` duplicate_source_cell: 4 estimates cite the same cell (Table E.3, row 8, column 3): E33_g, E34_g, E35_g, E36_g
- **fail** `estimates[E94_supp]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 2, column 2): E94_supp, E95_supp
- **fail** `estimates[E96_supp]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 2, column 3): E96_supp, E97_supp
- **fail** `estimates[E98_rob1]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 2, column 4): E98_rob1, E99_rob1
- **fail** `estimates[E100_rob1]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 2, column 5): E100_rob1, E101_rob1
- **fail** `estimates[E95_supp]` se_differs_from_table: se 3.6 but the table prints “(2.7)”
- **fail** `estimates[E97_supp]` se_differs_from_table: se 2.9 but the table prints “(2.3)”
- **fail** `estimates[E99_rob1]` se_differs_from_table: se 3.4 but the table prints “(3.7)”
- **fail** `estimates[E101_rob1]` se_differs_from_table: se 2.6 but the table prints “(1.6)”
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 29 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 59 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` n_not_in_quote: n_obs = 59 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.154 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.168 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 59 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].effect:p_value` number_on_page_not_in_quote: p_value = 0.425 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 59 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:p_value` number_on_page_not_in_quote: p_value = 0.425 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.165 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.195 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` n_not_in_quote: n_obs = 59 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[12].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` n_not_in_quote: n_obs = 59 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.152 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.162 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 29 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` n_not_in_quote: n_obs = 58 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[16].effect:p_value` number_on_page_not_in_quote: p_value = 0.071 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 29 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` n_not_in_quote: n_obs = 58 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[17].effect:p_value` number_on_page_not_in_quote: p_value = 0.071 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.177 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.178 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 60 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 60 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.148 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 60 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:p_value` number_on_page_not_in_quote: p_value = 0.957 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` n_not_in_quote: n_obs = 60 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[28].effect:p_value` number_on_page_not_in_quote: p_value = 0.957 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.134 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].stats:n` number_on_page_not_in_quote: n = 29 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` n_not_in_quote: n_obs = 59 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[30].effect:p_value` number_on_page_not_in_quote: p_value = 0.297 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 29 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` n_not_in_quote: n_obs = 59 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[31].effect:p_value` number_on_page_not_in_quote: p_value = 0.297 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 5 of 5; outcomes 28 of 28
- estimands: 131 in both runs, 0 only here, 0 only in r2
- estimates: 264 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 36/40
- design cells over 0 runs and the primary: 58 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
