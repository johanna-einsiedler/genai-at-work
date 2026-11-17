# Split extraction, a trial — Creative scar without generative AI: Individual creativity fails to sustain while homogeneity keeps climbing (72702679e38c)

Four passes run 2026-11-17 08:37 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 134,870 input and 101,475 output tokens, about $1.49. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Academic publications | Longitudinal analysis of scholars' publications before and after the release of ChatGPT, assessing quantity, quality, and homogeneity. | 17,144 authors from the Web of Science database | p. 3 ✓ “We randomly selected scholars from all 21 subject categories in the Web of Science (WOS) database.” |
| T2 | Alternative Uses Task (AUT) | Participants generated multiple creative uses for common objects within 3 minutes. Follow-up unaided tasks on Days 7, 30, and 60 were also conducted but are not evaluated as outcomes here. | 61 college students | p. 6 ✓ “First, we administered the Alternative Uses Task (AUT, Guilford, 1967), a classic paradigm widely used to measure divergent thinking, in which participants are given 3 min to generate multiple creative uses for common objects” |
| T3 | Problem-solving tasks | Participants proposed novel and useful solutions to complex, open-ended problems. Follow-up unaided tasks on Days 7, 30, and 60 were also conducted but are not evaluated as outcomes here. | 61 college students | p. 6 ✓ “Second, we employed problem-solving tasks that required participants to propose novel and useful solutions to complex, ill-defined, or open-ended problems (e.g., develop innovative features for the SmartBike; Noy & Zhang, 2023).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-ChatGPT | No access to ChatGPT (publications before 2023) | Scholars publishing before 2023 | 17144 | p. 3 ✓ “The final sample consisted of 17,144 authors and a total of 419,344 target publications.” | p. 4 ✓ “publications before 2023, without ChatGPT access” |
| T1 | T1 |  |  | Post-ChatGPT | Access to ChatGPT-3.5 (publications in and after 2023) | Scholars publishing in and after 2023 | 17144 | p. 3 ✓ “The final sample consisted of 17,144 authors and a total of 419,344 target publications.” | p. 4 ✓ “publications in and after 2023, with ChatGPT access” |
| C2 | T2, T3 | yes | no_ai_concurrent | Control group | Completed all tasks without AI assistance | College students in the control group | 30 | p. 6 ✓ “the control group, which completed all tasks without assistance (n = 30).” | p. 6 ✓ “the control group, which completed all tasks without assistance (n = 30).” |
| T2 | T2, T3 |  |  | Experimental group | Access to ChatGPT-4.0 to assist with their creative tasks | College students in the experimental group | 31 | p. 6 ✓ “the experimental group, which had access to ChatGPT (n = 31)” | p. 6 ✓ “the experimental group, which had access to ChatGPT (n = 31)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Publication quantity | Count | up | performance | output_count | productivity_time | worker | Number of publications recorded in Web of Science. | p. 3 ✓ “The number of publications served as the objective measure of output.” |
| O2 | Publication quality | JCR Quartiles | up | performance | rating | productivity_quality | output | Journal Citation Reports (JCR) Quartiles ranking from 1 to 4. | p. 3 ✓ “The quality of publications was evaluated by Journal Citation Reports (JCR)Quartiles” |
| O3 | Content similarity (Task 1) | Cosine similarity | neutral | performance | other | output_diversity | output | Cosine similarity of sentence-level embeddings using Sentence-BERT. | p. 3 ✓ “Semantic similarity between two texts was computed as the cosine similarity of their embeddings (range 0–1)” |
| O4 | Linguistic style similarity (Task 1) | Stylistic similarity index | neutral | performance | other | output_diversity | output | Aggregated repeated character sequences longer than two characters. | p. 4 ✓ “we detected repeated character sequences longer than two characters, and aggregated these matches into a stylistic similarity index.” |
| O5 | Novelty | Sum of scores (1-7 scale) | up | performance | rating | productivity_quality | output | Evaluated by two raters on a 7-point Likert scale, indexed by summing scores across ideas. | p. 6 ✓ “For each idea, two raters evaluated the novelty (i.e., the originality of the idea) and usefulness (i.e., the practicality of the idea) based on their tacit and personal understandings, on a 7-point Likert scale” |
| O6 | Usefulness | Sum of scores (1-7 scale) | up | performance | rating | productivity_quality | output | Evaluated by two raters on a 7-point Likert scale, indexed by summing scores across ideas. | p. 6 ✓ “novelty and usefulness were indexed by summing scores across all generated ideas.” |
| O7 | Flexibility | Count | up | performance | other | productivity_quality | output | Categorizing the diversity of distinct usage categories proposed. | p. 6 ✓ “flexibility was assessed by categorizing the diversity of distinct usage categories proposed.” |
| O8 | Content similarity (Task 2) | Cosine similarity | neutral | performance | other | output_diversity | output | Cosine similarity of sentence-level embeddings using the same algorithm as Study 1. | p. 8 ✓ “Consistent with Study 1, we employed the same algorithm to compute the content similarity and linguistic style similarity of the generated content.” |
| O9 | Linguistic style similarity (Task 2) | Stylistic similarity index | neutral | performance | other | output_diversity | output | Linguistic style matching algorithm using the same approach as Study 1. | p. 8 ✓ “Consistent with Study 1, we employed the same algorithm to compute the content similarity and linguistic style similarity of the generated content.” |
| O10 | Creativity | Score (1-7 scale) | up | performance | rating | productivity_quality | output | Rated by two independent raters on a 7-point Likert scale. | p. 7 ✓ “novelty and usefulness of the solution” |
| O11 | Content quality | Score (1-7 scale) | up | performance | rating | productivity_quality | output | Rated by two independent raters on a 7-point Likert scale. | p. 7 ✓ “(2) content quality (i.e., clarity, structure, and logic of the solution)” |
| O12 | Public favor | Score (1-7 scale) | up | performance | rating | productivity_quality | output | Rated by two independent raters on a 7-point Likert scale. | p. 7 ✓ “(3) public favor (i.e., expected consumer acceptance)” |
| O13 | Market success | Score (1-7 scale) | up | performance | rating | productivity_quality | output | Rated by two independent raters on a 7-point Likert scale. | p. 7 ✓ “(4) market success (i.e., predicted commercial viability)” |
| O14 | Content similarity (Task 3) | Cosine similarity | neutral | performance | other | output_diversity | output | Cosine similarity of sentence-level embeddings using the same algorithm as Study 1. | p. 10 ✓ “Similarly, content similarity became significantly higher from Day 2” |
| O15 | Linguistic style similarity (Task 3) | Stylistic similarity index | neutral | performance | other | output_diversity | output | Linguistic style matching algorithm using the same approach as Study 1. | p. 10 ✓ “Linguistic style similarity increased dramatically in the experimental group from Day 2” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quantity, for full sample | p. 5 ✓ “Results from local linear regressions demonstrated a positive causal influence of ChatGPT’s release on scholars’ publication quantity across five subject categories, with an average estimated coefficient of β = 0.90” |
| E2 | T1 | T1 vs C | O1 | Technology |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quantity, for Technology | p. 5 ✓ “The strongest effects appeared in Technology (β = 1.18, s.e. = 0.08, 95 % CIs = [1.03, 1.34]) and Physical Sciences” |
| E3 | T1 | T1 vs C | O1 | Physical Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quantity, for Physical Sciences | p. 5 ✓ “The strongest effects appeared in Technology (β = 1.18, s.e. = 0.08, 95 % CIs = [1.03, 1.34]) and Physical Sciences” |
| E4 | T1 | T1 vs C | O1 | Life Sciences & Biomedicine |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quantity, for Life Sciences & Biomedicine | p. 5 ✓ “followed by Life Sciences & Biomedicine (β = 0.86, s.e. = 0.07, 95 % CIs = [0.73, 1.00])” |
| E5 | T1 | T1 vs C | O1 | Arts & Humanities |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quantity, for Arts & Humanities | p. 5 ✓ “followed by Life Sciences & Biomedicine (β = 0.86, s.e. = 0.07, 95 % CIs = [0.73, 1.00]) and Arts & Humanities (β = 0.59, s.e. = 0.06, 95 % CIs = [0.48, 0.70]).” |
| E6 | T1 | T1 vs C | O1 | Social Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quantity, for Social Sciences | p. 5 ✓ “In contrast, the effect in Social Sciences was relatively smaller (β = 0.39, s.e. = 0.03, 95 % CIs = [0.33, 0.46]).” |
| E7 | T1 | T1 vs C | O2 | full sample |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quality, for full sample | p. 5 ✓ “ChatGPT’s release also showed a positive impact on the JCR Quartile rankings of scholars’ publications in most disciplines, with an average estimated coefficient of β = 0.06” |
| E8 | T1 | T1 vs C | O2 | Technology |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quality, for Technology | p. 5 ✓ “However, the effect was weaker in Social Sciences (β = 0.02, s.e. = 0.01, 95 % CIs = [0.002, 0.044]) and nonsignificant in Technology” |
| E9 | T1 | T1 vs C | O2 | Physical Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quality, for Physical Sciences | p. 5 ✓ “ChatGPT’s release also showed a positive impact on the JCR Quartile rankings of scholars’ publications in most disciplines, with an average estimated coefficient of β = 0.06” |
| E10 | T1 | T1 vs C | O2 | Life Sciences & Biomedicine |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quality, for Life Sciences & Biomedicine | p. 5 ✓ “ChatGPT’s release also showed a positive impact on the JCR Quartile rankings of scholars’ publications in most disciplines, with an average estimated coefficient of β = 0.06” |
| E11 | T1 | T1 vs C | O2 | Arts & Humanities |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quality, for Arts & Humanities | p. 5 ✓ “ChatGPT’s release also showed a positive impact on the JCR Quartile rankings of scholars’ publications in most disciplines, with an average estimated coefficient of β = 0.06” |
| E12 | T1 | T1 vs C | O2 | Social Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quality, for Social Sciences | p. 5 ✓ “However, the effect was weaker in Social Sciences (β = 0.02, s.e. = 0.01, 95 % CIs = [0.002, 0.044]) and nonsignificant in Technology” |
| E13 | T1 | T1 vs C | O3 | full sample |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Content similarity (Task 1), for full sample | p. 5 ✓ “Similarly, ChatGPT’s release also exhibited a positive and significant effect on content similarity was β = 0.007” |
| E14 | T1 | T1 vs C | O3 | Technology |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Content similarity (Task 1), for Technology | p. 5 ✓ “These findings were consistent across all five disciplinary fields. Detailed results were presented in Supplementary Tables S3 and S4.” |
| E15 | T1 | T1 vs C | O3 | Physical Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Content similarity (Task 1), for Physical Sciences | p. 5 ✓ “These findings were consistent across all five disciplinary fields. Detailed results were presented in Supplementary Tables S3 and S4.” |
| E16 | T1 | T1 vs C | O3 | Life Sciences & Biomedicine |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Content similarity (Task 1), for Life Sciences & Biomedicine | p. 5 ✓ “These findings were consistent across all five disciplinary fields. Detailed results were presented in Supplementary Tables S3 and S4.” |
| E17 | T1 | T1 vs C | O3 | Arts & Humanities |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Content similarity (Task 1), for Arts & Humanities | p. 5 ✓ “These findings were consistent across all five disciplinary fields. Detailed results were presented in Supplementary Tables S3 and S4.” |
| E18 | T1 | T1 vs C | O3 | Social Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Content similarity (Task 1), for Social Sciences | p. 5 ✓ “These findings were consistent across all five disciplinary fields. Detailed results were presented in Supplementary Tables S3 and S4.” |
| E19 | T1 | T1 vs C | O4 | full sample |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Linguistic style similarity (Task 1), for full sample | p. 5 ✓ “The average estimated coefficient for linguistic style similarity was β = 0.79” |
| E20 | T1 | T1 vs C | O4 | Technology |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Linguistic style similarity (Task 1), for Technology | p. 5 ✓ “In contrast, the effect was non-significant for scholars in Technology” |
| E21 | T1 | T1 vs C | O4 | Physical Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Linguistic style similarity (Task 1), for Physical Sciences | p. 5 ✓ “The strongest effects were observed in Physical Sciences (β = 1.48, s.e. = 0.18, 95 % CIs = [1.13, 1.84]) and Arts & Humanities” |
| E22 | T1 | T1 vs C | O4 | Life Sciences & Biomedicine |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Linguistic style similarity (Task 1), for Life Sciences & Biomedicine | p. 5 ✓ “The average estimated coefficient for linguistic style similarity was β = 0.79” |
| E23 | T1 | T1 vs C | O4 | Arts & Humanities |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Linguistic style similarity (Task 1), for Arts & Humanities | p. 5 ✓ “The strongest effects were observed in Physical Sciences (β = 1.48, s.e. = 0.18, 95 % CIs = [1.13, 1.84]) and Arts & Humanities” |
| E24 | T1 | T1 vs C | O4 | Social Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Linguistic style similarity (Task 1), for Social Sciences | p. 5 ✓ “The average estimated coefficient for linguistic style similarity was β = 0.79” |
| E25 | T2 | T2 vs C2 | O5 | full sample | Day 2 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Novelty, for full sample, at Day 2 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E26 | T2 | T2 vs C2 | O5 | full sample | Day 3 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Novelty, for full sample, at Day 3 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E27 | T2 | T2 vs C2 | O5 | full sample | Day 4 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Novelty, for full sample, at Day 4 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E28 | T2 | T2 vs C2 | O5 | full sample | Day 5 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Novelty, for full sample, at Day 5 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E29 | T2 | T2 vs C2 | O5 | full sample | Day 6 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Novelty, for full sample, at Day 6 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E30 | T2 | T2 vs C2 | O6 | full sample | Day 2 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Usefulness, for full sample, at Day 2 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E31 | T2 | T2 vs C2 | O6 | full sample | Day 3 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Usefulness, for full sample, at Day 3 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E32 | T2 | T2 vs C2 | O6 | full sample | Day 4 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Usefulness, for full sample, at Day 4 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E33 | T2 | T2 vs C2 | O6 | full sample | Day 5 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Usefulness, for full sample, at Day 5 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E34 | T2 | T2 vs C2 | O6 | full sample | Day 6 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Usefulness, for full sample, at Day 6 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E35 | T2 | T2 vs C2 | O7 | full sample | Day 2 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Flexibility, for full sample, at Day 2 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E36 | T2 | T2 vs C2 | O7 | full sample | Day 3 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Flexibility, for full sample, at Day 3 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E37 | T2 | T2 vs C2 | O7 | full sample | Day 4 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Flexibility, for full sample, at Day 4 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E38 | T2 | T2 vs C2 | O7 | full sample | Day 5 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Flexibility, for full sample, at Day 5 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E39 | T2 | T2 vs C2 | O7 | full sample | Day 6 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), Experimental group versus Control group on Flexibility, for full sample, at Day 6 | p. 9 ✓ “In the Alternative Uses Test (AUT), ChatGPT-assisted participants generated ideas that were more novel, useful, and flexible.” |
| E40 | T2 | T2 vs C2 | O8 | full sample | Day 2 | ai_vs_no_ai |  | Fig. 5 | In Alternative Uses Task (AUT), Experimental group versus Control group on Content similarity (Task 2), for full sample, at Day 2 | p. 9 ✓ “Starting from Day 2, participants with access to ChatGPT began to show significantly higher content similarity than the control group” |
| E41 | T2 | T2 vs C2 | O8 | full sample | Day 3 | ai_vs_no_ai |  | Fig. 5 | In Alternative Uses Task (AUT), Experimental group versus Control group on Content similarity (Task 2), for full sample, at Day 3 | p. 9 ✓ “Starting from Day 2, participants with access to ChatGPT began to show significantly higher content similarity than the control group” |
| E42 | T2 | T2 vs C2 | O8 | full sample | Day 4 | ai_vs_no_ai |  | Fig. 5 | In Alternative Uses Task (AUT), Experimental group versus Control group on Content similarity (Task 2), for full sample, at Day 4 | p. 9 ✓ “Starting from Day 2, participants with access to ChatGPT began to show significantly higher content similarity than the control group” |
| E43 | T2 | T2 vs C2 | O8 | full sample | Day 5 | ai_vs_no_ai |  | Fig. 5 | In Alternative Uses Task (AUT), Experimental group versus Control group on Content similarity (Task 2), for full sample, at Day 5 | p. 9 ✓ “Starting from Day 2, participants with access to ChatGPT began to show significantly higher content similarity than the control group” |
| E44 | T2 | T2 vs C2 | O8 | full sample | Day 6 | ai_vs_no_ai |  | Fig. 5 | In Alternative Uses Task (AUT), Experimental group versus Control group on Content similarity (Task 2), for full sample, at Day 6 | p. 9 ✓ “Starting from Day 2, participants with access to ChatGPT began to show significantly higher content similarity than the control group” |
| E45 | T2 | T2 vs C2 | O9 | full sample | Day 2 | ai_vs_no_ai |  | Fig. 6 | In Alternative Uses Task (AUT), Experimental group versus Control group on Linguistic style similarity (Task 2), for full sample, at Day 2 | p. 10 ✓ “A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2” |
| E46 | T2 | T2 vs C2 | O9 | full sample | Day 3 | ai_vs_no_ai |  | Fig. 6 | In Alternative Uses Task (AUT), Experimental group versus Control group on Linguistic style similarity (Task 2), for full sample, at Day 3 | p. 10 ✓ “A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2” |
| E47 | T2 | T2 vs C2 | O9 | full sample | Day 4 | ai_vs_no_ai |  | Fig. 6 | In Alternative Uses Task (AUT), Experimental group versus Control group on Linguistic style similarity (Task 2), for full sample, at Day 4 | p. 10 ✓ “A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2” |
| E48 | T2 | T2 vs C2 | O9 | full sample | Day 5 | ai_vs_no_ai |  | Fig. 6 | In Alternative Uses Task (AUT), Experimental group versus Control group on Linguistic style similarity (Task 2), for full sample, at Day 5 | p. 10 ✓ “A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2” |
| E49 | T2 | T2 vs C2 | O9 | full sample | Day 6 | ai_vs_no_ai |  | Fig. 6 | In Alternative Uses Task (AUT), Experimental group versus Control group on Linguistic style similarity (Task 2), for full sample, at Day 6 | p. 10 ✓ “A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2” |
| E50 | T3 | T2 vs C2 | O10 | full sample | Day 2 | ai_vs_no_ai |  | Fig. 4 | In Problem-solving tasks, Experimental group versus Control group on Creativity, for full sample, at Day 2 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E51 | T3 | T2 vs C2 | O10 | full sample | Day 3 | ai_vs_no_ai |  | Fig. 4 | In Problem-solving tasks, Experimental group versus Control group on Creativity, for full sample, at Day 3 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E52 | T3 | T2 vs C2 | O10 | full sample | Day 4 | ai_vs_no_ai |  | Fig. 4 | In Problem-solving tasks, Experimental group versus Control group on Creativity, for full sample, at Day 4 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E53 | T3 | T2 vs C2 | O10 | full sample | Day 5 | ai_vs_no_ai |  | Fig. 4 | In Problem-solving tasks, Experimental group versus Control group on Creativity, for full sample, at Day 5 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E54 | T3 | T2 vs C2 | O10 | full sample | Day 6 | ai_vs_no_ai |  | Fig. 4 | In Problem-solving tasks, Experimental group versus Control group on Creativity, for full sample, at Day 6 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E55 | T3 | T2 vs C2 | O11 | full sample | Day 2 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Content quality, for full sample, at Day 2 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E56 | T3 | T2 vs C2 | O11 | full sample | Day 3 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Content quality, for full sample, at Day 3 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E57 | T3 | T2 vs C2 | O11 | full sample | Day 4 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Content quality, for full sample, at Day 4 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E58 | T3 | T2 vs C2 | O11 | full sample | Day 5 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Content quality, for full sample, at Day 5 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E59 | T3 | T2 vs C2 | O11 | full sample | Day 6 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Content quality, for full sample, at Day 6 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E60 | T3 | T2 vs C2 | O12 | full sample | Day 2 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Public favor, for full sample, at Day 2 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E61 | T3 | T2 vs C2 | O12 | full sample | Day 3 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Public favor, for full sample, at Day 3 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E62 | T3 | T2 vs C2 | O12 | full sample | Day 4 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Public favor, for full sample, at Day 4 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E63 | T3 | T2 vs C2 | O12 | full sample | Day 5 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Public favor, for full sample, at Day 5 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E64 | T3 | T2 vs C2 | O12 | full sample | Day 6 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Public favor, for full sample, at Day 6 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E65 | T3 | T2 vs C2 | O13 | full sample | Day 2 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Market success, for full sample, at Day 2 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E66 | T3 | T2 vs C2 | O13 | full sample | Day 3 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Market success, for full sample, at Day 3 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E67 | T3 | T2 vs C2 | O13 | full sample | Day 4 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Market success, for full sample, at Day 4 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E68 | T3 | T2 vs C2 | O13 | full sample | Day 5 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Market success, for full sample, at Day 5 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E69 | T3 | T2 vs C2 | O13 | full sample | Day 6 | ai_vs_no_ai |  |  | In Problem-solving tasks, Experimental group versus Control group on Market success, for full sample, at Day 6 | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| E70 | T3 | T2 vs C2 | O14 | full sample | Day 2 | ai_vs_no_ai |  | Fig. 5 | In Problem-solving tasks, Experimental group versus Control group on Content similarity (Task 3), for full sample, at Day 2 | p. 10 ✓ “Similarly, content similarity became significantly higher from Day 2” |
| E71 | T3 | T2 vs C2 | O14 | full sample | Day 3 | ai_vs_no_ai |  | Fig. 5 | In Problem-solving tasks, Experimental group versus Control group on Content similarity (Task 3), for full sample, at Day 3 | p. 10 ✓ “Similarly, content similarity became significantly higher from Day 2” |
| E72 | T3 | T2 vs C2 | O14 | full sample | Day 4 | ai_vs_no_ai |  | Fig. 5 | In Problem-solving tasks, Experimental group versus Control group on Content similarity (Task 3), for full sample, at Day 4 | p. 10 ✓ “Similarly, content similarity became significantly higher from Day 2” |
| E73 | T3 | T2 vs C2 | O14 | full sample | Day 5 | ai_vs_no_ai |  | Fig. 5 | In Problem-solving tasks, Experimental group versus Control group on Content similarity (Task 3), for full sample, at Day 5 | p. 10 ✓ “Similarly, content similarity became significantly higher from Day 2” |
| E74 | T3 | T2 vs C2 | O14 | full sample | Day 6 | ai_vs_no_ai |  | Fig. 5 | In Problem-solving tasks, Experimental group versus Control group on Content similarity (Task 3), for full sample, at Day 6 | p. 10 ✓ “Similarly, content similarity became significantly higher from Day 2” |
| E75 | T3 | T2 vs C2 | O15 | full sample | Day 2 | ai_vs_no_ai |  | Fig. 6 | In Problem-solving tasks, Experimental group versus Control group on Linguistic style similarity (Task 3), for full sample, at Day 2 | p. 10 ✓ “Linguistic style similarity increased dramatically in the experimental group from Day 2” |
| E76 | T3 | T2 vs C2 | O15 | full sample | Day 3 | ai_vs_no_ai |  | Fig. 6 | In Problem-solving tasks, Experimental group versus Control group on Linguistic style similarity (Task 3), for full sample, at Day 3 | p. 10 ✓ “Linguistic style similarity increased dramatically in the experimental group from Day 2” |
| E77 | T3 | T2 vs C2 | O15 | full sample | Day 4 | ai_vs_no_ai |  | Fig. 6 | In Problem-solving tasks, Experimental group versus Control group on Linguistic style similarity (Task 3), for full sample, at Day 4 | p. 10 ✓ “Linguistic style similarity increased dramatically in the experimental group from Day 2” |
| E78 | T3 | T2 vs C2 | O15 | full sample | Day 5 | ai_vs_no_ai |  | Fig. 6 | In Problem-solving tasks, Experimental group versus Control group on Linguistic style similarity (Task 3), for full sample, at Day 5 | p. 10 ✓ “Linguistic style similarity increased dramatically in the experimental group from Day 2” |
| E79 | T3 | T2 vs C2 | O15 | full sample | Day 6 | ai_vs_no_ai |  | Fig. 6 | In Problem-solving tasks, Experimental group versus Control group on Linguistic style similarity (Task 3), for full sample, at Day 6 | p. 10 ✓ “Linguistic style similarity increased dramatically in the experimental group from Day 2” |

## b. The exhibits as printed

### Fig. 1 (p. 4) — Fig. 1. Visual representation of a natural experiment design.

Visual representation of natural experiment design.

### Fig. 2 (p. 5) — Fig. 2. Visual representation of RDD results.

Visual representation of RDD results.

### Fig. 3 (p. 7) — Fig. 3. Visual representation of a laboratory experiment design.

Visual representation of laboratory experiment design.

### Fig. 4 (p. 7) — Fig. 4. Creativity at divergent thinking tasks (a) and problem-solving tasks (b).

Creativity at divergent thinking tasks and problem-solving tasks.

### Fig. 5 (p. 8) — Fig. 5. Content similarity of divergent thinking tasks (a) and problem-solving tasks (b).

Content similarity of divergent thinking and problem-solving tasks.

### Fig. 6 (p. 9) — Fig. 6. Linguistic style similarity of divergent thinking tasks (a) and problem-solving tasks (b).

Linguistic style similarity of divergent thinking and problem-solving tasks.

### Numbers stated in the text

- p. 1 ✓ “Notably, ChatGPT was heralded by Nature as one of the most influential forces in the scientific community in 2023 ( Ghassemi et al., 2023 ; Gruda, 2024 ; Van Noorden & Webb, 2023 ) and, by late 2024, had surpassed 300 million weekly users worldwide.” — ChatGPT user count
- p. 3 ✓ “Study 1 leverages the longitudinal archival data of 419,473 academic papers across all 21 disciplines.” — Study 1 sample size of academic papers and disciplines
- p. 3 ✓ “We then randomly select 17,411 scholars from the Web of Science who have published articles both before and after the release of ChatGPT.” — Study 1 sample size of scholars
- p. 3 ✓ “Study 2 is a seven-day longitudinal laboratory experiment involving 61 participants, followed by surveys at the 30th and 60th days.” — Study 2 experiment duration and participant count
- p. 3 ✓ “We applied specific search parameters, setting the publication year to 2025 and limiting the document type to “article” or “review”, from which we extracted the first 1000 publications based on relevance, creating a raw pool of articles.” — Initial extraction parameters
- p. 3 ✓ “We officially and randomly sampled at least 2,000 authors (i.e., the target authors) from the raw author pool.” — Target author sampling
- p. 3 ✓ “This process was repeated for each of the 21 subject categories, resulting in a total of 646,329 raw articles authored by 8,496,385 authorships.” — Total raw articles and authorships
- p. 3 ✓ “After excluding authors who did not have publications prior to 2023, the final sample consisted of 17,144 authors and a total of 419,344 target publications.” — Final sample size after exclusion
- p. 5 ✓ “Results from local linear regressions demonstrated a positive causal influence of ChatGPT ’ s release on scholars ’ publication quantity across five subject categories, with an average estimated coefficient of β = 0.90 (all p-values < 0.001; 95 % confidence intervals exclude zero).” — Effect of ChatGPT release on publication quantity
- p. 5 ✓ “Practically, this implied that each year following ChatGPT ’ s release was associated with an average increase of 0.9 publications per scholar.” — Average increase in publications per scholar
- p. 5 ✓ “The strongest effects appeared in Technology ( β = 1.18, s.e. = 0.08, 95 % CIs = [1.03, 1.34]) and Physical Sciences ( β = 1.04, s.e. = 0.07, 95 % CIs = [0.09, 1.17]), followed by Life Sciences & Biomedicine ( β = 0.86, s.e. = 0.07, 95 % CIs = [0.73, 1.00]) and Arts & Humanities ( β = 0.59, s.e. = 0.06, 95 % CIs = [0.48, 0.70]).” — Effect sizes on publication quantity by discipline
- p. 5 ✓ “In contrast, the effect in Social Sciences was relatively smaller ( β = 0.39, s. e. = 0.03, 95 % CIs = [0.33, 0.46]).” — Effect size on publication quantity in Social Sciences
- p. 5 ✓ “ChatGPT ’ s release also showed a positive impact on the JCR Quartile rankings of scholars ’ publications in most disciplines, with an average estimated coefficient of β = 0.06 (all p- values are less than 0.05).” — Effect on JCR Quartile rankings
- p. 5 ✓ “This indicated that, on average, scholars published in journals approximately 6 % higher in ranking per year after ChatGPT ’ s release.” — Percentage increase in journal ranking
- p. 5 ✓ “However, the effect was weaker in Social Sciences ( β = 0.02, s.e. = 0.01, 95 % CIs = [0.002, 0.044]) and nonsignificant in Technology ( β = 0.03, s.e. = 0.02, 95 % CIs = [   0.018, 0.066]), suggesting relatively smaller benefits for publishing in higher-ranked journals in these fields.” — Effect on JCR rankings in Social Sciences and Technology
- p. 5 ✓ “The average estimated coefficient for linguistic style similarity was β = 0.79 (all p-values < 0.001, except for Technology).” — Average effect on linguistic style similarity
- p. 5 ✓ “This suggested that each year following ChatGPT ’ s release was associated with an average 79 % increase in linguistic style similarity.” — Percentage increase in linguistic style similarity
- p. 5 ✓ “The strongest effects were observed in Physical Sciences ( β = 1.48, s.e. = 0.18, 95 % CIs = [1.13, 1.84]) and Arts & Humanities ( β = 1.25, s.e. = 0.17, 95 % CIs = [0.93, 1.57]), indicating relatively higher levels of linguistic convergence in these fields compared to others.” — Effect on linguistic style similarity by discipline
- p. 5 ✓ “In contrast, the effect was non-significant for scholars in Technology ( β =   0.29, s.e. = 0.29, p = .32, 95 % CIs = [   0.87, 0.29]), suggesting no substantial increase in linguistic style similarity in this discipline.” — Effect on linguistic style similarity in Technology
- p. 5 ✓ “Similarly, ChatGPT ’ s release also exhibited a positive and significant effect on content similarity was β = 0.007 (all p- values < 0.01; 95 % CIs exclude zero), indicating an annual increase of approximately 7 ‰ in content similarity after the release of ChatGPT.” — Effect on content similarity
- p. 5 ✓ “Results of paired-sample t-tests showed that, in the Physical Sciences, papers published after the release of ChatGPT appeared in higher-ranked journals ( M afte r = 1.61) compared to those published before ( M before = 1.81, t = 19.3, p < .001, d = 0.38, 95 % CIs = [0.365, 0.444]).” — Differences in journal rankings before and after ChatGPT
- p. 5 ✓ “In addition, both content similarity ( M before = 0.53, M after = 0.534, t =   2.58, p = .01, d = 0.05, 95 % CIs = [   0.09,   0.01]) and linguistic style similarity ( M before = 22.82, M after = 24.19, t =   9.71, p < .001, d = 0.19, 95 % CIs = [   0.23,   0.15]) were significantly higher in the post-ChatGPT period.” — Differences in content and linguistic similarity before and after ChatGPT
- p. 5 ✓ “Interestingly, although the total number of papers published before ChatGPT was greater than after ( M before = 16.19, M after = 10.37, t = 21.72, p < .001, d = 0.42, 95 % CIs = [0.38, 0.46]), it is understandable because the post-ChatGPT period covers fewer years than the pre-ChatGPT period.” — Total number of papers published before and after ChatGPT
- p. 6 ✓ “Participants were 61 college students ( M age = 21.56, SD = 2.62; 34 females and 27 males) from thirty-one diverse academic disciplines at a leading university in Asia.” — Study 2 participant demographics
- p. 6 ✓ “For an independent t -test between two groups with an assumed large effect size (Cohen ’ s d = 0.80) recommended by Cohen (1988) , 80 % power, and α = 0.05 significance level, a required minimum sample size was 52 participants.” — Power analysis for sample size
- p. 6 ✓ “Participants were randomly assigned to either the experimental group, which had access to ChatGPT ( n = 31), or the control group, which completed all tasks without assistance ( n = 30).” — Group assignment and sizes
- p. 6 ✓ “Study 2 generated a dataset comprising 3593 ideas from AUT and 427 solutions from problem-solving tasks.” — Dataset size from experimental tasks
- p. 6 ✓ “Two raters evaluated the 3593 ideas from the AUT task, while the other two assessed the 427 solutions from the problem-solving task.” — Rater distribution for tasks
- p. 6 ✓ “Once satisfactory inter-rater consistency was achieved (ICCs > 0.70), raters proceeded to independently evaluate the remaining responses.” — Inter-rater consistency threshold
- p. 7 ✓ “Interrater reliabilities for these dimensions were similarly high, the ICCs ranged from 0.71 to 0.92.” — Inter-rater reliability for problem-solving task
- p. 9 ✓ “To be specific, novelty rose sharply from Day 2 ( M ChatGPT = 41.55 vs. M Control = 30.77, p = .093, 95 % CIs = [1.01, 20.55], d = 0.57) and became significant from Day 3 onwards ( p < .05), peaking on Day 6 ( M ChatGPT = 39.84 vs. M Control = 14.84, p < .001, 95 % CIs = [14.54, 35.54], d = 1.22).” — Effect of ChatGPT on novelty over time
- p. 9 ✓ “Usefulness followed a similar pattern, with the experimental group surpassing the control group from Day 2 ( M ChatGPT = 30.58 vs. M Control = 19.22, p = .005, 95 % CIs = [4.39, 18.34], d = 0.84) through Day 6 ( M ChatGPT = 51.87 vs. M Control = 28.67, p < .001, 95 % CIs = [11.45, 34.96], d = 1.01).” — Effect of ChatGPT on usefulness over time
- p. 9 ✓ “Flexibility differences became significant from Day 3 ( M ChatGPT = 6.24 vs. M Control = 4.58, p = .041, 95 % CIs = [0.35, 2.96], d = 0.65) and reached their highest on Day 6 ( M ChatGPT = 8.71 vs. M Control = 5.6, p < .001, d = 0.83).” — Effect of ChatGPT on flexibility over time
- p. 9 ✓ “On Day 1, no significant differences were observed between the experimental and control groups on either content similarity ( M Control = 0.35, M ChatGPT = 0.36, p = 0.61, 95 % CIs = [   0.01, 0.01], d = 0.11) or linguistic style similarity ( M Control = 0.17, M ChatGPT = 0.18, p = 0.78, 95 % CIs = [   0.09, 0.06], d = 0.07), indicating comparable baseline heterogeneity.” — Baseline differences in homogeneity
- p. 10 ✓ “A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2 ( M ChatGPT = 1.77, M Control = 0.16, p < .001, 95 % CIs = [0.99, 2.05], d = 1.48) and remained significantly higher on Day 6 ( M ChatGPT = 2.55, M Control = 0.16, p < .001, 95 % CIs = [1.76, 3.02], d = 1.95) (see Fig. 6 ).” — Effect of ChatGPT on linguistic style similarity over time
- p. 10 ✓ “Linguistic style similarity increased dramatically in the experimental group from Day 2 ( M ChatGPT = 215.3, M Control = 55.82, p < .001, 95 % CIs = [118.89, 200.09], d = 2.01) to Day 6 ( M ChatGPT = 209, M Control = 63.57, p < .001, 95 % CIs = [107.70, 183.22], d = 1.97).” — Effect of ChatGPT on linguistic style similarity in problem-solving
- p. 10 ✓ “Similarly, content similarity became significantly higher from Day 2 ( M ChatGPT = 0.79, M Control = 0.76, p < .001, 95 % CIs = [0.08, 0.13], d = 1.90) and peaked on Day 5 ( M ChatGPT = 0.72, M Control = 0.55, p < .001, 95 % CIs = [0.13, 0.20], d = 2.73), suggesting increasingly overlapping solutions among GPT users.” — Effect of ChatGPT on content similarity in problem-solving
- p. 10 ✓ “Starting from Day 7, there were no significant differences observed between the two groups on novelty ( M ChatGPT = 17.6, M Control = 13.02), usefulness ( M ChatGPT = 26.73, M Control = 27.27), and flexibility ( M ChatGPT = 5.71, M Control = 5.80), with all p-values nonsignificant.” — Creativity decline in divergent thinking tasks post-ChatGPT
- p. 10 ✓ “Specifically, participants in the experimental group no longer outperformed their peers in any of the four outcome indicators: creativity ( M ChatGPT = 3.9, M Control = 3.38), content quality ( M ChatGPT = 3.56, M Control = 3.15), public favor ( M ChatGPT = 3.87, M Control = 3.62), and market success ( M ChatGPT = 3.21, M Control = 2.92), all P -values are nonsignificant and 95 %CIs include zero.” — Creativity decline in problem-solving tasks post-ChatGPT
- p. 10 ✓ “Surprisingly, participants who had used ChatGPT achieve significant less score ( M ChatGPT = 5.45) than those who had not used ChatGPT ( M Control = 6.44), p = 0.05, t =   2.01, d = 0.52, 95 % CIs = [   1.99,   0.01].” — Negative effect of prior ChatGPT use on RAT score
- p. 10 ✓ “Among 31 participants who had used ChatGPT, only 13 of them correctly found the answers, while 20 of 29 participants who had not used ChatGPT did, X 2 (1) = 4.42, p < 0.03, φ = 0.27.” — Negative effect of prior ChatGPT use on Candle problem success
- p. 10 ✓ “This difference remained statistically significant on Day 7 ( M ChatGPT = 0.37, M Control = 0.14, p < .001, 95 % CIs = [0.10, 0.36], d = 0.94), Day 30 ( M ChatGPT = 0.16, M Control = 0.10, p = .05, 95 % CIs = [0.01, 0.13], d = 0.57) and Day 60 ( M ChatGPT = 0.11, M Control = 0.07, p = .05, 95 % CIs = [0.001, 0.08], d = 0.54).” — Persistent linguistic style similarity post-ChatGPT
- p. 10 ✓ “A similar pattern was observed in the problem-solving tasks, where participants in the experimental group produced creative solutions with greater linguistic style similarity than those in the control group ( M ChatGPT = 75.28, M Control = 54.74, p = .004, 95 % CIs = [6.77, 34.31], d = 0.76).” — Persistent linguistic style similarity in problem-solving tasks
- p. 10 ✓ “Moreover, the results for content similarity showed a similar trend, with the experimental group exhibiting slightly higher similarity scores than the control group ( M ChatGPT = 0.62, M Control = 0.60, p = .09, 95 % CIs = [   0.01, 0.06], d = 0.43).” — Persistent content similarity in problem-solving tasks
- p. 10 ✓ “In solutions to Duncker ’ s Candle problem, we repeatedly find that, compared to those never used ChatGPT in our study, participants from the experiment group were still trapped in the homogenization of ChatGPT, indicated by a higher level of content similarity ( M ChatGPT = 0.48, M Control = 0.47, p < .05) and linguistic style similarity ( M ChatGPT = 0.11, M Control = 0.07, p = .05).” — Persistent homogenization in Duncker's Candle problem
- p. 10 ✓ “For creative performance, publication quantity increases most prominently in Technology ( β = 1.18) and Physical Sciences ( β = 1.04), moderately in Life Sciences & Biomedicine ( β = 0.86) and Arts & Humanities ( β = 0.59), and marginally in Social Sciences ( β = 0.39).” — Summary of publication quantity increases by discipline
- p. 10 ✓ “Publication quality also rises overall ( β = 0.06) but is weaker in Social Sciences ( β = 0.02) and non-significant in Technology ( β = 0.03).” — Summary of publication quality increases
- p. 10 ✓ “For homogeneity, both content similarity ( β = 0.007) and linguistic style similarity increase overall ( β = 0.79), most strongly in Physical Sciences ( β = 1.48) and Arts & Humanities ( β = 1.25), with no significant change in Technology ( β =   0.29).” — Summary of homogeneity increases by discipline
- p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks (e.g., Day 6: novelty 39.84 vs. 14.80, d = 1.22; usefulness 51.87 vs. 28.67, d = 1.01; flexibility 8.71 vs. 5.60, d = 0.83; creativity 3.76 vs. 2.95, d = 1.29).” — Summary of creativity gains from ChatGPT usage
- p. 10 ✓ “These gains were accompanied by increased linguistic style similarity (2.55 vs. 0.16, d = 1.95) and content similarity (0.56 vs. 0.50, d = 1.24) in divergent thinking tasks.” — Summary of similarity increases in divergent thinking tasks
- p. 10 ✓ “In problem-solving tasks, homogenization emerged earlier and more strongly: linguistic style similarity surged from Day 2 (215.3 vs. 55.82, d = 2.01) and remained high on Day 6 (209 vs. 63.57, d = 1.97), and content similarity also rose from Day 2 (0.79 vs. 0.76, d = 1.90) and peaked at Day 5 (0.72 vs. 0.55, d = 2.73).” — Summary of homogenization in problem-solving tasks
- p. 11 ✓ “Unexpectedly, by Day 60, prior users even underperformed controls on convergent thinking tasks (RAT: d = 0.52; Duncker ’ s Candle Problem: χ 2 (1) = 4.42, p < .05), indicating a reversal of the initial gains.” — Summary of negative long-term effects on convergent thinking
- p. 11 ✓ “Prior ChatGPT users continued to show higher linguistic style similarity at Day 7 ( d = 0.94), Day 30 ( d = 0.57), and Day 60 ( d = 0.54), as well as content similarity by Day 30 ( d = 0.52) and Day 60 ( d = 0.60).” — Summary of persistent homogeneity post-ChatGPT

## c. The estimates mapped to the estimands

### E1 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quantity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | 0.9 | regression_coefficient | count |  |  |  | < 0.001 |  |  | p. 5 ✓ “Results from local linear re gressions demonstrated a positive causal influence of ChatGPT ’ s release on scholars ’ publication quantity across five subject categories, with an average estimated coefficient of β = 0.90 (all p-values < 0.001; 95 % confidence intervals exclude zero” |  |

*Why est_E1_main is the main estimate:* Stated in the main text as the primary RDD result

### E2 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quantity, for Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | 1.18 | regression_coefficient | count | 0.08 | [1.03, 1.34] |  |  |  |  | p. 5 ✓ “The strongest effects appeared in Technology ( β = 1.18, s.e. = 0.08, 95 % CIs = [1.03, 1.34]) and Physical Sciences ( β = 1.04, s.e. = 0.07, 95 % CIs = [0.09, 1.17]), followed by Life Sciences & Biomedicine ( β = 0.86, s.e. = 0.07, 95 % CIs = [0.73, 1.00]) and Arts & Humanities ( β = 0.59, s.e. = 0.06, 95 % CIs = [0.48, 0.70” |  |

*Why est_E2_main is the main estimate:* Stated in the main text as the primary result for this subgroup

### E3 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quantity, for Physical Sciences

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | 1.04 | regression_coefficient | count | 0.07 | [0.09, 1.17] |  |  |  |  | p. 5 ✓ “The strongest effects appeared in Technology ( β = 1.18, s.e. = 0.08, 95 % CIs = [1.03, 1.34]) and Physical Sciences ( β = 1.04, s.e. = 0.07, 95 % CIs = [0.09, 1.17]), followed by Life Sciences & Biomedicine ( β = 0.86, s.e. = 0.07, 95 % CIs = [0.73, 1.00]) and Arts & Humanities ( β = 0.59, s.e. = 0.06, 95 % CIs = [0.48, 0.70” |  |
| est_E3_rob | robustness | text | scholar-level paired-sample t-test |  | 16.19 |  |  | 10.37 |  |  |  | 0.42 | standardized_difference | standard deviations |  | [0.38, 0.46] |  | < .001 | t = 21.72 |  | p. 5 ✓ “period. Interestingly, although the total number of papers published before ChatGPT was greater than after ( M before = 16.19, M after = 10.37, t = 21.72, p < .001, d = 0.42, 95 % CIs = [0.38, 0.46]), it is understandable because the post-ChatGPT period covers fewer years than the pre-ChatGPT period” |  |

*Why est_E3_main is the main estimate:* Stated in the main text as the primary result for this subgroup

### E4 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quantity, for Life Sciences & Biomedicine

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | 0.86 | regression_coefficient | count | 0.07 | [0.73, 1.0] |  |  |  |  | p. 5 ✓ “The strongest effects appeared in Technology ( β = 1.18, s.e. = 0.08, 95 % CIs = [1.03, 1.34]) and Physical Sciences ( β = 1.04, s.e. = 0.07, 95 % CIs = [0.09, 1.17]), followed by Life Sciences & Biomedicine ( β = 0.86, s.e. = 0.07, 95 % CIs = [0.73, 1.00]) and Arts & Humanities ( β = 0.59, s.e. = 0.06, 95 % CIs = [0.48, 0.70” |  |

*Why est_E4_main is the main estimate:* Stated in the main text as the primary result for this subgroup

### E5 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quantity, for Arts & Humanities

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | 0.59 | regression_coefficient | count | 0.06 | [0.48, 0.7] |  |  |  |  | p. 5 ✓ “The strongest effects appeared in Technology ( β = 1.18, s.e. = 0.08, 95 % CIs = [1.03, 1.34]) and Physical Sciences ( β = 1.04, s.e. = 0.07, 95 % CIs = [0.09, 1.17]), followed by Life Sciences & Biomedicine ( β = 0.86, s.e. = 0.07, 95 % CIs = [0.73, 1.00]) and Arts & Humanities ( β = 0.59, s.e. = 0.06, 95 % CIs = [0.48, 0.70” |  |

*Why est_E5_main is the main estimate:* Stated in the main text as the primary result for this subgroup

### E6 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quantity, for Social Sciences

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | 0.39 | regression_coefficient | count | 0.03 | [0.33, 0.46] |  |  |  |  | p. 5 ✓ “In contrast, the effect in Social Sciences was relatively smaller ( β = 0.39, s. e. = 0.03, 95 % CIs = [0.33, 0.46” |  |

*Why est_E6_main is the main estimate:* Stated in the main text as the primary result for this subgroup

### E7 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | 0.06 | regression_coefficient | quartile ranking points |  |  |  | < 0.05 |  |  | p. 5 ✓ “ChatGPT ’ s release also showed a positive impact on the JCR Quartile rankings of scholars ’ publications in most disciplines, with an average estimated coefficient of β = 0.06 (all pvalues are less than 0.05” |  |

*Why est_E7_main is the main estimate:* Stated in the main text as the primary RDD result

### E8 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quality, for Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | 0.03 | regression_coefficient | quartile ranking points | 0.02 | [-0.018, 0.066] |  |  |  |  | p. 5 ✓ “However, the effect was weaker in Social Sciences ( β = 0.02, s.e. = 0.01, 95 % CIs = [0.002, 0.044]) and nonsignificant in Technology ( β = 0.03, s.e. = 0.02, 95 % CIs = [   0.018, 0.066]), sug gesting relatively smaller benefits for publishing in higher-ranked journals in these fields” |  |

*Why est_E8_main is the main estimate:* Stated in the main text as the primary result for this subgroup

### E9 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quality, for Physical Sciences

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_rob | main | text | scholar-level paired-sample t-test |  | 1.81 |  |  | 1.61 |  |  |  | 0.38 | standardized_difference | standard deviations |  | [0.365, 0.444] |  | < .001 | t = 19.3 |  | p. 5 ✓ “Results of paired-sample t-tests showed that, in the Physical Sciences, papers published after the release of ChatGPT appeared in higher-ranked journals ( M afte r = 1.61) compared to those published before ( M before = 1.81, t = 19.3, p < .001, d = 0.38, 95 % CIs = [0.365, 0.444” |  |

*Why est_E9_rob is the main estimate:* Presented as a robustness check via scholar-level paired-sample t-tests

### E10 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quality, for Life Sciences & Biomedicine

*No estimate mapped.*

### E11 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quality, for Arts & Humanities

*No estimate mapped.*

### E12 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Publication quality, for Social Sciences

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | 0.02 | regression_coefficient | quartile ranking points | 0.01 | [0.002, 0.044] |  |  |  |  | p. 5 ✓ “However, the effect was weaker in Social Sciences ( β = 0.02, s.e. = 0.01, 95 % CIs = [0.002, 0.044]) and nonsignificant in Technology ( β = 0.03, s.e. = 0.02, 95 % CIs = [   0.018, 0.066]), sug gesting relatively smaller benefits for publishing in higher-ranked journals in these fields” |  |

*Why est_E12_main is the main estimate:* Stated in the main text as the primary result for this subgroup

### E13 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Content similarity (Task 1), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | 0.007 | regression_coefficient | cosine similarity |  |  |  | < 0.01 |  |  | p. 5 ✓ “Similarly, ChatGPT ’ s release also exhibited a positive and significant effect on content similarity was β = 0.007 (all pvalues < 0.01; 95 % CIs exclude zero), indicating an annual increase of approximately 7 ‰ in content similarity after the release of ChatGPT” |  |

*Why est_E13_main is the main estimate:* Stated in the main text as the primary RDD result

### E14 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Content similarity (Task 1), for Technology

*No estimate mapped.*

### E15 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Content similarity (Task 1), for Physical Sciences

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_rob | main | text | scholar-level paired-sample t-test |  | 0.53 |  |  | 0.534 |  |  |  | 0.05 | standardized_difference | standard deviations |  | [-0.09, -0.01] |  | .01 | t = -2.58 |  | p. 5 ✓ “0.444]). In addition, both content similarity ( M before = 0.53, M after = 0.534, t =   2.58, p = .01, d = 0.05, 95 % CIs = [   0.09,   0.01]) and linguistic style similarity ( M before = 22.82, M after = 24.19, t =   9.71, p < .001, d = 0.19, 95 % CIs = [   0.23,   0.15]) were significantly higher in the post-ChatGPT period” |  |

*Why est_E15_rob is the main estimate:* Presented as a robustness check via scholar-level paired-sample t-tests

### E16 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Content similarity (Task 1), for Life Sciences & Biomedicine

*No estimate mapped.*

### E17 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Content similarity (Task 1), for Arts & Humanities

*No estimate mapped.*

### E18 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Content similarity (Task 1), for Social Sciences

*No estimate mapped.*

### E19 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Linguistic style similarity (Task 1), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | 0.79 | regression_coefficient | stylistic similarity index |  |  |  | < 0.001 |  |  | p. 5 ✓ “The average estimated co efficient for linguistic style similarity was β = 0.79 (all p-values < 0.001, except for Technology” |  |

*Why est_E19_main is the main estimate:* Stated in the main text as the primary RDD result

### E20 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Linguistic style similarity (Task 1), for Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | -0.29 | regression_coefficient | stylistic similarity index | 0.29 | [-0.87, 0.29] |  | .32 |  |  | p. 5 ✓ “In contrast, the effect was non-significant for scholars in Technology ( β =   0.29, s.e. = 0.29, p = .32, 95 % CIs = [   0.87, 0.29]), suggesting no substantial increase in linguistic style similarity in this discipline” |  |

*Why est_E20_main is the main estimate:* Stated in the main text as the primary result for this subgroup

### E21 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Linguistic style similarity (Task 1), for Physical Sciences

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | 1.48 | regression_coefficient | stylistic similarity index | 0.18 | [1.13, 1.84] |  |  |  |  | p. 5 ✓ “The strongest effects were observed in Phys ical Sciences ( β = 1.48, s.e. = 0.18, 95 % CIs = [1.13, 1.84]) and Arts & Humanities ( β = 1.25, s.e. = 0.17, 95 % CIs = [0.93, 1.57]), indicating relatively higher levels of linguistic convergence in these fields compared to others” |  |
| est_E21_rob | robustness | text | scholar-level paired-sample t-test |  | 22.82 |  |  | 24.19 |  |  |  | 0.19 | standardized_difference | standard deviations |  | [-0.23, -0.15] |  | < .001 | t = -9.71 |  | p. 5 ✓ “0.444]). In addition, both content similarity ( M before = 0.53, M after = 0.534, t =   2.58, p = .01, d = 0.05, 95 % CIs = [   0.09,   0.01]) and linguistic style similarity ( M before = 22.82, M after = 24.19, t =   9.71, p < .001, d = 0.19, 95 % CIs = [   0.23,   0.15]) were significantly higher in the post-ChatGPT period” |  |

*Why est_E21_main is the main estimate:* Stated in the main text as the primary result for this subgroup

### E22 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Linguistic style similarity (Task 1), for Life Sciences & Biomedicine

*No estimate mapped.*

### E23 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Linguistic style similarity (Task 1), for Arts & Humanities

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_main | main | text | local linear regression with individual fixed effects |  |  |  |  |  |  |  |  | 1.25 | regression_coefficient | stylistic similarity index | 0.17 | [0.93, 1.57] |  |  |  |  | p. 5 ✓ “The strongest effects were observed in Phys ical Sciences ( β = 1.48, s.e. = 0.18, 95 % CIs = [1.13, 1.84]) and Arts & Humanities ( β = 1.25, s.e. = 0.17, 95 % CIs = [0.93, 1.57]), indicating relatively higher levels of linguistic convergence in these fields compared to others” |  |

*Why est_E23_main is the main estimate:* Stated in the main text as the primary result for this subgroup

### E24 — In Academic publications, Post-ChatGPT versus Pre-ChatGPT on Linguistic style similarity (Task 1), for Social Sciences

*No estimate mapped.*

### E25 — In Alternative Uses Task (AUT), Experimental group versus Control group on Novelty, for full sample, at Day 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_main | main | text | two-sample comparison |  | 30.77 |  |  | 41.55 |  |  |  | 0.57 | standardized_difference | standard deviations |  | [1.01, 20.55] |  | .093 |  |  | p. 9 ✓ “To be specific, novelty rose sharply from Day 2 ( M ChatGPT = 41.55 vs. M Control = 30.77, p = .093, 95 % CIs = [1.01, 20.55], d = 0.57) and became significant from Day 3 onwards ( p < .05), peaking on Day 6 ( M ChatGPT = 39.84 vs. M Control = 14.84, p < .001, 95 % CIs = [14.54, 35.54], d = 1.22” |  |

*Why est_E25_main is the main estimate:* Stated in the text

### E26 — In Alternative Uses Task (AUT), Experimental group versus Control group on Novelty, for full sample, at Day 3

*No estimate mapped.*

### E27 — In Alternative Uses Task (AUT), Experimental group versus Control group on Novelty, for full sample, at Day 4

*No estimate mapped.*

### E28 — In Alternative Uses Task (AUT), Experimental group versus Control group on Novelty, for full sample, at Day 5

*No estimate mapped.*

### E29 — In Alternative Uses Task (AUT), Experimental group versus Control group on Novelty, for full sample, at Day 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_main | main | text | two-sample comparison |  | 14.84 |  |  | 39.84 |  |  |  | 1.22 | standardized_difference | standard deviations |  | [14.54, 35.54] |  | < .001 |  |  | p. 9 ✓ “To be specific, novelty rose sharply from Day 2 ( M ChatGPT = 41.55 vs. M Control = 30.77, p = .093, 95 % CIs = [1.01, 20.55], d = 0.57) and became significant from Day 3 onwards ( p < .05), peaking on Day 6 ( M ChatGPT = 39.84 vs. M Control = 14.84, p < .001, 95 % CIs = [14.54, 35.54], d = 1.22” |  |

*Why est_E29_main is the main estimate:* Stated in the text

### E30 — In Alternative Uses Task (AUT), Experimental group versus Control group on Usefulness, for full sample, at Day 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30_main | main | text | two-sample comparison |  | 19.22 |  |  | 30.58 |  |  |  | 0.84 | standardized_difference | standard deviations |  | [4.39, 18.34] |  | .005 |  |  | p. 9 ✓ “Usefulness followed a similar pattern, with the experimental group surpassing the control group from Day 2 ( M ChatGPT = 30.58 vs. M Control = 19.22, p = .005, 95 % CIs = [4.39, 18.34], d = 0.84) through Day 6 ( M ChatGPT = 51.87 vs. M Control = 28.67, p < .001, 95 % CIs = [11.45, 34.96], d = 1.01” |  |

*Why est_E30_main is the main estimate:* Stated in the text

### E31 — In Alternative Uses Task (AUT), Experimental group versus Control group on Usefulness, for full sample, at Day 3

*No estimate mapped.*

### E32 — In Alternative Uses Task (AUT), Experimental group versus Control group on Usefulness, for full sample, at Day 4

*No estimate mapped.*

### E33 — In Alternative Uses Task (AUT), Experimental group versus Control group on Usefulness, for full sample, at Day 5

*No estimate mapped.*

### E34 — In Alternative Uses Task (AUT), Experimental group versus Control group on Usefulness, for full sample, at Day 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_main | main | text | two-sample comparison |  | 28.67 |  |  | 51.87 |  |  |  | 1.01 | standardized_difference | standard deviations |  | [11.45, 34.96] |  | < .001 |  |  | p. 9 ✓ “Usefulness followed a similar pattern, with the experimental group surpassing the control group from Day 2 ( M ChatGPT = 30.58 vs. M Control = 19.22, p = .005, 95 % CIs = [4.39, 18.34], d = 0.84) through Day 6 ( M ChatGPT = 51.87 vs. M Control = 28.67, p < .001, 95 % CIs = [11.45, 34.96], d = 1.01” |  |

*Why est_E34_main is the main estimate:* Stated in the text

### E35 — In Alternative Uses Task (AUT), Experimental group versus Control group on Flexibility, for full sample, at Day 2

*No estimate mapped.*

### E36 — In Alternative Uses Task (AUT), Experimental group versus Control group on Flexibility, for full sample, at Day 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36_main | main | text | two-sample comparison |  | 4.58 |  |  | 6.24 |  |  |  | 0.65 | standardized_difference | standard deviations |  | [0.35, 2.96] |  | .041 |  |  | p. 9 ✓ “96], d = 1.01). Flexibility differences became significant from Day 3 ( M ChatGPT = 6.24 vs. M Control = 4.58, p = .041, 95 % CIs = [0.35, 2.96], d = 0.65) and reached their highest on Day 6 ( M ChatGPT = 8.71 vs. M Control = 5.6, p < .001, d = 0.83” |  |

*Why est_E36_main is the main estimate:* Stated in the text

### E37 — In Alternative Uses Task (AUT), Experimental group versus Control group on Flexibility, for full sample, at Day 4

*No estimate mapped.*

### E38 — In Alternative Uses Task (AUT), Experimental group versus Control group on Flexibility, for full sample, at Day 5

*No estimate mapped.*

### E39 — In Alternative Uses Task (AUT), Experimental group versus Control group on Flexibility, for full sample, at Day 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_main | main | text | two-sample comparison |  | 5.6 |  |  | 8.71 |  |  |  | 0.83 | standardized_difference | standard deviations |  |  |  | < .001 |  |  | p. 9 ✓ “96], d = 1.01). Flexibility differences became significant from Day 3 ( M ChatGPT = 6.24 vs. M Control = 4.58, p = .041, 95 % CIs = [0.35, 2.96], d = 0.65) and reached their highest on Day 6 ( M ChatGPT = 8.71 vs. M Control = 5.6, p < .001, d = 0.83” |  |

*Why est_E39_main is the main estimate:* Stated in the text

### E40 — In Alternative Uses Task (AUT), Experimental group versus Control group on Content similarity (Task 2), for full sample, at Day 2

*No estimate mapped.*

### E41 — In Alternative Uses Task (AUT), Experimental group versus Control group on Content similarity (Task 2), for full sample, at Day 3

*No estimate mapped.*

### E42 — In Alternative Uses Task (AUT), Experimental group versus Control group on Content similarity (Task 2), for full sample, at Day 4

*No estimate mapped.*

### E43 — In Alternative Uses Task (AUT), Experimental group versus Control group on Content similarity (Task 2), for full sample, at Day 5

*No estimate mapped.*

### E44 — In Alternative Uses Task (AUT), Experimental group versus Control group on Content similarity (Task 2), for full sample, at Day 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44_main | main | text | two-sample comparison |  | 0.5 |  |  | 0.56 |  |  |  | 1.24 | standardized_difference | standard deviations |  |  |  |  |  |  | p. 10 ✓ “1.29). These gains were accompanied by increased linguistic style similarity (2.55 vs. 0.16, d = 1.95) and content similarity (0.56 vs. 0.50, d = 1.24) in divergent thinking tasks” |  |

*Why est_E44_main is the main estimate:* Stated in the text

### E45 — In Alternative Uses Task (AUT), Experimental group versus Control group on Linguistic style similarity (Task 2), for full sample, at Day 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_main | main | text | two-sample comparison |  | 0.16 |  |  | 1.77 |  |  |  | 1.48 | standardized_difference | standard deviations |  | [0.99, 2.05] |  | < .001 |  |  | p. 10 ✓ “1.24). A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2 ( M ChatGPT = 1.77, M Control = 0.16, p < .001, 95 % CIs = [0.99, 2.05], d = 1.48) and remained significantly higher on Day 6 ( M ChatGPT = 2.55, M Control = 0.16, p < .001, 95 % CIs = [1.76, 3.02], d = 1.95) (see Fig. 6” |  |

*Why est_E45_main is the main estimate:* Stated in the text

### E46 — In Alternative Uses Task (AUT), Experimental group versus Control group on Linguistic style similarity (Task 2), for full sample, at Day 3

*No estimate mapped.*

### E47 — In Alternative Uses Task (AUT), Experimental group versus Control group on Linguistic style similarity (Task 2), for full sample, at Day 4

*No estimate mapped.*

### E48 — In Alternative Uses Task (AUT), Experimental group versus Control group on Linguistic style similarity (Task 2), for full sample, at Day 5

*No estimate mapped.*

### E49 — In Alternative Uses Task (AUT), Experimental group versus Control group on Linguistic style similarity (Task 2), for full sample, at Day 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E49_main | main | text | two-sample comparison |  | 0.16 |  |  | 2.55 |  |  |  | 1.95 | standardized_difference | standard deviations |  | [1.76, 3.02] |  | < .001 |  |  | p. 10 ✓ “1.24). A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2 ( M ChatGPT = 1.77, M Control = 0.16, p < .001, 95 % CIs = [0.99, 2.05], d = 1.48) and remained significantly higher on Day 6 ( M ChatGPT = 2.55, M Control = 0.16, p < .001, 95 % CIs = [1.76, 3.02], d = 1.95) (see Fig. 6” |  |

*Why est_E49_main is the main estimate:* Stated in the text

### E50 — In Problem-solving tasks, Experimental group versus Control group on Creativity, for full sample, at Day 2

*No estimate mapped.*

### E51 — In Problem-solving tasks, Experimental group versus Control group on Creativity, for full sample, at Day 3

*No estimate mapped.*

### E52 — In Problem-solving tasks, Experimental group versus Control group on Creativity, for full sample, at Day 4

*No estimate mapped.*

### E53 — In Problem-solving tasks, Experimental group versus Control group on Creativity, for full sample, at Day 5

*No estimate mapped.*

### E54 — In Problem-solving tasks, Experimental group versus Control group on Creativity, for full sample, at Day 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E54_main | main | text | two-sample comparison |  | 2.95 |  |  | 3.76 |  |  |  | 1.29 | standardized_difference | standard deviations |  |  |  |  |  |  | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks (e.g., Day 6: novelty 39.84 vs. 14.80, d = 1.22; usefulness 51.87 vs. 28.67, d = 1.01; flexibility 8.71 vs. 5.60, d = 0.83; creativity 3.76 vs. 2.95, d = 1.29” |  |

*Why est_E54_main is the main estimate:* Stated in the text

### E55 — In Problem-solving tasks, Experimental group versus Control group on Content quality, for full sample, at Day 2

*No estimate mapped.*

### E56 — In Problem-solving tasks, Experimental group versus Control group on Content quality, for full sample, at Day 3

*No estimate mapped.*

### E57 — In Problem-solving tasks, Experimental group versus Control group on Content quality, for full sample, at Day 4

*No estimate mapped.*

### E58 — In Problem-solving tasks, Experimental group versus Control group on Content quality, for full sample, at Day 5

*No estimate mapped.*

### E59 — In Problem-solving tasks, Experimental group versus Control group on Content quality, for full sample, at Day 6

*No estimate mapped.*

### E60 — In Problem-solving tasks, Experimental group versus Control group on Public favor, for full sample, at Day 2

*No estimate mapped.*

### E61 — In Problem-solving tasks, Experimental group versus Control group on Public favor, for full sample, at Day 3

*No estimate mapped.*

### E62 — In Problem-solving tasks, Experimental group versus Control group on Public favor, for full sample, at Day 4

*No estimate mapped.*

### E63 — In Problem-solving tasks, Experimental group versus Control group on Public favor, for full sample, at Day 5

*No estimate mapped.*

### E64 — In Problem-solving tasks, Experimental group versus Control group on Public favor, for full sample, at Day 6

*No estimate mapped.*

### E65 — In Problem-solving tasks, Experimental group versus Control group on Market success, for full sample, at Day 2

*No estimate mapped.*

### E66 — In Problem-solving tasks, Experimental group versus Control group on Market success, for full sample, at Day 3

*No estimate mapped.*

### E67 — In Problem-solving tasks, Experimental group versus Control group on Market success, for full sample, at Day 4

*No estimate mapped.*

### E68 — In Problem-solving tasks, Experimental group versus Control group on Market success, for full sample, at Day 5

*No estimate mapped.*

### E69 — In Problem-solving tasks, Experimental group versus Control group on Market success, for full sample, at Day 6

*No estimate mapped.*

### E70 — In Problem-solving tasks, Experimental group versus Control group on Content similarity (Task 3), for full sample, at Day 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E70_main | main | text | two-sample comparison |  | 0.76 |  |  | 0.79 |  |  |  | 1.9 | standardized_difference | standard deviations |  | [0.08, 0.13] |  | < .001 |  |  | p. 10 ✓ “1.97). Similarly, content similarity became significantly higher from Day 2 ( M ChatGPT = 0.79, M Control = 0.76, p < .001, 95 % CIs = [0.08, 0.13], d = 1.90) and peaked on Day 5 ( M ChatGPT = 0.72, M Control = 0.55, p < .001, 95 % CIs = [0.13, 0.20], d = 2.73), suggesting increasingly overlapping solutions among GPT users” |  |

*Why est_E70_main is the main estimate:* Stated in the text

### E71 — In Problem-solving tasks, Experimental group versus Control group on Content similarity (Task 3), for full sample, at Day 3

*No estimate mapped.*

### E72 — In Problem-solving tasks, Experimental group versus Control group on Content similarity (Task 3), for full sample, at Day 4

*No estimate mapped.*

### E73 — In Problem-solving tasks, Experimental group versus Control group on Content similarity (Task 3), for full sample, at Day 5

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E73_main | main | text | two-sample comparison |  | 0.55 |  |  | 0.72 |  |  |  | 2.73 | standardized_difference | standard deviations |  | [0.13, 0.2] |  | < .001 |  |  | p. 10 ✓ “1.97). Similarly, content similarity became significantly higher from Day 2 ( M ChatGPT = 0.79, M Control = 0.76, p < .001, 95 % CIs = [0.08, 0.13], d = 1.90) and peaked on Day 5 ( M ChatGPT = 0.72, M Control = 0.55, p < .001, 95 % CIs = [0.13, 0.20], d = 2.73), suggesting increasingly overlapping solutions among GPT users” |  |

*Why est_E73_main is the main estimate:* Stated in the text

### E74 — In Problem-solving tasks, Experimental group versus Control group on Content similarity (Task 3), for full sample, at Day 6

*No estimate mapped.*

### E75 — In Problem-solving tasks, Experimental group versus Control group on Linguistic style similarity (Task 3), for full sample, at Day 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E75_main | main | text | two-sample comparison |  | 55.82 |  |  | 215.3 |  |  |  | 2.01 | standardized_difference | standard deviations |  | [118.89, 200.09] |  | < .001 |  |  | p. 10 ✓ “Linguistic style similarity increased dramati cally in the experimental group from Day 2 ( M ChatGPT = 215.3, M Control = 55.82, p < .001, 95 % CIs = [118.89, 200.09], d = 2.01) to Day 6 ( M ChatGPT = 209, M Control = 63.57, p < .001, 95 % CIs = [107.70, 183.22], d = 1.97” |  |

*Why est_E75_main is the main estimate:* Stated in the text

### E76 — In Problem-solving tasks, Experimental group versus Control group on Linguistic style similarity (Task 3), for full sample, at Day 3

*No estimate mapped.*

### E77 — In Problem-solving tasks, Experimental group versus Control group on Linguistic style similarity (Task 3), for full sample, at Day 4

*No estimate mapped.*

### E78 — In Problem-solving tasks, Experimental group versus Control group on Linguistic style similarity (Task 3), for full sample, at Day 5

*No estimate mapped.*

### E79 — In Problem-solving tasks, Experimental group versus Control group on Linguistic style similarity (Task 3), for full sample, at Day 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E79_main | main | text | two-sample comparison |  | 63.57 |  |  | 209.0 |  |  |  | 1.97 | standardized_difference | standard deviations |  | [107.7, 183.22] |  | < .001 |  |  | p. 10 ✓ “Linguistic style similarity increased dramati cally in the experimental group from Day 2 ( M ChatGPT = 215.3, M Control = 55.82, p < .001, 95 % CIs = [118.89, 200.09], d = 2.01) to Day 6 ( M ChatGPT = 209, M Control = 63.57, p < .001, 95 % CIs = [107.70, 183.22], d = 1.97” |  |

*Why est_E79_main is the main estimate:* Stated in the text

### Estimands without a number

- E9: No specific number is reported in the text for JCR Quartile rank effect in Physical Sciences
- E10: No specific number is reported in the text for JCR Quartile rank effect in Life Sciences & Biomedicine
- E11: No specific number is reported in the text for JCR Quartile rank effect in Arts & Humanities
- E14: Figure 2 does not print numbers for content similarity by discipline
- E15: Figure 2 does not print numbers for content similarity by discipline
- E16: Figure 2 does not print numbers for content similarity by discipline
- E17: Figure 2 does not print numbers for content similarity by discipline
- E18: Figure 2 does not print numbers for content similarity by discipline
- E22: Figure 2 does not print numbers for linguistic style similarity in Life Sciences & Biomedicine
- E24: Figure 2 does not print numbers for linguistic style similarity in Social Sciences
- E26: Figure 4 does not print numbers for Day 3
- E27: Figure 4 does not print numbers for Day 4
- E28: Figure 4 does not print numbers for Day 5
- E31: Figure 4 does not print numbers for Day 3
- E32: Figure 4 does not print numbers for Day 4
- E33: Figure 4 does not print numbers for Day 5
- E35: Figure 4 does not print numbers for Day 2
- E37: Figure 4 does not print numbers for Day 4
- E38: Figure 4 does not print numbers for Day 5
- E40: Figure 5 does not print numbers for Day 2
- E41: Figure 5 does not print numbers for Day 3
- E42: Figure 5 does not print numbers for Day 4
- E43: Figure 5 does not print numbers for Day 5
- E46: Figure 6 does not print numbers for Day 3
- E47: Figure 6 does not print numbers for Day 4
- E48: Figure 6 does not print numbers for Day 5
- E50: Figure 4 does not print numbers for Day 2
- E51: Figure 4 does not print numbers for Day 3
- E52: Figure 4 does not print numbers for Day 4
- E53: Figure 4 does not print numbers for Day 5
- E55: Content quality is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E56: Content quality is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E57: Content quality is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E58: Content quality is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E59: Content quality is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E60: Public favor is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E61: Public favor is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E62: Public favor is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E63: Public favor is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E64: Public favor is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E65: Market success is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E66: Market success is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E67: Market success is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E68: Market success is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E69: Market success is aggregated in descriptive text but not specifically estimated by day during the intervention period
- E71: Figure 5 does not print numbers for Day 3
- E72: Figure 5 does not print numbers for Day 4
- E74: Figure 5 does not print numbers for Day 6
- E76: Figure 6 does not print numbers for Day 3
- E77: Figure 6 does not print numbers for Day 4
- E78: Figure 6 does not print numbers for Day 5

### Effect estimates in the exhibits that belong to no estimand

- text, page 10: Creativity decline in divergent thinking tasks post-ChatGPT (Day 7)
- text, page 10: Creativity decline in problem-solving tasks post-ChatGPT (Day 7)
- text, page 10: Negative effect of prior ChatGPT use on RAT score (Day 60)
- text, page 10: Negative effect of prior ChatGPT use on Candle problem success (Day 60)
- text, page 10: Persistent linguistic style similarity post-ChatGPT (Day 7, 30, 60)
- text, page 10: Persistent linguistic style similarity in problem-solving tasks (Day 7+)
- text, page 10: Persistent content similarity in problem-solving tasks (Day 7+)
- text, page 10: Persistent homogenization in Duncker's Candle problem

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" (p. 3 ✓) |
| identification_strategy | "regression_discontinuity" (p. 3 ✓) |
| experimental_design | "within_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["other", "experimental_data"] [proposed: bibliometric database] (p. 3 ✓) |
| period_start_year | 2021 (p. 4 ✓) |
| period_start_month | null |
| period_end_year | 2025 (p. 4 ✓) |
| period_end_month | null |
| sample_size | 17144 (p. 3 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| incentivized | "no" (p. 6 ✓) |
| focus_topic | "other" [proposed: creativity and homogeneity] (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper combines a natural experiment on scholarly publications (Study 1) with a randomized controlled trial in a laboratory setting (Study 2). Following the codebook rules, the overall study design reflects the main large-scale natural experiment (Study 1), while the task notes detail the lab RCT design for Tasks 2 and 3." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Academic publications" |
| task_label | "writing" (p. 3 ✓) |
| soc_major_group | "19" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Study 1 is a natural experiment observing scholars' publication records before and after ChatGPT release." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-ChatGPT" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "scholars from all 21 subject categories in the Web of Science (WOS) database" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "population_wide" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 17144 (p. 3 ✓) |
| arm_description | "No access to ChatGPT (publications before 2023)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-ChatGPT" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "scholars from all 21 subject categories in the Web of Science (WOS) database" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "population_wide" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 17144 (p. 3 ✓) |
| arm_description | "Access to ChatGPT-3.5 (publications in and after 2023)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-3.5" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Alternative Uses Task (AUT)" |
| task_label | "ideation" (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Study 2 is a laboratory experiment. Follow-up measurements without AI (Days 7, 30, 60) exist but are not outcome variables here." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "college students from thirty-one diverse academic disciplines at a leading university in Asia" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Asia"] (p. 6 ✓) |
| n_arm | 30 (p. 6 ✓) |
| arm_description | "Completed all tasks without AI assistance" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Experimental group" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "college students from thirty-one diverse academic disciplines at a leading university in Asia" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Asia"] (p. 6 ✓) |
| n_arm | 31 (p. 6 ✓) |
| arm_description | "Access to ChatGPT-4.0 to assist with their creative tasks" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Problem-solving tasks" |
| task_label | "ideation" (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Study 2 laboratory experiment problem-solving task (like SmartBike feature ideation)." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "college students from thirty-one diverse academic disciplines at a leading university in Asia" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Asia"] (p. 6 ✓) |
| n_arm | 30 (p. 6 ✓) |
| arm_description | "Completed all tasks without AI assistance" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Experimental group" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "college students from thirty-one diverse academic disciplines at a leading university in Asia" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Asia"] (p. 6 ✓) |
| n_arm | 31 (p. 6 ✓) |
| arm_description | "Access to ChatGPT-4.0 to assist with their creative tasks" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 62 result row(s) (30 reference-arm rows, 60 marked main). Quotes found: 195/195.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Publication quantity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Publication quantity | full sample |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T1 | C |  | Publication quantity | Technology |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Publication quantity | Technology |  | main | ✓ |  |  |  |  | 0.08 |  | text |
| T1 | C |  | Publication quantity | Physical Sciences |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Publication quantity | Physical Sciences |  | main | ✓ |  |  |  |  | 0.07 |  | text |
| T1 | T1 | C | Publication quantity | Physical Sciences |  | robustness |  |  | 10.37 |  |  |  | < .001 | text |
| T1 | C |  | Publication quantity | Life Sciences & Biomedicine |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Publication quantity | Life Sciences & Biomedicine |  | main | ✓ |  |  |  |  | 0.07 |  | text |
| T1 | C |  | Publication quantity | Arts & Humanities |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Publication quantity | Arts & Humanities |  | main | ✓ |  |  |  |  | 0.06 |  | text |
| T1 | C |  | Publication quantity | Social Sciences |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Publication quantity | Social Sciences |  | main | ✓ |  |  |  |  | 0.03 |  | text |
| T1 | C |  | Publication quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Publication quality | full sample |  | main | ✓ |  |  |  |  |  | < 0.05 | text |
| T1 | C |  | Publication quality | Technology |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Publication quality | Technology |  | main | ✓ |  |  |  |  | 0.02 |  | text |
| T1 | C |  | Publication quality | Physical Sciences |  | reference | ✓ |  | 1.81 |  |  |  |  | text |
| T1 | T1 | C | Publication quality | Physical Sciences |  | main | ✓ |  | 1.61 |  |  |  | < .001 | text |
| T1 | C |  | Publication quality | Social Sciences |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Publication quality | Social Sciences |  | main | ✓ |  |  |  |  | 0.01 |  | text |
| T1 | C |  | Content similarity (Task 1) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Content similarity (Task 1) | full sample |  | main | ✓ |  |  |  |  |  | < 0.01 | text |
| T1 | C |  | Content similarity (Task 1) | Physical Sciences |  | reference | ✓ |  | 0.53 |  |  |  |  | text |
| T1 | T1 | C | Content similarity (Task 1) | Physical Sciences |  | main | ✓ |  | 0.534 |  |  |  | .01 | text |
| T1 | C |  | Linguistic style similarity (Task 1) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Linguistic style similarity (Task 1) | full sample |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T1 | C |  | Linguistic style similarity (Task 1) | Technology |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Linguistic style similarity (Task 1) | Technology |  | main | ✓ |  |  |  |  | 0.29 | .32 | text |
| T1 | C |  | Linguistic style similarity (Task 1) | Physical Sciences |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Linguistic style similarity (Task 1) | Physical Sciences |  | main | ✓ |  |  |  |  | 0.18 |  | text |
| T1 | T1 | C | Linguistic style similarity (Task 1) | Physical Sciences |  | robustness |  |  | 24.19 |  |  |  | < .001 | text |
| T1 | C |  | Linguistic style similarity (Task 1) | Arts & Humanities |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Linguistic style similarity (Task 1) | Arts & Humanities |  | main | ✓ |  |  |  |  | 0.17 |  | text |
| T2 | C2 |  | Novelty | full sample | Day 2 | reference | ✓ |  | 30.77 |  |  |  |  | text |
| T2 | T2 | C2 | Novelty | full sample | Day 2 | main | ✓ |  | 41.55 |  |  |  | .093 | text |
| T2 | C2 |  | Novelty | full sample | Day 6 | reference | ✓ |  | 14.84 |  |  |  |  | text |
| T2 | T2 | C2 | Novelty | full sample | Day 6 | main | ✓ |  | 39.84 |  |  |  | < .001 | text |
| T2 | C2 |  | Usefulness | full sample | Day 2 | reference | ✓ |  | 19.22 |  |  |  |  | text |
| T2 | T2 | C2 | Usefulness | full sample | Day 2 | main | ✓ |  | 30.58 |  |  |  | .005 | text |
| T2 | C2 |  | Usefulness | full sample | Day 6 | reference | ✓ |  | 28.67 |  |  |  |  | text |
| T2 | T2 | C2 | Usefulness | full sample | Day 6 | main | ✓ |  | 51.87 |  |  |  | < .001 | text |
| T2 | C2 |  | Flexibility | full sample | Day 3 | reference | ✓ |  | 4.58 |  |  |  |  | text |
| T2 | T2 | C2 | Flexibility | full sample | Day 3 | main | ✓ |  | 6.24 |  |  |  | .041 | text |
| T2 | C2 |  | Flexibility | full sample | Day 6 | reference | ✓ |  | 5.6 |  |  |  |  | text |
| T2 | T2 | C2 | Flexibility | full sample | Day 6 | main | ✓ |  | 8.71 |  |  |  | < .001 | text |
| T2 | C2 |  | Content similarity (Task 2) | full sample | Day 6 | reference | ✓ |  | 0.5 |  |  |  |  | text |
| T2 | T2 | C2 | Content similarity (Task 2) | full sample | Day 6 | main | ✓ |  | 0.56 |  |  |  |  | text |
| T2 | C2 |  | Linguistic style similarity (Task 2) | full sample | Day 2 | reference | ✓ |  | 0.16 |  |  |  |  | text |
| T2 | T2 | C2 | Linguistic style similarity (Task 2) | full sample | Day 2 | main | ✓ |  | 1.77 |  |  |  | < .001 | text |
| T2 | C2 |  | Linguistic style similarity (Task 2) | full sample | Day 6 | reference | ✓ |  | 0.16 |  |  |  |  | text |
| T2 | T2 | C2 | Linguistic style similarity (Task 2) | full sample | Day 6 | main | ✓ |  | 2.55 |  |  |  | < .001 | text |
| T3 | C2 |  | Creativity | full sample | Day 6 | reference | ✓ |  | 2.95 |  |  |  |  | text |
| T3 | T2 | C2 | Creativity | full sample | Day 6 | main | ✓ |  | 3.76 |  |  |  |  | text |
| T3 | C2 |  | Content similarity (Task 3) | full sample | Day 2 | reference | ✓ |  | 0.76 |  |  |  |  | text |
| T3 | T2 | C2 | Content similarity (Task 3) | full sample | Day 2 | main | ✓ |  | 0.79 |  |  |  | < .001 | text |
| T3 | C2 |  | Content similarity (Task 3) | full sample | Day 5 | reference | ✓ |  | 0.55 |  |  |  |  | text |
| T3 | T2 | C2 | Content similarity (Task 3) | full sample | Day 5 | main | ✓ |  | 0.72 |  |  |  | < .001 | text |
| T3 | C2 |  | Linguistic style similarity (Task 3) | full sample | Day 2 | reference | ✓ |  | 55.82 |  |  |  |  | text |
| T3 | T2 | C2 | Linguistic style similarity (Task 3) | full sample | Day 2 | main | ✓ |  | 215.3 |  |  |  | < .001 | text |
| T3 | C2 |  | Linguistic style similarity (Task 3) | full sample | Day 6 | reference | ✓ |  | 63.57 |  |  |  |  | text |
| T3 | T2 | C2 | Linguistic style similarity (Task 3) | full sample | Day 6 | main | ✓ |  | 209.0 |  |  |  | < .001 | text |

### Checks: 10 failing, 3 warnings

- **fail** `tasks[0].results[24]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[0].results[31]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[1].results[1]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[1].results[3]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[1].results[5]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[1].results[7]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[2].results[3]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[2].results[5]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[2].results[7]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[2].results[9]` effect_outside_ci: effect_value lies outside its interval
- **warn** `estimates[est_E3_main]` ci_se_inconsistent: (ci_high − ci_low)/(2·se) = 7.71
- **warn** `estimates[est_E5_main]` ci_se_inconsistent: (ci_high − ci_low)/(2·se) = 1.83
- **warn** `estimates[est_E23_main]` ci_se_inconsistent: (ci_high − ci_low)/(2·se) = 1.88

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 4 of 4; outcomes 15 of 15
- estimands: 79 in both runs, 0 only here, 0 only in r2
- estimates: 32 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 11/12, arms 45/48
- design cells over 0 runs and the primary: 69 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'no' by 2 of 3 readings; also yes (1)
- `tasks[0].arms[0].sample_representativeness`: 'population_wide' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].sample_representativeness`: 'population_wide' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also exposure (1)
- `tasks[2].task_label`: 'ideation' by 2 of 3 readings; also problem_solving_reasoning (1)
