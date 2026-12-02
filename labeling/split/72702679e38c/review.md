# Split extraction, a trial — Creative scar without generative AI: Individual creativity fails to sustain while homogeneity keeps climbing (72702679e38c)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 115,257 input and 113,213 output tokens, about $1.59. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Academic publishing | Scholars' publications extracted from Web of Science before and after the release of ChatGPT in December 2022, assessed for quantity, quality, and homogeneity. | scholars from all 21 subject categories in the Web of Science | p. 3 ✓ “we officially and randomly sampled at least 2,000 authors (i.e., the target authors) from the raw author pool. Then, we collected all their publications” |
| T2 | Alternative Uses Task (AUT) | Participants generated multiple creative uses for common objects within 3 minutes over consecutive days. Follow-up tasks without AI, including the RAT and Duncker's Candle Problem, were completed on Days 30 and 60. | college students | p. 6 ✓ “an AUT within 3 min and a problem-solving task without time limits.” |
| T3 | Problem-solving tasks | Participants proposed novel and useful solutions to complex, open-ended problems without time limits over consecutive days. Follow-up tasks without AI were completed on Days 7, 30, and 60. | college students | p. 6 ✓ “employed problem-solving tasks that required participants to propose novel and useful solutions to complex, ill-defined, or open-ended problems” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-ChatGPT | publications before 2023, without ChatGPT access | scholars from all 21 subject categories in the Web of Science | 17144 | p. 3 ✓ “the final sample consisted of 17,144 authors and a total of 419,344 target publications.” | p. 4 ✓ “a control group (i.e., publications before 2023, without ChatGPT access)” |
| T1 | T1 |  |  | Post-ChatGPT | publications in and after 2023, with ChatGPT access | scholars from all 21 subject categories in the Web of Science | 17144 | p. 3 ✓ “the final sample consisted of 17,144 authors and a total of 419,344 target publications.” | p. 4 ✓ “a treatment group (i.e., publications in and after 2023, with ChatGPT access)” |
| C2 | T2, T3 | yes | no_ai_concurrent | Control | completed all tasks without assistance | college students | 30 | p. 6 ✓ “the control group, which completed all tasks without assistance (n = 30).” | p. 6 ✓ “the control group, which completed all tasks without assistance (n = 30).” |
| T2 | T2, T3 |  |  | ChatGPT | had access to ChatGPT- 4 to assist with their creative tasks | college students | 31 | p. 6 ✓ “the experimental group, which had access to ChatGPT (n = 31)” | p. 6 ✓ “the experimental group, which had access to ChatGPT (n = 31)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_S1_Quantity | number of publications | count | up | performance | output_count | productivity_time | worker | counted in Web of Science | p. 3 ✓ “The number of publications served as the objective measure of output.” |
| O_S1_Quality | JCR Quartiles | quartile | down | performance | rating | productivity_quality | worker | evaluated using Clarivate Analytics ranking system | p. 3 ✓ “The quality of publications was evaluated by Journal Citation Reports (JCR) Quartiles” |
| O_S1_ContentSim | content similarity | cosine similarity | neutral | performance | other | output_diversity | output | computed using SBERT embeddings of abstracts | p. 3 ✓ “Semantic similarity between two texts was computed as the cosine similarity of their embeddings (range 0–1)” |
| O_S1_LingSim | linguistic style similarity | index | neutral | performance | other | output_diversity | output | linguistic style matching algorithm detecting character-sequence overlap | p. 3 ✓ “For each abstract pair, we detected repeated character sequences longer than two characters, and aggregated these matches into a stylistic similarity index.” |
| O_S2_AUT_Nov | novelty | summed score | up | performance | rating | productivity_quality | output | rated by independent experts on a 1-7 scale | p. 6 ✓ “For each idea, two raters evaluated the novelty (i.e., the originality of the idea) and usefulness (i.e., the practicality of the idea) based on their tacit and personal understandings, on a 7-point Likert scale” |
| O_S2_AUT_Use | usefulness | summed score | up | performance | rating | productivity_quality | output | rated by independent experts on a 1-7 scale | p. 6 ✓ “For each participant, novelty and usefulness were indexed by summing scores across all generated ideas.” |
| O_S2_AUT_Flex | flexibility | count | up | performance | other | output_diversity | output | categorizing the diversity of distinct usage categories proposed | p. 6 ✓ “flexibility was assessed by categorizing the diversity of distinct usage categories proposed.” |
| O_S2_AUT_ConSim | content similarity | cosine similarity | neutral | performance | other | output_diversity | output | computed using SBERT embeddings | p. 8 ✓ “Consistent with Study 1, we employed the same algorithm to compute the content similarity and linguistic style similarity of the generated content.” |
| O_S2_AUT_LingSim | linguistic style similarity | index | neutral | performance | other | output_diversity | output | linguistic style matching algorithm | p. 10 ✓ “A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2” |
| O_S2_PS_Crea | creativity | score | up | performance | rating | productivity_quality | output | rated by independent experts on a 1-7 scale | p. 6 ✓ “Another two raters with substantial experience in new project development independently evaluated each project on four different dimensions” |
| O_S2_PS_Qual | content quality | score | up | performance | rating | productivity_quality | output | rated by independent experts on a 1-7 scale | p. 9 ✓ “This trend extended to the problem-solving tasks, where ChatGPT-assisted participants generated solutions that were more creative, of higher quality, and with greater potential for public popularity and market success.” |
| O_S2_PS_Pub | public favor | score | up | performance | rating | productivity_quality | output | rated by independent experts on a 1-7 scale | p. 7 ✓ “They rated each project using a 7-point Likert scale ranging from 1 (not at all) to 7 (very much so).” |
| O_S2_PS_Mark | market success | score | up | performance | rating | productivity_quality | output | rated by independent experts on a 1-7 scale | p. 7 ✓ “Interrater reliabilities for these dimensions were similarly high, the ICCs ranged from 0.71 to 0.92.” |
| O_S2_PS_ConSim | content similarity | cosine similarity | neutral | performance | other | output_diversity | output | computed using SBERT embeddings | p. 10 ✓ “Moreover, the results for content similarity showed a similar trend, with the experimental group exhibiting slightly higher similarity scores than the control group” |
| O_S2_PS_LingSim | linguistic style similarity | index | neutral | performance | other | output_diversity | output | linguistic style matching algorithm | p. 10 ✓ “A similar pattern was observed in the problem-solving tasks, where participants in the experimental group produced creative solutions with greater linguistic style similarity than those in the control group” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_Quant_Full | T1 | T1 vs C | O_S1_Quantity | full sample |  | pre_vs_post |  |  | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on number of publications, for full sample. | p. 5 ✓ “results ... consistently indicated an upward trend in the number of publications, and a downward trend in JCR Quartiles” |
| E_T1_Qual_Full | T1 | T1 vs C | O_S1_Quality | full sample |  | pre_vs_post |  |  | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on JCR Quartiles, for full sample. | p. 5 ✓ “results ... consistently indicated an upward trend in the number of publications, and a downward trend in JCR Quartiles” |
| E_T1_ConSim_Full | T1 | T1 vs C | O_S1_ContentSim | full sample |  | pre_vs_post |  |  | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on content similarity, for full sample. | p. 5 ✓ “content similarity ... and linguistic style similarity ... were significantly higher in the post-ChatGPT period.” |
| E_T1_LingSim_Full | T1 | T1 vs C | O_S1_LingSim | full sample |  | pre_vs_post |  |  | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on linguistic style similarity, for full sample. | p. 5 ✓ “content similarity ... and linguistic style similarity ... were significantly higher in the post-ChatGPT period.” |
| E_T1_Quant_Arts | T1 | T1 vs C | O_S1_Quantity | Arts & Humanities |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on number of publications, for Arts & Humanities. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_Qual_Arts | T1 | T1 vs C | O_S1_Quality | Arts & Humanities |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on JCR Quartiles, for Arts & Humanities. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_ConSim_Arts | T1 | T1 vs C | O_S1_ContentSim | Arts & Humanities |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on content similarity, for Arts & Humanities. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_LingSim_Arts | T1 | T1 vs C | O_S1_LingSim | Arts & Humanities |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on linguistic style similarity, for Arts & Humanities. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_Quant_Life | T1 | T1 vs C | O_S1_Quantity | Life Sciences & Biomedicine |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on number of publications, for Life Sciences & Biomedicine. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_Qual_Life | T1 | T1 vs C | O_S1_Quality | Life Sciences & Biomedicine |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on JCR Quartiles, for Life Sciences & Biomedicine. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_ConSim_Life | T1 | T1 vs C | O_S1_ContentSim | Life Sciences & Biomedicine |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on content similarity, for Life Sciences & Biomedicine. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_LingSim_Life | T1 | T1 vs C | O_S1_LingSim | Life Sciences & Biomedicine |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on linguistic style similarity, for Life Sciences & Biomedicine. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_Quant_Physical | T1 | T1 vs C | O_S1_Quantity | Physical Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on number of publications, for Physical Sciences. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_Qual_Physical | T1 | T1 vs C | O_S1_Quality | Physical Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on JCR Quartiles, for Physical Sciences. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_ConSim_Physical | T1 | T1 vs C | O_S1_ContentSim | Physical Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on content similarity, for Physical Sciences. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_LingSim_Physical | T1 | T1 vs C | O_S1_LingSim | Physical Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on linguistic style similarity, for Physical Sciences. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_Quant_Social | T1 | T1 vs C | O_S1_Quantity | Social Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on number of publications, for Social Sciences. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_Qual_Social | T1 | T1 vs C | O_S1_Quality | Social Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on JCR Quartiles, for Social Sciences. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_ConSim_Social | T1 | T1 vs C | O_S1_ContentSim | Social Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on content similarity, for Social Sciences. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_LingSim_Social | T1 | T1 vs C | O_S1_LingSim | Social Sciences |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on linguistic style similarity, for Social Sciences. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_Quant_Tech | T1 | T1 vs C | O_S1_Quantity | Technology |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on number of publications, for Technology. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_Qual_Tech | T1 | T1 vs C | O_S1_Quality | Technology |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on JCR Quartiles, for Technology. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_ConSim_Tech | T1 | T1 vs C | O_S1_ContentSim | Technology |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on content similarity, for Technology. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T1_LingSim_Tech | T1 | T1 vs C | O_S1_LingSim | Technology |  | pre_vs_post |  | Fig. 2 | In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on linguistic style similarity, for Technology. | p. 5 ✓ “The detailed results were provided in Supplementary Material Tables S1 and S2, and a visual depiction of these effects was presented in Fig. 2.” |
| E_T2_Nov_D2 | T2 | T2 vs C2 | O_S2_AUT_Nov | full sample | Day 2 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), ChatGPT versus Control on novelty, at Day 2. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Nov_D3 | T2 | T2 vs C2 | O_S2_AUT_Nov | full sample | Day 3 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), ChatGPT versus Control on novelty, at Day 3. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Nov_D4 | T2 | T2 vs C2 | O_S2_AUT_Nov | full sample | Day 4 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), ChatGPT versus Control on novelty, at Day 4. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Nov_D5 | T2 | T2 vs C2 | O_S2_AUT_Nov | full sample | Day 5 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), ChatGPT versus Control on novelty, at Day 5. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Nov_D6 | T2 | T2 vs C2 | O_S2_AUT_Nov | full sample | Day 6 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), ChatGPT versus Control on novelty, at Day 6. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Use_D2 | T2 | T2 vs C2 | O_S2_AUT_Use | full sample | Day 2 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), ChatGPT versus Control on usefulness, at Day 2. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Use_D3 | T2 | T2 vs C2 | O_S2_AUT_Use | full sample | Day 3 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), ChatGPT versus Control on usefulness, at Day 3. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Use_D4 | T2 | T2 vs C2 | O_S2_AUT_Use | full sample | Day 4 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), ChatGPT versus Control on usefulness, at Day 4. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Use_D5 | T2 | T2 vs C2 | O_S2_AUT_Use | full sample | Day 5 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), ChatGPT versus Control on usefulness, at Day 5. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Use_D6 | T2 | T2 vs C2 | O_S2_AUT_Use | full sample | Day 6 | ai_vs_no_ai |  | Fig. 4 | In Alternative Uses Task (AUT), ChatGPT versus Control on usefulness, at Day 6. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Flex_D2 | T2 | T2 vs C2 | O_S2_AUT_Flex | full sample | Day 2 | ai_vs_no_ai |  |  | In Alternative Uses Task (AUT), ChatGPT versus Control on flexibility, at Day 2. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Flex_D3 | T2 | T2 vs C2 | O_S2_AUT_Flex | full sample | Day 3 | ai_vs_no_ai |  |  | In Alternative Uses Task (AUT), ChatGPT versus Control on flexibility, at Day 3. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Flex_D4 | T2 | T2 vs C2 | O_S2_AUT_Flex | full sample | Day 4 | ai_vs_no_ai |  |  | In Alternative Uses Task (AUT), ChatGPT versus Control on flexibility, at Day 4. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Flex_D5 | T2 | T2 vs C2 | O_S2_AUT_Flex | full sample | Day 5 | ai_vs_no_ai |  |  | In Alternative Uses Task (AUT), ChatGPT versus Control on flexibility, at Day 5. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_Flex_D6 | T2 | T2 vs C2 | O_S2_AUT_Flex | full sample | Day 6 | ai_vs_no_ai |  |  | In Alternative Uses Task (AUT), ChatGPT versus Control on flexibility, at Day 6. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T2_ConSim_D2 | T2 | T2 vs C2 | O_S2_AUT_ConSim | full sample | Day 2 | ai_vs_no_ai |  | Fig. 5 | In Alternative Uses Task (AUT), ChatGPT versus Control on content similarity, at Day 2. | p. 10 ✓ “this gap steadily widened through Day 6” |
| E_T2_ConSim_D3 | T2 | T2 vs C2 | O_S2_AUT_ConSim | full sample | Day 3 | ai_vs_no_ai |  | Fig. 5 | In Alternative Uses Task (AUT), ChatGPT versus Control on content similarity, at Day 3. | p. 10 ✓ “this gap steadily widened through Day 6” |
| E_T2_ConSim_D4 | T2 | T2 vs C2 | O_S2_AUT_ConSim | full sample | Day 4 | ai_vs_no_ai |  | Fig. 5 | In Alternative Uses Task (AUT), ChatGPT versus Control on content similarity, at Day 4. | p. 10 ✓ “this gap steadily widened through Day 6” |
| E_T2_ConSim_D5 | T2 | T2 vs C2 | O_S2_AUT_ConSim | full sample | Day 5 | ai_vs_no_ai |  | Fig. 5 | In Alternative Uses Task (AUT), ChatGPT versus Control on content similarity, at Day 5. | p. 10 ✓ “this gap steadily widened through Day 6” |
| E_T2_ConSim_D6 | T2 | T2 vs C2 | O_S2_AUT_ConSim | full sample | Day 6 | ai_vs_no_ai |  | Fig. 5 | In Alternative Uses Task (AUT), ChatGPT versus Control on content similarity, at Day 6. | p. 10 ✓ “this gap steadily widened through Day 6” |
| E_T2_LingSim_D2 | T2 | T2 vs C2 | O_S2_AUT_LingSim | full sample | Day 2 | ai_vs_no_ai |  | Fig. 6 | In Alternative Uses Task (AUT), ChatGPT versus Control on linguistic style similarity, at Day 2. | p. 10 ✓ “A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2” |
| E_T2_LingSim_D3 | T2 | T2 vs C2 | O_S2_AUT_LingSim | full sample | Day 3 | ai_vs_no_ai |  | Fig. 6 | In Alternative Uses Task (AUT), ChatGPT versus Control on linguistic style similarity, at Day 3. | p. 10 ✓ “A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2” |
| E_T2_LingSim_D4 | T2 | T2 vs C2 | O_S2_AUT_LingSim | full sample | Day 4 | ai_vs_no_ai |  | Fig. 6 | In Alternative Uses Task (AUT), ChatGPT versus Control on linguistic style similarity, at Day 4. | p. 10 ✓ “A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2” |
| E_T2_LingSim_D5 | T2 | T2 vs C2 | O_S2_AUT_LingSim | full sample | Day 5 | ai_vs_no_ai |  | Fig. 6 | In Alternative Uses Task (AUT), ChatGPT versus Control on linguistic style similarity, at Day 5. | p. 10 ✓ “A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2” |
| E_T2_LingSim_D6 | T2 | T2 vs C2 | O_S2_AUT_LingSim | full sample | Day 6 | ai_vs_no_ai |  | Fig. 6 | In Alternative Uses Task (AUT), ChatGPT versus Control on linguistic style similarity, at Day 6. | p. 10 ✓ “A parallel pattern emerged for linguistic style similarity, which rose sharply in the experimental group from Day 2” |
| E_T3_Crea_D2 | T3 | T2 vs C2 | O_S2_PS_Crea | full sample | Day 2 | ai_vs_no_ai |  | Fig. 4 | In Problem-solving tasks, ChatGPT versus Control on creativity, at Day 2. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Crea_D3 | T3 | T2 vs C2 | O_S2_PS_Crea | full sample | Day 3 | ai_vs_no_ai |  | Fig. 4 | In Problem-solving tasks, ChatGPT versus Control on creativity, at Day 3. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Crea_D4 | T3 | T2 vs C2 | O_S2_PS_Crea | full sample | Day 4 | ai_vs_no_ai |  | Fig. 4 | In Problem-solving tasks, ChatGPT versus Control on creativity, at Day 4. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Crea_D5 | T3 | T2 vs C2 | O_S2_PS_Crea | full sample | Day 5 | ai_vs_no_ai |  | Fig. 4 | In Problem-solving tasks, ChatGPT versus Control on creativity, at Day 5. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Crea_D6 | T3 | T2 vs C2 | O_S2_PS_Crea | full sample | Day 6 | ai_vs_no_ai |  | Fig. 4 | In Problem-solving tasks, ChatGPT versus Control on creativity, at Day 6. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Qual_D2 | T3 | T2 vs C2 | O_S2_PS_Qual | full sample | Day 2 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on content quality, at Day 2. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Qual_D3 | T3 | T2 vs C2 | O_S2_PS_Qual | full sample | Day 3 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on content quality, at Day 3. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Qual_D4 | T3 | T2 vs C2 | O_S2_PS_Qual | full sample | Day 4 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on content quality, at Day 4. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Qual_D5 | T3 | T2 vs C2 | O_S2_PS_Qual | full sample | Day 5 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on content quality, at Day 5. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Qual_D6 | T3 | T2 vs C2 | O_S2_PS_Qual | full sample | Day 6 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on content quality, at Day 6. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Pub_D2 | T3 | T2 vs C2 | O_S2_PS_Pub | full sample | Day 2 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on public favor, at Day 2. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Pub_D3 | T3 | T2 vs C2 | O_S2_PS_Pub | full sample | Day 3 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on public favor, at Day 3. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Pub_D4 | T3 | T2 vs C2 | O_S2_PS_Pub | full sample | Day 4 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on public favor, at Day 4. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Pub_D5 | T3 | T2 vs C2 | O_S2_PS_Pub | full sample | Day 5 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on public favor, at Day 5. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Pub_D6 | T3 | T2 vs C2 | O_S2_PS_Pub | full sample | Day 6 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on public favor, at Day 6. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Mark_D2 | T3 | T2 vs C2 | O_S2_PS_Mark | full sample | Day 2 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on market success, at Day 2. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Mark_D3 | T3 | T2 vs C2 | O_S2_PS_Mark | full sample | Day 3 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on market success, at Day 3. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Mark_D4 | T3 | T2 vs C2 | O_S2_PS_Mark | full sample | Day 4 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on market success, at Day 4. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Mark_D5 | T3 | T2 vs C2 | O_S2_PS_Mark | full sample | Day 5 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on market success, at Day 5. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_Mark_D6 | T3 | T2 vs C2 | O_S2_PS_Mark | full sample | Day 6 | ai_vs_no_ai |  |  | In Problem-solving tasks, ChatGPT versus Control on market success, at Day 6. | p. 10 ✓ “Across Day 2 – 6, ChatGPT users outperformed controls on both AUT and problem-solving tasks” |
| E_T3_ConSim_D2 | T3 | T2 vs C2 | O_S2_PS_ConSim | full sample | Day 2 | ai_vs_no_ai |  | Fig. 5 | In Problem-solving tasks, ChatGPT versus Control on content similarity, at Day 2. | p. 10 ✓ “All p-values during Days 2 – 6 were below 0.001 and all 95 %CIs excluded zero.” |
| E_T3_ConSim_D3 | T3 | T2 vs C2 | O_S2_PS_ConSim | full sample | Day 3 | ai_vs_no_ai |  | Fig. 5 | In Problem-solving tasks, ChatGPT versus Control on content similarity, at Day 3. | p. 10 ✓ “All p-values during Days 2 – 6 were below 0.001 and all 95 %CIs excluded zero.” |
| E_T3_ConSim_D4 | T3 | T2 vs C2 | O_S2_PS_ConSim | full sample | Day 4 | ai_vs_no_ai |  | Fig. 5 | In Problem-solving tasks, ChatGPT versus Control on content similarity, at Day 4. | p. 10 ✓ “All p-values during Days 2 – 6 were below 0.001 and all 95 %CIs excluded zero.” |
| E_T3_ConSim_D5 | T3 | T2 vs C2 | O_S2_PS_ConSim | full sample | Day 5 | ai_vs_no_ai |  | Fig. 5 | In Problem-solving tasks, ChatGPT versus Control on content similarity, at Day 5. | p. 10 ✓ “All p-values during Days 2 – 6 were below 0.001 and all 95 %CIs excluded zero.” |
| E_T3_ConSim_D6 | T3 | T2 vs C2 | O_S2_PS_ConSim | full sample | Day 6 | ai_vs_no_ai |  | Fig. 5 | In Problem-solving tasks, ChatGPT versus Control on content similarity, at Day 6. | p. 10 ✓ “All p-values during Days 2 – 6 were below 0.001 and all 95 %CIs excluded zero.” |
| E_T3_LingSim_D2 | T3 | T2 vs C2 | O_S2_PS_LingSim | full sample | Day 2 | ai_vs_no_ai |  | Fig. 6 | In Problem-solving tasks, ChatGPT versus Control on linguistic style similarity, at Day 2. | p. 10 ✓ “A similar pattern was observed in the problem-solving tasks, where participants in the experimental group produced creative solutions with greater linguistic style similarity than those in the control group” |
| E_T3_LingSim_D3 | T3 | T2 vs C2 | O_S2_PS_LingSim | full sample | Day 3 | ai_vs_no_ai |  | Fig. 6 | In Problem-solving tasks, ChatGPT versus Control on linguistic style similarity, at Day 3. | p. 10 ✓ “A similar pattern was observed in the problem-solving tasks, where participants in the experimental group produced creative solutions with greater linguistic style similarity than those in the control group” |
| E_T3_LingSim_D4 | T3 | T2 vs C2 | O_S2_PS_LingSim | full sample | Day 4 | ai_vs_no_ai |  | Fig. 6 | In Problem-solving tasks, ChatGPT versus Control on linguistic style similarity, at Day 4. | p. 10 ✓ “A similar pattern was observed in the problem-solving tasks, where participants in the experimental group produced creative solutions with greater linguistic style similarity than those in the control group” |
| E_T3_LingSim_D5 | T3 | T2 vs C2 | O_S2_PS_LingSim | full sample | Day 5 | ai_vs_no_ai |  | Fig. 6 | In Problem-solving tasks, ChatGPT versus Control on linguistic style similarity, at Day 5. | p. 10 ✓ “A similar pattern was observed in the problem-solving tasks, where participants in the experimental group produced creative solutions with greater linguistic style similarity than those in the control group” |
| E_T3_LingSim_D6 | T3 | T2 vs C2 | O_S2_PS_LingSim | full sample | Day 6 | ai_vs_no_ai |  | Fig. 6 | In Problem-solving tasks, ChatGPT versus Control on linguistic style similarity, at Day 6. | p. 10 ✓ “A similar pattern was observed in the problem-solving tasks, where participants in the experimental group produced creative solutions with greater linguistic style similarity than those in the control group” |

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

### E_T1_Quant_Full — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on number of publications, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Quant_Full | main | text | local linear regression |  |  |  |  |  |  |  | 0.90 | 0.9 | regression_coefficient | outcome_units |  |  |  | < 0.001 |  |  | p. 5 ✓ “with an average estimated coefficient of β = 0.90 (all p-values < 0.001; 95 % confidence intervals exclude zero).” |  |

*Why est_T1_Quant_Full is the main estimate:* Main result reported in text

### E_T1_Qual_Full — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on JCR Quartiles, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Qual_Full | main | text | local linear regression |  |  |  |  |  |  |  | 0.06 | 0.06 | regression_coefficient | outcome_units |  |  |  | < 0.05 |  |  | p. 5 ✓ “with an average estimated coefficient of β = 0.06 (all p- values are less than 0.05).” |  |
| est_T1_Qual_Full_perc | supporting | text | percentage translation |  |  |  |  |  |  |  | 6 | 6.0 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “This indicated that, on average, scholars published in journals approximately 6 % higher in ranking per year after ChatGPT’s release.” |  |

*Why est_T1_Qual_Full is the main estimate:* Main result reported in text

### E_T1_ConSim_Full — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on content similarity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_ConSim_Full | main | text | local linear regression |  |  |  |  |  |  |  | 0.007 | 0.007 | regression_coefficient | outcome_units |  |  |  | < 0.01 |  |  | p. 5 ✓ “Similarly, ChatGPT’s release also exhibited a positive and significant effect on content similarity was β = 0.007 (all p- values < 0.01; 95 % CIs exclude zero)” |  |
| est_T1_ConSim_Full_permille | supporting | text | per mille translation |  |  |  |  |  |  |  | 7 | 7.0 | other | other |  |  |  |  |  |  | p. 5 ✓ “indicating an annual increase of approximately 7 ‰ in content similarity after the release of ChatGPT.” |  |

*Why est_T1_ConSim_Full is the main estimate:* Main result reported in text

### E_T1_LingSim_Full — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on linguistic style similarity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_LingSim_Full | main | text | local linear regression |  |  |  |  |  |  |  | 0.79 | 0.79 | regression_coefficient | outcome_units |  |  |  | < 0.001 |  |  | p. 5 ✓ “The average estimated coefficient for linguistic style similarity was β = 0.79 (all p-values < 0.001, except for Technology).” |  |
| est_T1_LingSim_Full_perc | supporting | text | percentage translation |  |  |  |  |  |  |  | 79 | 79.0 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “This suggested that each year following ChatGPT’s release was associated with an average 79 % increase in linguistic style similarity.” |  |

*Why est_T1_LingSim_Full is the main estimate:* Main result reported in text

### E_T1_Quant_Arts — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on number of publications, for Arts & Humanities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Quant_Arts | main | text | local linear regression |  |  |  |  |  |  |  | 0.59 | 0.59 | regression_coefficient | outcome_units | 0.06 | [0.48, 0.7] |  |  |  |  | p. 5 ✓ “Arts & Humanities ( β = 0.59, s.e. = 0.06, 95 % CIs = [0.48, 0.70])” |  |

*Why est_T1_Quant_Arts is the main estimate:* Subgroup result reported in text

### E_T1_Qual_Arts — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on JCR Quartiles, for Arts & Humanities.

*No estimate mapped.*

### E_T1_ConSim_Arts — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on content similarity, for Arts & Humanities.

*No estimate mapped.*

### E_T1_LingSim_Arts — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on linguistic style similarity, for Arts & Humanities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_LingSim_Arts | main | text | local linear regression |  |  |  |  |  |  |  | 1.25 | 1.25 | regression_coefficient | outcome_units | 0.17 | [0.93, 1.57] |  |  |  |  | p. 5 ✓ “Arts & Humanities ( β = 1.25, s.e. = 0.17, 95 % CIs = [0.93, 1.57])” |  |

*Why est_T1_LingSim_Arts is the main estimate:* Subgroup result reported in text

### E_T1_Quant_Life — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on number of publications, for Life Sciences & Biomedicine.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Quant_Life | main | text | local linear regression |  |  |  |  |  |  |  | 0.86 | 0.86 | regression_coefficient | outcome_units | 0.07 | [0.73, 1.0] |  |  |  |  | p. 5 ✓ “Life Sciences & Biomedicine ( β = 0.86, s.e. = 0.07, 95 % CIs = [0.73, 1.00])” |  |

*Why est_T1_Quant_Life is the main estimate:* Subgroup result reported in text

### E_T1_Qual_Life — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on JCR Quartiles, for Life Sciences & Biomedicine.

*No estimate mapped.*

### E_T1_ConSim_Life — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on content similarity, for Life Sciences & Biomedicine.

*No estimate mapped.*

### E_T1_LingSim_Life — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on linguistic style similarity, for Life Sciences & Biomedicine.

*No estimate mapped.*

### E_T1_Quant_Physical — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on number of publications, for Physical Sciences.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Quant_Physical | main | text | local linear regression |  |  |  |  |  |  |  | 1.04 | 1.04 | regression_coefficient | outcome_units | 0.07 | [0.09, 1.17] |  |  |  |  | p. 5 ✓ “Physical Sciences ( β = 1.04, s.e. = 0.07, 95 % CIs = [0.09, 1.17])” |  |
| est_T1_Quant_Physical_rob1 | robustness | text | paired-sample t-test |  | 16.19 |  |  | 10.37 |  |  |  |  | mean_difference | outcome_units |  |  |  | < .001 | t = 21.72 |  | p. 5 ✓ “although the total number of papers published before ChatGPT was greater than after ( M before = 16.19, M after = 10.37, t = 21.72, p < .001, d = 0.42, 95 % CIs = [0.38, 0.46])” |  |
| est_T1_Quant_Physical_rob2 | robustness | text | Cohen's d |  | 16.19 |  |  | 10.37 |  |  | 0.42 | 0.42 | standardized_difference | SDs |  | [0.38, 0.46] |  | < .001 | t = 21.72 |  | p. 5 ✓ “although the total number of papers published before ChatGPT was greater than after ( M before = 16.19, M after = 10.37, t = 21.72, p < .001, d = 0.42, 95 % CIs = [0.38, 0.46])” |  |

*Why est_T1_Quant_Physical is the main estimate:* Subgroup result reported in text

### E_T1_Qual_Physical — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on JCR Quartiles, for Physical Sciences.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Qual_Physical_rob1 | robustness | text | paired-sample t-test |  | 1.81 |  |  | 1.61 |  |  |  |  | mean_difference | outcome_units |  |  |  | < .001 | t = 19.3 |  | p. 5 ✓ “Results of paired-sample t-tests showed that, in the Physical Sciences, papers published after the release of ChatGPT appeared in higher-ranked journals ( M afte r = 1.61) compared to those published before ( M before = 1.81, t = 19.3, p < .001, d = 0.38, 95 % CIs = [0.365, 0.444]).” |  |
| est_T1_Qual_Physical_rob2 | robustness | text | Cohen's d |  | 1.81 |  |  | 1.61 |  |  | 0.38 | 0.38 | standardized_difference | SDs |  | [0.365, 0.444] |  | < .001 | t = 19.3 |  | p. 5 ✓ “Results of paired-sample t-tests showed that, in the Physical Sciences, papers published after the release of ChatGPT appeared in higher-ranked journals ( M afte r = 1.61) compared to those published before ( M before = 1.81, t = 19.3, p < .001, d = 0.38, 95 % CIs = [0.365, 0.444]).” |  |

### E_T1_ConSim_Physical — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on content similarity, for Physical Sciences.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_ConSim_Physical_rob1 | robustness | text | paired-sample t-test |  | 0.53 |  |  | 0.534 |  |  |  |  | mean_difference | outcome_units |  |  | 0.01 |  | t =   2.58 |  | p. 5 ✓ “In addition, both content similarity ( M before = 0.53, M after = 0.534, t =   2.58, p = .01, d = 0.05, 95 % CIs = [   0.09,   0.01])” |  |
| est_T1_ConSim_Physical_rob2 | robustness | text | Cohen's d |  | 0.53 |  |  | 0.534 |  |  | 0.05 | 0.05 | standardized_difference | SDs |  | [-0.09, -0.01] | 0.01 |  | t =   2.58 |  | p. 5 ✓ “In addition, both content similarity ( M before = 0.53, M after = 0.534, t =   2.58, p = .01, d = 0.05, 95 % CIs = [   0.09,   0.01])” |  |

### E_T1_LingSim_Physical — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on linguistic style similarity, for Physical Sciences.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_LingSim_Physical | main | text | local linear regression |  |  |  |  |  |  |  | 1.48 | 1.48 | regression_coefficient | outcome_units | 0.18 | [1.13, 1.84] |  |  |  |  | p. 5 ✓ “Physical Sciences ( β = 1.48, s.e. = 0.18, 95 % CIs = [1.13, 1.84])” |  |
| est_T1_LingSim_Physical_rob1 | robustness | text | paired-sample t-test |  | 22.82 |  |  | 24.19 |  |  |  |  | mean_difference | outcome_units |  |  |  | < .001 | t =   9.71 |  | p. 5 ✓ “and linguistic style similarity ( M before = 22.82, M after = 24.19, t =   9.71, p < .001, d = 0.19, 95 % CIs = [   0.23,   0.15]) were significantly higher in the post-ChatGPT period.” |  |
| est_T1_LingSim_Physical_rob2 | robustness | text | Cohen's d |  | 22.82 |  |  | 24.19 |  |  | 0.19 | 0.19 | standardized_difference | SDs |  | [-0.23, -0.15] |  | < .001 | t =   9.71 |  | p. 5 ✓ “and linguistic style similarity ( M before = 22.82, M after = 24.19, t =   9.71, p < .001, d = 0.19, 95 % CIs = [   0.23,   0.15]) were significantly higher in the post-ChatGPT period.” |  |

*Why est_T1_LingSim_Physical is the main estimate:* Subgroup result reported in text

### E_T1_Quant_Social — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on number of publications, for Social Sciences.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Quant_Social | main | text | local linear regression |  |  |  |  |  |  |  | 0.39 | 0.39 | regression_coefficient | outcome_units | 0.03 | [0.33, 0.46] |  |  |  |  | p. 5 ✓ “Social Sciences ( β = 0.39, s. e. = 0.03, 95 % CIs = [0.33, 0.46])” |  |

*Why est_T1_Quant_Social is the main estimate:* Subgroup result reported in text

### E_T1_Qual_Social — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on JCR Quartiles, for Social Sciences.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Qual_Social | main | text | local linear regression |  |  |  |  |  |  |  | 0.02 | 0.02 | regression_coefficient | outcome_units | 0.01 | [0.002, 0.044] |  |  |  |  | p. 5 ✓ “Social Sciences ( β = 0.02, s.e. = 0.01, 95 % CIs = [0.002, 0.044])” |  |

*Why est_T1_Qual_Social is the main estimate:* Subgroup result reported in text

### E_T1_ConSim_Social — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on content similarity, for Social Sciences.

*No estimate mapped.*

### E_T1_LingSim_Social — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on linguistic style similarity, for Social Sciences.

*No estimate mapped.*

### E_T1_Quant_Tech — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on number of publications, for Technology.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Quant_Tech | main | text | local linear regression |  |  |  |  |  |  |  | 1.18 | 1.18 | regression_coefficient | outcome_units | 0.08 | [1.03, 1.34] |  |  |  |  | p. 5 ✓ “Technology ( β = 1.18, s.e. = 0.08, 95 % CIs = [1.03, 1.34])” |  |

*Why est_T1_Quant_Tech is the main estimate:* Subgroup result reported in text

### E_T1_Qual_Tech — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on JCR Quartiles, for Technology.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Qual_Tech | main | text | local linear regression |  |  |  |  |  |  |  | 0.03 | 0.03 | regression_coefficient | outcome_units | 0.02 | [-0.018, 0.066] |  |  |  |  | p. 5 ✓ “Technology ( β = 0.03, s.e. = 0.02, 95 % CIs = [   0.018, 0.066])” |  |

*Why est_T1_Qual_Tech is the main estimate:* Subgroup result reported in text

### E_T1_ConSim_Tech — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on content similarity, for Technology.

*No estimate mapped.*

### E_T1_LingSim_Tech — In Academic publishing, Post-ChatGPT versus Pre-ChatGPT on linguistic style similarity, for Technology.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_LingSim_Tech | main | text | local linear regression |  |  |  |  |  |  |  | -0.29 | -0.29 | regression_coefficient | outcome_units | 0.29 | [-0.87, 0.29] | 0.32 |  |  |  | p. 5 ✓ “Technology ( β =   0.29, s.e. = 0.29, p = .32, 95 % CIs = [   0.87, 0.29])” |  |

*Why est_T1_LingSim_Tech is the main estimate:* Subgroup result reported in text

### E_T2_Nov_D2 — In Alternative Uses Task (AUT), ChatGPT versus Control on novelty, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Nov_D2_raw | main | text | t-test |  | 30.77 |  |  | 41.55 |  |  |  |  | mean_difference | outcome_units |  | [1.01, 20.55] | 0.093 |  |  |  | p. 9 ✓ “To be specific, novelty rose sharply from Day 2 ( M ChatGPT = 41.55 vs. M Control = 30.77, p = .093, 95 % CIs = [1.01, 20.55], d = 0.57)” |  |
| est_T2_Nov_D2_std | supporting | text | Cohen's d |  | 30.77 |  |  | 41.55 |  |  | 0.57 | 0.57 | standardized_difference | SDs |  |  | 0.093 |  |  |  | p. 9 ✓ “To be specific, novelty rose sharply from Day 2 ( M ChatGPT = 41.55 vs. M Control = 30.77, p = .093, 95 % CIs = [1.01, 20.55], d = 0.57)” |  |

*Why est_T2_Nov_D2_raw is the main estimate:* Main result reported in text

### E_T2_Nov_D3 — In Alternative Uses Task (AUT), ChatGPT versus Control on novelty, at Day 3.

*No estimate mapped.*

### E_T2_Nov_D4 — In Alternative Uses Task (AUT), ChatGPT versus Control on novelty, at Day 4.

*No estimate mapped.*

### E_T2_Nov_D5 — In Alternative Uses Task (AUT), ChatGPT versus Control on novelty, at Day 5.

*No estimate mapped.*

### E_T2_Nov_D6 — In Alternative Uses Task (AUT), ChatGPT versus Control on novelty, at Day 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Nov_D6_raw | main | text | t-test |  | 14.84 |  |  | 39.84 |  |  |  |  | mean_difference | outcome_units |  | [14.54, 35.54] |  | < .001 |  |  | p. 9 ✓ “peaking on Day 6 ( M ChatGPT = 39.84 vs. M Control = 14.84, p < .001, 95 % CIs = [14.54, 35.54], d = 1.22).” |  |
| est_T2_Nov_D6_std | supporting | text | Cohen's d |  | 14.84 |  |  | 39.84 |  |  | 1.22 | 1.22 | standardized_difference | SDs |  |  |  | < .001 |  |  | p. 9 ✓ “peaking on Day 6 ( M ChatGPT = 39.84 vs. M Control = 14.84, p < .001, 95 % CIs = [14.54, 35.54], d = 1.22).” |  |

*Why est_T2_Nov_D6_raw is the main estimate:* Main result reported in text

### E_T2_Use_D2 — In Alternative Uses Task (AUT), ChatGPT versus Control on usefulness, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Use_D2_raw | main | text | t-test |  | 19.22 |  |  | 30.58 |  |  |  |  | mean_difference | outcome_units |  | [4.39, 18.34] | 0.005 |  |  |  | p. 9 ✓ “with the experimental group surpassing the control group from Day 2 ( M ChatGPT = 30.58 vs. M Control = 19.22, p = .005, 95 % CIs = [4.39, 18.34], d = 0.84)” |  |
| est_T2_Use_D2_std | supporting | text | Cohen's d |  | 19.22 |  |  | 30.58 |  |  | 0.84 | 0.84 | standardized_difference | SDs |  |  | 0.005 |  |  |  | p. 9 ✓ “with the experimental group surpassing the control group from Day 2 ( M ChatGPT = 30.58 vs. M Control = 19.22, p = .005, 95 % CIs = [4.39, 18.34], d = 0.84)” |  |

*Why est_T2_Use_D2_raw is the main estimate:* Main result reported in text

### E_T2_Use_D3 — In Alternative Uses Task (AUT), ChatGPT versus Control on usefulness, at Day 3.

*No estimate mapped.*

### E_T2_Use_D4 — In Alternative Uses Task (AUT), ChatGPT versus Control on usefulness, at Day 4.

*No estimate mapped.*

### E_T2_Use_D5 — In Alternative Uses Task (AUT), ChatGPT versus Control on usefulness, at Day 5.

*No estimate mapped.*

### E_T2_Use_D6 — In Alternative Uses Task (AUT), ChatGPT versus Control on usefulness, at Day 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Use_D6_raw | main | text | t-test |  | 28.67 |  |  | 51.87 |  |  |  |  | mean_difference | outcome_units |  | [11.45, 34.96] |  | < .001 |  |  | p. 9 ✓ “through Day 6 ( M ChatGPT = 51.87 vs. M Control = 28.67, p < .001, 95 % CIs = [11.45, 34.96], d = 1.01).” |  |
| est_T2_Use_D6_std | supporting | text | Cohen's d |  | 28.67 |  |  | 51.87 |  |  | 1.01 | 1.01 | standardized_difference | SDs |  |  |  | < .001 |  |  | p. 9 ✓ “through Day 6 ( M ChatGPT = 51.87 vs. M Control = 28.67, p < .001, 95 % CIs = [11.45, 34.96], d = 1.01).” |  |

*Why est_T2_Use_D6_raw is the main estimate:* Main result reported in text

### E_T2_Flex_D2 — In Alternative Uses Task (AUT), ChatGPT versus Control on flexibility, at Day 2.

*No estimate mapped.*

### E_T2_Flex_D3 — In Alternative Uses Task (AUT), ChatGPT versus Control on flexibility, at Day 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Flex_D3_raw | main | text | t-test |  | 4.58 |  |  | 6.24 |  |  |  |  | mean_difference | outcome_units |  | [0.35, 2.96] | 0.041 |  |  |  | p. 9 ✓ “Flexibility differences became significant from Day 3 ( M ChatGPT = 6.24 vs. M Control = 4.58, p = .041, 95 % CIs = [0.35, 2.96], d = 0.65)” |  |
| est_T2_Flex_D3_std | supporting | text | Cohen's d |  | 4.58 |  |  | 6.24 |  |  | 0.65 | 0.65 | standardized_difference | SDs |  |  | 0.041 |  |  |  | p. 9 ✓ “Flexibility differences became significant from Day 3 ( M ChatGPT = 6.24 vs. M Control = 4.58, p = .041, 95 % CIs = [0.35, 2.96], d = 0.65)” |  |

*Why est_T2_Flex_D3_raw is the main estimate:* Main result reported in text

### E_T2_Flex_D4 — In Alternative Uses Task (AUT), ChatGPT versus Control on flexibility, at Day 4.

*No estimate mapped.*

### E_T2_Flex_D5 — In Alternative Uses Task (AUT), ChatGPT versus Control on flexibility, at Day 5.

*No estimate mapped.*

### E_T2_Flex_D6 — In Alternative Uses Task (AUT), ChatGPT versus Control on flexibility, at Day 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Flex_D6_raw | main | text | t-test |  | 5.6 |  |  | 8.71 |  |  |  |  | mean_difference | outcome_units |  |  |  | < .001 |  |  | p. 9 ✓ “and reached their highest on Day 6 ( M ChatGPT = 8.71 vs. M Control = 5.6, p < .001, d = 0.83).” |  |
| est_T2_Flex_D6_std | supporting | text | Cohen's d |  | 5.6 |  |  | 8.71 |  |  | 0.83 | 0.83 | standardized_difference | SDs |  |  |  | < .001 |  |  | p. 9 ✓ “and reached their highest on Day 6 ( M ChatGPT = 8.71 vs. M Control = 5.6, p < .001, d = 0.83).” |  |

*Why est_T2_Flex_D6_raw is the main estimate:* Main result reported in text

### E_T2_ConSim_D2 — In Alternative Uses Task (AUT), ChatGPT versus Control on content similarity, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_ConSim_D2_raw | main | text | t-test |  | 0.48 |  |  | 0.5 |  |  |  |  | mean_difference | outcome_units |  | [0.01, 0.04] | 0.01 |  |  |  | p. 9 ✓ “Starting from Day 2, participants with access to ChatGPT began to show significantly higher content similarity than the control group ( M ChatGPT Fig. 6. Linguistic style similarity of divergent” |  |
| est_T2_ConSim_D2_std | supporting | text | Cohen's d |  | 0.48 |  |  | 0.5 |  |  | 0.65 | 0.65 | standardized_difference | SDs |  |  | 0.01 |  |  |  | p. 9 ✓ “Starting from Day 2, participants with access to ChatGPT began to show significantly higher content similarity than the control group ( M ChatGPT Fig. 6. Linguistic style similarity of divergent” |  |

*Why est_T2_ConSim_D2_raw is the main estimate:* Main result reported in text

### E_T2_ConSim_D3 — In Alternative Uses Task (AUT), ChatGPT versus Control on content similarity, at Day 3.

*No estimate mapped.*

### E_T2_ConSim_D4 — In Alternative Uses Task (AUT), ChatGPT versus Control on content similarity, at Day 4.

*No estimate mapped.*

### E_T2_ConSim_D5 — In Alternative Uses Task (AUT), ChatGPT versus Control on content similarity, at Day 5.

*No estimate mapped.*

### E_T2_ConSim_D6 — In Alternative Uses Task (AUT), ChatGPT versus Control on content similarity, at Day 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_ConSim_D6_raw | main | text | t-test |  | 0.5 |  |  | 0.56 |  |  |  |  | mean_difference | outcome_units |  | [0.03, 0.08] |  | < .001 |  |  | p. 10 ✓ “and this gap steadily widened through Day 6 ( M ChatGPT = 0.56, M Control = 0.50, p < .001, 95 % CIs = [0.03, 0.08], d = 1.24).” |  |
| est_T2_ConSim_D6_std | supporting | text | Cohen's d |  | 0.5 |  |  | 0.56 |  |  | 1.24 | 1.24 | standardized_difference | SDs |  |  |  | < .001 |  |  | p. 10 ✓ “and this gap steadily widened through Day 6 ( M ChatGPT = 0.56, M Control = 0.50, p < .001, 95 % CIs = [0.03, 0.08], d = 1.24).” |  |

*Why est_T2_ConSim_D6_raw is the main estimate:* Main result reported in text

### E_T2_LingSim_D2 — In Alternative Uses Task (AUT), ChatGPT versus Control on linguistic style similarity, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_LingSim_D2_raw | main | text | t-test |  | 0.16 |  |  | 1.77 |  |  |  |  | mean_difference | outcome_units |  | [0.99, 2.05] |  | < .001 |  |  | p. 10 ✓ “rose sharply in the experimental group from Day 2 ( M ChatGPT = 1.77, M Control = 0.16, p < .001, 95 % CIs = [0.99, 2.05], d = 1.48)” |  |
| est_T2_LingSim_D2_std | supporting | text | Cohen's d |  | 0.16 |  |  | 1.77 |  |  | 1.48 | 1.48 | standardized_difference | SDs |  |  |  | < .001 |  |  | p. 10 ✓ “rose sharply in the experimental group from Day 2 ( M ChatGPT = 1.77, M Control = 0.16, p < .001, 95 % CIs = [0.99, 2.05], d = 1.48)” |  |

*Why est_T2_LingSim_D2_raw is the main estimate:* Main result reported in text

### E_T2_LingSim_D3 — In Alternative Uses Task (AUT), ChatGPT versus Control on linguistic style similarity, at Day 3.

*No estimate mapped.*

### E_T2_LingSim_D4 — In Alternative Uses Task (AUT), ChatGPT versus Control on linguistic style similarity, at Day 4.

*No estimate mapped.*

### E_T2_LingSim_D5 — In Alternative Uses Task (AUT), ChatGPT versus Control on linguistic style similarity, at Day 5.

*No estimate mapped.*

### E_T2_LingSim_D6 — In Alternative Uses Task (AUT), ChatGPT versus Control on linguistic style similarity, at Day 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_LingSim_D6_raw | main | text | t-test |  | 0.16 |  |  | 2.55 |  |  |  |  | mean_difference | outcome_units |  | [1.76, 3.02] |  | < .001 |  |  | p. 10 ✓ “and remained significantly higher on Day 6 ( M ChatGPT = 2.55, M Control = 0.16, p < .001, 95 % CIs = [1.76, 3.02], d = 1.95)” |  |
| est_T2_LingSim_D6_std | supporting | text | Cohen's d |  | 0.16 |  |  | 2.55 |  |  | 1.95 | 1.95 | standardized_difference | SDs |  |  |  | < .001 |  |  | p. 10 ✓ “and remained significantly higher on Day 6 ( M ChatGPT = 2.55, M Control = 0.16, p < .001, 95 % CIs = [1.76, 3.02], d = 1.95)” |  |

*Why est_T2_LingSim_D6_raw is the main estimate:* Main result reported in text

### E_T3_Crea_D2 — In Problem-solving tasks, ChatGPT versus Control on creativity, at Day 2.

*No estimate mapped.*

### E_T3_Crea_D3 — In Problem-solving tasks, ChatGPT versus Control on creativity, at Day 3.

*No estimate mapped.*

### E_T3_Crea_D4 — In Problem-solving tasks, ChatGPT versus Control on creativity, at Day 4.

*No estimate mapped.*

### E_T3_Crea_D5 — In Problem-solving tasks, ChatGPT versus Control on creativity, at Day 5.

*No estimate mapped.*

### E_T3_Crea_D6 — In Problem-solving tasks, ChatGPT versus Control on creativity, at Day 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Crea_D6_raw | main | text | t-test |  | 2.95 |  |  | 3.76 |  |  |  |  | mean_difference | outcome_units |  |  |  |  |  |  | p. 10 ✓ “creativity 3.76 vs. 2.95, d = 1.29” |  |
| est_T3_Crea_D6_std | supporting | text | Cohen's d |  | 2.95 |  |  | 3.76 |  |  | 1.29 | 1.29 | standardized_difference | SDs |  |  |  |  |  |  | p. 10 ✓ “creativity 3.76 vs. 2.95, d = 1.29” |  |

*Why est_T3_Crea_D6_raw is the main estimate:* Main result reported in text

### E_T3_Qual_D2 — In Problem-solving tasks, ChatGPT versus Control on content quality, at Day 2.

*No estimate mapped.*

### E_T3_Qual_D3 — In Problem-solving tasks, ChatGPT versus Control on content quality, at Day 3.

*No estimate mapped.*

### E_T3_Qual_D4 — In Problem-solving tasks, ChatGPT versus Control on content quality, at Day 4.

*No estimate mapped.*

### E_T3_Qual_D5 — In Problem-solving tasks, ChatGPT versus Control on content quality, at Day 5.

*No estimate mapped.*

### E_T3_Qual_D6 — In Problem-solving tasks, ChatGPT versus Control on content quality, at Day 6.

*No estimate mapped.*

### E_T3_Pub_D2 — In Problem-solving tasks, ChatGPT versus Control on public favor, at Day 2.

*No estimate mapped.*

### E_T3_Pub_D3 — In Problem-solving tasks, ChatGPT versus Control on public favor, at Day 3.

*No estimate mapped.*

### E_T3_Pub_D4 — In Problem-solving tasks, ChatGPT versus Control on public favor, at Day 4.

*No estimate mapped.*

### E_T3_Pub_D5 — In Problem-solving tasks, ChatGPT versus Control on public favor, at Day 5.

*No estimate mapped.*

### E_T3_Pub_D6 — In Problem-solving tasks, ChatGPT versus Control on public favor, at Day 6.

*No estimate mapped.*

### E_T3_Mark_D2 — In Problem-solving tasks, ChatGPT versus Control on market success, at Day 2.

*No estimate mapped.*

### E_T3_Mark_D3 — In Problem-solving tasks, ChatGPT versus Control on market success, at Day 3.

*No estimate mapped.*

### E_T3_Mark_D4 — In Problem-solving tasks, ChatGPT versus Control on market success, at Day 4.

*No estimate mapped.*

### E_T3_Mark_D5 — In Problem-solving tasks, ChatGPT versus Control on market success, at Day 5.

*No estimate mapped.*

### E_T3_Mark_D6 — In Problem-solving tasks, ChatGPT versus Control on market success, at Day 6.

*No estimate mapped.*

### E_T3_ConSim_D2 — In Problem-solving tasks, ChatGPT versus Control on content similarity, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_ConSim_D2_raw | main | text | t-test |  | 0.76 |  |  | 0.79 |  |  |  |  | mean_difference | outcome_units |  | [0.08, 0.13] |  | < .001 |  |  | p. 10 ✓ “Similarly, content similarity became significantly higher from Day 2 ( M ChatGPT = 0.79, M Control = 0.76, p < .001, 95 % CIs = [0.08, 0.13], d = 1.90)” |  |
| est_T3_ConSim_D2_std | supporting | text | Cohen's d |  | 0.76 |  |  | 0.79 |  |  | 1.90 | 1.9 | standardized_difference | SDs |  |  |  | < .001 |  |  | p. 10 ✓ “Similarly, content similarity became significantly higher from Day 2 ( M ChatGPT = 0.79, M Control = 0.76, p < .001, 95 % CIs = [0.08, 0.13], d = 1.90)” |  |

*Why est_T3_ConSim_D2_raw is the main estimate:* Main result reported in text

### E_T3_ConSim_D3 — In Problem-solving tasks, ChatGPT versus Control on content similarity, at Day 3.

*No estimate mapped.*

### E_T3_ConSim_D4 — In Problem-solving tasks, ChatGPT versus Control on content similarity, at Day 4.

*No estimate mapped.*

### E_T3_ConSim_D5 — In Problem-solving tasks, ChatGPT versus Control on content similarity, at Day 5.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_ConSim_D5_raw | main | text | t-test |  | 0.55 |  |  | 0.72 |  |  |  |  | mean_difference | outcome_units |  | [0.13, 0.2] |  | < .001 |  |  | p. 10 ✓ “and peaked on Day 5 ( M ChatGPT = 0.72, M Control = 0.55, p < .001, 95 % CIs = [0.13, 0.20], d = 2.73)” |  |
| est_T3_ConSim_D5_std | supporting | text | Cohen's d |  | 0.55 |  |  | 0.72 |  |  | 2.73 | 2.73 | standardized_difference | SDs |  |  |  | < .001 |  |  | p. 10 ✓ “and peaked on Day 5 ( M ChatGPT = 0.72, M Control = 0.55, p < .001, 95 % CIs = [0.13, 0.20], d = 2.73)” |  |

*Why est_T3_ConSim_D5_raw is the main estimate:* Main result reported in text

### E_T3_ConSim_D6 — In Problem-solving tasks, ChatGPT versus Control on content similarity, at Day 6.

*No estimate mapped.*

### E_T3_LingSim_D2 — In Problem-solving tasks, ChatGPT versus Control on linguistic style similarity, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_LingSim_D2_raw | main | text | t-test |  | 55.82 |  |  | 215.3 |  |  |  |  | mean_difference | outcome_units |  | [118.89, 200.09] |  | < .001 |  |  | p. 10 ✓ “Linguistic style similarity increased dramatically in the experimental group from Day 2 ( M ChatGPT = 215.3, M Control = 55.82, p < .001, 95 % CIs = [118.89, 200.09], d = 2.01)” |  |
| est_T3_LingSim_D2_std | supporting | text | Cohen's d |  | 55.82 |  |  | 215.3 |  |  | 2.01 | 2.01 | standardized_difference | SDs |  |  |  | < .001 |  |  | p. 10 ✓ “Linguistic style similarity increased dramatically in the experimental group from Day 2 ( M ChatGPT = 215.3, M Control = 55.82, p < .001, 95 % CIs = [118.89, 200.09], d = 2.01)” |  |

*Why est_T3_LingSim_D2_raw is the main estimate:* Main result reported in text

### E_T3_LingSim_D3 — In Problem-solving tasks, ChatGPT versus Control on linguistic style similarity, at Day 3.

*No estimate mapped.*

### E_T3_LingSim_D4 — In Problem-solving tasks, ChatGPT versus Control on linguistic style similarity, at Day 4.

*No estimate mapped.*

### E_T3_LingSim_D5 — In Problem-solving tasks, ChatGPT versus Control on linguistic style similarity, at Day 5.

*No estimate mapped.*

### E_T3_LingSim_D6 — In Problem-solving tasks, ChatGPT versus Control on linguistic style similarity, at Day 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_LingSim_D6_raw | main | text | t-test |  | 63.57 |  |  | 209.0 |  |  |  |  | mean_difference | outcome_units |  | [107.7, 183.22] |  | < .001 |  |  | p. 10 ✓ “to Day 6 ( M ChatGPT = 209, M Control = 63.57, p < .001, 95 % CIs = [107.70, 183.22], d = 1.97).” |  |
| est_T3_LingSim_D6_std | supporting | text | Cohen's d |  | 63.57 |  |  | 209.0 |  |  | 1.97 | 1.97 | standardized_difference | SDs |  |  |  | < .001 |  |  | p. 10 ✓ “to Day 6 ( M ChatGPT = 209, M Control = 63.57, p < .001, 95 % CIs = [107.70, 183.22], d = 1.97).” |  |

*Why est_T3_LingSim_D6_raw is the main estimate:* Main result reported in text

### Estimands without a number

- E_T1_Qual_Arts: Text does not report values for this subgroup
- E_T1_Qual_Life: Text does not report values for this subgroup
- E_T1_ConSim_Arts: Text does not report values for this subgroup
- E_T1_ConSim_Life: Text does not report values for this subgroup
- E_T1_ConSim_Social: Text does not report values for this subgroup
- E_T1_ConSim_Tech: Text does not report values for this subgroup
- E_T1_LingSim_Life: Text does not report values for this subgroup
- E_T1_LingSim_Social: Text does not report values for this subgroup
- E_T2_Nov_D3: Text describes comparison without printing numbers
- E_T2_Nov_D4: Text describes comparison without printing numbers
- E_T2_Nov_D5: Text describes comparison without printing numbers
- E_T2_Use_D3: Text describes comparison without printing numbers
- E_T2_Use_D4: Text describes comparison without printing numbers
- E_T2_Use_D5: Text describes comparison without printing numbers
- E_T2_Flex_D2: Text describes comparison without printing numbers
- E_T2_Flex_D4: Text describes comparison without printing numbers
- E_T2_Flex_D5: Text describes comparison without printing numbers
- E_T2_ConSim_D3: Text describes comparison without printing numbers
- E_T2_ConSim_D4: Text describes comparison without printing numbers
- E_T2_ConSim_D5: Text describes comparison without printing numbers
- E_T2_LingSim_D3: Text describes comparison without printing numbers
- E_T2_LingSim_D4: Text describes comparison without printing numbers
- E_T2_LingSim_D5: Text describes comparison without printing numbers
- E_T3_Crea_D2: Text describes comparison without printing numbers
- E_T3_Crea_D3: Text describes comparison without printing numbers
- E_T3_Crea_D4: Text describes comparison without printing numbers
- E_T3_Crea_D5: Text describes comparison without printing numbers
- E_T3_Qual_D2: Text describes comparison without printing numbers
- E_T3_Qual_D3: Text describes comparison without printing numbers
- E_T3_Qual_D4: Text describes comparison without printing numbers
- E_T3_Qual_D5: Text describes comparison without printing numbers
- E_T3_Qual_D6: Text describes comparison without printing numbers
- E_T3_Pub_D2: Text describes comparison without printing numbers
- E_T3_Pub_D3: Text describes comparison without printing numbers
- E_T3_Pub_D4: Text describes comparison without printing numbers
- E_T3_Pub_D5: Text describes comparison without printing numbers
- E_T3_Pub_D6: Text describes comparison without printing numbers
- E_T3_Mark_D2: Text describes comparison without printing numbers
- E_T3_Mark_D3: Text describes comparison without printing numbers
- E_T3_Mark_D4: Text describes comparison without printing numbers
- E_T3_Mark_D5: Text describes comparison without printing numbers
- E_T3_Mark_D6: Text describes comparison without printing numbers
- E_T3_ConSim_D3: Text describes comparison without printing numbers
- E_T3_ConSim_D4: Text describes comparison without printing numbers
- E_T3_ConSim_D6: Text describes comparison without printing numbers
- E_T3_LingSim_D3: Text describes comparison without printing numbers
- E_T3_LingSim_D4: Text describes comparison without printing numbers
- E_T3_LingSim_D5: Text describes comparison without printing numbers

### Effect estimates in the exhibits that belong to no estimand

- text, p. 9: Baseline (Day 1) content similarity
- text, p. 10: Day 7 AUT novelty

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" (p. 3 ✓) |
| identification_strategy | "regression_discontinuity" (p. 4 ✓) |
| experimental_design | "within_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["other", "experimental_data"] [proposed: bibliometric_database] (p. 3 ✓) |
| period_start_year | 2021 (p. 4 ✓) |
| period_start_month | null |
| period_end_year | 2025 (p. 4 ✓) |
| period_end_month | null |
| sample_size | 17144 (p. 3 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| preregistration_id | "https://aspredicted.org/see_one.php ; Study 2, https://osf.io/h ea8r" (p. 3 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 6 ✓) |
| focus_topic | "other" [proposed: creativity] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper contains two studies: a large-scale natural experiment (Study 1) using RDD on academic publications, and an RCT (Study 2) tracking creativity tasks over a week." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Academic publishing" |
| task_label | "writing_editing" (p. 3 ✓) |
| soc_major_group | "19" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-ChatGPT" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "scholars from all 21 subject categories in the Web of Science" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 17144 (p. 3 ✓) |
| arm_description | "publications before 2023, without ChatGPT access" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-ChatGPT" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "scholars from all 21 subject categories in the Web of Science" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 17144 (p. 3 ✓) |
| arm_description | "publications in and after 2023, with ChatGPT access" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-3.5" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Alternative Uses Task (AUT)" |
| task_label | "thinking_creatively" (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "college students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 30 (p. 6 ✓) |
| arm_description | "completed all tasks without assistance" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "college students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 31 (p. 6 ✓) |
| arm_description | "had access to ChatGPT- 4 to assist with their creative tasks" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT- 4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Problem-solving tasks" |
| task_label | "thinking_creatively" (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "college students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 30 (p. 6 ✓) |
| arm_description | "completed all tasks without assistance" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "college students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 31 (p. 6 ✓) |
| arm_description | "had access to ChatGPT- 4 to assist with their creative tasks" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT- 4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 86 result row(s) (31 reference-arm rows, 58 marked main). Quotes found: 245/245.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | number of publications | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | number of publications | full sample |  | main | ✓ |  |  |  | 0.90 |  | < 0.001 | text |
| T1 | C |  | JCR Quartiles | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | JCR Quartiles | full sample |  | main | ✓ |  |  |  | 0.06 |  | < 0.05 | text |
| T1 | T1 | C | JCR Quartiles | full sample |  | supporting |  |  |  |  | 6 |  |  | text |
| T1 | C |  | linguistic style similarity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | linguistic style similarity | full sample |  | main | ✓ |  |  |  | 0.79 |  | < 0.001 | text |
| T1 | T1 | C | linguistic style similarity | full sample |  | supporting |  |  |  |  | 79 |  |  | text |
| T1 | C |  | content similarity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | content similarity | full sample |  | main | ✓ |  |  |  | 0.007 |  | < 0.01 | text |
| T1 | T1 | C | content similarity | full sample |  | supporting |  |  |  |  | 7 |  |  | text |
| T1 | C |  | number of publications | Technology |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | number of publications | Technology |  | main | ✓ |  |  |  | 1.18 | 0.08 |  | text |
| T1 | C |  | number of publications | Physical Sciences |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | number of publications | Physical Sciences |  | main | ✓ |  |  |  | 1.04 | 0.07 |  | text |
| T1 | T1 | C | number of publications | Physical Sciences |  | robustness |  |  | 10.37 |  |  |  | < .001 | text |
| T1 | T1 | C | number of publications | Physical Sciences |  | robustness |  |  | 10.37 |  | 0.42 |  | < .001 | text |
| T1 | C |  | number of publications | Life Sciences & Biomedicine |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | number of publications | Life Sciences & Biomedicine |  | main | ✓ |  |  |  | 0.86 | 0.07 |  | text |
| T1 | C |  | number of publications | Arts & Humanities |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | number of publications | Arts & Humanities |  | main | ✓ |  |  |  | 0.59 | 0.06 |  | text |
| T1 | C |  | number of publications | Social Sciences |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | number of publications | Social Sciences |  | main | ✓ |  |  |  | 0.39 | 0.03 |  | text |
| T1 | C |  | JCR Quartiles | Social Sciences |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | JCR Quartiles | Social Sciences |  | main | ✓ |  |  |  | 0.02 | 0.01 |  | text |
| T1 | C |  | JCR Quartiles | Technology |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | JCR Quartiles | Technology |  | main | ✓ |  |  |  | 0.03 | 0.02 |  | text |
| T1 | C |  | JCR Quartiles | Physical Sciences |  | reference |  |  | 1.81 |  |  |  |  | text |
| T1 | T1 | C | JCR Quartiles | Physical Sciences |  | robustness |  |  | 1.61 |  |  |  | < .001 | text |
| T1 | T1 | C | JCR Quartiles | Physical Sciences |  | robustness |  |  | 1.61 |  | 0.38 |  | < .001 | text |
| T1 | C |  | linguistic style similarity | Physical Sciences |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | linguistic style similarity | Physical Sciences |  | main | ✓ |  |  |  | 1.48 | 0.18 |  | text |
| T1 | C |  | linguistic style similarity | Arts & Humanities |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | linguistic style similarity | Arts & Humanities |  | main | ✓ |  |  |  | 1.25 | 0.17 |  | text |
| T1 | C |  | linguistic style similarity | Technology |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | linguistic style similarity | Technology |  | main | ✓ |  |  |  | -0.29 | 0.29 | 0.32 | text |
| T1 | T1 | C | linguistic style similarity | Physical Sciences |  | robustness |  |  | 24.19 |  |  |  | < .001 | text |
| T1 | T1 | C | linguistic style similarity | Physical Sciences |  | robustness |  |  | 24.19 |  | 0.19 |  | < .001 | text |
| T1 | C |  | content similarity | Physical Sciences |  | reference |  |  | 0.53 |  |  |  |  | text |
| T1 | T1 | C | content similarity | Physical Sciences |  | robustness |  |  | 0.534 |  |  |  | 0.01 | text |
| T1 | T1 | C | content similarity | Physical Sciences |  | robustness |  |  | 0.534 |  | 0.05 |  | 0.01 | text |
| T2 | C2 |  | novelty | full sample | Day 2 | reference | ✓ |  | 30.77 |  |  |  |  | text |
| T2 | T2 | C2 | novelty | full sample | Day 2 | main | ✓ |  | 41.55 |  |  |  | 0.093 | text |
| T2 | T2 | C2 | novelty | full sample | Day 2 | supporting |  |  | 41.55 |  | 0.57 |  | 0.093 | text |
| T2 | C2 |  | novelty | full sample | Day 6 | reference | ✓ |  | 14.84 |  |  |  |  | text |
| T2 | T2 | C2 | novelty | full sample | Day 6 | main | ✓ |  | 39.84 |  |  |  | < .001 | text |
| T2 | T2 | C2 | novelty | full sample | Day 6 | supporting |  |  | 39.84 |  | 1.22 |  | < .001 | text |
| T2 | C2 |  | usefulness | full sample | Day 2 | reference | ✓ |  | 19.22 |  |  |  |  | text |
| T2 | T2 | C2 | usefulness | full sample | Day 2 | main | ✓ |  | 30.58 |  |  |  | 0.005 | text |
| T2 | T2 | C2 | usefulness | full sample | Day 2 | supporting |  |  | 30.58 |  | 0.84 |  | 0.005 | text |
| T2 | C2 |  | usefulness | full sample | Day 6 | reference | ✓ |  | 28.67 |  |  |  |  | text |
| T2 | T2 | C2 | usefulness | full sample | Day 6 | main | ✓ |  | 51.87 |  |  |  | < .001 | text |
| T2 | T2 | C2 | usefulness | full sample | Day 6 | supporting |  |  | 51.87 |  | 1.01 |  | < .001 | text |
| T2 | C2 |  | flexibility | full sample | Day 3 | reference | ✓ |  | 4.58 |  |  |  |  | text |
| T2 | T2 | C2 | flexibility | full sample | Day 3 | main | ✓ |  | 6.24 |  |  |  | 0.041 | text |
| T2 | T2 | C2 | flexibility | full sample | Day 3 | supporting |  |  | 6.24 |  | 0.65 |  | 0.041 | text |
| T2 | C2 |  | flexibility | full sample | Day 6 | reference | ✓ |  | 5.6 |  |  |  |  | text |
| T2 | T2 | C2 | flexibility | full sample | Day 6 | main | ✓ |  | 8.71 |  |  |  | < .001 | text |
| T2 | T2 | C2 | flexibility | full sample | Day 6 | supporting |  |  | 8.71 |  | 0.83 |  | < .001 | text |
| T2 | C2 |  | content similarity | full sample | Day 2 | reference | ✓ |  | 0.48 |  |  |  |  | text |
| T2 | T2 | C2 | content similarity | full sample | Day 2 | main | ✓ |  | 0.5 |  |  |  | 0.01 | text |
| T2 | T2 | C2 | content similarity | full sample | Day 2 | supporting |  |  | 0.5 |  | 0.65 |  | 0.01 | text |
| T2 | C2 |  | content similarity | full sample | Day 6 | reference | ✓ |  | 0.5 |  |  |  |  | text |
| T2 | T2 | C2 | content similarity | full sample | Day 6 | main | ✓ |  | 0.56 |  |  |  | < .001 | text |
| T2 | T2 | C2 | content similarity | full sample | Day 6 | supporting |  |  | 0.56 |  | 1.24 |  | < .001 | text |
| T2 | C2 |  | linguistic style similarity | full sample | Day 2 | reference | ✓ |  | 0.16 |  |  |  |  | text |
| T2 | T2 | C2 | linguistic style similarity | full sample | Day 2 | main | ✓ |  | 1.77 |  |  |  | < .001 | text |
| T2 | T2 | C2 | linguistic style similarity | full sample | Day 2 | supporting |  |  | 1.77 |  | 1.48 |  | < .001 | text |
| T2 | C2 |  | linguistic style similarity | full sample | Day 6 | reference | ✓ |  | 0.16 |  |  |  |  | text |
| T2 | T2 | C2 | linguistic style similarity | full sample | Day 6 | main | ✓ |  | 2.55 |  |  |  | < .001 | text |
| T2 | T2 | C2 | linguistic style similarity | full sample | Day 6 | supporting |  |  | 2.55 |  | 1.95 |  | < .001 | text |
| T3 | C2 |  | linguistic style similarity | full sample | Day 2 | reference | ✓ |  | 55.82 |  |  |  |  | text |
| T3 | T2 | C2 | linguistic style similarity | full sample | Day 2 | main | ✓ |  | 215.3 |  |  |  | < .001 | text |
| T3 | T2 | C2 | linguistic style similarity | full sample | Day 2 | supporting |  |  | 215.3 |  | 2.01 |  | < .001 | text |
| T3 | C2 |  | linguistic style similarity | full sample | Day 6 | reference | ✓ |  | 63.57 |  |  |  |  | text |
| T3 | T2 | C2 | linguistic style similarity | full sample | Day 6 | main | ✓ |  | 209.0 |  |  |  | < .001 | text |
| T3 | T2 | C2 | linguistic style similarity | full sample | Day 6 | supporting |  |  | 209.0 |  | 1.97 |  | < .001 | text |
| T3 | C2 |  | content similarity | full sample | Day 2 | reference | ✓ |  | 0.76 |  |  |  |  | text |
| T3 | T2 | C2 | content similarity | full sample | Day 2 | main | ✓ |  | 0.79 |  |  |  | < .001 | text |
| T3 | T2 | C2 | content similarity | full sample | Day 2 | supporting |  |  | 0.79 |  | 1.90 |  | < .001 | text |
| T3 | C2 |  | content similarity | full sample | Day 5 | reference | ✓ |  | 0.55 |  |  |  |  | text |
| T3 | T2 | C2 | content similarity | full sample | Day 5 | main | ✓ |  | 0.72 |  |  |  | < .001 | text |
| T3 | T2 | C2 | content similarity | full sample | Day 5 | supporting |  |  | 0.72 |  | 2.73 |  | < .001 | text |
| T3 | C2 |  | creativity | full sample | Day 6 | reference | ✓ |  | 2.95 |  |  |  |  | text |
| T3 | T2 | C2 | creativity | full sample | Day 6 | main | ✓ |  | 3.76 |  |  |  |  | text |
| T3 | T2 | C2 | creativity | full sample | Day 6 | supporting |  |  | 3.76 |  | 1.29 |  |  | text |

### Checks: 6 failing, 22 warnings

- **fail** `tasks[1].results[18].stats:mean` number_not_in_quote: mean = 0.48 does not appear in its quote
- **fail** `tasks[1].results[19].stats:mean` number_not_in_quote: mean = 0.5 does not appear in its quote
- **fail** `tasks[1].results[20].stats:mean` number_not_in_quote: mean = 0.5 does not appear in its quote
- **fail** `tasks[1].results[20].effect:effect_value` number_not_in_quote: effect_value = 0.65 does not appear in its quote
- **fail** `tasks[0].results[37]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[0].results[40]` effect_outside_ci: effect_value lies outside its interval
- **warn** `tasks[1].results[19].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.01 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.04 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].p_value` p_ci_inconsistent: p = 0.093 but the interval [1.01, 20.55] excludes 0
- **warn** `estimands[E_T1_Qual_Physical]` no_main: 2 estimates, none marked main
- **warn** `estimands[E_T1_ConSim_Physical]` no_main: 2 estimates, none marked main
- **warn** `estimates[est_T1_Quant_Physical]` ci_se_inconsistent: (ci_high − ci_low)/(2·se) = 7.71
- **info** `estimates[est_T1_Quant_Full]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_Qual_Full]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_LingSim_Full]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_ConSim_Full]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_Quant_Tech]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_Quant_Physical]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_Quant_Life]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_Quant_Arts]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_Quant_Social]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_Qual_Social]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_Qual_Tech]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_LingSim_Physical]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_LingSim_Arts]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_LingSim_Tech]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 4 of 4; outcomes 15 of 15
- estimands: 79 in both runs, 0 only here, 0 only in r2
- estimates: 55 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 12/12, arms 45/48
- design cells over 0 runs and the primary: 67 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also () (1)
- `tasks[0].task_label`: 'writing_editing' by 2 of 3 readings; also None (1)
- `tasks[0].arms[0].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].ai_measure`: 'exposure' by 2 of 3 readings; also adoption (1)
