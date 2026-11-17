# Split extraction, a trial — Too Late to Prune: Generative AI, the Screen, and Team Creative Decisions (a2b5575a20df)

Four passes run 2026-11-18 00:51 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 625,747 input and 245,098 output tokens, about $4.19. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Product-design task | A 40-minute product-design task comprising divergent-search, convergent-selection, and final-review stages. | 148 three-person teams (444 participants) | p. 3 ✓ “We randomly assigned 148 three-person teams (444 participants) to five schedules of access to the same language model during a 40-minute product-design task with a 15-minute search stage, a 15-minute selection stage, and a 10-minute review stage.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No-AI control (C4) | No AI assistant during any stage. | Teams | 29 | p. 33 ✓ “No AI (C4) n = 29” | p. 14 ✓ “under the no-AI control (C4), never.” |
| T1 | T1 |  |  | Early-search access (C1) | AI assistant available during the 15-minute divergent-search stage (S1) only. | Teams | 30 | p. 33 ✓ “Early-search (C1) n = 30” | p. 14 ✓ “Under early-search access (C1), the assistant was available during S1 only” |
| T2 | T1 |  |  | Later-selection access (C2) | AI assistant available during the 15-minute convergent-selection stage (S2) only. | Teams | 30 | p. 33 ✓ “Later-selection (C2) n = 30” | p. 14 ✓ “under later-selection access (C2), during S2 only” |
| T3 | T1 |  |  | Full-process access (C3) | AI assistant available throughout the session. | Teams | 30 | p. 33 ✓ “Full-process (C3) n = 30” | p. 14 ✓ “under full-process access (C3), throughout the session” |
| T4 | T1 |  |  | Early-search + warning (C5) | AI assistant available during S1 only, with a warning against overreliance after every response. | Teams | 29 | p. 33 ✓ “Early-search + warning (C5) n = 29” | p. 14 ✓ “under early-search access with warning (C5), the assistant was available during S1 only, and every response was followed by a statement in bold italics” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Rated creativity | Points | up | performance | rating | productivity_quality | output | Graded by 4 blind expert raters on a 1-7 composite scale | p. 38 ✓ “The dependent variable is the calibrated creativity composite from four blind expert raters, averaged over the proposals in a team’s submission” |
| O2 | Rated originality | Points | up | performance | rating | productivity_quality | output | Graded by 4 blind expert raters on a 1-7 scale plus components | p. 39 ✓ “each dependent variable is the team mean of a rated dimension (1–7 scale; originality also includes the capped feature-count score and naming bonus).” |
| O3 | Rated appropriateness | Points | up | performance | rating | productivity_quality | output | Graded by 4 blind expert raters on a 1-7 scale | p. 39 ✓ “each dependent variable is the team mean of a rated dimension (1–7 scale; originality also includes the capped feature-count score and naming bonus).” |
| O4 | Rated elaboration | Points | up | performance | rating | productivity_quality | output | Graded by 4 blind expert raters on a 1-7 scale | p. 39 ✓ “each dependent variable is the team mean of a rated dimension (1–7 scale; originality also includes the capped feature-count score and naming bonus).” |
| O5 | Rated originality quality | Points | up | performance | rating | productivity_quality | output | Graded by 4 blind expert raters on a 1-7 scale | p. 39 ✓ “originality quality is the main component of originality” |
| O6 | Rated text quality | Points | up | performance | rating | productivity_quality | output | Graded by 4 blind expert raters on a 1-7 scale | p. 39 ✓ “text quality is rated separately and does not enter the composite.” |
| O7 | Pool at the gate (distinct ideas) All | Ideas | up | performance | output_count | productivity_time | worker | Counted from personal drafts | p. 40 ✓ “The pool at the gate is the set of distinct ideas in the members’ last personal drafts of the search stage, split at list markers and de-duplicated within team” |
| O8 | Pool at the gate (distinct ideas) Team's own | Ideas | up | performance | output_count | productivity_time | worker | Counted from personal drafts | p. 40 ✓ “an idea is AI-derived if it matches the team’s search-stage assistant output.” |
| O9 | Pool at the gate (distinct ideas) AI-derived | Ideas | up | performance | output_count | productivity_time | worker | Counted from personal drafts | p. 40 ✓ “an idea is AI-derived if it matches the team’s search-stage assistant output.” |
| O10 | Pool ideas in submission | Share | neutral | behaviour |  | other | output | Computed from text matching | p. 40 ✓ “Pool ideas in submission are pool ideas that reappear in the final submission.” |
| O11 | Proposals per submission | Proposals | up | performance | output_count | productivity_time | output | Counted by expert raters | p. 41 ✓ “Proposals per submission is the rater-coded number of distinct proposals” |
| O12 | Submission text from before the gate | Share | neutral | behaviour |  | other | output | Computed from text matching | p. 40 ✓ “Submission text from before the gate is the share of submission sentences that match the team’s search-stage drafts, chat or assistant output” |
| O13 | Submission length | Characters | neutral | performance | output_count | productivity_time | output | Character count | p. 41 ✓ “Submission length (chars)” |
| O14 | Characters per proposal | Characters | neutral | performance | other | productivity_time | output | Calculated length per item | p. 41 ✓ “characters per proposal is computed within team and then averaged” |
| O15 | Stage-1 chat volume | 1,000 characters | neutral | behaviour |  | other | worker | Character count of chat logs | p. 41 ✓ “Stage-1 chat (1,000 chars)” |
| O16 | Semantic dispersion | Distance | neutral | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Computed from TF-IDF cosine distance | p. 41 ✓ “semantic dispersion is the mean pairwise TF–IDF cosine distance among paragraph-level idea units of the submission.” |
| O17 | Share of queries to generating new options | Percentage | neutral | behaviour |  | adoption_usage | worker | Count of generation queries over total queries | p. 41 ✓ “later-selection teams devoted a team-average 29.1% of queries to generating new options against 11.0% for full-process teams” |
| O18 | Generation queries per team | Queries | neutral | behaviour |  | adoption_usage | worker | Count of queries coded as generation | p. 41 ✓ “and issued 4.07 versus 1.20 generation queries per team” |
| O19 | Share of idea units entered the submission | Percentage points | neutral | behaviour |  | adoption_usage | worker | Computed from text matching algorithm | p. 42 ✓ “A unit entered the submission if one of its sentences has a TF–IDF (character 2–3-gram) cosine similarity of at least 0.35 with a sentence of the team’s final submission” |
| O20 | Share of idea units entered near-verbatim | Percentage points | neutral | behaviour |  | adoption_usage | worker | Computed from text matching algorithm | p. 42 ✓ “near-verbatim if the similarity is at least 0.70” |
| O21 | Share of idea units shared in team chat | Percentage points | neutral | behaviour |  | adoption_usage | worker | Computed from text matching algorithm against chat logs | p. 42 ✓ “and shared if it reaches the same threshold with a team-chat message posted after the response arrived.” |
| O22 | Share of idea units entered without being shared | Percentage points | neutral | behaviour |  | adoption_usage | worker | Computed from tracing analysis | p. 42 ✗ “Entered without being shared” |
| O23 | AI panel score | Standard deviations | up | performance | rating | productivity_quality | output | Scored by 10 frontier language models | p. 44 ✓ “AI scores are standardized within model, averaged over models, and then re-standardized.” |
| O24 | AI minus human z-scores | Standard deviations | neutral | performance | rating | productivity_quality | output | Difference between AI and human standard scores | p. 44 ✓ “Column 4 is the difference between the AI and human z-scores, so it measures relative rather than absolute leniency.” |
| O25 | Best proposal score | Points | up | performance | rating | productivity_quality | output | Maximized rater composite score across proposals | p. 74 ✓ “For each rater, the creativity composite of a team’s proposals is averaged (column 1), maximized (column 2) or summed (column 3)” |
| O26 | Total score | Points | up | performance | rating | productivity_quality | output | Summed rater composite score across proposals | p. 74 ✓ “For each rater, the creativity composite of a team’s proposals is averaged (column 1), maximized (column 2) or summed (column 3)” |
| O27 | AI-derived share of submission sentences | Share | neutral | behaviour |  | adoption_usage | worker | Matched via sentence embeddings to assistant output | p. 86 ✗ “AI-derived share of submission sentences; of which never shared in chat; of which shared in chat” |
| O28 | AI-derived share of submission sentences never shared in chat | Share | neutral | behaviour |  | adoption_usage | worker | Matched via sentence embeddings to assistant output and chat logs | p. 86 ✗ “AI-derived share of submission sentences; of which never shared in chat; of which shared in chat” |
| O29 | AI-derived share of submission sentences shared in chat | Share | neutral | behaviour |  | adoption_usage | worker | Matched via sentence embeddings to assistant output and chat logs | p. 86 ✗ “AI-derived share of submission sentences; of which never shared in chat; of which shared in chat” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 7, Table E.1, Table E.2, Figure 2 | In T1, C1 versus C4 on Rated creativity, for full sample | p. 38 ✓ “Coefficients are differences from the no-AI control (C4).” |
| E2 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table E.1, Table E.2 | In T1, C2 versus C4 on Rated creativity, for full sample | p. 38 ✓ “Coefficients are differences from the no-AI control (C4).” |
| E3 | T1 | T3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 7, Table E.1, Table E.2, Figure 2 | In T1, C3 versus C4 on Rated creativity, for full sample | p. 38 ✓ “Coefficients are differences from the no-AI control (C4).” |
| E4 | T1 | T4 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table E.1, Table E.2 | In T1, C5 versus C4 on Rated creativity, for full sample | p. 38 ✓ “Coefficients are differences from the no-AI control (C4).” |
| E5 | T1 | T1 vs T2 | O1 | full sample |  | other |  | Table 2, Table 7, Table E.1, Table E.2, Figure 2 | In T1, C1 versus C2 on Rated creativity, for full sample | p. 38 ✓ “C1 − C2 (timing contrast)” |
| E6 | T1 | T3 vs T1 | O1 | full sample |  | dose |  | Table 2, Table E.1, Table E.2 | In T1, C3 versus C1 on Rated creativity, for full sample | p. 38 ✓ “C3 − C1; C3 − C1 (SE)” |
| E7 | T1 | T4 vs T1 | O1 | full sample |  | ai_variant |  | Table 2, Table E.1, Table E.2 | In T1, C5 versus C1 on Rated creativity, for full sample | p. 38 ✓ “C5 − C1; C5 − C1 (SE)” |
| E8 | T1 | T3 vs T4 | O1 | full sample |  | ai_vs_ai |  | Table E.1, Table E.2 | In T1, C3 versus C5 on Rated creativity, for full sample | p. 69 ✓ “Full-process vs. warning (C3–C5)” |
| E9 | T1 | T1 vs C | O1 | Industry-expert raters only |  | ai_vs_no_ai |  | Table 7 | In T1, C1 versus C4 on Rated creativity, for Industry-expert raters only | p. 43 ✓ “Industry-expert raters only (A, D)” |
| E10 | T1 | T1 vs T2 | O1 | Industry-expert raters only |  | other |  | Table 7 | In T1, C1 versus C2 on Rated creativity, for Industry-expert raters only | p. 43 ✓ “Industry-expert raters only (A, D)” |
| E11 | T1 | T3 vs C | O1 | Industry-expert raters only |  | ai_vs_no_ai |  | Table 7 | In T1, C3 versus C4 on Rated creativity, for Industry-expert raters only | p. 43 ✓ “Industry-expert raters only (A, D)” |
| E12 | T1 | T1 vs C | O1 | Doctoral raters only |  | ai_vs_no_ai |  | Table 7 | In T1, C1 versus C4 on Rated creativity, for Doctoral raters only | p. 43 ✓ “Doctoral raters only (B, C)” |
| E13 | T1 | T1 vs T2 | O1 | Doctoral raters only |  | other |  | Table 7 | In T1, C1 versus C2 on Rated creativity, for Doctoral raters only | p. 43 ✓ “Doctoral raters only (B, C)” |
| E14 | T1 | T3 vs C | O1 | Doctoral raters only |  | ai_vs_no_ai |  | Table 7 | In T1, C3 versus C4 on Rated creativity, for Doctoral raters only | p. 43 ✓ “Doctoral raters only (B, C)” |
| E15 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C1 versus C4 on Rated originality, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E16 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C2 versus C4 on Rated originality, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E17 | T1 | T3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C3 versus C4 on Rated originality, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E18 | T1 | T4 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C5 versus C4 on Rated originality, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E19 | T1 | T1 vs T2 | O2 | full sample |  | other |  | Table 3 | In T1, C1 versus C2 on Rated originality, for full sample | p. 39 ✓ “C1 − C2; C1 − C2 (SE)” |
| E20 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C1 versus C4 on Rated appropriateness, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E21 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C2 versus C4 on Rated appropriateness, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E22 | T1 | T3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C3 versus C4 on Rated appropriateness, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E23 | T1 | T4 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C5 versus C4 on Rated appropriateness, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E24 | T1 | T1 vs T2 | O3 | full sample |  | other |  | Table 3 | In T1, C1 versus C2 on Rated appropriateness, for full sample | p. 39 ✓ “C1 − C2; C1 − C2 (SE)” |
| E25 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 5, Table E.3 | In T1, C1 versus C4 on Rated elaboration, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E26 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 5, Table E.3 | In T1, C2 versus C4 on Rated elaboration, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E27 | T1 | T3 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 5, Table E.3 | In T1, C3 versus C4 on Rated elaboration, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E28 | T1 | T4 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 5, Table E.3 | In T1, C5 versus C4 on Rated elaboration, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E29 | T1 | T1 vs T2 | O4 | full sample |  | other |  | Table 3, Table 5 | In T1, C1 versus C2 on Rated elaboration, for full sample | p. 39 ✓ “C1 − C2; C1 − C2 (SE)” |
| E30 | T1 | T2 vs T3 | O4 | full sample |  | dose |  | Table 5 | In T1, C2 versus C3 on Rated elaboration, for full sample | p. 41 ✓ “C2 − C3; C2 − C3 (SE)” |
| E31 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C1 versus C4 on Rated originality quality, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E32 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C2 versus C4 on Rated originality quality, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E33 | T1 | T3 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C3 versus C4 on Rated originality quality, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E34 | T1 | T4 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C5 versus C4 on Rated originality quality, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E35 | T1 | T1 vs T2 | O5 | full sample |  | other |  | Table 3 | In T1, C1 versus C2 on Rated originality quality, for full sample | p. 39 ✓ “C1 − C2; C1 − C2 (SE)” |
| E36 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C1 versus C4 on Rated text quality, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E37 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C2 versus C4 on Rated text quality, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E38 | T1 | T3 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C3 versus C4 on Rated text quality, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E39 | T1 | T4 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table E.3 | In T1, C5 versus C4 on Rated text quality, for full sample | p. 71 ✓ “OLS of each team-level dimension score on condition indicators and task fixed effects” |
| E40 | T1 | T1 vs T2 | O6 | full sample |  | other |  | Table 3 | In T1, C1 versus C2 on Rated text quality, for full sample | p. 39 ✓ “C1 − C2; C1 − C2 (SE)” |
| E41 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 4, Table F.1 | In T1, C1 versus C4 on Pool at the gate (distinct ideas) All, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E42 | T1 | T1 vs T2 | O7 | full sample |  | other |  | Table 4, Table F.1 | In T1, C1 versus C2 on Pool at the gate (distinct ideas) All, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E43 | T1 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 4, Table F.1 | In T1, C2 versus C4 on Pool at the gate (distinct ideas) All, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E44 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 4 | In T1, C1 versus C4 on Pool at the gate (distinct ideas) Team's own, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E45 | T1 | T1 vs T2 | O8 | full sample |  | other |  | Table 4 | In T1, C1 versus C2 on Pool at the gate (distinct ideas) Team's own, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E46 | T1 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 4 | In T1, C2 versus C4 on Pool at the gate (distinct ideas) Team's own, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E47 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 4 | In T1, C1 versus C4 on Pool at the gate (distinct ideas) AI-derived, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E48 | T1 | T1 vs T2 | O9 | full sample |  | other |  | Table 4 | In T1, C1 versus C2 on Pool at the gate (distinct ideas) AI-derived, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E49 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 4 | In T1, C1 versus C4 on Pool ideas in submission, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E50 | T1 | T1 vs T2 | O10 | full sample |  | other |  | Table 4 | In T1, C1 versus C2 on Pool ideas in submission, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E51 | T1 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 4 | In T1, C2 versus C4 on Pool ideas in submission, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E52 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5, Table E.6 | In T1, C1 versus C4 on Proposals per submission, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E53 | T1 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5, Table E.6 | In T1, C2 versus C4 on Proposals per submission, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E54 | T1 | T3 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 5, Table E.6 | In T1, C3 versus C4 on Proposals per submission, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E55 | T1 | T4 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 5, Table E.6 | In T1, C5 versus C4 on Proposals per submission, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E56 | T1 | T1 vs T2 | O11 | full sample |  | other |  | Table 4, Table 5, Table E.6 | In T1, C1 versus C2 on Proposals per submission, for full sample | p. 41 ✓ “C1 − C2; C1 − C2 (SE)” |
| E57 | T1 | T2 vs T3 | O11 | full sample |  | dose |  | Table 5 | In T1, C2 versus C3 on Proposals per submission, for full sample | p. 41 ✓ “C2 − C3; C2 − C3 (SE)” |
| E58 | T1 | T3 vs T1 | O11 | full sample |  | dose |  | Table E.6 | In T1, C3 versus C1 on Proposals per submission, for full sample | p. 74 ✓ “C3 − C1; C3 − C1 (SE)” |
| E59 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 4, Table F.1 | In T1, C1 versus C4 on Submission text from before the gate, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E60 | T1 | T1 vs T2 | O12 | full sample |  | other |  | Table 4, Table F.1 | In T1, C1 versus C2 on Submission text from before the gate, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E61 | T1 | T2 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 4, Table F.1 | In T1, C2 versus C4 on Submission text from before the gate, for full sample | p. 40 ✓ “Differences (Welch tests;p in parentheses)” |
| E62 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C1 versus C4 on Submission length, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E63 | T1 | T2 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C2 versus C4 on Submission length, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E64 | T1 | T3 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C3 versus C4 on Submission length, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E65 | T1 | T4 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C5 versus C4 on Submission length, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E66 | T1 | T1 vs T2 | O13 | full sample |  | other |  | Table 5 | In T1, C1 versus C2 on Submission length, for full sample | p. 41 ✓ “C1 − C2; C1 − C2 (SE)” |
| E67 | T1 | T2 vs T3 | O13 | full sample |  | dose |  | Table 5 | In T1, C2 versus C3 on Submission length, for full sample | p. 41 ✓ “C2 − C3; C2 − C3 (SE)” |
| E68 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C1 versus C4 on Characters per proposal, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E69 | T1 | T2 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C2 versus C4 on Characters per proposal, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E70 | T1 | T3 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C3 versus C4 on Characters per proposal, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E71 | T1 | T4 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C5 versus C4 on Characters per proposal, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E72 | T1 | T1 vs T2 | O14 | full sample |  | other |  | Table 5 | In T1, C1 versus C2 on Characters per proposal, for full sample | p. 41 ✓ “C1 − C2; C1 − C2 (SE)” |
| E73 | T1 | T2 vs T3 | O14 | full sample |  | dose |  | Table 5 | In T1, C2 versus C3 on Characters per proposal, for full sample | p. 41 ✓ “C2 − C3; C2 − C3 (SE)” |
| E74 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C1 versus C4 on Stage-1 chat volume, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E75 | T1 | T2 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C2 versus C4 on Stage-1 chat volume, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E76 | T1 | T3 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C3 versus C4 on Stage-1 chat volume, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E77 | T1 | T4 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C5 versus C4 on Stage-1 chat volume, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E78 | T1 | T1 vs T2 | O15 | full sample |  | other |  | Table 5 | In T1, C1 versus C2 on Stage-1 chat volume, for full sample | p. 41 ✓ “C1 − C2; C1 − C2 (SE)” |
| E79 | T1 | T2 vs T3 | O15 | full sample |  | dose |  | Table 5 | In T1, C2 versus C3 on Stage-1 chat volume, for full sample | p. 41 ✓ “C2 − C3; C2 − C3 (SE)” |
| E80 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C1 versus C4 on Semantic dispersion, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E81 | T1 | T2 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C2 versus C4 on Semantic dispersion, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E82 | T1 | T3 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C3 versus C4 on Semantic dispersion, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E83 | T1 | T4 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, C5 versus C4 on Semantic dispersion, for full sample | p. 41 ✓ “OLS with task fixed effects and HC3 standard errors” |
| E84 | T1 | T1 vs T2 | O16 | full sample |  | other |  | Table 5 | In T1, C1 versus C2 on Semantic dispersion, for full sample | p. 41 ✓ “C1 − C2; C1 − C2 (SE)” |
| E85 | T1 | T2 vs T3 | O16 | full sample |  | dose |  | Table 5 | In T1, C2 versus C3 on Semantic dispersion, for full sample | p. 41 ✓ “C2 − C3; C2 − C3 (SE)” |
| E86 | T1 | T2 vs T3 | O17 | full sample |  | dose |  | Table 5 | In T1, C2 versus C3 on Share of queries to generating new options, for full sample | p. 41 ✓ “later-selection teams devoted a team-average 29.1% of queries to generating new options against 11.0% for full-process teams” |
| E87 | T1 | T2 vs T3 | O18 | full sample |  | dose |  | Table 5 | In T1, C2 versus C3 on Generation queries per team, for full sample | p. 41 ✓ “and issued 4.07 versus 1.20 generation queries per team” |
| E88 | T1 | T2 vs T1 | O19 | full sample |  | other |  | Table 6, Table G.2 | In T1, C2 versus C1 on Share of idea units entered the submission, for full sample | p. 42 ✓ “Late vs. early options: C2 (S2) − C1 (S1)” |
| E89 | T1 | T2 vs T3 | O19 | full sample |  | dose |  | Table 6, Table G.2 | In T1, C2 versus C3 on Share of idea units entered the submission, for full sample | p. 42 ✓ “Same window: C2 (S2) − C3 (S2)” |
| E90 | T1 | T2 vs T1 | O20 | full sample |  | other |  | Table 6, Table G.2 | In T1, C2 versus C1 on Share of idea units entered near-verbatim, for full sample | p. 42 ✓ “Late vs. early options: C2 (S2) − C1 (S1)” |
| E91 | T1 | T2 vs T3 | O20 | full sample |  | dose |  | Table 6, Table G.2 | In T1, C2 versus C3 on Share of idea units entered near-verbatim, for full sample | p. 42 ✓ “Same window: C2 (S2) − C3 (S2)” |
| E92 | T1 | T2 vs T1 | O21 | full sample |  | other |  | Table 6, Table G.2 | In T1, C2 versus C1 on Share of idea units shared in team chat, for full sample | p. 42 ✓ “Late vs. early options: C2 (S2) − C1 (S1)” |
| E93 | T1 | T2 vs T3 | O21 | full sample |  | dose |  | Table 6, Table G.2 | In T1, C2 versus C3 on Share of idea units shared in team chat, for full sample | p. 42 ✓ “Same window: C2 (S2) − C3 (S2)” |
| E94 | T1 | T2 vs T1 | O22 | full sample |  | other |  | Table 6, Table G.2 | In T1, C2 versus C1 on Share of idea units entered without being shared, for full sample | p. 42 ✓ “Late vs. early options: C2 (S2) − C1 (S1)” |
| E95 | T1 | T2 vs T3 | O22 | full sample |  | dose |  | Table 6, Table G.2 | In T1, C2 versus C3 on Share of idea units entered without being shared, for full sample | p. 42 ✓ “Same window: C2 (S2) − C3 (S2)” |
| E96 | T1 | T1 vs C | O23 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C1 versus C4 on AI panel score, for full sample | p. 44 ✓ “Condition effects by evaluator (standardized team scores)” |
| E97 | T1 | T2 vs C | O23 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C2 versus C4 on AI panel score, for full sample | p. 44 ✓ “Condition effects by evaluator (standardized team scores)” |
| E98 | T1 | T3 vs C | O23 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C3 versus C4 on AI panel score, for full sample | p. 44 ✓ “Condition effects by evaluator (standardized team scores)” |
| E99 | T1 | T4 vs C | O23 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C5 versus C4 on AI panel score, for full sample | p. 44 ✓ “Condition effects by evaluator (standardized team scores)” |
| E100 | T1 | T1 vs T2 | O23 | full sample |  | other |  | Table 8 | In T1, C1 versus C2 on AI panel score, for full sample | p. 44 ✓ “C1 − C2; C1 − C2 (SE)” |
| E101 | T1 | T1 vs C | O24 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C1 versus C4 on AI minus human z-scores, for full sample | p. 44 ✓ “Condition effects by evaluator (standardized team scores)” |
| E102 | T1 | T2 vs C | O24 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C2 versus C4 on AI minus human z-scores, for full sample | p. 44 ✓ “Condition effects by evaluator (standardized team scores)” |
| E103 | T1 | T3 vs C | O24 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C3 versus C4 on AI minus human z-scores, for full sample | p. 44 ✓ “Condition effects by evaluator (standardized team scores)” |
| E104 | T1 | T4 vs C | O24 | full sample |  | ai_vs_no_ai |  | Table 8 | In T1, C5 versus C4 on AI minus human z-scores, for full sample | p. 44 ✓ “Condition effects by evaluator (standardized team scores)” |
| E105 | T1 | T1 vs T2 | O24 | full sample |  | other |  | Table 8 | In T1, C1 versus C2 on AI minus human z-scores, for full sample | p. 44 ✓ “C1 − C2; C1 − C2 (SE)” |
| E106 | T1 | T1 vs C | O25 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C1 versus C4 on Best proposal score, for full sample | p. 74 ✓ “OLS with task fixed effects and HC3 standard errors.” |
| E107 | T1 | T2 vs C | O25 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C2 versus C4 on Best proposal score, for full sample | p. 74 ✓ “OLS with task fixed effects and HC3 standard errors.” |
| E108 | T1 | T3 vs C | O25 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C3 versus C4 on Best proposal score, for full sample | p. 74 ✓ “OLS with task fixed effects and HC3 standard errors.” |
| E109 | T1 | T4 vs C | O25 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C5 versus C4 on Best proposal score, for full sample | p. 74 ✓ “OLS with task fixed effects and HC3 standard errors.” |
| E110 | T1 | T1 vs T2 | O25 | full sample |  | other |  | Table E.6 | In T1, C1 versus C2 on Best proposal score, for full sample | p. 74 ✓ “C1 − C2; C1 − C2 (SE)” |
| E111 | T1 | T3 vs T1 | O25 | full sample |  | dose |  | Table E.6 | In T1, C3 versus C1 on Best proposal score, for full sample | p. 74 ✓ “C3 − C1; C3 − C1 (SE)” |
| E112 | T1 | T1 vs C | O26 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C1 versus C4 on Total score, for full sample | p. 74 ✓ “OLS with task fixed effects and HC3 standard errors.” |
| E113 | T1 | T2 vs C | O26 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C2 versus C4 on Total score, for full sample | p. 74 ✓ “OLS with task fixed effects and HC3 standard errors.” |
| E114 | T1 | T3 vs C | O26 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C3 versus C4 on Total score, for full sample | p. 74 ✓ “OLS with task fixed effects and HC3 standard errors.” |
| E115 | T1 | T4 vs C | O26 | full sample |  | ai_vs_no_ai |  | Table E.6 | In T1, C5 versus C4 on Total score, for full sample | p. 74 ✓ “OLS with task fixed effects and HC3 standard errors.” |
| E116 | T1 | T1 vs T2 | O26 | full sample |  | other |  | Table E.6 | In T1, C1 versus C2 on Total score, for full sample | p. 74 ✓ “C1 − C2; C1 − C2 (SE)” |
| E117 | T1 | T3 vs T1 | O26 | full sample |  | dose |  | Table E.6 | In T1, C3 versus C1 on Total score, for full sample | p. 74 ✓ “C3 − C1; C3 − C1 (SE)” |
| E118 | T1 | T2 vs T1 | O27 | full sample |  | other |  | Table G.4 | In T1, C2 versus C1 on AI-derived share of submission sentences, for full sample | p. 86 ✓ “Content shares (team means; Welch tests)” |
| E119 | T1 | T2 vs T3 | O27 | full sample |  | dose |  | Table G.4 | In T1, C2 versus C3 on AI-derived share of submission sentences, for full sample | p. 86 ✓ “Content shares (team means; Welch tests)” |
| E120 | T1 | T1 vs C | O27 | full sample |  | ai_vs_no_ai |  | Table G.4 | In T1, C1 versus C4 on AI-derived share of submission sentences, for full sample | p. 86 ✓ “Content shares (team means; Welch tests)” |
| E121 | T1 | T4 vs T1 | O27 | full sample |  | ai_variant |  | Table G.4 | In T1, C5 versus C1 on AI-derived share of submission sentences, for full sample | p. 86 ✓ “Content shares (team means; Welch tests)” |
| E122 | T1 | T2 vs T1 | O28 | full sample |  | other |  | Table G.4 | In T1, C2 versus C1 on AI-derived share of submission sentences never shared in chat, for full sample | p. 86 ✓ “Content shares (team means; Welch tests)” |
| E123 | T1 | T2 vs T3 | O28 | full sample |  | dose |  | Table G.4 | In T1, C2 versus C3 on AI-derived share of submission sentences never shared in chat, for full sample | p. 86 ✓ “Content shares (team means; Welch tests)” |
| E124 | T1 | T1 vs C | O28 | full sample |  | ai_vs_no_ai |  | Table G.4 | In T1, C1 versus C4 on AI-derived share of submission sentences never shared in chat, for full sample | p. 86 ✓ “Content shares (team means; Welch tests)” |
| E125 | T1 | T4 vs T1 | O28 | full sample |  | ai_variant |  | Table G.4 | In T1, C5 versus C1 on AI-derived share of submission sentences never shared in chat, for full sample | p. 86 ✓ “Content shares (team means; Welch tests)” |
| E126 | T1 | T2 vs T1 | O29 | full sample |  | other |  | Table G.4 | In T1, C2 versus C1 on AI-derived share of submission sentences shared in chat, for full sample | p. 86 ✓ “Content shares (team means; Welch tests)” |
| E127 | T1 | T2 vs T3 | O29 | full sample |  | dose |  | Table G.4 | In T1, C2 versus C3 on AI-derived share of submission sentences shared in chat, for full sample | p. 86 ✓ “Content shares (team means; Welch tests)” |
| E128 | T1 | T1 vs C | O29 | full sample |  | ai_vs_no_ai |  | Table G.4 | In T1, C1 versus C4 on AI-derived share of submission sentences shared in chat, for full sample | p. 86 ✓ “Content shares (team means; Welch tests)” |
| E129 | T1 | T4 vs T1 | O29 | full sample |  | ai_variant |  | Table G.4 | In T1, C5 versus C1 on AI-derived share of submission sentences shared in chat, for full sample | p. 86 ✓ “Content shares (team means; Welch tests)” |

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
- p. 16 ✓ “ten pretreatment covariates differs across conditions (p ≥ 0.114), and an omnibus permutation test across all five conditions yields p = 0.66” — Pretreatment covariate balance.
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
- p. 18 ✓ “Relative to the control, early-search access raised rated creativity by 0.486 points ( g = 0.83, p = 0.002), which supports Hypothesis 1, and continuous access raised it 18” — Creativity effect sizes against control.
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
- p. 21 ✓ “Sentence-embedding similarity, which recognizes paraphrase, yields the same pattern (7% compared with 23% without AI and 36% under full-process access), so the low share does not reflect the assistant rewording pre-gate ideas (Online Appendix F” — Sentence-embedding survival analysis shares.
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
- p. 24 ✓ “increase of 73% over the control mean of 2.10 and twice the increase under early-search access (0.74, p = 0.081” — Percentage increase in proposal numbers.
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
- p. 26 ✓ “and continuous access relative to the control survive every adjustment, including Westfall–Young (p = 0.012 for both” — Multiplicity adjusted p values for effects.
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

### E1 — In T1, C1 versus C4 on Rated creativity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_T2_1 | main | Table 2, col (1), row Early-search access (C1) | OLS, no covariates |  | 4.392 |  |  |  |  | 148 | 0.486*** | 0.486 | mean_difference | Points | 0.154 |  |  | *** |  | team | p. 38 ✓ “Early-search access (C1) \| 0.486***” | p. 18 ✓ “Relative to the control, early-search access raised rated creativity by 0.486 points” |
| E1_T2_2 | supporting | Table 2, col (2), row Early-search access (C1) | OLS, task FE |  | 4.392 |  |  |  |  | 148 | 0.486*** | 0.486 | mean_difference | Points | 0.147 |  |  | *** |  | team | p. 38 ✓ “Early-search access (C1) \| 0.486***” |  |
| E1_T2_3 | supporting | Table 2, col (3), row Early-search access (C1) | OLS, task FE + team covariates |  | 4.392 |  |  |  |  | 148 | 0.441*** | 0.441 | mean_difference | Points | 0.168 |  |  | *** |  | team | p. 38 ✓ “Early-search access (C1) 0 .486∗∗∗ 0.486” |  |
| E1_T2_4 | supporting | Table 2, col (4), row Early-search access (C1) | Rater x team, rater + task FE |  |  |  |  |  |  | 592 | 0.486*** | 0.486 | mean_difference | Points | 0.141 |  |  | *** |  | team | p. 38 ✓ “Early-search access (C1) \| 0.486***” |  |
| E1_T2_5 | robustness | Table 2, col (5), row Early-search access (C1) | Proposal level (proposal-weighted) |  |  |  |  |  |  | 1573 | 0.488*** | 0.488 | mean_difference | Points | 0.163 |  |  | *** |  | team | p. 38 ✓ “Early-search access (C1) 0 .486∗∗∗ 0.486” |  |
| E1_T7_1 | robustness | Table 7, col Early-search vs. no AI (C1–C4), row Welch t-test, calibrated score | Welch t-test, calibrated score |  |  |  |  |  |  |  | 0.486 | 0.486 | mean_difference | Points |  | [0.182, 0.79] |  |  |  |  | p. 43 ✓ “Welch t-test, calibrated score \| 0.486 [0.182, 0.790]” |  |
| E1_T7_2 | robustness | Table 7, col Early-search vs. no AI (C1–C4), row Excl. 8 teams with off-schedule stages | Excl. 8 teams with off-schedule stages |  |  |  |  |  |  |  | 0.473 | 0.473 | mean_difference | Points |  | [0.155, 0.792] |  |  |  |  | p. 43 ✓ “Excl. 8 teams with off-schedule stages \| 0.473 [0.155, 0.792]” |  |
| E1_TE1 | robustness | Table E.1, col Difference (points), row Early-search vs. no AI (C1–C4) | Welch t-test |  |  |  |  |  |  | 148 | 0.486 | 0.486 | mean_difference | Points |  |  | 0.002 |  |  |  | p. 69 ✓ “Early-search vs. no AI (C1–C4) \| 0.486” |  |
| E1_TE2 | robustness | Table E.2, col Difference [95% CI], row Early-search vs. no AI (C1–C4) | Welch t-test | 29 | 4.39 | 0.64 | 30 | 4.88 | 0.52 |  | 0.486 | 0.486 | mean_difference | Points |  | [0.182, 0.79] | 0.002 |  |  |  | p. 70 ✓ “Early-search vs. no AI (C1–C4) \| 30/29 \| 4.88 (0.52) \| 4.39 (0.64) \| 0.486 [0.182, 0.790]” |  |
| E1_F2 | robustness | Figure 2 | Standardized difference |  | 4.39 |  |  | 4.88 |  | 148 | 0.83 | 0.83 | standardized_difference | Standard deviations |  |  | 0.002 |  |  |  | p. 34 ✓ “g = 0.83, p = 0.002” |  |

*Why E1_T2_1 is the main estimate:* First column of the main-text table.

### E2 — In T1, C2 versus C4 on Rated creativity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_T2_1 | main | Table 2, col (1), row Later-selection access (C2) | OLS, no covariates |  | 4.392 |  |  |  |  | 148 | 0.130 | 0.13 | mean_difference | Points | 0.165 |  |  |  |  | team | p. 38 ✓ “Later-selection access (C2) \| 0.130” | p. 19 ✓ “Later-selection access... produced a gain of 0.130 points that is statistically indistinguishable from zero” |
| E2_T2_2 | supporting | Table 2, col (2), row Later-selection access (C2) | OLS, task FE |  | 4.392 |  |  |  |  | 148 | 0.124 | 0.124 | mean_difference | Points | 0.165 |  |  |  |  | team | p. 38 ✓ “Later-selection access (C2) \| 0.124” |  |
| E2_T2_3 | supporting | Table 2, col (3), row Later-selection access (C2) | OLS, task FE + team covariates |  | 4.392 |  |  |  |  | 148 | 0.073 | 0.073 | mean_difference | Points | 0.195 |  |  |  |  | team | p. 38 ✓ “Later-selection access (C2) 0 .130” |  |
| E2_TE2 | robustness | Table E.2, col Difference [95% CI], row Later-selection vs. no AI (C2–C4) | Welch t-test | 29 | 4.39 | 0.64 | 30 | 4.52 | 0.61 |  | 0.130 | 0.13 | mean_difference | Points |  | [-0.194, 0.455] | 0.425 |  |  |  | p. 70 ✓ “Later-selection vs. no AI (C2–C4) \| 30/29 \| 4.52 (0.61) \| 4.39 (0.64) \| 0.130 [ −0.194, 0.455]” |  |

*Why E2_T2_1 is the main estimate:* First column of the main-text table.

### E3 — In T1, C3 versus C4 on Rated creativity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_T2_1 | main | Table 2, col (1), row Full-process access (C3) | OLS, no covariates |  | 4.392 |  |  |  |  | 148 | 0.479*** | 0.479 | mean_difference | Points | 0.152 |  |  | *** |  | team | p. 38 ✓ “Full-process access (C3) \| 0.479***” | p. 18 ✓ “continuous access raised it” |
| E3_T2_2 | supporting | Table 2, col (2), row Full-process access (C3) | OLS, task FE |  | 4.392 |  |  |  |  | 148 | 0.473*** | 0.473 | mean_difference | Points | 0.148 |  |  | *** |  | team | p. 38 ✓ “Full-process access (C3) \| 0.473***” |  |
| E3_T2_3 | supporting | Table 2, col (3), row Full-process access (C3) | OLS, task FE + team covariates |  | 4.392 |  |  |  |  | 148 | 0.523*** | 0.523 | mean_difference | Points | 0.162 |  |  | *** |  | team | p. 38 ✓ “Full-process access (C3) 0 .479∗∗∗ 0.473” |  |
| E3_TE2 | robustness | Table E.2, col Difference [95% CI], row Full-process vs. no AI (C3–C4) | Welch t-test | 29 | 4.39 | 0.64 | 30 | 4.87 | 0.5 |  | 0.479 | 0.479 | mean_difference | Points |  | [0.179, 0.779] | 0.002 |  |  |  | p. 70 ✓ “Full-process vs. no AI (C3–C4) \| 30/29 \| 4.87 (0.50) \| 4.39 (0.64) \| 0.479 [0.179, 0.779]” |  |

*Why E3_T2_1 is the main estimate:* First column of the main-text table.

### E4 — In T1, C5 versus C4 on Rated creativity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_T2_1 | main | Table 2, col (1), row Early-search + warning (C5) | OLS, no covariates |  | 4.392 |  |  |  |  | 148 | 0.319* | 0.319 | mean_difference | Points | 0.177 |  |  | * |  | team | p. 38 ✓ “Early-search + warning (C5) \| 0.319*” |  |
| E4_TE2 | robustness | Table E.2, col Difference [95% CI], row Warning vs. no AI (C5–C4) | Welch t-test | 29 | 4.39 | 0.64 | 29 | 4.71 | 0.68 |  | 0.319 | 0.319 | mean_difference | Points |  | [-0.028, 0.667] | 0.071 |  |  |  | p. 70 ✓ “Warning vs. no AI (C5–C4) \| 29/29 \| 4.71 (0.68) \| 4.39 (0.64) \| 0.319 [ −0.028, 0.667]” |  |

*Why E4_T2_1 is the main estimate:* First column of the main-text table.

### E5 — In T1, C1 versus C2 on Rated creativity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_T2_1 | main | Table 2, col (1), row C1 − C2 (timing contrast) | OLS, no covariates |  |  |  |  |  |  | 148 | 0.356** | 0.356 | mean_difference | Points | 0.148 |  |  | ** |  | team | p. 38 ✓ “C1 − C2 (timing contrast) \| 0.356**” | p. 18 ✓ “The timing contrast is 0.356 points” |
| E5_T2_2 | supporting | Table 2, col (2), row C1 − C2 (timing contrast) | OLS, task FE |  |  |  |  |  |  | 148 | 0.361** | 0.361 | mean_difference | Points | 0.153 |  |  | ** |  | team | p. 38 ✓ “C1 − C2 (timing contrast) 0 .356∗∗ 0.361” |  |
| E5_TE2 | robustness | Table E.2, col Difference [95% CI], row Early-search vs. later-selection (C1–C2) | Welch t-test | 30 | 4.52 | 0.61 | 30 | 4.88 | 0.52 |  | 0.356 | 0.356 | mean_difference | Points |  | [0.064, 0.648] | 0.018 |  |  |  | p. 70 ✓ “Early-search vs. later-selection (C1–C2) \| 30/30 \| 4.88 (0.52) \| 4.52 (0.61) \| 0.356 [0.064, 0.648]” |  |

*Why E5_T2_1 is the main estimate:* First column of the main-text table.

### E6 — In T1, C3 versus C1 on Rated creativity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_T2_1 | main | Table 2, col (1), row C3 − C1 | OLS, no covariates |  |  |  |  |  |  | 148 | -0.007 | -0.007 | mean_difference | Points | 0.134 |  |  |  |  | team | p. 38 ✓ “C3 − C1 \| −0.007” | p. 19 ✓ “Continuous access performed as well as early-search access, and no better (difference −0.007” |
| E6_TE2 | robustness | Table E.2, col Difference [95% CI], row Full-process vs. early-search (C3–C1) | Welch t-test | 30 | 4.88 | 0.52 | 30 | 4.87 | 0.5 |  | -0.007 | -0.007 | mean_difference | Points |  | [-0.272, 0.257] | 0.957 |  |  |  | p. 70 ✓ “Full-process vs. early-search (C3–C1) \| 30/30 \| 4.87 (0.50) \| 4.88 (0.52) \| −0.007 [−0.272, 0.257]” |  |

*Why E6_T2_1 is the main estimate:* First column of the main-text table.

### E7 — In T1, C5 versus C1 on Rated creativity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_T2_1 | main | Table 2, col (1), row C5 − C1 | OLS, no covariates |  |  |  |  |  |  | 148 | -0.167 | -0.167 | mean_difference | Points | 0.161 |  |  |  |  | team | p. 38 ✓ “C5 − C1 \| −0.167” |  |
| E7_TE2 | robustness | Table E.2, col Difference [95% CI], row Warning vs. early-search (C5–C1) | Welch t-test | 30 | 4.88 | 0.52 | 29 | 4.71 | 0.68 |  | -0.167 | -0.167 | mean_difference | Points |  | [-0.485, 0.151] | 0.297 |  |  |  | p. 70 ✓ “Warning vs. early-search (C5–C1) \| 29/30 \| 4.71 (0.68) \| 4.88 (0.52) \| −0.167 [−0.485, 0.151]” |  |

*Why E7_T2_1 is the main estimate:* First column of the main-text table.

### E8 — In T1, C3 versus C5 on Rated creativity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_TE2 | main | Table E.2, col Difference [95% CI], row Full-process vs. warning (C3–C5) | Welch t-test | 29 | 4.71 | 0.68 | 30 | 4.87 | 0.5 |  | 0.160 | 0.16 | mean_difference | Points |  | [-0.155, 0.475] | 0.313 |  |  |  | p. 70 ✓ “Full-process vs. warning (C3–C5) \| 30/29 \| 4.87 (0.50) \| 4.71 (0.68) \| 0.160 [ −0.155, 0.475]” |  |

*Why E8_TE2 is the main estimate:* Best primary estimate available (only in appendix).

### E9 — In T1, C1 versus C4 on Rated creativity, for Industry-expert raters only

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_T7_1 | main | Table 7, col Early-search vs. no AI (C1–C4), row Industry-expert raters only (A, D) | Subgroup |  |  |  |  |  |  |  | 0.778 | 0.778 | mean_difference | Points |  | [0.342, 1.213] |  |  |  |  | p. 43 ✓ “Industry-expert raters only (A, D) \| 0.435 [0.056, 0.814] \| 0.778 [0.342, 1.213]” |  |

*Why E9_T7_1 is the main estimate:* Only estimate for this subgroup.

### E10 — In T1, C1 versus C2 on Rated creativity, for Industry-expert raters only

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_T7_1 | main | Table 7, col Early-search vs. later-selection (C1–C2), row Industry-expert raters only (A, D) | Subgroup |  |  |  |  |  |  |  | 0.435 | 0.435 | mean_difference | Points |  | [0.056, 0.814] |  |  |  |  | p. 43 ✓ “Industry-expert raters only (A, D) \| 0.435 [0.056, 0.814]” | p. 25 ✓ “It holds for the two industry experts alone (0.435)” |

*Why E10_T7_1 is the main estimate:* Only estimate for this subgroup.

### E11 — In T1, C3 versus C4 on Rated creativity, for Industry-expert raters only

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_T7_1 | main | Table 7, col Full-process vs. no AI (C3–C4), row Industry-expert raters only (A, D) | Subgroup |  |  |  |  |  |  |  | 0.700 | 0.7 | mean_difference | Points |  | [0.264, 1.136] |  |  |  |  | p. 43 ✓ “Industry-expert raters only (A, D) \| 0.435 [0.056, 0.814] \| 0.778 [0.342, 1.213] \| 0.700 [0.264, 1.136]” |  |

*Why E11_T7_1 is the main estimate:* Only estimate for this subgroup.

### E12 — In T1, C1 versus C4 on Rated creativity, for Doctoral raters only

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_T7_1 | main | Table 7, col Early-search vs. no AI (C1–C4), row Doctoral raters only (B, C) | Subgroup |  |  |  |  |  |  |  | 0.195 | 0.195 | mean_difference | Points |  | [-0.066, 0.456] |  |  |  |  | p. 43 ✓ “Doctoral raters only (B, C) \| 0.277 [0.005, 0.550] \| 0.195 [ −0.066, 0.456]†” |  |

*Why E12_T7_1 is the main estimate:* Only estimate for this subgroup.

### E13 — In T1, C1 versus C2 on Rated creativity, for Doctoral raters only

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_T7_1 | main | Table 7, col Early-search vs. later-selection (C1–C2), row Doctoral raters only (B, C) | Subgroup |  |  |  |  |  |  |  | 0.277 | 0.277 | mean_difference | Points |  | [0.005, 0.55] |  |  |  |  | p. 43 ✓ “Doctoral raters only (B, C) \| 0.277 [0.005, 0.550]” | p. 25 ✓ “and for the two doctoral raters alone (0.277)” |

*Why E13_T7_1 is the main estimate:* Only estimate for this subgroup.

### E14 — In T1, C3 versus C4 on Rated creativity, for Doctoral raters only

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_T7_1 | main | Table 7, col Full-process vs. no AI (C3–C4), row Doctoral raters only (B, C) | Subgroup |  |  |  |  |  |  |  | 0.258 | 0.258 | mean_difference | Points |  | [-0.012, 0.528] |  |  |  |  | p. 43 ✓ “Doctoral raters only (B, C) \| 0.277 [0.005, 0.550] \| 0.195 [ −0.066, 0.456]† \| 0.258 [−0.012, 0.528]†” |  |

*Why E14_T7_1 is the main estimate:* Only estimate for this subgroup.

### E15 — In T1, C1 versus C4 on Rated originality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_T3_1 | main | Table 3, col (1) Originality, row Early-search access (C1) | OLS, task FE |  | 4.466 |  |  |  |  | 148 | 0.431** | 0.431 | mean_difference | Points | 0.172 |  |  | ** |  |  | p. 39 ✓ “Early-search access (C1) \| 0.431**” | p. 19 ✓ “least on originality 19” |

*Why E15_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E16 — In T1, C2 versus C4 on Rated originality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_T3_1 | main | Table 3, col (1) Originality, row Later-selection access (C2) | OLS, task FE |  | 4.466 |  |  |  |  | 148 | 0.068 | 0.068 | mean_difference | Points | 0.192 |  |  |  |  |  | p. 39 ✓ “Later-selection access (C2) \| 0.068” |  |

*Why E16_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E17 — In T1, C3 versus C4 on Rated originality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_T3_1 | main | Table 3, col (1) Originality, row Full-process access (C3) | OLS, task FE |  | 4.466 |  |  |  |  | 148 | 0.461*** | 0.461 | mean_difference | Points | 0.17 |  |  | *** |  |  | p. 39 ✓ “Full-process access (C3) \| 0.461***” |  |

*Why E17_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E18 — In T1, C5 versus C4 on Rated originality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_T3_1 | main | Table 3, col (1) Originality, row Early-search + warning (C5) | OLS, task FE |  | 4.466 |  |  |  |  | 148 | 0.332* | 0.332 | mean_difference | Points | 0.188 |  |  | * |  |  | p. 39 ✓ “Early-search + warning (C5) \| 0.332*” |  |

*Why E18_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E19 — In T1, C1 versus C2 on Rated originality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_T3_1 | main | Table 3, col (1) Originality, row C1 − C2 | OLS, task FE |  |  |  |  |  |  | 148 | 0.364** | 0.364 | mean_difference | Points | 0.173 |  |  | ** |  |  | p. 39 ✓ “C1 − C2 \| 0.364**” | p. 19 ✓ “Relative to later-selection access, early-search access was rated higher by... 0.36 on originality” |

*Why E19_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E20 — In T1, C1 versus C4 on Rated appropriateness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_T3_1 | main | Table 3, col (2) Appropriateness, row Early-search access (C1) | OLS, task FE |  | 4.57 |  |  |  |  | 148 | 0.530*** | 0.53 | mean_difference | Points | 0.121 |  |  | *** |  |  | p. 39 ✓ “Early-search access (C1) \| 0.431** \| 0.530***” | p. 19 ✓ “and appropriateness (0.530)” |

*Why E20_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E21 — In T1, C2 versus C4 on Rated appropriateness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_T3_1 | main | Table 3, col (2) Appropriateness, row Later-selection access (C2) | OLS, task FE |  | 4.57 |  |  |  |  | 148 | 0.188 | 0.188 | mean_difference | Points | 0.121 |  |  |  |  |  | p. 39 ✓ “Later-selection access (C2) \| 0.068 \| 0.188” |  |

*Why E21_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E22 — In T1, C3 versus C4 on Rated appropriateness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_T3_1 | main | Table 3, col (2) Appropriateness, row Full-process access (C3) | OLS, task FE |  | 4.57 |  |  |  |  | 148 | 0.428*** | 0.428 | mean_difference | Points | 0.126 |  |  | *** |  |  | p. 39 ✓ “Full-process access (C3) \| 0.461*** \| 0.428***” |  |

*Why E22_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E23 — In T1, C5 versus C4 on Rated appropriateness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_T3_1 | main | Table 3, col (2) Appropriateness, row Early-search + warning (C5) | OLS, task FE |  | 4.57 |  |  |  |  | 148 | 0.203 | 0.203 | mean_difference | Points | 0.138 |  |  |  |  |  | p. 39 ✓ “Early-search + warning (C5) \| 0.332* \| 0.203” |  |

*Why E23_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E24 — In T1, C1 versus C2 on Rated appropriateness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_T3_1 | main | Table 3, col (2) Appropriateness, row C1 − C2 | OLS, task FE |  |  |  |  |  |  | 148 | 0.342*** | 0.342 | mean_difference | Points | 0.111 |  |  | *** |  |  | p. 39 ✓ “C1 − C2 \| 0.364** \| 0.342***” | p. 19 ✓ “0.34 on appropriateness” |

*Why E24_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E25 — In T1, C1 versus C4 on Rated elaboration, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_T3_1 | main | Table 3, col (3) Elaboration, row Early-search access (C1) | OLS, task FE |  | 3.867 |  |  |  |  | 148 | 0.695*** | 0.695 | mean_difference | Points | 0.157 |  |  | *** |  |  | p. 39 ✓ “Early-search access (C1) \| 0.431** \| 0.530*** \| 0.695***” | p. 19 ✓ “most on elaboration (0.695 points)” |

*Why E25_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E26 — In T1, C2 versus C4 on Rated elaboration, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_T3_1 | main | Table 3, col (3) Elaboration, row Later-selection access (C2) | OLS, task FE |  | 3.867 |  |  |  |  | 148 | 0.326* | 0.326 | mean_difference | Points | 0.178 |  |  | * |  |  | p. 39 ✓ “Later-selection access (C2) \| 0.068 \| 0.188 \| 0.326*” |  |

*Why E26_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E27 — In T1, C3 versus C4 on Rated elaboration, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_T3_1 | main | Table 3, col (3) Elaboration, row Full-process access (C3) | OLS, task FE |  | 3.867 |  |  |  |  | 148 | 0.579*** | 0.579 | mean_difference | Points | 0.163 |  |  | *** |  |  | p. 39 ✓ “Full-process access (C3) \| 0.461*** \| 0.428*** \| 0.579***” |  |

*Why E27_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E28 — In T1, C5 versus C4 on Rated elaboration, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_T3_1 | main | Table 3, col (3) Elaboration, row Early-search + warning (C5) | OLS, task FE |  | 3.867 |  |  |  |  | 148 | 0.338** | 0.338 | mean_difference | Points | 0.166 |  |  | ** |  |  | p. 39 ✓ “Early-search + warning (C5) \| 0.332* \| 0.203 \| 0.338**” |  |

*Why E28_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E29 — In T1, C1 versus C2 on Rated elaboration, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_T3_1 | main | Table 3, col (3) Elaboration, row C1 − C2 | OLS, task FE |  |  |  |  |  |  | 148 | 0.369* | 0.369 | mean_difference | Points | 0.197 |  |  | * |  |  | p. 39 ✓ “C1 − C2 \| 0.364** \| 0.342*** \| 0.369*” | p. 19 ✓ “0.37 points higher on elaboration” |

*Why E29_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E30 — In T1, C2 versus C3 on Rated elaboration, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_T5_1 | main | Table 5, panel A. Submission and process measures, col (2) Rated elaboration, row C2 − C3 | OLS, task FE |  |  |  |  |  |  | 148 | -0.25 | -0.25 | mean_difference | Points | 0.2 |  |  |  |  |  | p. 41 ✓ “C2 − C3 \| 1.13* \| −0.25” |  |

*Why E30_T5_1 is the main estimate:* Only estimate for this estimand.

### E31 — In T1, C1 versus C4 on Rated originality quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_T3_1 | main | Table 3, col (4) Originality quality, row Early-search access (C1) | OLS, task FE |  | 4.075 |  |  |  |  | 148 | 0.483*** | 0.483 | mean_difference | Points | 0.147 |  |  | *** |  |  | p. 39 ✓ “Early-search access (C1) \| 0.431** \| 0.530*** \| 0.695*** \| 0.483***” |  |

*Why E31_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E32 — In T1, C2 versus C4 on Rated originality quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_T3_1 | main | Table 3, col (4) Originality quality, row Later-selection access (C2) | OLS, task FE |  | 4.075 |  |  |  |  | 148 | 0.123 | 0.123 | mean_difference | Points | 0.153 |  |  |  |  |  | p. 39 ✓ “Later-selection access (C2) \| 0.068 \| 0.188 \| 0.326* \| 0.123” |  |

*Why E32_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E33 — In T1, C3 versus C4 on Rated originality quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_T3_1 | main | Table 3, col (4) Originality quality, row Full-process access (C3) | OLS, task FE |  | 4.075 |  |  |  |  | 148 | 0.442*** | 0.442 | mean_difference | Points | 0.143 |  |  | *** |  |  | p. 39 ✓ “Full-process access (C3) \| 0.461*** \| 0.428*** \| 0.579*** \| 0.442***” |  |

*Why E33_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E34 — In T1, C5 versus C4 on Rated originality quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_T3_1 | main | Table 3, col (4) Originality quality, row Early-search + warning (C5) | OLS, task FE |  | 4.075 |  |  |  |  | 148 | 0.347** | 0.347 | mean_difference | Points | 0.158 |  |  | ** |  |  | p. 39 ✓ “Early-search + warning (C5) \| 0.332* \| 0.203 \| 0.338** \| 0.347**” |  |

*Why E34_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E35 — In T1, C1 versus C2 on Rated originality quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_T3_1 | main | Table 3, col (4) Originality quality, row C1 − C2 | OLS, task FE |  |  |  |  |  |  | 148 | 0.360** | 0.36 | mean_difference | Points | 0.142 |  |  | ** |  |  | p. 39 ✓ “C1 − C2 \| 0.364** \| 0.342*** \| 0.369* \| 0.360**” | p. 19 ✓ “0.36 on originality and on originality quality” |

*Why E35_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E36 — In T1, C1 versus C4 on Rated text quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_T3_1 | main | Table 3, col (5) Text quality, row Early-search access (C1) | OLS, task FE |  | 3.978 |  |  |  |  | 148 | 0.502*** | 0.502 | mean_difference | Points | 0.13 |  |  | *** |  |  | p. 39 ✓ “Early-search access (C1) \| 0.431** \| 0.530*** \| 0.695*** \| 0.483*** \| 0.502***” |  |

*Why E36_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E37 — In T1, C2 versus C4 on Rated text quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_T3_1 | main | Table 3, col (5) Text quality, row Later-selection access (C2) | OLS, task FE |  | 3.978 |  |  |  |  | 148 | 0.183 | 0.183 | mean_difference | Points | 0.135 |  |  |  |  |  | p. 39 ✓ “Later-selection access (C2) \| 0.068 \| 0.188 \| 0.326* \| 0.123 \| 0.183” |  |

*Why E37_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E38 — In T1, C3 versus C4 on Rated text quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_T3_1 | main | Table 3, col (5) Text quality, row Full-process access (C3) | OLS, task FE |  | 3.978 |  |  |  |  | 148 | 0.408*** | 0.408 | mean_difference | Points | 0.14 |  |  | *** |  |  | p. 39 ✓ “Full-process access (C3) \| 0.461*** \| 0.428*** \| 0.579*** \| 0.442*** \| 0.408***” |  |

*Why E38_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E39 — In T1, C5 versus C4 on Rated text quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_T3_1 | main | Table 3, col (5) Text quality, row Early-search + warning (C5) | OLS, task FE |  | 3.978 |  |  |  |  | 148 | 0.456*** | 0.456 | mean_difference | Points | 0.12 |  |  | *** |  |  | p. 39 ✓ “Early-search + warning (C5) \| 0.332* \| 0.203 \| 0.338** \| 0.347** \| 0.456***” |  |

*Why E39_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E40 — In T1, C1 versus C2 on Rated text quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_T3_1 | main | Table 3, col (5) Text quality, row C1 − C2 | OLS, task FE |  |  |  |  |  |  | 148 | 0.319* | 0.319 | mean_difference | Points | 0.167 |  |  | * |  |  | p. 39 ✓ “C1 − C2 \| 0.364** \| 0.342*** \| 0.369* \| 0.360** \| 0.319*” | p. 19 ✓ “and 0.32 on text quality” |

*Why E40_T3_1 is the main estimate:* Main table for dimensional outcomes.

### E41 — In T1, C1 versus C4 on Pool at the gate (distinct ideas) All, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−no AI | Welch t-test |  | 3.9 |  |  | 19.8 |  |  | +15.9 | 15.9 | mean_difference |  |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−no AI” | p. 20 ✓ “Early-search teams held 19.8 distinct ideas at the gate, compared with 3.9 for teams without AI (difference 15.9, p < 0.001, g = 1.23).” |
| E41_text_g | supporting | text | Hedges g |  |  |  |  |  |  |  | 1.23 | 1.23 | standardized_difference |  |  |  |  | < 0.001 |  |  | p. 20 ✓ “Early-search teams held 19.8 distinct ideas at the gate, compared with 3.9 for teams without AI (difference 15.9, p < 0.001, g = 1.23).” |  |
| E41_tblF1_r1 | robustness | Table F.1, col C1 − C4, row Pool: ideas in any search-stage draft | Welch t-test, alternative ideas definition |  | 6.69 |  |  | 23.5 |  |  | +16.81 | 16.81 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: ideas in any search-stage draft” |  |
| E41_tblF1_r2 | robustness | Table F.1, col C1 − C4, row Pool: de-duplication at 0.40 | Welch t-test, de-duplication at 0.40 |  | 3.76 |  |  | 19.57 |  |  | +15.81 | 15.81 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: de-duplication at 0.40” |  |
| E41_tblF1_r3 | robustness | Table F.1, col C1 − C4, row Pool: de-duplication at 0.60 | Welch t-test, de-duplication at 0.60 |  | 4.0 |  |  | 19.9 |  |  | +15.90 | 15.9 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: de-duplication at 0.60” |  |
| E41_tblF1_r4 | robustness | Table F.1, col C1 − C4, row Pool: embedding de-duplication (0.85) | Welch t-test, embedding de-duplication |  | 3.69 |  |  | 18.53 |  |  | +14.84 | 14.84 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: embedding de-duplication (0.85)” |  |

*Why E41_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E42 — In T1, C1 versus C2 on Pool at the gate (distinct ideas) All, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−later-selection | Welch t-test |  | 3.8 |  |  | 19.8 |  |  | +16.0 | 16.0 | mean_difference |  |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−later-selection” |  |
| E42_tblF1_r1 | robustness | Table F.1, col C1 − C2, row Pool: ideas in any search-stage draft | Welch t-test, alternative ideas definition |  | 6.3 |  |  | 23.5 |  |  | +17.20 | 17.2 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: ideas in any search-stage draft” |  |
| E42_tblF1_r2 | robustness | Table F.1, col C1 − C2, row Pool: de-duplication at 0.40 | Welch t-test, de-duplication at 0.40 |  | 3.77 |  |  | 19.57 |  |  | +15.80 | 15.8 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: de-duplication at 0.40” |  |
| E42_tblF1_r3 | robustness | Table F.1, col C1 − C2, row Pool: de-duplication at 0.60 | Welch t-test, de-duplication at 0.60 |  | 3.87 |  |  | 19.9 |  |  | +16.03 | 16.03 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: de-duplication at 0.60” |  |
| E42_tblF1_r4 | robustness | Table F.1, col C1 − C2, row Pool: embedding de-duplication (0.85) | Welch t-test, embedding de-duplication |  | 3.37 |  |  | 18.53 |  |  | +15.17 | 15.17 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pool: embedding de-duplication (0.85)” |  |

*Why E42_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E43 — In T1, C2 versus C4 on Pool at the gate (distinct ideas) All, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Later-selection−no AI | Welch t-test |  | 3.9 |  |  | 3.8 |  |  | -0.1 | -0.1 | mean_difference |  |  |  | 0.87 |  |  |  | p. 40 ✓ “Later-selection−no AI” |  |
| E43_tblF1_r1 | robustness | Table F.1, col C2 − C4, row Pool: ideas in any search-stage draft | Welch t-test, alternative ideas definition |  | 6.69 |  |  | 6.3 |  |  | -0.39 | -0.39 | mean_difference |  |  |  | 0.659 |  |  |  | p. 77 ✓ “Pool: ideas in any search-stage draft” |  |
| E43_tblF1_r2 | robustness | Table F.1, col C2 − C4, row Pool: de-duplication at 0.40 | Welch t-test, de-duplication at 0.40 |  | 3.76 |  |  | 3.77 |  |  | +0.01 | 0.01 | mean_difference |  |  |  | 0.989 |  |  |  | p. 77 ✓ “Pool: de-duplication at 0.40” |  |
| E43_tblF1_r3 | robustness | Table F.1, col C2 − C4, row Pool: de-duplication at 0.60 | Welch t-test, de-duplication at 0.60 |  | 4.0 |  |  | 3.87 |  |  | -0.13 | -0.13 | mean_difference |  |  |  | 0.82 |  |  |  | p. 77 ✓ “Pool: de-duplication at 0.60” |  |
| E43_tblF1_r4 | robustness | Table F.1, col C2 − C4, row Pool: embedding de-duplication (0.85) | Welch t-test, embedding de-duplication |  | 3.69 |  |  | 3.37 |  |  | -0.32 | -0.32 | mean_difference |  |  |  | 0.527 |  |  |  | p. 77 ✓ “Pool: embedding de-duplication (0.85)” |  |

*Why E43_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E44 — In T1, C1 versus C4 on Pool at the gate (distinct ideas) Team's own, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−no AI | Welch t-test |  | 3.9 |  |  | 1.3 |  |  | -2.7 | -2.7 | mean_difference |  |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−no AI” | p. 20 ✓ “the teams’ own drafted ideas fell from 3.9 to 1.3 ( p < 0.001)” |

*Why E44_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E45 — In T1, C1 versus C2 on Pool at the gate (distinct ideas) Team's own, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−later-selection | Welch t-test |  | 3.8 |  |  | 1.3 |  |  | -2.6 | -2.6 | mean_difference |  |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−later-selection” |  |

*Why E45_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E46 — In T1, C2 versus C4 on Pool at the gate (distinct ideas) Team's own, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Later-selection−no AI | Welch t-test |  | 3.9 |  |  | 3.8 |  |  | -0.1 | -0.1 | mean_difference |  |  |  | 0.87 |  |  |  | p. 40 ✓ “Later-selection−no AI” |  |

*Why E46_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E47 — In T1, C1 versus C4 on Pool at the gate (distinct ideas) AI-derived, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−no AI | Welch t-test |  | 0.0 |  |  | 18.6 |  |  | +18.6 | 18.6 | mean_difference |  |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−no AI” | p. 20 ✓ “Most of these ideas were AI-derived (18.6)” |

*Why E47_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E48 — In T1, C1 versus C2 on Pool at the gate (distinct ideas) AI-derived, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−later-selection | Welch t-test |  | 0.0 |  |  | 18.6 |  |  | +18.6 | 18.6 | mean_difference |  |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−later-selection” |  |

*Why E48_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E49 — In T1, C1 versus C4 on Pool ideas in submission, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−no AI | Welch t-test |  | 1.2 |  |  | 5.1 |  |  | +3.9 | 3.9 | mean_difference |  |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−no AI” |  |

*Why E49_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E50 — In T1, C1 versus C2 on Pool ideas in submission, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−later-selection | Welch t-test |  | 0.4 |  |  | 5.1 |  |  | +4.7 | 4.7 | mean_difference |  |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−later-selection” |  |

*Why E50_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E51 — In T1, C2 versus C4 on Pool ideas in submission, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Later-selection−no AI | Welch t-test |  | 1.2 |  |  | 0.4 |  |  | -0.8 | -0.8 | mean_difference |  |  |  | 0.007 |  |  |  | p. 40 ✓ “Later-selection−no AI” |  |

*Why E51_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E52 — In T1, C1 versus C4 on Proposals per submission, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Early-search access (C1) | OLS with task fixed effects |  | 2.1 |  |  |  |  |  | 0.74* | 0.74 | mean_difference |  | 0.43 |  |  |  |  | HC3 | p. 41 ✓ “Early-search access (C1)” | p. 24 ✓ “increase of 73% over the control mean of 2.10 and twice the increase under early-search access (0.74, p = 0.081” |
| E52_tbl4 | supporting | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Proposals submitted, row Early-search−no AI | Welch t-test |  | 2.1 |  |  | 2.87 |  |  | +0.76 | 0.76 | mean_difference |  |  |  | 0.077 |  |  |  | p. 40 ✓ “Early-search−no AI” |  |
| E52_tblE6 | robustness | Table E.6, col (4) Number of proposals, row Early-search access (C1) | OLS with task fixed effects |  | 2.1 |  |  |  |  | 148 | 0.74* | 0.74 | mean_difference |  | 0.43 |  |  |  |  | HC3 | p. 74 ✓ “Early-search access (C1)” |  |

*Why E52_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E53 — In T1, C2 versus C4 on Proposals per submission, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Later-selection access (C2) | OLS with task fixed effects |  | 2.1 |  |  |  |  |  | 1.53*** | 1.53 | mean_difference |  | 0.54 |  |  |  |  | HC3 | p. 41 ✓ “Later-selection access (C2)” | p. 23 ✓ “Later-selection access raised the number of proposals per submission by 1.53 relative to the control (SE 0.54, p = 0 .005).” |
| E53_tbl4 | supporting | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Proposals submitted, row Later-selection−no AI | Welch t-test |  | 2.1 |  |  | 3.63 |  |  | +1.53 | 1.53 | mean_difference |  |  |  | 0.006 |  |  |  | p. 40 ✓ “Later-selection−no AI” |  |
| E53_tblE6 | robustness | Table E.6, col (4) Number of proposals, row Later-selection access (C2) | OLS with task fixed effects |  | 2.1 |  |  |  |  | 148 | 1.53*** | 1.53 | mean_difference |  | 0.54 |  |  |  |  | HC3 | p. 74 ✓ “Later-selection access (C2)” |  |

*Why E53_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E54 — In T1, C3 versus C4 on Proposals per submission, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Full-process access (C3) | OLS with task fixed effects |  | 2.1 |  |  |  |  |  | 0.39 | 0.39 | mean_difference |  | 0.46 |  |  |  |  | HC3 | p. 41 ✓ “Full-process access (C3)” |  |
| E54_tbl4 | supporting | Table 4, panel Panel A. Condition means, col Proposals submitted, row Full-process (C3) | Descriptive statistics |  | 2.1 |  |  | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 40 ✓ “Full-process (C3)” |  |
| E54_tblE6 | robustness | Table E.6, col (4) Number of proposals, row Full-process access (C3) | OLS with task fixed effects |  | 2.1 |  |  |  |  | 148 | 0.39 | 0.39 | mean_difference |  | 0.46 |  |  |  |  | HC3 | p. 74 ✓ “Full-process access (C3)” |  |

*Why E54_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E55 — In T1, C5 versus C4 on Proposals per submission, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Early-search + warning (C5) | OLS with task fixed effects |  | 2.1 |  |  |  |  |  | 0.12 | 0.12 | mean_difference |  | 0.4 |  |  |  |  | HC3 | p. 41 ✓ “Early-search + warning (C5)” |  |
| E55_tbl4 | supporting | Table 4, panel Panel A. Condition means, col Proposals submitted, row Early-search + warning (C5) | Descriptive statistics |  | 2.1 |  |  | 2.24 |  |  |  |  |  |  |  |  |  |  |  |  | p. 40 ✓ “Early-search + warning (C5)” |  |
| E55_tblE6 | robustness | Table E.6, col (4) Number of proposals, row Early-search + warning (C5) | OLS with task fixed effects |  | 2.1 |  |  |  |  | 148 | 0.12 | 0.12 | mean_difference |  | 0.4 |  |  |  |  | HC3 | p. 74 ✓ “Early-search + warning (C5)” |  |

*Why E55_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E56 — In T1, C1 versus C2 on Proposals per submission, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  |  | -0.78 | -0.78 | mean_difference |  | 0.6 |  |  |  |  | HC3 | p. 41 ✗ “C1 − C2” | p. 24 ✓ “The difference between the two windows, 0.78 proposals, has the predicted sign but is imprecisely estimated ( p = 0.19)” |
| E56_tbl4 | supporting | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Proposals submitted, row Early-search−later-selection | Welch t-test |  | 3.63 |  |  | 2.87 |  |  | -0.77 | -0.77 | mean_difference |  |  |  | 0.198 |  |  |  | p. 40 ✓ “Early-search−later-selection” |  |
| E56_tblE6 | robustness | Table E.6, col (4) Number of proposals, row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | -0.78 | -0.78 | mean_difference |  | 0.6 |  |  |  |  | HC3 | p. 74 ✗ “C1 − C2” |  |

*Why E56_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E57 — In T1, C2 versus C3 on Proposals per submission, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C2 − C3 | OLS with task fixed effects |  |  |  |  |  |  |  | 1.13* | 1.13 | mean_difference |  | 0.62 |  |  |  |  | HC3 | p. 41 ✗ “C2 − C3” | p. 24 ✓ “full-process teams ... submitted 2.50 proposals, 1.13 fewer than later-selection teams (p = 0.069).” |

*Why E57_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E58 — In T1, C3 versus C1 on Proposals per submission, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_tblE6 | main | Table E.6, col (4) Number of proposals, row C3 − C1 | OLS with task fixed effects |  |  |  |  |  |  | 148 | -0.35 | -0.35 | mean_difference |  | 0.52 |  |  |  |  | HC3 | p. 74 ✗ “C3 − C1” |  |

*Why E58_tblE6 is the main estimate:* Only estimate of this contrast.

### E59 — In T1, C1 versus C4 on Submission text from before the gate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−no AI | Welch t-test |  | 22 |  |  | 71 |  |  | +48 pp | 48 | mean_difference | percentage points |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−no AI” | p. 21 ✓ “Only 5% of their submitted text existed before the gate, compared with 22% for teams without AI and 71% for teams with early access.” |
| E59_tblF1_r5 | robustness | Table F.1, col C1 − C4, row Pre-gate text share: TF–IDF threshold 0.25 | Welch t-test, alternative similarity threshold |  | 0.26 |  |  | 0.74 |  |  | +0.48 | 0.48 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pre-gate text share: TF–IDF threshold 0.25” |  |
| E59_tblF1_r6 | robustness | Table F.1, col C1 − C4, row Pre-gate text share: TF–IDF threshold 0.50 | Welch t-test, alternative similarity threshold |  | 0.16 |  |  | 0.65 |  |  | +0.49 | 0.49 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pre-gate text share: TF–IDF threshold 0.50” |  |
| E59_tblF1_r7 | robustness | Table F.1, col C1 − C4, row Pre-gate text share: embeddings, 5% placebo rate | Welch t-test, alternative similarity metric |  | 0.23 |  |  | 0.63 |  |  | +0.40 | 0.4 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pre-gate text share: embeddings, 5% placebo rate” |  |
| E59_tblF1_r8 | robustness | Table F.1, col C1 − C4, row Pre-gate text share: embeddings, 1% placebo rate | Welch t-test, alternative similarity metric |  | 0.11 |  |  | 0.54 |  |  | +0.42 | 0.42 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pre-gate text share: embeddings, 1% placebo rate” |  |

*Why E59_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E60 — In T1, C1 versus C2 on Submission text from before the gate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−later-selection | Welch t-test |  | 5 |  |  | 71 |  |  | +65 pp | 65 | mean_difference | percentage points |  |  |  | <0.001 |  |  | p. 40 ✓ “Early-search−later-selection” | p. 21 ✓ “Only 5% of their submitted text existed before the gate, compared with 22% for teams without AI and 71% for teams with early access.” |
| E60_tblF1_r5 | robustness | Table F.1, col C1 − C2, row Pre-gate text share: TF–IDF threshold 0.25 | Welch t-test, alternative similarity threshold |  | 0.07 |  |  | 0.74 |  |  | +0.67 | 0.67 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pre-gate text share: TF–IDF threshold 0.25” |  |
| E60_tblF1_r6 | robustness | Table F.1, col C1 − C2, row Pre-gate text share: TF–IDF threshold 0.50 | Welch t-test, alternative similarity threshold |  | 0.03 |  |  | 0.65 |  |  | +0.62 | 0.62 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pre-gate text share: TF–IDF threshold 0.50” |  |
| E60_tblF1_r7 | robustness | Table F.1, col C1 − C2, row Pre-gate text share: embeddings, 5% placebo rate | Welch t-test, alternative similarity metric |  | 0.07 |  |  | 0.63 |  |  | +0.55 | 0.55 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pre-gate text share: embeddings, 5% placebo rate” |  |
| E60_tblF1_r8 | robustness | Table F.1, col C1 − C2, row Pre-gate text share: embeddings, 1% placebo rate | Welch t-test, alternative similarity metric |  | 0.04 |  |  | 0.54 |  |  | +0.50 | 0.5 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pre-gate text share: embeddings, 1% placebo rate” |  |

*Why E60_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E61 — In T1, C2 versus C4 on Submission text from before the gate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_tbl4 | main | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Later-selection−no AI | Welch t-test |  | 22 |  |  | 5 |  |  | -17 pp | -17 | mean_difference | percentage points |  |  |  | <0.001 |  |  | p. 40 ✓ “Later-selection−no AI” | p. 21 ✓ “Only 5% of their submitted text existed before the gate, compared with 22% for teams without AI and 71% for teams with early access.” |
| E61_tblF1_r5 | robustness | Table F.1, col C2 − C4, row Pre-gate text share: TF–IDF threshold 0.25 | Welch t-test, alternative similarity threshold |  |  |  |  |  |  |  | -0.19 | -0.19 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pre-gate text share: TF–IDF threshold 0.25” |  |
| E61_tblF1_r6 | robustness | Table F.1, col C2 − C4, row Pre-gate text share: TF–IDF threshold 0.50 | Welch t-test, alternative similarity threshold |  |  |  |  |  |  |  | -0.12 | -0.12 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pre-gate text share: TF–IDF threshold 0.50” |  |
| E61_tblF1_r7 | robustness | Table F.1, col C2 − C4, row Pre-gate text share: embeddings, 5% placebo rate | Welch t-test, alternative similarity metric |  |  |  |  |  |  |  | -0.16 | -0.16 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 77 ✓ “Pre-gate text share: embeddings, 5% placebo rate” |  |
| E61_tblF1_r8 | robustness | Table F.1, col C2 − C4, row Pre-gate text share: embeddings, 1% placebo rate | Welch t-test, alternative similarity metric |  |  |  |  |  |  |  | -0.08 | -0.08 | mean_difference |  |  |  | 0.004 |  |  |  | p. 77 ✓ “Pre-gate text share: embeddings, 1% placebo rate” |  |

*Why E61_tbl4 is the main estimate:* Main text table reporting the primary funnel results.

### E62 — In T1, C1 versus C4 on Submission length, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search access (C1) | OLS with task fixed effects |  | 442.2 |  |  |  |  |  | 220.5*** | 220.5 | mean_difference |  | 72.7 |  |  |  |  | HC3 | p. 41 ✓ “Early-search access (C1)” |  |

*Why E62_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E63 — In T1, C2 versus C4 on Submission length, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Later-selection access (C2) | OLS with task fixed effects |  | 442.2 |  |  |  |  |  | 310.9*** | 310.9 | mean_difference |  | 77.4 |  |  |  |  | HC3 | p. 41 ✓ “Later-selection access (C2)” |  |

*Why E63_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E64 — In T1, C3 versus C4 on Submission length, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Full-process access (C3) | OLS with task fixed effects |  | 442.2 |  |  |  |  |  | 262.9** | 262.9 | mean_difference |  | 107.8 |  |  |  |  | HC3 | p. 41 ✓ “Full-process access (C3)” |  |

*Why E64_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E65 — In T1, C5 versus C4 on Submission length, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search + warning (C5) | OLS with task fixed effects |  | 442.2 |  |  |  |  |  | 129.6* | 129.6 | mean_difference |  | 71.0 |  |  |  |  | HC3 | p. 41 ✓ “Early-search + warning (C5)” |  |

*Why E65_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E66 — In T1, C1 versus C2 on Submission length, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  |  | -90.5 | -90.5 | mean_difference |  | 93.3 |  |  |  |  | HC3 | p. 41 ✗ “C1 − C2” |  |

*Why E66_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E67 — In T1, C2 versus C3 on Submission length, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C2 − C3 | OLS with task fixed effects |  |  |  |  |  |  |  | 48.0 | 48.0 | mean_difference |  | 122.9 |  |  |  |  | HC3 | p. 41 ✗ “C2 − C3” |  |

*Why E67_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E68 — In T1, C1 versus C4 on Characters per proposal, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search access (C1) | OLS with task fixed effects |  | 243.9 |  |  |  |  |  | 28.6 | 28.6 | mean_difference |  | 27.9 |  |  |  |  | HC3 | p. 41 ✓ “Early-search access (C1)” |  |

*Why E68_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E69 — In T1, C2 versus C4 on Characters per proposal, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Later-selection access (C2) | OLS with task fixed effects |  | 243.9 |  |  |  |  |  | 15.2 | 15.2 | mean_difference |  | 31.7 |  |  |  |  | HC3 | p. 41 ✓ “Later-selection access (C2)” | p. 24 ✓ “were about as long (15 more characters per proposal, p = 0 .63).” |

*Why E69_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E70 — In T1, C3 versus C4 on Characters per proposal, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Full-process access (C3) | OLS with task fixed effects |  | 243.9 |  |  |  |  |  | 120.2 | 120.2 | mean_difference |  | 77.6 |  |  |  |  | HC3 | p. 41 ✓ “Full-process access (C3)” |  |

*Why E70_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E71 — In T1, C5 versus C4 on Characters per proposal, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search + warning (C5) | OLS with task fixed effects |  | 243.9 |  |  |  |  |  | 97.5* | 97.5 | mean_difference |  | 58.4 |  |  |  |  | HC3 | p. 41 ✓ “Early-search + warning (C5)” |  |

*Why E71_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E72 — In T1, C1 versus C2 on Characters per proposal, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  |  | 13.4 | 13.4 | mean_difference |  | 36.0 |  |  |  |  | HC3 | p. 41 ✗ “C1 − C2” |  |

*Why E72_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E73 — In T1, C2 versus C3 on Characters per proposal, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E73_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C2 − C3 | OLS with task fixed effects |  |  |  |  |  |  |  | -105.0 | -105.0 | mean_difference |  | 81.7 |  |  |  |  | HC3 | p. 41 ✗ “C2 − C3” |  |

*Why E73_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E74 — In T1, C1 versus C4 on Stage-1 chat volume, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E74_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search access (C1) | OLS with task fixed effects |  | 0.6 |  |  |  |  |  | 1.02*** | 1.02 | mean_difference |  | 0.23 |  |  |  |  | HC3 | p. 41 ✓ “Early-search access (C1)” |  |

*Why E74_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E75 — In T1, C2 versus C4 on Stage-1 chat volume, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E75_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Later-selection access (C2) | OLS with task fixed effects |  | 0.6 |  |  |  |  |  | -0.02 | -0.02 | mean_difference |  | 0.08 |  |  |  |  | HC3 | p. 41 ✓ “Later-selection access (C2)” |  |

*Why E75_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E76 — In T1, C3 versus C4 on Stage-1 chat volume, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E76_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Full-process access (C3) | OLS with task fixed effects |  | 0.6 |  |  |  |  |  | 1.04*** | 1.04 | mean_difference |  | 0.19 |  |  |  |  | HC3 | p. 41 ✓ “Full-process access (C3)” |  |

*Why E76_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E77 — In T1, C5 versus C4 on Stage-1 chat volume, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E77_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search + warning (C5) | OLS with task fixed effects |  | 0.6 |  |  |  |  |  | 1.14*** | 1.14 | mean_difference |  | 0.25 |  |  |  |  | HC3 | p. 41 ✓ “Early-search + warning (C5)” |  |

*Why E77_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E78 — In T1, C1 versus C2 on Stage-1 chat volume, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E78_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  |  | 1.04*** | 1.04 | mean_difference |  | 0.23 |  |  |  |  | HC3 | p. 41 ✗ “C1 − C2” |  |

*Why E78_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E79 — In T1, C2 versus C3 on Stage-1 chat volume, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E79_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C2 − C3 | OLS with task fixed effects |  |  |  |  |  |  |  | -1.06*** | -1.06 | mean_difference |  | 0.19 |  |  |  |  | HC3 | p. 41 ✗ “C2 − C3” |  |

*Why E79_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E80 — In T1, C1 versus C4 on Semantic dispersion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E80_tbl5 | main | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Early-search access (C1) | OLS with task fixed effects |  | 0.916 |  |  |  |  |  | 0.033*** | 0.033 | mean_difference |  | 0.008 |  |  |  |  | HC3 | p. 41 ✓ “Early-search access (C1)” | p. 24 ✓ “The semantic dispersion of submissions rose by the same amount under both single-window conditions (0.033 and 0.032 relative to the control; difference p = 0.78).” |

*Why E80_tbl5 is the main estimate:* Full-sample estimate in the main-text table that carries the preferred controls (task fixed effects).

### E81 — In T1, C2 versus C4 on Semantic dispersion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E81_main | main | Table 5, panel Panel A, col (6) Semantic dispersion, row Later-selection access (C2) | OLS with task fixed effects |  | 0.916 |  |  |  |  | 148 | 0.032*** | 0.032 | regression_coefficient | Distance | 0.009 |  |  |  |  |  | p. 41 ✗ “0.032***” | p. 24 ✓ “The semantic dispersion of submissions rose by the same amount under both single-window conditions (0.033 and 0.032 relative to the control; difference p = 0.78).” |

*Why E81_main is the main estimate:* Primary estimate reported in the main text and preferred table column.

### E82 — In T1, C3 versus C4 on Semantic dispersion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E82_main | main | Table 5, panel Panel A, col (6) Semantic dispersion, row Full-process access (C3) | OLS with task fixed effects |  | 0.916 |  |  |  |  | 148 | 0.037*** | 0.037 | regression_coefficient | Distance | 0.008 |  |  |  |  |  | p. 41 ✗ “0.037***” |  |

*Why E82_main is the main estimate:* Primary estimate reported in the main text and preferred table column.

### E83 — In T1, C5 versus C4 on Semantic dispersion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E83_main | main | Table 5, panel Panel A, col (6) Semantic dispersion, row Early-search + warning (C5) | OLS with task fixed effects |  | 0.916 |  |  |  |  | 148 | 0.030*** | 0.03 | regression_coefficient | Distance | 0.009 |  |  |  |  |  | p. 41 ✗ “0.030***” |  |

*Why E83_main is the main estimate:* Primary estimate reported in the preferred table column.

### E84 — In T1, C1 versus C2 on Semantic dispersion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E84_main | main | Table 5, panel Panel A, col (6) Semantic dispersion, row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | 0.002 | 0.002 | regression_coefficient | Distance | 0.006 |  |  |  |  |  | p. 41 ✗ “0.002” | p. 24 ✓ “The semantic dispersion of submissions rose by the same amount under both single-window conditions (0.033 and 0.032 relative to the control; difference p = 0.78).” |

*Why E84_main is the main estimate:* Primary estimate reported in the main text and preferred table column.

### E85 — In T1, C2 versus C3 on Semantic dispersion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E85_main | main | Table 5, panel Panel A, col (6) Semantic dispersion, row C2 − C3 | OLS with task fixed effects |  |  |  |  |  |  | 148 | −0.005 | -0.005 | regression_coefficient | Distance | 0.006 |  |  |  |  |  | p. 41 ✗ “−0.005” |  |

*Why E85_main is the main estimate:* Primary estimate reported in the preferred table column.

### E86 — In T1, C2 versus C3 on Share of queries to generating new options, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E86_main | main | Table 5, panel Panel B caption | Difference in team-average query shares |  | 11.0 |  |  | 29.1 |  | 60 | 18.1 percentage points | 18.1 | mean_difference | percentage points |  |  |  | < 0.001 |  |  | p. 41 ✓ “In the selection window, later-selection teams devoted a team-average 29.1% of queries to generating new options against 11.0% for full-process teams (difference 18.1 percentage points, p < 0.001)” | p. 22 ✓ “At the team level, the generation share was 29.1% compared with 11.0% (difference 18.1 percentage points, p < 0.001)” |
| E86_robustness | robustness | Table 5, panel Panel B caption | Difference in shares excluding first three queries per team |  | 8.9 |  |  | 21.1 |  | 60 |  |  | mean_difference | percentage points |  |  | 0.011 |  |  |  | p. 41 ✓ “setting aside each team’s first three queries in the window leaves generation shares of 21.1% and 8.9% ( p = 0.011)” | p. 22 ✓ “setting aside each team’s first three queries in the window leaves generation shares of 21.1% and 8.9% ( p = 0.011).” |

*Why E86_main is the main estimate:* The primary contrast of interest explicitly derived and tested in the text and table note.

### E87 — In T1, C2 versus C3 on Generation queries per team, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E87_main | main | Table 5, panel Panel B caption | Welch t-tests on generation queries per team |  | 1.2 |  |  | 4.07 |  | 60 |  | 2.87 | mean_difference | Queries |  |  |  | < 0.001 |  |  | p. 41 ✓ “and issued 4.07 versus 1.20 generation queries per team ( p < 0.001; Welch t-tests, 30 teams each).” | p. 22 ✓ “teams issued 4.07 compared with 1.20 generation requests ( p < 0.001; g = 1.15).” |

*Why E87_main is the main estimate:* Primary estimate of query volume comparison reported in text and table notes.

### E88 — In T1, C2 versus C1 on Share of idea units entered the submission, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E88_main | main | Table 6, panel Panel B, col Entered the submission, row Late vs. early options: C2 (S2) − C1 (S1) | Linear probability model with task fixed effects |  |  |  |  |  |  |  | +8.3*** | 8.3 | mean_difference | percentage points | 2.9 |  |  |  |  | team | p. 42 ✗ “+8.3***” | p. 23 ✓ “Output from the selection window entered submissions more often than output from the search window: 23.7% of later-selection teams’ idea units, compared with 14.6% of early-search teams’ units (unit-level difference 8.3 percentage points, p = 0.005).” |
| E88_robustness_type_fe | robustness | Table 6, panel Panel B, col Entered the submission, row holding request type fixed | Linear probability model with task and request type fixed effects |  |  |  |  |  |  |  | +4.2 | 4.2 | mean_difference | percentage points | 2.7 |  |  |  |  | team | p. 42 ✗ “+4.2” |  |

*Why E88_main is the main estimate:* Main specification in Table 6, Panel B.

### E89 — In T1, C2 versus C3 on Share of idea units entered the submission, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E89_main | main | Table 6, panel Panel B, col Entered the submission, row Same window: C2 (S2) − C3 (S2) | Linear probability model with task fixed effects |  |  |  |  |  |  |  | +2.7 | 2.7 | mean_difference | percentage points | 3.6 |  |  |  |  | team | p. 42 ✗ “+2.7” |  |
| E89_robustness_type_fe | robustness | Table 6, panel Panel B, col Entered the submission, row holding request type fixed | Linear probability model with task and request type fixed effects |  |  |  |  |  |  |  | +4.2 | 4.2 | mean_difference | percentage points | 3.6 |  |  |  |  | team | p. 42 ✗ “+4.2” |  |

*Why E89_main is the main estimate:* Main specification in Table 6, Panel B.

### E90 — In T1, C2 versus C1 on Share of idea units entered near-verbatim, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E90_main | main | Table 6, panel Panel B, col Entered near-verbatim, row Late vs. early options: C2 (S2) − C1 (S1) | Linear probability model with task fixed effects |  |  |  |  |  |  |  | +6.1** | 6.1 | mean_difference | percentage points | 2.4 |  |  |  |  | team | p. 42 ✗ “+6.1**” | p. 23 ✓ “It entered near-verbatim more often (15.8% compared with 8.7%; 6.1 points, p = 0.014)” |
| E90_robustness_type_fe | robustness | Table 6, panel Panel B, col Entered near-verbatim, row holding request type fixed | Linear probability model with task and request type fixed effects |  |  |  |  |  |  |  | +3.4 | 3.4 | mean_difference | percentage points | 2.3 |  |  |  |  | team | p. 42 ✗ “+3.4” |  |

*Why E90_main is the main estimate:* Main specification in Table 6, Panel B.

### E91 — In T1, C2 versus C3 on Share of idea units entered near-verbatim, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E91_main | main | Table 6, panel Panel B, col Entered near-verbatim, row Same window: C2 (S2) − C3 (S2) | Linear probability model with task fixed effects |  |  |  |  |  |  |  | +6.6** | 6.6 | mean_difference | percentage points | 2.8 |  |  |  |  | team | p. 42 ✗ “+6.6**” | p. 23 ✓ “In the selection window, later-selection teams used the assistant’s output near-verbatim about twice as often as full-process teams (15.8% compared with 8.2%; 6.6 points, p = 0.024; 8.0 points, p = 0.009, holding the request type fixed).” |
| E91_robustness_type_fe | robustness | Table 6, panel Panel B, col Entered near-verbatim, row holding request type fixed | Linear probability model with task and request type fixed effects |  |  |  |  |  |  |  | +8.0*** | 8.0 | mean_difference | percentage points | 2.9 |  |  |  |  | team | p. 42 ✗ “+8.0***” |  |

*Why E91_main is the main estimate:* Main specification in Table 6, Panel B.

### E92 — In T1, C2 versus C1 on Share of idea units shared in team chat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E92_main | main | Table 6, panel Panel B, col Shared in team chat, row Late vs. early options: C2 (S2) − C1 (S1) | Linear probability model with task fixed effects |  |  |  |  |  |  |  | −0.8 | -0.8 | mean_difference | percentage points | 3.5 |  |  |  |  | team | p. 42 ✗ “−0.8” | p. 23 ✓ “The share of output shared in the chat did not differ (26% compared with 28%):...” |
| E92_robustness_type_fe | robustness | Table 6, panel Panel B, col Shared in team chat, row holding request type fixed | Linear probability model with task and request type fixed effects |  |  |  |  |  |  |  | −3.2 | -3.2 | mean_difference | percentage points | 3.7 |  |  |  |  | team | p. 42 ✗ “−3.2” |  |

*Why E92_main is the main estimate:* Main specification in Table 6, Panel B.

### E93 — In T1, C2 versus C3 on Share of idea units shared in team chat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E93_main | main | Table 6, panel Panel B, col Shared in team chat, row Same window: C2 (S2) − C3 (S2) | Linear probability model with task fixed effects |  |  |  |  |  |  |  | +4.2 | 4.2 | mean_difference | percentage points | 3.4 |  |  |  |  | team | p. 42 ✗ “+4.2” |  |
| E93_robustness_type_fe | robustness | Table 6, panel Panel B, col Shared in team chat, row holding request type fixed | Linear probability model with task and request type fixed effects |  |  |  |  |  |  |  | +4.0 | 4.0 | mean_difference | percentage points | 3.4 |  |  |  |  | team | p. 42 ✗ “+4.0” |  |

*Why E93_main is the main estimate:* Main specification in Table 6, Panel B.

### E94 — In T1, C2 versus C1 on Share of idea units entered without being shared, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E94_main | main | Table 6, panel Panel B, col Entered without being shared, row Late vs. early options: C2 (S2) − C1 (S1) | Linear probability model with task fixed effects |  |  |  |  |  |  |  | +5.1*** | 5.1 | mean_difference | percentage points | 1.8 |  |  |  |  | team | p. 42 ✗ “+5.1***” | p. 23 ✓ “and more often without ever having been shared with teammates (9.6% compared with 3.9%; 5.1 points, p = 0.006).” |
| E94_robustness_type_fe | robustness | Table 6, panel Panel B, col Entered without being shared, row holding request type fixed | Linear probability model with task and request type fixed effects |  |  |  |  |  |  |  | +3.3** | 3.3 | mean_difference | percentage points | 1.6 |  |  |  |  | team | p. 42 ✗ “+3.3**” | p. 23 ✓ “whereas the difference in unshared adoption remains (3.3 points, p = 0 .046).” |

*Why E94_main is the main estimate:* Main specification in Table 6, Panel B.

### E95 — In T1, C2 versus C3 on Share of idea units entered without being shared, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E95_main | main | Table 6, panel Panel B, col Entered without being shared, row Same window: C2 (S2) − C3 (S2) | Linear probability model with task fixed effects |  |  |  |  |  |  |  | −2.0 | -2.0 | mean_difference | percentage points | 2.5 |  |  |  |  | team | p. 42 ✗ “−2.0” |  |
| E95_robustness_type_fe | robustness | Table 6, panel Panel B, col Entered without being shared, row holding request type fixed | Linear probability model with task and request type fixed effects |  |  |  |  |  |  |  | −1.2 | -1.2 | mean_difference | percentage points | 2.6 |  |  |  |  | team | p. 42 ✗ “−1.2” |  |

*Why E95_main is the main estimate:* Main specification in Table 6, Panel B.

### E96 — In T1, C1 versus C4 on AI panel score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E96_main | main | Table 8, panel Panel A, col (2) AI panel (10 models), row Early-search access (C1) | OLS with task fixed effects on standardized AI panel scores |  |  |  |  |  |  | 148 | 0.703*** | 0.703 | regression_coefficient | Standard deviations | 0.23 |  |  |  |  |  | p. 44 ✗ “0.703***” |  |

*Why E96_main is the main estimate:* Primary estimate of condition effect from AI panel scores.

### E97 — In T1, C2 versus C4 on AI panel score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E97_main | main | Table 8, panel Panel A, col (2) AI panel (10 models), row Later-selection access (C2) | OLS with task fixed effects on standardized AI panel scores |  |  |  |  |  |  | 148 | 0.779*** | 0.779 | regression_coefficient | Standard deviations | 0.255 |  |  |  |  |  | p. 44 ✗ “0.779***” |  |

*Why E97_main is the main estimate:* Primary estimate of condition effect from AI panel scores.

### E98 — In T1, C3 versus C4 on AI panel score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E98_main | main | Table 8, panel Panel A, col (2) AI panel (10 models), row Full-process access (C3) | OLS with task fixed effects on standardized AI panel scores |  |  |  |  |  |  | 148 | 1.411*** | 1.411 | regression_coefficient | Standard deviations | 0.224 |  |  |  |  |  | p. 44 ✗ “1.411***” |  |

*Why E98_main is the main estimate:* Primary estimate of condition effect from AI panel scores.

### E99 — In T1, C5 versus C4 on AI panel score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E99_main | main | Table 8, panel Panel A, col (2) AI panel (10 models), row Early-search + warning (C5) | OLS with task fixed effects on standardized AI panel scores |  |  |  |  |  |  | 148 | 0.577** | 0.577 | regression_coefficient | Standard deviations | 0.235 |  |  |  |  |  | p. 44 ✗ “0.577**” |  |

*Why E99_main is the main estimate:* Primary estimate of condition effect from AI panel scores.

### E100 — In T1, C1 versus C2 on AI panel score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E100_main | main | Table 8, panel Panel A, col (2) AI panel (10 models), row C1 − C2 | OLS with task fixed effects on standardized AI panel scores |  |  |  |  |  |  | 148 | −0.075 | -0.075 | regression_coefficient | Standard deviations | 0.256 |  |  |  |  |  | p. 44 ✗ “−0.075” | p. 26 ✓ “and −0.08 under the model panel (p = 0.77).” |
| E100_robustness | robustness | Table 8, panel Panel A, col (3) AI panel excl. DeepSeek V3, row C1 − C2 | OLS on standardized AI panel scores excluding DeepSeek V3 |  |  |  |  |  |  | 148 | −0.100 | -0.1 | regression_coefficient | Standard deviations | 0.254 |  |  |  |  |  | p. 44 ✗ “−0.100” | p. 26 ✓ “Excluding DeepSeek V3, the model closest to the DeepSeek V3.2 assistant, leaves the contrast at−0.10, and excluding both DeepSeek models leaves it at −0.08.” |

*Why E100_main is the main estimate:* Primary estimate of timing contrast from AI panel scores.

### E101 — In T1, C1 versus C4 on AI minus human z-scores, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E101_main | main | Table 8, panel Panel A, col (4) AI minus human, row Early-search access (C1) | OLS on difference between AI and human standardized z-scores |  |  |  |  |  |  | 148 | −0.085 | -0.085 | regression_coefficient | Standard deviations | 0.23 |  |  |  |  |  | p. 44 ✗ “−0.085” |  |

*Why E101_main is the main estimate:* Primary estimate of differential leniency across conditions.

### E102 — In T1, C2 versus C4 on AI minus human z-scores, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E102_main | main | Table 8, panel Panel A, col (4) AI minus human, row Later-selection access (C2) | OLS on difference between AI and human standardized z-scores |  |  |  |  |  |  | 148 | 0.577** | 0.577 | regression_coefficient | Standard deviations | 0.225 |  |  |  |  |  | p. 44 ✗ “0.577**” |  |

*Why E102_main is the main estimate:* Primary estimate of differential leniency across conditions.

### E103 — In T1, C3 versus C4 on AI minus human z-scores, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E103_main | main | Table 8, panel Panel A, col (4) AI minus human, row Full-process access (C3) | OLS on difference between AI and human standardized z-scores |  |  |  |  |  |  | 148 | 0.642*** | 0.642 | regression_coefficient | Standard deviations | 0.218 |  |  |  |  |  | p. 44 ✗ “0.642***” |  |

*Why E103_main is the main estimate:* Primary estimate of differential leniency across conditions.

### E104 — In T1, C5 versus C4 on AI minus human z-scores, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E104_main | main | Table 8, panel Panel A, col (4) AI minus human, row Early-search + warning (C5) | OLS on difference between AI and human standardized z-scores |  |  |  |  |  |  | 148 | 0.068 | 0.068 | regression_coefficient | Standard deviations | 0.232 |  |  |  |  |  | p. 44 ✗ “0.068” |  |

*Why E104_main is the main estimate:* Primary estimate of differential leniency across conditions.

### E105 — In T1, C1 versus C2 on AI minus human z-scores, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E105_main | main | Table 8, panel Panel A, col (4) AI minus human, row C1 − C2 | OLS on difference between AI and human standardized z-scores |  |  |  |  |  |  | 148 | −0.662*** | -0.662 | regression_coefficient | Standard deviations | 0.222 |  |  |  |  |  | p. 44 ✗ “−0.662***” |  |

*Why E105_main is the main estimate:* Primary estimate of differential leniency across conditions.

### E106 — In T1, C1 versus C4 on Best proposal score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E106_main | main | Table E.6, col (2) Best proposal score, row Early-search access (C1) | OLS with task fixed effects |  | 4.699 |  |  |  |  | 148 | 0.646*** | 0.646 | regression_coefficient | Points | 0.129 |  |  |  |  |  | p. 74 ✗ “0.646***” |  |

*Why E106_main is the main estimate:* Alternative portfolio aggregation reported in appendix table.

### E107 — In T1, C2 versus C4 on Best proposal score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E107_main | main | Table E.6, col (2) Best proposal score, row Later-selection access (C2) | OLS with task fixed effects |  | 4.699 |  |  |  |  | 148 | 0.426*** | 0.426 | regression_coefficient | Points | 0.129 |  |  |  |  |  | p. 74 ✗ “0.426***” | p. 24 ✓ “Relative to no AI, later-selection access raised the best proposal by 0.426 points and the total by 6.31 points (both p = 0 .001).” |

*Why E107_main is the main estimate:* Alternative portfolio aggregation reported in appendix table.

### E108 — In T1, C3 versus C4 on Best proposal score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E108_main | main | Table E.6, col (2) Best proposal score, row Full-process access (C3) | OLS with task fixed effects |  | 4.699 |  |  |  |  | 148 | 0.541*** | 0.541 | regression_coefficient | Points | 0.126 |  |  |  |  |  | p. 74 ✗ “0.541***” |  |

*Why E108_main is the main estimate:* Alternative portfolio aggregation reported in appendix table.

### E109 — In T1, C5 versus C4 on Best proposal score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E109_main | main | Table E.6, col (2) Best proposal score, row Early-search + warning (C5) | OLS with task fixed effects |  | 4.699 |  |  |  |  | 148 | 0.366*** | 0.366 | regression_coefficient | Points | 0.138 |  |  |  |  |  | p. 74 ✗ “0.366***” |  |

*Why E109_main is the main estimate:* Alternative portfolio aggregation reported in appendix table.

### E110 — In T1, C1 versus C2 on Best proposal score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E110_main | main | Table E.6, col (2) Best proposal score, row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | 0.221* | 0.221 | regression_coefficient | Points | 0.115 |  |  |  |  |  | p. 74 ✗ “0.221*” | p. 24 ✓ “0.221 points in the best proposal (g = 0.50, p = 0.055)” |

*Why E110_main is the main estimate:* Alternative portfolio aggregation reported in appendix table.

### E111 — In T1, C3 versus C1 on Best proposal score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E111_main | main | Table E.6, col (2) Best proposal score, row C3 − C1 | OLS with task fixed effects |  |  |  |  |  |  | 148 | −0.105 | -0.105 | regression_coefficient | Points | 0.111 |  |  |  |  |  | p. 74 ✗ “−0.105” |  |

*Why E111_main is the main estimate:* Alternative portfolio aggregation reported in appendix table.

### E112 — In T1, C1 versus C4 on Total score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E112_main | main | Table E.6, col (3) Total score (sum), row Early-search access (C1) | OLS with task fixed effects |  | 8.81 |  |  |  |  | 148 | 4.25*** | 4.25 | regression_coefficient | Points | 1.63 |  |  |  |  |  | p. 74 ✗ “4.25***” |  |

*Why E112_main is the main estimate:* Alternative portfolio aggregation reported in appendix table.

### E113 — In T1, C2 versus C4 on Total score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E113_main | main | Table E.6, col (3) Total score (sum), row Later-selection access (C2) | OLS with task fixed effects |  | 8.81 |  |  |  |  | 148 | 6.31*** | 6.31 | regression_coefficient | Points | 1.95 |  |  |  |  |  | p. 74 ✗ “6.31***” | p. 24 ✓ “Relative to no AI, later-selection access raised the best proposal by 0.426 points and the total by 6.31 points (both p = 0 .001).” |

*Why E113_main is the main estimate:* Alternative portfolio aggregation reported in appendix table.

### E114 — In T1, C3 versus C4 on Total score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E114_main | main | Table E.6, col (3) Total score (sum), row Full-process access (C3) | OLS with task fixed effects |  | 8.81 |  |  |  |  | 148 | 2.85 | 2.85 | regression_coefficient | Points | 1.89 |  |  |  |  |  | p. 74 ✗ “2.85” |  |

*Why E114_main is the main estimate:* Alternative portfolio aggregation reported in appendix table.

### E115 — In T1, C5 versus C4 on Total score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E115_main | main | Table E.6, col (3) Total score (sum), row Early-search + warning (C5) | OLS with task fixed effects |  | 8.81 |  |  |  |  | 148 | 1.00 | 1.0 | regression_coefficient | Points | 1.52 |  |  |  |  |  | p. 74 ✗ “1.00” |  |

*Why E115_main is the main estimate:* Alternative portfolio aggregation reported in appendix table.

### E116 — In T1, C1 versus C2 on Total score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E116_main | main | Table E.6, col (3) Total score (sum), row C1 − C2 | OLS with task fixed effects |  |  |  |  |  |  | 148 | −2.06 | -2.06 | regression_coefficient | Points | 2.2 |  |  |  |  |  | p. 74 ✗ “−2.06” | p. 24 ✓ “later-selection submissions summed to 2.06 points more (g = −0.23, p = 0.35).” |

*Why E116_main is the main estimate:* Alternative portfolio aggregation reported in appendix table.

### E117 — In T1, C3 versus C1 on Total score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E117_main | main | Table E.6, col (3) Total score (sum), row C3 − C1 | OLS with task fixed effects |  |  |  |  |  |  | 148 | −1.41 | -1.41 | regression_coefficient | Points | 2.13 |  |  |  |  |  | p. 74 ✗ “−1.41” |  |

*Why E117_main is the main estimate:* Alternative portfolio aggregation reported in appendix table.

### E118 — In T1, C2 versus C1 on AI-derived share of submission sentences, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E118_main | main | Table G.4, panel Panel A, col C2 − C1, row AI-derived share of submission sentences | Welch tests on team means |  |  |  |  |  |  | 148 | +0.167 | 0.167 | mean_difference | Share |  |  | 0.008 |  |  |  | p. 86 ✓ “+0.167 (0.008)” |  |

*Why E118_main is the main estimate:* Main specification in Table G.4.

### E119 — In T1, C2 versus C3 on AI-derived share of submission sentences, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E119_main | main | Table G.4, panel Panel A, col C2 − C3, row AI-derived share of submission sentences | Welch tests on team means |  |  |  |  |  |  | 148 | −0.110 | -0.11 | mean_difference | Share |  |  | 0.009 |  |  |  | p. 86 ✓ “−0.110 (0.009)” |  |

*Why E119_main is the main estimate:* Main specification in Table G.4.

### E120 — In T1, C1 versus C4 on AI-derived share of submission sentences, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E120_main | main | Table G.4, panel Panel A, col C1 − C4, row AI-derived share of submission sentences | Welch tests on team means |  |  |  |  |  |  | 148 | +0.650 | 0.65 | mean_difference | Share |  |  |  | < 0.001 |  |  | p. 86 ✓ “+0.650 (< 0.001)” |  |

*Why E120_main is the main estimate:* Main specification in Table G.4.

### E121 — In T1, C5 versus C1 on AI-derived share of submission sentences, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E121_1 | main | Table G.4, panel Panel A, col C5 − C1, row AI-derived share of submission sentences | Welch tests |  |  |  |  |  |  |  | −0.182 | -0.182 | mean_difference | share |  | [-0.34, -0.03] | 0.02 | 0.020 |  |  | p. 86 ✓ “\| AI-derived share of submission sentences \| +0.167 (0.008) \| −0.110 (0.009) \| +0.650 (< 0.001) \| −0.182 (0.020) \|” | p. 25 ✓ “The share of submission sentences that closely match the team’s own assistant output, a measure defined for every assigned team and therefore a randomized comparison, fell from 65% to 47% (difference −0.18; 95% CI [ −0.34, −0.03]; p = 0 .020; Online Appendix Table G.4).” |

*Why E121_1 is the main estimate:* Only estimate reported for this estimand.

### E122 — In T1, C2 versus C1 on AI-derived share of submission sentences never shared in chat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E122_1 | main | Table G.4, panel Panel A, col C2 − C1, row of which never shared in chat | Welch tests |  |  |  |  |  |  |  | +0.062 | 0.062 | mean_difference | share |  |  | 0.236 | 0.236 |  |  | p. 86 ✓ “\| of which never shared in chat \| +0.062 (0.236) \| −0.201 (0.005) \| +0.133 (0.001) \| −0.049 (0.260) \|” |  |

*Why E122_1 is the main estimate:* Only estimate reported for this estimand.

### E123 — In T1, C2 versus C3 on AI-derived share of submission sentences never shared in chat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E123_1 | main | Table G.4, panel Panel A, col C2 − C3, row of which never shared in chat | Welch tests |  |  |  |  |  |  |  | −0.201 | -0.201 | mean_difference | share |  |  | 0.005 | 0.005 |  |  | p. 86 ✓ “\| of which never shared in chat \| +0.062 (0.236) \| −0.201 (0.005) \| +0.133 (0.001) \| −0.049 (0.260) \|” |  |

*Why E123_1 is the main estimate:* Only estimate reported for this estimand.

### E124 — In T1, C1 versus C4 on AI-derived share of submission sentences never shared in chat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E124_1 | main | Table G.4, panel Panel A, col C1 − C4, row of which never shared in chat | Welch tests |  |  |  |  |  |  |  | +0.133 | 0.133 | mean_difference | share |  |  | 0.001 | 0.001 |  |  | p. 86 ✓ “\| of which never shared in chat \| +0.062 (0.236) \| −0.201 (0.005) \| +0.133 (0.001) \| −0.049 (0.260) \|” |  |

*Why E124_1 is the main estimate:* Only estimate reported for this estimand.

### E125 — In T1, C5 versus C1 on AI-derived share of submission sentences never shared in chat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E125_1 | main | Table G.4, panel Panel A, col C5 − C1, row of which never shared in chat | Welch tests |  |  |  |  |  |  |  | −0.049 | -0.049 | mean_difference | share |  |  | 0.26 | 0.260 |  |  | p. 86 ✓ “\| of which never shared in chat \| +0.062 (0.236) \| −0.201 (0.005) \| +0.133 (0.001) \| −0.049 (0.260) \|” |  |

*Why E125_1 is the main estimate:* Only estimate reported for this estimand.

### E126 — In T1, C2 versus C1 on AI-derived share of submission sentences shared in chat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E126_1 | main | Table G.4, panel Panel A, col C2 − C1, row of which shared in chat | Welch tests |  |  |  |  |  |  |  | +0.104 | 0.104 | mean_difference | share |  |  | 0.088 | 0.088 |  |  | p. 86 ✓ “\| of which shared in chat \| +0.104 (0.088) \| +0.091 (0.187) \| +0.517 (< 0.001) \| −0.133 (0.058) \|” |  |

*Why E126_1 is the main estimate:* Only estimate reported for this estimand.

### E127 — In T1, C2 versus C3 on AI-derived share of submission sentences shared in chat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E127_1 | main | Table G.4, panel Panel A, col C2 − C3, row of which shared in chat | Welch tests |  |  |  |  |  |  |  | +0.091 | 0.091 | mean_difference | share |  |  | 0.187 | 0.187 |  |  | p. 86 ✓ “\| of which shared in chat \| +0.104 (0.088) \| +0.091 (0.187) \| +0.517 (< 0.001) \| −0.133 (0.058) \|” |  |

*Why E127_1 is the main estimate:* Only estimate reported for this estimand.

### E128 — In T1, C1 versus C4 on AI-derived share of submission sentences shared in chat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E128_1 | main | Table G.4, panel Panel A, col C1 − C4, row of which shared in chat | Welch tests |  |  |  |  |  |  |  | +0.517 | 0.517 | mean_difference | share |  |  |  | < 0.001 |  |  | p. 86 ✓ “\| of which shared in chat \| +0.104 (0.088) \| +0.091 (0.187) \| +0.517 (< 0.001) \| −0.133 (0.058) \|” |  |

*Why E128_1 is the main estimate:* Only estimate reported for this estimand.

### E129 — In T1, C5 versus C1 on AI-derived share of submission sentences shared in chat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E129_1 | main | Table G.4, panel Panel A, col C5 − C1, row of which shared in chat | Welch tests |  |  |  |  |  |  |  | −0.133 | -0.133 | mean_difference | share |  |  | 0.058 | 0.058 |  |  | p. 86 ✓ “\| of which shared in chat \| +0.104 (0.088) \| +0.091 (0.187) \| +0.517 (< 0.001) \| −0.133 (0.058) \|” |  |

*Why E129_1 is the main estimate:* Only estimate reported for this estimand.

### Effect estimates in the exhibits that belong to no estimand

- Table D.2, Column 'Hedges g C1-C2', Row 'A': In T1, C1 vs C2 on Rated creativity, for Rater A only
- Table E.5, Row 'Backpack + pet accessory', Column 'C1-C2': In T1, C1 vs C2 on Rated creativity, for Backpack + pet accessory task only
- Table G.2, Row 'C3 (S2) - C3 (S1)', Column 'Raw Entered submission': In T1, C3 selection stage vs C3 search stage on Share of idea units entered the submission
- Table G.4, Panel C, Row 'Similarity to other teams' submissions', Column 'C2-C1': In T1, C2 vs C1 on Similarity to other teams' submissions
- Table H.2, Panel B, Row 'C2 vs. C1', Column 'Estimate': In T1, C2 vs C1 on Semantic proximity among assistant users
- Table I.2, Upper panel, Row '0.1', Column 'C1-C2': In T1, C1 vs C2 on Rated creativity plus 0.1 points per proposal
- Table I.3, Panel B, Row 'Originality quality', Column 'Model panel': In T1, C1 vs C2 on AI panel originality quality score

*Pass c was asked in 4 request(s) of 40, 40, 40, 9 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "lab_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "team" (p. 16 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2026 (p. 15 ✓) |
| period_start_month | 2 |
| period_end_year | 2026 (p. 15 ✓) |
| period_end_month | 3 |
| sample_size | 444 (p. 3 ✓) |
| preregistered | "yes" (p. 15 ✓) |
| incentivized | "yes" (p. 15 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper focuses on the timing of AI exposure in team creative decision tasks." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Product-design task" |
| task_label | "ideation" (p. 10 ✓) |
| soc_major_group | "27" (p. 10 ✓) |
| task_structure | "open_ended" (p. 16 ✓) |
| task_embodiment | "remote" (p. 13 ✓) |
| task_notes | "Task involved three stages: divergent search, convergent selection, and final review." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No-AI control (C4)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "students at a large public university in China" (p. 15 ✓) |
| sample_population_type | "students" (p. 15 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["China"] (p. 15 ✓) |
| n_arm | 29 (p. 33 ✓) |
| arm_description | "No AI assistant during any stage." (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 10 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Early-search access (C1)" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "students at a large public university in China" (p. 15 ✓) |
| sample_population_type | "students" (p. 15 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["China"] (p. 15 ✓) |
| n_arm | 30 (p. 33 ✓) |
| arm_description | "AI assistant available during the 15-minute divergent-search stage (S1) only." (p. 14 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Later-selection access (C2)" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "students at a large public university in China" (p. 15 ✓) |
| sample_population_type | "students" (p. 15 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["China"] (p. 15 ✓) |
| n_arm | 30 (p. 33 ✓) |
| arm_description | "AI assistant available during the 15-minute convergent-selection stage (S2) only." (p. 14 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Full-process access (C3)" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "students at a large public university in China" (p. 15 ✓) |
| sample_population_type | "students" (p. 15 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["China"] (p. 15 ✓) |
| n_arm | 30 (p. 33 ✓) |
| arm_description | "AI assistant available throughout the session." (p. 14 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Early-search + warning (C5)" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "students at a large public university in China" (p. 15 ✓) |
| sample_population_type | "students" (p. 15 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["China"] (p. 15 ✓) |
| n_arm | 29 (p. 33 ✓) |
| arm_description | "AI assistant available during S1 only, with a warning against overreliance after every response." (p. 14 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek V3.2" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 5 arm(s), 268 result row(s) (74 reference-arm rows, 203 marked main). Quotes found: 538/540.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Rated creativity | full sample |  | reference | ✓ |  | 4.392 |  |  |  |  | Table 2, col (1), row Early-search access (C1) |
| T1 | T1 | C | Rated creativity | full sample |  | main | ✓ |  |  |  | 0.486*** | 0.154 | *** | Table 2, col (1), row Early-search access (C1) |
| T1 | T1 | C | Rated creativity | full sample |  | supporting |  |  |  |  | 0.486*** | 0.147 | *** | Table 2, col (2), row Early-search access (C1) |
| T1 | T1 | C | Rated creativity | full sample |  | supporting |  |  |  |  | 0.441*** | 0.168 | *** | Table 2, col (3), row Early-search access (C1) |
| T1 | T1 | C | Rated creativity | full sample |  | supporting |  |  |  |  | 0.486*** | 0.141 | *** | Table 2, col (4), row Early-search access (C1) |
| T1 | T1 | C | Rated creativity | full sample |  | robustness |  |  |  |  | 0.488*** | 0.163 | *** | Table 2, col (5), row Early-search access (C1) |
| T1 | T1 | C | Rated creativity | full sample |  | robustness |  |  |  |  | 0.486 |  |  | Table 7, col Early-search vs. no AI (C1–C4), row Welch t-test, calibrated score |
| T1 | T1 | C | Rated creativity | full sample |  | robustness |  |  |  |  | 0.473 |  |  | Table 7, col Early-search vs. no AI (C1–C4), row Excl. 8 teams with off-schedule stages |
| T1 | T1 | C | Rated creativity | full sample |  | robustness |  |  |  |  | 0.486 |  | 0.002 | Table E.1, col Difference (points), row Early-search vs. no AI (C1–C4) |
| T1 | T1 | C | Rated creativity | full sample |  | robustness |  | 30 | 4.88 | 0.52 | 0.486 |  | 0.002 | Table E.2, col Difference [95% CI], row Early-search vs. no AI (C1–C4) |
| T1 | T1 | C | Rated creativity | full sample |  | robustness |  |  | 4.88 |  | 0.83 |  | 0.002 | Figure 2 |
| T1 | T2 | C | Rated creativity | full sample |  | main | ✓ |  |  |  | 0.130 | 0.165 |  | Table 2, col (1), row Later-selection access (C2) |
| T1 | T2 | C | Rated creativity | full sample |  | supporting |  |  |  |  | 0.124 | 0.165 |  | Table 2, col (2), row Later-selection access (C2) |
| T1 | T2 | C | Rated creativity | full sample |  | supporting |  |  |  |  | 0.073 | 0.195 |  | Table 2, col (3), row Later-selection access (C2) |
| T1 | T2 | C | Rated creativity | full sample |  | robustness |  | 30 | 4.52 | 0.61 | 0.130 |  | 0.425 | Table E.2, col Difference [95% CI], row Later-selection vs. no AI (C2–C4) |
| T1 | T3 | C | Rated creativity | full sample |  | main | ✓ |  |  |  | 0.479*** | 0.152 | *** | Table 2, col (1), row Full-process access (C3) |
| T1 | T3 | C | Rated creativity | full sample |  | supporting |  |  |  |  | 0.473*** | 0.148 | *** | Table 2, col (2), row Full-process access (C3) |
| T1 | T3 | C | Rated creativity | full sample |  | supporting |  |  |  |  | 0.523*** | 0.162 | *** | Table 2, col (3), row Full-process access (C3) |
| T1 | T3 | C | Rated creativity | full sample |  | robustness |  | 30 | 4.87 | 0.5 | 0.479 |  | 0.002 | Table E.2, col Difference [95% CI], row Full-process vs. no AI (C3–C4) |
| T1 | T4 | C | Rated creativity | full sample |  | main | ✓ |  |  |  | 0.319* | 0.177 | * | Table 2, col (1), row Early-search + warning (C5) |
| T1 | T4 | C | Rated creativity | full sample |  | robustness |  | 29 | 4.71 | 0.68 | 0.319 |  | 0.071 | Table E.2, col Difference [95% CI], row Warning vs. no AI (C5–C4) |
| T1 | T2 |  | Rated creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1), row C1 − C2 (timing contrast) |
| T1 | T1 | T2 | Rated creativity | full sample |  | main | ✓ |  |  |  | 0.356** | 0.148 | ** | Table 2, col (1), row C1 − C2 (timing contrast) |
| T1 | T1 | T2 | Rated creativity | full sample |  | supporting |  |  |  |  | 0.361** | 0.153 | ** | Table 2, col (2), row C1 − C2 (timing contrast) |
| T1 | T1 | T2 | Rated creativity | full sample |  | robustness |  | 30 | 4.88 | 0.52 | 0.356 |  | 0.018 | Table E.2, col Difference [95% CI], row Early-search vs. later-selection (C1–C2) |
| T1 | T1 |  | Rated creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1), row C3 − C1 |
| T1 | T3 | T1 | Rated creativity | full sample |  | main | ✓ |  |  |  | -0.007 | 0.134 |  | Table 2, col (1), row C3 − C1 |
| T1 | T3 | T1 | Rated creativity | full sample |  | robustness |  | 30 | 4.87 | 0.5 | -0.007 |  | 0.957 | Table E.2, col Difference [95% CI], row Full-process vs. early-search (C3–C1) |
| T1 | T4 | T1 | Rated creativity | full sample |  | main | ✓ |  |  |  | -0.167 | 0.161 |  | Table 2, col (1), row C5 − C1 |
| T1 | T4 | T1 | Rated creativity | full sample |  | robustness |  | 29 | 4.71 | 0.68 | -0.167 |  | 0.297 | Table E.2, col Difference [95% CI], row Warning vs. early-search (C5–C1) |
| T1 | T4 |  | Rated creativity | full sample |  | reference | ✓ | 29 | 4.71 | 0.68 |  |  |  | Table E.2, col Difference [95% CI], row Full-process vs. warning (C3–C5) |
| T1 | T3 | T4 | Rated creativity | full sample |  | main | ✓ | 30 | 4.87 | 0.5 | 0.160 |  | 0.313 | Table E.2, col Difference [95% CI], row Full-process vs. warning (C3–C5) |
| T1 | C |  | Rated creativity | Industry-expert raters only |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Early-search vs. no AI (C1–C4), row Industry-expert raters only (A, D) |
| T1 | T1 | C | Rated creativity | Industry-expert raters only |  | main | ✓ |  |  |  | 0.778 |  |  | Table 7, col Early-search vs. no AI (C1–C4), row Industry-expert raters only (A, D) |
| T1 | T2 |  | Rated creativity | Industry-expert raters only |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Early-search vs. later-selection (C1–C2), row Industry-expert raters only (A, D) |
| T1 | T1 | T2 | Rated creativity | Industry-expert raters only |  | main | ✓ |  |  |  | 0.435 |  |  | Table 7, col Early-search vs. later-selection (C1–C2), row Industry-expert raters only (A, D) |
| T1 | T3 | C | Rated creativity | Industry-expert raters only |  | main | ✓ |  |  |  | 0.700 |  |  | Table 7, col Full-process vs. no AI (C3–C4), row Industry-expert raters only (A, D) |
| T1 | C |  | Rated creativity | Doctoral raters only |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Early-search vs. no AI (C1–C4), row Doctoral raters only (B, C) |
| T1 | T1 | C | Rated creativity | Doctoral raters only |  | main | ✓ |  |  |  | 0.195 |  |  | Table 7, col Early-search vs. no AI (C1–C4), row Doctoral raters only (B, C) |
| T1 | T2 |  | Rated creativity | Doctoral raters only |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Early-search vs. later-selection (C1–C2), row Doctoral raters only (B, C) |
| T1 | T1 | T2 | Rated creativity | Doctoral raters only |  | main | ✓ |  |  |  | 0.277 |  |  | Table 7, col Early-search vs. later-selection (C1–C2), row Doctoral raters only (B, C) |
| T1 | T3 | C | Rated creativity | Doctoral raters only |  | main | ✓ |  |  |  | 0.258 |  |  | Table 7, col Full-process vs. no AI (C3–C4), row Doctoral raters only (B, C) |
| T1 | C |  | Rated originality | full sample |  | reference | ✓ |  | 4.466 |  |  |  |  | Table 3, col (1) Originality, row Early-search access (C1) |
| T1 | T1 | C | Rated originality | full sample |  | main | ✓ |  |  |  | 0.431** | 0.172 | ** | Table 3, col (1) Originality, row Early-search access (C1) |
| T1 | T2 | C | Rated originality | full sample |  | main | ✓ |  |  |  | 0.068 | 0.192 |  | Table 3, col (1) Originality, row Later-selection access (C2) |
| T1 | T3 | C | Rated originality | full sample |  | main | ✓ |  |  |  | 0.461*** | 0.17 | *** | Table 3, col (1) Originality, row Full-process access (C3) |
| T1 | T4 | C | Rated originality | full sample |  | main | ✓ |  |  |  | 0.332* | 0.188 | * | Table 3, col (1) Originality, row Early-search + warning (C5) |
| T1 | T2 |  | Rated originality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (1) Originality, row C1 − C2 |
| T1 | T1 | T2 | Rated originality | full sample |  | main | ✓ |  |  |  | 0.364** | 0.173 | ** | Table 3, col (1) Originality, row C1 − C2 |
| T1 | C |  | Rated appropriateness | full sample |  | reference | ✓ |  | 4.57 |  |  |  |  | Table 3, col (2) Appropriateness, row Early-search access (C1) |
| T1 | T1 | C | Rated appropriateness | full sample |  | main | ✓ |  |  |  | 0.530*** | 0.121 | *** | Table 3, col (2) Appropriateness, row Early-search access (C1) |
| T1 | T2 | C | Rated appropriateness | full sample |  | main | ✓ |  |  |  | 0.188 | 0.121 |  | Table 3, col (2) Appropriateness, row Later-selection access (C2) |
| T1 | T3 | C | Rated appropriateness | full sample |  | main | ✓ |  |  |  | 0.428*** | 0.126 | *** | Table 3, col (2) Appropriateness, row Full-process access (C3) |
| T1 | T4 | C | Rated appropriateness | full sample |  | main | ✓ |  |  |  | 0.203 | 0.138 |  | Table 3, col (2) Appropriateness, row Early-search + warning (C5) |
| T1 | T2 |  | Rated appropriateness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (2) Appropriateness, row C1 − C2 |
| T1 | T1 | T2 | Rated appropriateness | full sample |  | main | ✓ |  |  |  | 0.342*** | 0.111 | *** | Table 3, col (2) Appropriateness, row C1 − C2 |
| T1 | C |  | Rated elaboration | full sample |  | reference | ✓ |  | 3.867 |  |  |  |  | Table 3, col (3) Elaboration, row Early-search access (C1) |
| T1 | T1 | C | Rated elaboration | full sample |  | main | ✓ |  |  |  | 0.695*** | 0.157 | *** | Table 3, col (3) Elaboration, row Early-search access (C1) |
| T1 | T2 | C | Rated elaboration | full sample |  | main | ✓ |  |  |  | 0.326* | 0.178 | * | Table 3, col (3) Elaboration, row Later-selection access (C2) |
| T1 | T3 | C | Rated elaboration | full sample |  | main | ✓ |  |  |  | 0.579*** | 0.163 | *** | Table 3, col (3) Elaboration, row Full-process access (C3) |
| T1 | T4 | C | Rated elaboration | full sample |  | main | ✓ |  |  |  | 0.338** | 0.166 | ** | Table 3, col (3) Elaboration, row Early-search + warning (C5) |
| T1 | T2 |  | Rated elaboration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (3) Elaboration, row C1 − C2 |
| T1 | T1 | T2 | Rated elaboration | full sample |  | main | ✓ |  |  |  | 0.369* | 0.197 | * | Table 3, col (3) Elaboration, row C1 − C2 |
| T1 | T3 |  | Rated elaboration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel A. Submission and process measures, col (2) Rated elaboration, row C2 − C3 |
| T1 | T2 | T3 | Rated elaboration | full sample |  | main | ✓ |  |  |  | -0.25 | 0.2 |  | Table 5, panel A. Submission and process measures, col (2) Rated elaboration, row C2 − C3 |
| T1 | C |  | Rated originality quality | full sample |  | reference | ✓ |  | 4.075 |  |  |  |  | Table 3, col (4) Originality quality, row Early-search access (C1) |
| T1 | T1 | C | Rated originality quality | full sample |  | main | ✓ |  |  |  | 0.483*** | 0.147 | *** | Table 3, col (4) Originality quality, row Early-search access (C1) |
| T1 | T2 | C | Rated originality quality | full sample |  | main | ✓ |  |  |  | 0.123 | 0.153 |  | Table 3, col (4) Originality quality, row Later-selection access (C2) |
| T1 | T3 | C | Rated originality quality | full sample |  | main | ✓ |  |  |  | 0.442*** | 0.143 | *** | Table 3, col (4) Originality quality, row Full-process access (C3) |
| T1 | T4 | C | Rated originality quality | full sample |  | main | ✓ |  |  |  | 0.347** | 0.158 | ** | Table 3, col (4) Originality quality, row Early-search + warning (C5) |
| T1 | T2 |  | Rated originality quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (4) Originality quality, row C1 − C2 |
| T1 | T1 | T2 | Rated originality quality | full sample |  | main | ✓ |  |  |  | 0.360** | 0.142 | ** | Table 3, col (4) Originality quality, row C1 − C2 |
| T1 | C |  | Rated text quality | full sample |  | reference | ✓ |  | 3.978 |  |  |  |  | Table 3, col (5) Text quality, row Early-search access (C1) |
| T1 | T1 | C | Rated text quality | full sample |  | main | ✓ |  |  |  | 0.502*** | 0.13 | *** | Table 3, col (5) Text quality, row Early-search access (C1) |
| T1 | T2 | C | Rated text quality | full sample |  | main | ✓ |  |  |  | 0.183 | 0.135 |  | Table 3, col (5) Text quality, row Later-selection access (C2) |
| T1 | T3 | C | Rated text quality | full sample |  | main | ✓ |  |  |  | 0.408*** | 0.14 | *** | Table 3, col (5) Text quality, row Full-process access (C3) |
| T1 | T4 | C | Rated text quality | full sample |  | main | ✓ |  |  |  | 0.456*** | 0.12 | *** | Table 3, col (5) Text quality, row Early-search + warning (C5) |
| T1 | T2 |  | Rated text quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (5) Text quality, row C1 − C2 |
| T1 | T1 | T2 | Rated text quality | full sample |  | main | ✓ |  |  |  | 0.319* | 0.167 | * | Table 3, col (5) Text quality, row C1 − C2 |
| T1 | C |  | Pool at the gate (distinct ideas) All | full sample |  | reference | ✓ |  | 3.9 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−no AI |
| T1 | T1 | C | Pool at the gate (distinct ideas) All | full sample |  | main | ✓ |  | 19.8 |  | +15.9 |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−no AI |
| T1 | T1 | C | Pool at the gate (distinct ideas) All | full sample |  | supporting |  |  |  |  | 1.23 |  | < 0.001 | text |
| T1 | T1 | C | Pool at the gate (distinct ideas) All | full sample |  | robustness |  |  | 23.5 |  | +16.81 |  | < 0.001 | Table F.1, col C1 − C4, row Pool: ideas in any search-stage draft |
| T1 | T1 | C | Pool at the gate (distinct ideas) All | full sample |  | robustness |  |  | 19.57 |  | +15.81 |  | < 0.001 | Table F.1, col C1 − C4, row Pool: de-duplication at 0.40 |
| T1 | T1 | C | Pool at the gate (distinct ideas) All | full sample |  | robustness |  |  | 19.9 |  | +15.90 |  | < 0.001 | Table F.1, col C1 − C4, row Pool: de-duplication at 0.60 |
| T1 | T1 | C | Pool at the gate (distinct ideas) All | full sample |  | robustness |  |  | 18.53 |  | +14.84 |  | < 0.001 | Table F.1, col C1 − C4, row Pool: embedding de-duplication (0.85) |
| T1 | T2 |  | Pool at the gate (distinct ideas) All | full sample |  | reference | ✓ |  | 3.8 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−later-selection |
| T1 | T1 | T2 | Pool at the gate (distinct ideas) All | full sample |  | main | ✓ |  | 19.8 |  | +16.0 |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−later-selection |
| T1 | T1 | T2 | Pool at the gate (distinct ideas) All | full sample |  | robustness |  |  | 23.5 |  | +17.20 |  | < 0.001 | Table F.1, col C1 − C2, row Pool: ideas in any search-stage draft |
| T1 | T1 | T2 | Pool at the gate (distinct ideas) All | full sample |  | robustness |  |  | 19.57 |  | +15.80 |  | < 0.001 | Table F.1, col C1 − C2, row Pool: de-duplication at 0.40 |
| T1 | T1 | T2 | Pool at the gate (distinct ideas) All | full sample |  | robustness |  |  | 19.9 |  | +16.03 |  | < 0.001 | Table F.1, col C1 − C2, row Pool: de-duplication at 0.60 |
| T1 | T1 | T2 | Pool at the gate (distinct ideas) All | full sample |  | robustness |  |  | 18.53 |  | +15.17 |  | < 0.001 | Table F.1, col C1 − C2, row Pool: embedding de-duplication (0.85) |
| T1 | T2 | C | Pool at the gate (distinct ideas) All | full sample |  | main | ✓ |  | 3.8 |  | -0.1 |  | 0.87 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Later-selection−no AI |
| T1 | T2 | C | Pool at the gate (distinct ideas) All | full sample |  | robustness |  |  | 6.3 |  | -0.39 |  | 0.659 | Table F.1, col C2 − C4, row Pool: ideas in any search-stage draft |
| T1 | T2 | C | Pool at the gate (distinct ideas) All | full sample |  | robustness |  |  | 3.77 |  | +0.01 |  | 0.989 | Table F.1, col C2 − C4, row Pool: de-duplication at 0.40 |
| T1 | T2 | C | Pool at the gate (distinct ideas) All | full sample |  | robustness |  |  | 3.87 |  | -0.13 |  | 0.82 | Table F.1, col C2 − C4, row Pool: de-duplication at 0.60 |
| T1 | T2 | C | Pool at the gate (distinct ideas) All | full sample |  | robustness |  |  | 3.37 |  | -0.32 |  | 0.527 | Table F.1, col C2 − C4, row Pool: embedding de-duplication (0.85) |
| T1 | C |  | Pool at the gate (distinct ideas) Team's own | full sample |  | reference | ✓ |  | 3.9 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−no AI |
| T1 | T1 | C | Pool at the gate (distinct ideas) Team's own | full sample |  | main | ✓ |  | 1.3 |  | -2.7 |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−no AI |
| T1 | T2 |  | Pool at the gate (distinct ideas) Team's own | full sample |  | reference | ✓ |  | 3.8 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−later-selection |
| T1 | T1 | T2 | Pool at the gate (distinct ideas) Team's own | full sample |  | main | ✓ |  | 1.3 |  | -2.6 |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−later-selection |
| T1 | T2 | C | Pool at the gate (distinct ideas) Team's own | full sample |  | main | ✓ |  | 3.8 |  | -0.1 |  | 0.87 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Later-selection−no AI |
| T1 | C |  | Pool at the gate (distinct ideas) AI-derived | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−no AI |
| T1 | T1 | C | Pool at the gate (distinct ideas) AI-derived | full sample |  | main | ✓ |  | 18.6 |  | +18.6 |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−no AI |
| T1 | T2 |  | Pool at the gate (distinct ideas) AI-derived | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−later-selection |
| T1 | T1 | T2 | Pool at the gate (distinct ideas) AI-derived | full sample |  | main | ✓ |  | 18.6 |  | +18.6 |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−later-selection |
| T1 | C |  | Pool ideas in submission | full sample |  | reference | ✓ |  | 1.2 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−no AI |
| T1 | T1 | C | Pool ideas in submission | full sample |  | main | ✓ |  | 5.1 |  | +3.9 |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−no AI |
| T1 | T2 |  | Pool ideas in submission | full sample |  | reference | ✓ |  | 0.4 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−later-selection |
| T1 | T1 | T2 | Pool ideas in submission | full sample |  | main | ✓ |  | 5.1 |  | +4.7 |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−later-selection |
| T1 | T2 | C | Pool ideas in submission | full sample |  | main | ✓ |  | 0.4 |  | -0.8 |  | 0.007 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Later-selection−no AI |
| T1 | C |  | Proposals per submission | full sample |  | reference | ✓ |  | 2.1 |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Early-search access (C1) |
| T1 | T1 | C | Proposals per submission | full sample |  | main | ✓ |  |  |  | 0.74* | 0.43 |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Early-search access (C1) |
| T1 | T1 | C | Proposals per submission | full sample |  | supporting |  |  | 2.87 |  | +0.76 |  | 0.077 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Proposals submitted, row Early-search−no AI |
| T1 | T1 | C | Proposals per submission | full sample |  | robustness |  |  |  |  | 0.74* | 0.43 |  | Table E.6, col (4) Number of proposals, row Early-search access (C1) |
| T1 | T2 | C | Proposals per submission | full sample |  | main | ✓ |  |  |  | 1.53*** | 0.54 |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Later-selection access (C2) |
| T1 | T2 | C | Proposals per submission | full sample |  | supporting |  |  | 3.63 |  | +1.53 |  | 0.006 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Proposals submitted, row Later-selection−no AI |
| T1 | T2 | C | Proposals per submission | full sample |  | robustness |  |  |  |  | 1.53*** | 0.54 |  | Table E.6, col (4) Number of proposals, row Later-selection access (C2) |
| T1 | T3 | C | Proposals per submission | full sample |  | main | ✓ |  |  |  | 0.39 | 0.46 |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Full-process access (C3) |
| T1 | T3 | C | Proposals per submission | full sample |  | supporting |  |  | 2.5 |  |  |  |  | Table 4, panel Panel A. Condition means, col Proposals submitted, row Full-process (C3) |
| T1 | T3 | C | Proposals per submission | full sample |  | robustness |  |  |  |  | 0.39 | 0.46 |  | Table E.6, col (4) Number of proposals, row Full-process access (C3) |
| T1 | T4 | C | Proposals per submission | full sample |  | main | ✓ |  |  |  | 0.12 | 0.4 |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Early-search + warning (C5) |
| T1 | T4 | C | Proposals per submission | full sample |  | supporting |  |  | 2.24 |  |  |  |  | Table 4, panel Panel A. Condition means, col Proposals submitted, row Early-search + warning (C5) |
| T1 | T4 | C | Proposals per submission | full sample |  | robustness |  |  |  |  | 0.12 | 0.4 |  | Table E.6, col (4) Number of proposals, row Early-search + warning (C5) |
| T1 | T2 |  | Proposals per submission | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C1 − C2 |
| T1 | T1 | T2 | Proposals per submission | full sample |  | main | ✓ |  |  |  | -0.78 | 0.6 |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C1 − C2 |
| T1 | T1 | T2 | Proposals per submission | full sample |  | supporting |  |  | 2.87 |  | -0.77 |  | 0.198 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Proposals submitted, row Early-search−later-selection |
| T1 | T1 | T2 | Proposals per submission | full sample |  | robustness |  |  |  |  | -0.78 | 0.6 |  | Table E.6, col (4) Number of proposals, row C1 − C2 |
| T1 | T3 |  | Proposals per submission | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C2 − C3 |
| T1 | T2 | T3 | Proposals per submission | full sample |  | main | ✓ |  |  |  | 1.13* | 0.62 |  | Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C2 − C3 |
| T1 | T1 |  | Proposals per submission | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.6, col (4) Number of proposals, row C3 − C1 |
| T1 | T3 | T1 | Proposals per submission | full sample |  | main | ✓ |  |  |  | -0.35 | 0.52 |  | Table E.6, col (4) Number of proposals, row C3 − C1 |
| T1 | C |  | Submission text from before the gate | full sample |  | reference | ✓ |  | 22 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−no AI |
| T1 | T1 | C | Submission text from before the gate | full sample |  | main | ✓ |  | 71 |  | +48 pp |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−no AI |
| T1 | T1 | C | Submission text from before the gate | full sample |  | robustness |  |  | 0.74 |  | +0.48 |  | < 0.001 | Table F.1, col C1 − C4, row Pre-gate text share: TF–IDF threshold 0.25 |
| T1 | T1 | C | Submission text from before the gate | full sample |  | robustness |  |  | 0.65 |  | +0.49 |  | < 0.001 | Table F.1, col C1 − C4, row Pre-gate text share: TF–IDF threshold 0.50 |
| T1 | T1 | C | Submission text from before the gate | full sample |  | robustness |  |  | 0.63 |  | +0.40 |  | < 0.001 | Table F.1, col C1 − C4, row Pre-gate text share: embeddings, 5% placebo rate |
| T1 | T1 | C | Submission text from before the gate | full sample |  | robustness |  |  | 0.54 |  | +0.42 |  | < 0.001 | Table F.1, col C1 − C4, row Pre-gate text share: embeddings, 1% placebo rate |
| T1 | T2 |  | Submission text from before the gate | full sample |  | reference | ✓ |  | 5 |  |  |  |  | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−later-selection |
| T1 | T1 | T2 | Submission text from before the gate | full sample |  | main | ✓ |  | 71 |  | +65 pp |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−later-selection |
| T1 | T1 | T2 | Submission text from before the gate | full sample |  | robustness |  |  | 0.74 |  | +0.67 |  | < 0.001 | Table F.1, col C1 − C2, row Pre-gate text share: TF–IDF threshold 0.25 |
| T1 | T1 | T2 | Submission text from before the gate | full sample |  | robustness |  |  | 0.65 |  | +0.62 |  | < 0.001 | Table F.1, col C1 − C2, row Pre-gate text share: TF–IDF threshold 0.50 |
| T1 | T1 | T2 | Submission text from before the gate | full sample |  | robustness |  |  | 0.63 |  | +0.55 |  | < 0.001 | Table F.1, col C1 − C2, row Pre-gate text share: embeddings, 5% placebo rate |
| T1 | T1 | T2 | Submission text from before the gate | full sample |  | robustness |  |  | 0.54 |  | +0.50 |  | < 0.001 | Table F.1, col C1 − C2, row Pre-gate text share: embeddings, 1% placebo rate |
| T1 | T2 | C | Submission text from before the gate | full sample |  | main | ✓ |  | 5 |  | -17 pp |  | <0.001 | Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Later-selection−no AI |
| T1 | T2 | C | Submission text from before the gate | full sample |  | robustness |  |  |  |  | -0.19 |  | < 0.001 | Table F.1, col C2 − C4, row Pre-gate text share: TF–IDF threshold 0.25 |
| T1 | T2 | C | Submission text from before the gate | full sample |  | robustness |  |  |  |  | -0.12 |  | < 0.001 | Table F.1, col C2 − C4, row Pre-gate text share: TF–IDF threshold 0.50 |
| T1 | T2 | C | Submission text from before the gate | full sample |  | robustness |  |  |  |  | -0.16 |  | < 0.001 | Table F.1, col C2 − C4, row Pre-gate text share: embeddings, 5% placebo rate |
| T1 | T2 | C | Submission text from before the gate | full sample |  | robustness |  |  |  |  | -0.08 |  | 0.004 | Table F.1, col C2 − C4, row Pre-gate text share: embeddings, 1% placebo rate |
| T1 | C |  | Submission length | full sample |  | reference | ✓ |  | 442.2 |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search access (C1) |
| T1 | T1 | C | Submission length | full sample |  | main | ✓ |  |  |  | 220.5*** | 72.7 |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search access (C1) |
| T1 | T2 | C | Submission length | full sample |  | main | ✓ |  |  |  | 310.9*** | 77.4 |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Later-selection access (C2) |
| T1 | T3 | C | Submission length | full sample |  | main | ✓ |  |  |  | 262.9** | 107.8 |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Full-process access (C3) |
| T1 | T4 | C | Submission length | full sample |  | main | ✓ |  |  |  | 129.6* | 71.0 |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search + warning (C5) |
| T1 | T2 |  | Submission length | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C1 − C2 |
| T1 | T1 | T2 | Submission length | full sample |  | main | ✓ |  |  |  | -90.5 | 93.3 |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C1 − C2 |
| T1 | T3 |  | Submission length | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C2 − C3 |
| T1 | T2 | T3 | Submission length | full sample |  | main | ✓ |  |  |  | 48.0 | 122.9 |  | Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C2 − C3 |
| T1 | C |  | Characters per proposal | full sample |  | reference | ✓ |  | 243.9 |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search access (C1) |
| T1 | T1 | C | Characters per proposal | full sample |  | main | ✓ |  |  |  | 28.6 | 27.9 |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search access (C1) |
| T1 | T2 | C | Characters per proposal | full sample |  | main | ✓ |  |  |  | 15.2 | 31.7 |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Later-selection access (C2) |
| T1 | T3 | C | Characters per proposal | full sample |  | main | ✓ |  |  |  | 120.2 | 77.6 |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Full-process access (C3) |
| T1 | T4 | C | Characters per proposal | full sample |  | main | ✓ |  |  |  | 97.5* | 58.4 |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search + warning (C5) |
| T1 | T2 |  | Characters per proposal | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C1 − C2 |
| T1 | T1 | T2 | Characters per proposal | full sample |  | main | ✓ |  |  |  | 13.4 | 36.0 |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C1 − C2 |
| T1 | T3 |  | Characters per proposal | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C2 − C3 |
| T1 | T2 | T3 | Characters per proposal | full sample |  | main | ✓ |  |  |  | -105.0 | 81.7 |  | Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C2 − C3 |
| T1 | C |  | Stage-1 chat volume | full sample |  | reference | ✓ |  | 0.6 |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search access (C1) |
| T1 | T1 | C | Stage-1 chat volume | full sample |  | main | ✓ |  |  |  | 1.02*** | 0.23 |  | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search access (C1) |
| T1 | T2 | C | Stage-1 chat volume | full sample |  | main | ✓ |  |  |  | -0.02 | 0.08 |  | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Later-selection access (C2) |
| T1 | T3 | C | Stage-1 chat volume | full sample |  | main | ✓ |  |  |  | 1.04*** | 0.19 |  | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Full-process access (C3) |
| T1 | T4 | C | Stage-1 chat volume | full sample |  | main | ✓ |  |  |  | 1.14*** | 0.25 |  | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search + warning (C5) |
| T1 | T2 |  | Stage-1 chat volume | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C1 − C2 |
| T1 | T1 | T2 | Stage-1 chat volume | full sample |  | main | ✓ |  |  |  | 1.04*** | 0.23 |  | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C1 − C2 |
| T1 | T3 |  | Stage-1 chat volume | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C2 − C3 |
| T1 | T2 | T3 | Stage-1 chat volume | full sample |  | main | ✓ |  |  |  | -1.06*** | 0.19 |  | Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C2 − C3 |
| T1 | C |  | Semantic dispersion | full sample |  | reference | ✓ |  | 0.916 |  |  |  |  | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Early-search access (C1) |
| T1 | T1 | C | Semantic dispersion | full sample |  | main | ✓ |  |  |  | 0.033*** | 0.008 |  | Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Early-search access (C1) |
| T1 | T2 | C | Semantic dispersion | full sample |  | main | ✓ |  |  |  | 0.032*** | 0.009 |  | Table 5, panel Panel A, col (6) Semantic dispersion, row Later-selection access (C2) |
| T1 | T3 | C | Semantic dispersion | full sample |  | main | ✓ |  |  |  | 0.037*** | 0.008 |  | Table 5, panel Panel A, col (6) Semantic dispersion, row Full-process access (C3) |
| T1 | T4 | C | Semantic dispersion | full sample |  | main | ✓ |  |  |  | 0.030*** | 0.009 |  | Table 5, panel Panel A, col (6) Semantic dispersion, row Early-search + warning (C5) |
| T1 | T2 |  | Semantic dispersion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A, col (6) Semantic dispersion, row C1 − C2 |
| T1 | T1 | T2 | Semantic dispersion | full sample |  | main | ✓ |  |  |  | 0.002 | 0.006 |  | Table 5, panel Panel A, col (6) Semantic dispersion, row C1 − C2 |
| T1 | T3 |  | Semantic dispersion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A, col (6) Semantic dispersion, row C2 − C3 |
| T1 | T2 | T3 | Semantic dispersion | full sample |  | main | ✓ |  |  |  | −0.005 | 0.006 |  | Table 5, panel Panel A, col (6) Semantic dispersion, row C2 − C3 |
| T1 | T3 |  | Share of queries to generating new options | full sample |  | reference | ✓ |  | 11.0 |  |  |  |  | Table 5, panel Panel B caption |
| T1 | T2 | T3 | Share of queries to generating new options | full sample |  | main | ✓ |  | 29.1 |  | 18.1 percentage points |  | < 0.001 | Table 5, panel Panel B caption |
| T1 | T2 | T3 | Share of queries to generating new options | full sample |  | robustness |  |  | 21.1 |  |  |  | 0.011 | Table 5, panel Panel B caption |
| T1 | T3 |  | Generation queries per team | full sample |  | reference | ✓ |  | 1.2 |  |  |  |  | Table 5, panel Panel B caption |
| T1 | T2 | T3 | Generation queries per team | full sample |  | main | ✓ |  | 4.07 |  |  |  | < 0.001 | Table 5, panel Panel B caption |
| T1 | T1 |  | Share of idea units entered the submission | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B, col Entered the submission, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | T2 | T1 | Share of idea units entered the submission | full sample |  | main | ✓ |  |  |  | +8.3*** | 2.9 |  | Table 6, panel Panel B, col Entered the submission, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | T2 | T1 | Share of idea units entered the submission | full sample |  | robustness |  |  |  |  | +4.2 | 2.7 |  | Table 6, panel Panel B, col Entered the submission, row holding request type fixed |
| T1 | T3 |  | Share of idea units entered the submission | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B, col Entered the submission, row Same window: C2 (S2) − C3 (S2) |
| T1 | T2 | T3 | Share of idea units entered the submission | full sample |  | main | ✓ |  |  |  | +2.7 | 3.6 |  | Table 6, panel Panel B, col Entered the submission, row Same window: C2 (S2) − C3 (S2) |
| T1 | T2 | T3 | Share of idea units entered the submission | full sample |  | robustness |  |  |  |  | +4.2 | 3.6 |  | Table 6, panel Panel B, col Entered the submission, row holding request type fixed |
| T1 | T1 |  | Share of idea units entered near-verbatim | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B, col Entered near-verbatim, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | T2 | T1 | Share of idea units entered near-verbatim | full sample |  | main | ✓ |  |  |  | +6.1** | 2.4 |  | Table 6, panel Panel B, col Entered near-verbatim, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | T2 | T1 | Share of idea units entered near-verbatim | full sample |  | robustness |  |  |  |  | +3.4 | 2.3 |  | Table 6, panel Panel B, col Entered near-verbatim, row holding request type fixed |
| T1 | T3 |  | Share of idea units entered near-verbatim | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B, col Entered near-verbatim, row Same window: C2 (S2) − C3 (S2) |
| T1 | T2 | T3 | Share of idea units entered near-verbatim | full sample |  | main | ✓ |  |  |  | +6.6** | 2.8 |  | Table 6, panel Panel B, col Entered near-verbatim, row Same window: C2 (S2) − C3 (S2) |
| T1 | T2 | T3 | Share of idea units entered near-verbatim | full sample |  | robustness |  |  |  |  | +8.0*** | 2.9 |  | Table 6, panel Panel B, col Entered near-verbatim, row holding request type fixed |
| T1 | T1 |  | Share of idea units shared in team chat | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B, col Shared in team chat, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | T2 | T1 | Share of idea units shared in team chat | full sample |  | main | ✓ |  |  |  | −0.8 | 3.5 |  | Table 6, panel Panel B, col Shared in team chat, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | T2 | T1 | Share of idea units shared in team chat | full sample |  | robustness |  |  |  |  | −3.2 | 3.7 |  | Table 6, panel Panel B, col Shared in team chat, row holding request type fixed |
| T1 | T3 |  | Share of idea units shared in team chat | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B, col Shared in team chat, row Same window: C2 (S2) − C3 (S2) |
| T1 | T2 | T3 | Share of idea units shared in team chat | full sample |  | main | ✓ |  |  |  | +4.2 | 3.4 |  | Table 6, panel Panel B, col Shared in team chat, row Same window: C2 (S2) − C3 (S2) |
| T1 | T2 | T3 | Share of idea units shared in team chat | full sample |  | robustness |  |  |  |  | +4.0 | 3.4 |  | Table 6, panel Panel B, col Shared in team chat, row holding request type fixed |
| T1 | T1 |  | Share of idea units entered without being shared | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B, col Entered without being shared, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | T2 | T1 | Share of idea units entered without being shared | full sample |  | main | ✓ |  |  |  | +5.1*** | 1.8 |  | Table 6, panel Panel B, col Entered without being shared, row Late vs. early options: C2 (S2) − C1 (S1) |
| T1 | T2 | T1 | Share of idea units entered without being shared | full sample |  | robustness |  |  |  |  | +3.3** | 1.6 |  | Table 6, panel Panel B, col Entered without being shared, row holding request type fixed |
| T1 | T3 |  | Share of idea units entered without being shared | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B, col Entered without being shared, row Same window: C2 (S2) − C3 (S2) |
| T1 | T2 | T3 | Share of idea units entered without being shared | full sample |  | main | ✓ |  |  |  | −2.0 | 2.5 |  | Table 6, panel Panel B, col Entered without being shared, row Same window: C2 (S2) − C3 (S2) |
| T1 | T2 | T3 | Share of idea units entered without being shared | full sample |  | robustness |  |  |  |  | −1.2 | 2.6 |  | Table 6, panel Panel B, col Entered without being shared, row holding request type fixed |
| T1 | C |  | AI panel score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A, col (2) AI panel (10 models), row Early-search access (C1) |
| T1 | T1 | C | AI panel score | full sample |  | main | ✓ |  |  |  | 0.703*** | 0.23 |  | Table 8, panel Panel A, col (2) AI panel (10 models), row Early-search access (C1) |
| T1 | T2 | C | AI panel score | full sample |  | main | ✓ |  |  |  | 0.779*** | 0.255 |  | Table 8, panel Panel A, col (2) AI panel (10 models), row Later-selection access (C2) |
| T1 | T3 | C | AI panel score | full sample |  | main | ✓ |  |  |  | 1.411*** | 0.224 |  | Table 8, panel Panel A, col (2) AI panel (10 models), row Full-process access (C3) |
| T1 | T4 | C | AI panel score | full sample |  | main | ✓ |  |  |  | 0.577** | 0.235 |  | Table 8, panel Panel A, col (2) AI panel (10 models), row Early-search + warning (C5) |
| T1 | T2 |  | AI panel score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A, col (2) AI panel (10 models), row C1 − C2 |
| T1 | T1 | T2 | AI panel score | full sample |  | main | ✓ |  |  |  | −0.075 | 0.256 |  | Table 8, panel Panel A, col (2) AI panel (10 models), row C1 − C2 |
| T1 | T1 | T2 | AI panel score | full sample |  | robustness |  |  |  |  | −0.100 | 0.254 |  | Table 8, panel Panel A, col (3) AI panel excl. DeepSeek V3, row C1 − C2 |
| T1 | C |  | AI minus human z-scores | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A, col (4) AI minus human, row Early-search access (C1) |
| T1 | T1 | C | AI minus human z-scores | full sample |  | main | ✓ |  |  |  | −0.085 | 0.23 |  | Table 8, panel Panel A, col (4) AI minus human, row Early-search access (C1) |
| T1 | T2 | C | AI minus human z-scores | full sample |  | main | ✓ |  |  |  | 0.577** | 0.225 |  | Table 8, panel Panel A, col (4) AI minus human, row Later-selection access (C2) |
| T1 | T3 | C | AI minus human z-scores | full sample |  | main | ✓ |  |  |  | 0.642*** | 0.218 |  | Table 8, panel Panel A, col (4) AI minus human, row Full-process access (C3) |
| T1 | T4 | C | AI minus human z-scores | full sample |  | main | ✓ |  |  |  | 0.068 | 0.232 |  | Table 8, panel Panel A, col (4) AI minus human, row Early-search + warning (C5) |
| T1 | T2 |  | AI minus human z-scores | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Panel A, col (4) AI minus human, row C1 − C2 |
| T1 | T1 | T2 | AI minus human z-scores | full sample |  | main | ✓ |  |  |  | −0.662*** | 0.222 |  | Table 8, panel Panel A, col (4) AI minus human, row C1 − C2 |
| T1 | C |  | Best proposal score | full sample |  | reference | ✓ |  | 4.699 |  |  |  |  | Table E.6, col (2) Best proposal score, row Early-search access (C1) |
| T1 | T1 | C | Best proposal score | full sample |  | main | ✓ |  |  |  | 0.646*** | 0.129 |  | Table E.6, col (2) Best proposal score, row Early-search access (C1) |
| T1 | T2 | C | Best proposal score | full sample |  | main | ✓ |  |  |  | 0.426*** | 0.129 |  | Table E.6, col (2) Best proposal score, row Later-selection access (C2) |
| T1 | T3 | C | Best proposal score | full sample |  | main | ✓ |  |  |  | 0.541*** | 0.126 |  | Table E.6, col (2) Best proposal score, row Full-process access (C3) |
| T1 | T4 | C | Best proposal score | full sample |  | main | ✓ |  |  |  | 0.366*** | 0.138 |  | Table E.6, col (2) Best proposal score, row Early-search + warning (C5) |
| T1 | T2 |  | Best proposal score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.6, col (2) Best proposal score, row C1 − C2 |
| T1 | T1 | T2 | Best proposal score | full sample |  | main | ✓ |  |  |  | 0.221* | 0.115 |  | Table E.6, col (2) Best proposal score, row C1 − C2 |
| T1 | T1 |  | Best proposal score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.6, col (2) Best proposal score, row C3 − C1 |
| T1 | T3 | T1 | Best proposal score | full sample |  | main | ✓ |  |  |  | −0.105 | 0.111 |  | Table E.6, col (2) Best proposal score, row C3 − C1 |
| T1 | C |  | Total score | full sample |  | reference | ✓ |  | 8.81 |  |  |  |  | Table E.6, col (3) Total score (sum), row Early-search access (C1) |
| T1 | T1 | C | Total score | full sample |  | main | ✓ |  |  |  | 4.25*** | 1.63 |  | Table E.6, col (3) Total score (sum), row Early-search access (C1) |
| T1 | T2 | C | Total score | full sample |  | main | ✓ |  |  |  | 6.31*** | 1.95 |  | Table E.6, col (3) Total score (sum), row Later-selection access (C2) |
| T1 | T3 | C | Total score | full sample |  | main | ✓ |  |  |  | 2.85 | 1.89 |  | Table E.6, col (3) Total score (sum), row Full-process access (C3) |
| T1 | T4 | C | Total score | full sample |  | main | ✓ |  |  |  | 1.00 | 1.52 |  | Table E.6, col (3) Total score (sum), row Early-search + warning (C5) |
| T1 | T2 |  | Total score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.6, col (3) Total score (sum), row C1 − C2 |
| T1 | T1 | T2 | Total score | full sample |  | main | ✓ |  |  |  | −2.06 | 2.2 |  | Table E.6, col (3) Total score (sum), row C1 − C2 |
| T1 | T1 |  | Total score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.6, col (3) Total score (sum), row C3 − C1 |
| T1 | T3 | T1 | Total score | full sample |  | main | ✓ |  |  |  | −1.41 | 2.13 |  | Table E.6, col (3) Total score (sum), row C3 − C1 |
| T1 | T1 |  | AI-derived share of submission sentences | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4, panel Panel A, col C2 − C1, row AI-derived share of submission sentences |
| T1 | T2 | T1 | AI-derived share of submission sentences | full sample |  | main | ✓ |  |  |  | +0.167 |  | 0.008 | Table G.4, panel Panel A, col C2 − C1, row AI-derived share of submission sentences |
| T1 | T3 |  | AI-derived share of submission sentences | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4, panel Panel A, col C2 − C3, row AI-derived share of submission sentences |
| T1 | T2 | T3 | AI-derived share of submission sentences | full sample |  | main | ✓ |  |  |  | −0.110 |  | 0.009 | Table G.4, panel Panel A, col C2 − C3, row AI-derived share of submission sentences |
| T1 | C |  | AI-derived share of submission sentences | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4, panel Panel A, col C1 − C4, row AI-derived share of submission sentences |
| T1 | T1 | C | AI-derived share of submission sentences | full sample |  | main | ✓ |  |  |  | +0.650 |  | < 0.001 | Table G.4, panel Panel A, col C1 − C4, row AI-derived share of submission sentences |
| T1 | T4 | T1 | AI-derived share of submission sentences | full sample |  | main | ✓ |  |  |  | −0.182 |  | 0.02 | Table G.4, panel Panel A, col C5 − C1, row AI-derived share of submission sentences |
| T1 | T1 |  | AI-derived share of submission sentences never shared in chat | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4, panel Panel A, col C2 − C1, row of which never shared in chat |
| T1 | T2 | T1 | AI-derived share of submission sentences never shared in chat | full sample |  | main | ✓ |  |  |  | +0.062 |  | 0.236 | Table G.4, panel Panel A, col C2 − C1, row of which never shared in chat |
| T1 | T3 |  | AI-derived share of submission sentences never shared in chat | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4, panel Panel A, col C2 − C3, row of which never shared in chat |
| T1 | T2 | T3 | AI-derived share of submission sentences never shared in chat | full sample |  | main | ✓ |  |  |  | −0.201 |  | 0.005 | Table G.4, panel Panel A, col C2 − C3, row of which never shared in chat |
| T1 | C |  | AI-derived share of submission sentences never shared in chat | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4, panel Panel A, col C1 − C4, row of which never shared in chat |
| T1 | T1 | C | AI-derived share of submission sentences never shared in chat | full sample |  | main | ✓ |  |  |  | +0.133 |  | 0.001 | Table G.4, panel Panel A, col C1 − C4, row of which never shared in chat |
| T1 | T4 | T1 | AI-derived share of submission sentences never shared in chat | full sample |  | main | ✓ |  |  |  | −0.049 |  | 0.26 | Table G.4, panel Panel A, col C5 − C1, row of which never shared in chat |
| T1 | T1 |  | AI-derived share of submission sentences shared in chat | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4, panel Panel A, col C2 − C1, row of which shared in chat |
| T1 | T2 | T1 | AI-derived share of submission sentences shared in chat | full sample |  | main | ✓ |  |  |  | +0.104 |  | 0.088 | Table G.4, panel Panel A, col C2 − C1, row of which shared in chat |
| T1 | T3 |  | AI-derived share of submission sentences shared in chat | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4, panel Panel A, col C2 − C3, row of which shared in chat |
| T1 | T2 | T3 | AI-derived share of submission sentences shared in chat | full sample |  | main | ✓ |  |  |  | +0.091 |  | 0.187 | Table G.4, panel Panel A, col C2 − C3, row of which shared in chat |
| T1 | C |  | AI-derived share of submission sentences shared in chat | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4, panel Panel A, col C1 − C4, row of which shared in chat |
| T1 | T1 | C | AI-derived share of submission sentences shared in chat | full sample |  | main | ✓ |  |  |  | +0.517 |  | < 0.001 | Table G.4, panel Panel A, col C1 − C4, row of which shared in chat |
| T1 | T4 | T1 | AI-derived share of submission sentences shared in chat | full sample |  | main | ✓ |  |  |  | −0.133 |  | 0.058 | Table G.4, panel Panel A, col C5 − C1, row of which shared in chat |

### Checks: 144 failing, 418 warnings

- **fail** `tasks[0].results[182].effect` quote_not_found: quote not found in the PDF text (p. 41): "0.002 | The semantic dispersion of submissions rose by the same amount under both single-window conditions (0.033 and 0."
- **fail** `tasks[0].results[220].effect` quote_not_found: quote not found in the PDF text (p. 44): "−0.075 | and −0.08 under the model panel (p = 0.77)."
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 4.392 does not appear in its quote
- **fail** `tasks[0].results[3].effect:effect_value` number_not_in_quote: effect_value = 0.441 does not appear in its quote
- **fail** `tasks[0].results[5].effect:effect_value` number_not_in_quote: effect_value = 0.488 does not appear in its quote
- **fail** `tasks[0].results[13].effect:effect_value` number_not_in_quote: effect_value = 0.073 does not appear in its quote
- **fail** `tasks[0].results[17].effect:effect_value` number_not_in_quote: effect_value = 0.523 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 4.466 does not appear in its quote
- **fail** `tasks[0].results[49].stats:mean` number_not_in_quote: mean = 4.57 does not appear in its quote
- **fail** `tasks[0].results[56].stats:mean` number_not_in_quote: mean = 3.867 does not appear in its quote
- **fail** `tasks[0].results[65].stats:mean` number_not_in_quote: mean = 4.075 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 3.978 does not appear in its quote
- **fail** `tasks[0].results[82].stats:mean` number_not_in_quote: mean = 23.5 does not appear in its quote
- **fail** `tasks[0].results[82].effect:effect_value` number_not_in_quote: effect_value = 16.81 does not appear in its quote
- **fail** `tasks[0].results[83].stats:mean` number_not_in_quote: mean = 19.57 does not appear in its quote
- **fail** `tasks[0].results[83].effect:effect_value` number_not_in_quote: effect_value = 15.81 does not appear in its quote
- **fail** `tasks[0].results[84].stats:mean` number_not_in_quote: mean = 19.9 does not appear in its quote
- **fail** `tasks[0].results[84].effect:effect_value` number_not_in_quote: effect_value = 15.9 does not appear in its quote
- **fail** `tasks[0].results[85].stats:mean` number_not_in_quote: mean = 18.53 does not appear in its quote
- **fail** `tasks[0].results[85].effect:effect_value` number_not_in_quote: effect_value = 14.84 does not appear in its quote
- **fail** `tasks[0].results[86].stats:mean` number_not_in_quote: mean = 3.8 does not appear in its quote
- **fail** `tasks[0].results[87].stats:mean` number_not_in_quote: mean = 19.8 does not appear in its quote
- **fail** `tasks[0].results[87].effect:effect_value` number_not_in_quote: effect_value = 16.0 does not appear in its quote
- **fail** `tasks[0].results[88].stats:mean` number_not_in_quote: mean = 23.5 does not appear in its quote
- **fail** `tasks[0].results[88].effect:effect_value` number_not_in_quote: effect_value = 17.2 does not appear in its quote
- **fail** `tasks[0].results[89].stats:mean` number_not_in_quote: mean = 19.57 does not appear in its quote
- **fail** `tasks[0].results[89].effect:effect_value` number_not_in_quote: effect_value = 15.8 does not appear in its quote
- **fail** `tasks[0].results[90].stats:mean` number_not_in_quote: mean = 19.9 does not appear in its quote
- **fail** `tasks[0].results[90].effect:effect_value` number_not_in_quote: effect_value = 16.03 does not appear in its quote
- **fail** `tasks[0].results[91].stats:mean` number_not_in_quote: mean = 18.53 does not appear in its quote
- **fail** `tasks[0].results[91].effect:effect_value` number_not_in_quote: effect_value = 15.17 does not appear in its quote
- **fail** `tasks[0].results[92].stats:mean` number_not_in_quote: mean = 3.8 does not appear in its quote
- **fail** `tasks[0].results[92].effect:effect_value` number_not_in_quote: effect_value = -0.1 does not appear in its quote
- **fail** `tasks[0].results[93].stats:mean` number_not_in_quote: mean = 6.3 does not appear in its quote
- **fail** `tasks[0].results[93].effect:effect_value` number_not_in_quote: effect_value = -0.39 does not appear in its quote
- **fail** `tasks[0].results[94].stats:mean` number_not_in_quote: mean = 3.77 does not appear in its quote
- **fail** `tasks[0].results[94].effect:effect_value` number_not_in_quote: effect_value = 0.01 does not appear in its quote
- **fail** `tasks[0].results[95].stats:mean` number_not_in_quote: mean = 3.87 does not appear in its quote
- **fail** `tasks[0].results[95].effect:effect_value` number_not_in_quote: effect_value = -0.13 does not appear in its quote
- **fail** `tasks[0].results[96].stats:mean` number_not_in_quote: mean = 3.37 does not appear in its quote
- **fail** `tasks[0].results[96].effect:effect_value` number_not_in_quote: effect_value = -0.32 does not appear in its quote
- **fail** `tasks[0].results[98].effect:effect_value` number_not_in_quote: effect_value = -2.7 does not appear in its quote
- **fail** `tasks[0].results[99].stats:mean` number_not_in_quote: mean = 3.8 does not appear in its quote
- **fail** `tasks[0].results[100].stats:mean` number_not_in_quote: mean = 1.3 does not appear in its quote
- **fail** `tasks[0].results[100].effect:effect_value` number_not_in_quote: effect_value = -2.6 does not appear in its quote
- **fail** `tasks[0].results[101].stats:mean` number_not_in_quote: mean = 3.8 does not appear in its quote
- **fail** `tasks[0].results[101].effect:effect_value` number_not_in_quote: effect_value = -0.1 does not appear in its quote
- **fail** `tasks[0].results[102].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[104].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[105].stats:mean` number_not_in_quote: mean = 18.6 does not appear in its quote
- **fail** `tasks[0].results[105].effect:effect_value` number_not_in_quote: effect_value = 18.6 does not appear in its quote
- **fail** `tasks[0].results[106].stats:mean` number_not_in_quote: mean = 1.2 does not appear in its quote
- **fail** `tasks[0].results[107].stats:mean` number_not_in_quote: mean = 5.1 does not appear in its quote
- **fail** `tasks[0].results[107].effect:effect_value` number_not_in_quote: effect_value = 3.9 does not appear in its quote
- **fail** `tasks[0].results[108].stats:mean` number_not_in_quote: mean = 0.4 does not appear in its quote
- **fail** `tasks[0].results[109].stats:mean` number_not_in_quote: mean = 5.1 does not appear in its quote
- **fail** `tasks[0].results[109].effect:effect_value` number_not_in_quote: effect_value = 4.7 does not appear in its quote
- **fail** `tasks[0].results[110].stats:mean` number_not_in_quote: mean = 0.4 does not appear in its quote
- **fail** `tasks[0].results[110].effect:effect_value` number_not_in_quote: effect_value = -0.8 does not appear in its quote
- **fail** `tasks[0].results[113].stats:mean` number_not_in_quote: mean = 2.87 does not appear in its quote
- **fail** `tasks[0].results[113].effect:effect_value` number_not_in_quote: effect_value = 0.76 does not appear in its quote
- **fail** `tasks[0].results[114].effect:effect_value` number_not_in_quote: effect_value = 0.74 does not appear in its quote
- **fail** `tasks[0].results[116].stats:mean` number_not_in_quote: mean = 3.63 does not appear in its quote
- **fail** `tasks[0].results[116].effect:effect_value` number_not_in_quote: effect_value = 1.53 does not appear in its quote
- **fail** `tasks[0].results[117].effect:effect_value` number_not_in_quote: effect_value = 1.53 does not appear in its quote
- **fail** `tasks[0].results[118].effect:effect_value` number_not_in_quote: effect_value = 0.39 does not appear in its quote
- **fail** `tasks[0].results[119].stats:mean` number_not_in_quote: mean = 2.5 does not appear in its quote
- **fail** `tasks[0].results[120].effect:effect_value` number_not_in_quote: effect_value = 0.39 does not appear in its quote
- **fail** `tasks[0].results[121].effect:effect_value` number_not_in_quote: effect_value = 0.12 does not appear in its quote
- **fail** `tasks[0].results[122].stats:mean` number_not_in_quote: mean = 2.24 does not appear in its quote
- **fail** `tasks[0].results[123].effect:effect_value` number_not_in_quote: effect_value = 0.12 does not appear in its quote
- **fail** `tasks[0].results[126].stats:mean` number_not_in_quote: mean = 2.87 does not appear in its quote
- **fail** `tasks[0].results[126].effect:effect_value` number_not_in_quote: effect_value = -0.77 does not appear in its quote
- **fail** `tasks[0].results[127].effect:effect_value` number_not_in_quote: effect_value = -0.78 does not appear in its quote
- **fail** `tasks[0].results[131].effect:effect_value` number_not_in_quote: effect_value = -0.35 does not appear in its quote
- **fail** `tasks[0].results[133].effect:effect_value` number_not_in_quote: effect_value = 48 does not appear in its quote
- **fail** `tasks[0].results[134].stats:mean` number_not_in_quote: mean = 0.74 does not appear in its quote
- **fail** `tasks[0].results[134].effect:effect_value` number_not_in_quote: effect_value = 0.48 does not appear in its quote
- **fail** `tasks[0].results[135].stats:mean` number_not_in_quote: mean = 0.65 does not appear in its quote
- **fail** `tasks[0].results[135].effect:effect_value` number_not_in_quote: effect_value = 0.49 does not appear in its quote
- **fail** `tasks[0].results[136].stats:mean` number_not_in_quote: mean = 0.63 does not appear in its quote
- **fail** `tasks[0].results[136].effect:effect_value` number_not_in_quote: effect_value = 0.4 does not appear in its quote
- **fail** `tasks[0].results[137].stats:mean` number_not_in_quote: mean = 0.54 does not appear in its quote
- **fail** `tasks[0].results[137].effect:effect_value` number_not_in_quote: effect_value = 0.42 does not appear in its quote
- **fail** `tasks[0].results[139].effect:effect_value` number_not_in_quote: effect_value = 65 does not appear in its quote
- **fail** `tasks[0].results[140].stats:mean` number_not_in_quote: mean = 0.74 does not appear in its quote
- **fail** `tasks[0].results[140].effect:effect_value` number_not_in_quote: effect_value = 0.67 does not appear in its quote
- **fail** `tasks[0].results[141].stats:mean` number_not_in_quote: mean = 0.65 does not appear in its quote
- **fail** `tasks[0].results[141].effect:effect_value` number_not_in_quote: effect_value = 0.62 does not appear in its quote
- **fail** `tasks[0].results[142].stats:mean` number_not_in_quote: mean = 0.63 does not appear in its quote
- **fail** `tasks[0].results[142].effect:effect_value` number_not_in_quote: effect_value = 0.55 does not appear in its quote
- **fail** `tasks[0].results[143].stats:mean` number_not_in_quote: mean = 0.54 does not appear in its quote
- **fail** `tasks[0].results[143].effect:effect_value` number_not_in_quote: effect_value = 0.5 does not appear in its quote
- **fail** `tasks[0].results[144].effect:effect_value` number_not_in_quote: effect_value = -17 does not appear in its quote
- **fail** `tasks[0].results[145].effect:effect_value` number_not_in_quote: effect_value = -0.19 does not appear in its quote
- **fail** `tasks[0].results[146].effect:effect_value` number_not_in_quote: effect_value = -0.12 does not appear in its quote
- **fail** `tasks[0].results[147].effect:effect_value` number_not_in_quote: effect_value = -0.16 does not appear in its quote
- **fail** `tasks[0].results[148].effect:effect_value` number_not_in_quote: effect_value = -0.08 does not appear in its quote
- **fail** `tasks[0].results[149].stats:mean` number_not_in_quote: mean = 442.2 does not appear in its quote
- **fail** `tasks[0].results[150].effect:effect_value` number_not_in_quote: effect_value = 220.5 does not appear in its quote
- **fail** `tasks[0].results[151].effect:effect_value` number_not_in_quote: effect_value = 310.9 does not appear in its quote
- **fail** `tasks[0].results[152].effect:effect_value` number_not_in_quote: effect_value = 262.9 does not appear in its quote
- **fail** `tasks[0].results[153].effect:effect_value` number_not_in_quote: effect_value = 129.6 does not appear in its quote
- **fail** `tasks[0].results[155].effect:effect_value` number_not_in_quote: effect_value = -90.5 does not appear in its quote
- **fail** `tasks[0].results[157].effect:effect_value` number_not_in_quote: effect_value = 48.0 does not appear in its quote
- **fail** `tasks[0].results[158].stats:mean` number_not_in_quote: mean = 243.9 does not appear in its quote
- **fail** `tasks[0].results[159].effect:effect_value` number_not_in_quote: effect_value = 28.6 does not appear in its quote
- **fail** `tasks[0].results[160].effect:effect_value` number_not_in_quote: effect_value = 15.2 does not appear in its quote
- **fail** `tasks[0].results[161].effect:effect_value` number_not_in_quote: effect_value = 120.2 does not appear in its quote
- **fail** `tasks[0].results[162].effect:effect_value` number_not_in_quote: effect_value = 97.5 does not appear in its quote
- **fail** `tasks[0].results[164].effect:effect_value` number_not_in_quote: effect_value = 13.4 does not appear in its quote
- **fail** `tasks[0].results[166].effect:effect_value` number_not_in_quote: effect_value = -105.0 does not appear in its quote
- **fail** `tasks[0].results[167].stats:mean` number_not_in_quote: mean = 0.6 does not appear in its quote
- **fail** `tasks[0].results[168].effect:effect_value` number_not_in_quote: effect_value = 1.02 does not appear in its quote
- **fail** `tasks[0].results[170].effect:effect_value` number_not_in_quote: effect_value = 1.04 does not appear in its quote
- **fail** `tasks[0].results[171].effect:effect_value` number_not_in_quote: effect_value = 1.14 does not appear in its quote
- **fail** `tasks[0].results[173].effect:effect_value` number_not_in_quote: effect_value = 1.04 does not appear in its quote
- **fail** `tasks[0].results[175].effect:effect_value` number_not_in_quote: effect_value = -1.06 does not appear in its quote
- **fail** `tasks[0].results[176].stats:mean` number_not_in_quote: mean = 0.916 does not appear in its quote
- **fail** `tasks[0].results[189].effect:effect_value` number_not_in_quote: effect_value = 2.87 does not appear in its quote
- **fail** `tasks[0].results[210].effect:se` number_not_in_quote: se = 1.6 does not appear in its quote
- **fail** `tasks[0].results[229].stats:mean` number_not_in_quote: mean = 4.699 does not appear in its quote
- **fail** `tasks[0].results[238].stats:mean` number_not_in_quote: mean = 8.81 does not appear in its quote
- **fail** `tasks[0].results[93]` sign_disagrees: effect_value -0.39 has the opposite sign of mean difference 2.4
- **fail** `tasks[0].results[94]` sign_disagrees: effect_value 0.01 has the opposite sign of mean difference -0.13
- **fail** `tasks[0].results[134]` sign_disagrees: effect_value 0.48 has the opposite sign of mean difference -21.26
- **fail** `tasks[0].results[135]` sign_disagrees: effect_value 0.49 has the opposite sign of mean difference -21.35
- **fail** `tasks[0].results[136]` sign_disagrees: effect_value 0.4 has the opposite sign of mean difference -21.37
- **fail** `tasks[0].results[137]` sign_disagrees: effect_value 0.42 has the opposite sign of mean difference -21.46
- **fail** `tasks[0].results[140]` sign_disagrees: effect_value 0.67 has the opposite sign of mean difference -4.26
- **fail** `tasks[0].results[141]` sign_disagrees: effect_value 0.62 has the opposite sign of mean difference -4.35
- **fail** `tasks[0].results[142]` sign_disagrees: effect_value 0.55 has the opposite sign of mean difference -4.37
- **fail** `tasks[0].results[143]` sign_disagrees: effect_value 0.5 has the opposite sign of mean difference -4.46
- **fail** `estimates[E91_robustness_type_fe]` source_cell_mismatch: effect 8.0 is not printed in the cited cell “+3.4” (Table 6, row “holding request type fixed”, column “Entered near-verbatim”)
- **fail** `estimates[E93_robustness_type_fe]` source_cell_mismatch: effect 4.0 is not printed in the cited cell “−3.2” (Table 6, row “holding request type fixed”, column “Shared in team chat”)
- **fail** `estimates[E95_robustness_type_fe]` source_cell_mismatch: effect -1.2 is not printed in the cited cell “+3.3**” (Table 6, row “holding request type fixed”, column “Entered without being shared”)
- **fail** `estimates[E88_robustness_type_fe]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 2, column 2): E88_robustness_type_fe, E89_robustness_type_fe
- **fail** `estimates[E90_robustness_type_fe]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 2, column 3): E90_robustness_type_fe, E91_robustness_type_fe
- **fail** `estimates[E92_robustness_type_fe]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 2, column 4): E92_robustness_type_fe, E93_robustness_type_fe
- **fail** `estimates[E94_robustness_type_fe]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 2, column 5): E94_robustness_type_fe, E95_robustness_type_fe
- **fail** `estimates[E89_robustness_type_fe]` se_differs_from_table: se 3.6 but the table prints “(2.7)”
- **fail** `estimates[E91_robustness_type_fe]` se_differs_from_table: se 2.9 but the table prints “(2.3)”
- **fail** `estimates[E93_robustness_type_fe]` se_differs_from_table: se 3.4 but the table prints “(3.7)”
- **fail** `estimates[E95_robustness_type_fe]` se_differs_from_table: se 2.6 but the table prints “(1.6)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.154 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.147 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.168 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 592 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.141 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 1573 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.163 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:p_value` number_on_page_not_in_quote: p_value = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:p_value` number_on_page_not_in_quote: p_value = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.165 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.165 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.195 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:p_value` number_on_page_not_in_quote: p_value = 0.425 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.152 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.148 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.162 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:p_value` number_on_page_not_in_quote: p_value = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.177 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:p_value` number_on_page_not_in_quote: p_value = 0.071 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.148 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.153 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:p_value` number_on_page_not_in_quote: p_value = 0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.134 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:p_value` number_on_page_not_in_quote: p_value = 0.957 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.161 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:p_value` number_on_page_not_in_quote: p_value = 0.297 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:p_value` number_on_page_not_in_quote: p_value = 0.313 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.172 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.192 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.188 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 0.173 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:se` number_on_page_not_in_quote: se = 0.121 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.121 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 0.126 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 5 of 5; outcomes 29 of 29
- estimands: 129 in both runs, 0 only here, 0 only in r2
- estimates: 194 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 40/40
- design cells over 0 runs and the primary: 58 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
