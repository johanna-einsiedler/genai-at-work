# Split extraction, a trial — Tracing AI Assistance and AI Agents in Survey Research (12a1cd676850)

Four passes run 2026-11-04 05:43 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 105,364 input and 13,486 output tokens, about $0.37. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Article summary and comprehension | Participants read a short article, wrote a summary in their own words, and answered a comprehension question. | CloudResearch Connect participants and browser-based AI agents | p. 10 ✓ “In the survey, respondents completed a short survey that included an open-ended task: they read a brief article and then wrote a short summary in their own words.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Baseline Control | Instructed not to use external AI tools. | CloudResearch Connect participants | 428 | p. 11 ✓ “respondents assigned to the blocked-AI control condition (n=428)” | p. 10 ✓ “In the control condition, respondents were instructed not to use external AI tools.” |
| T1 | T1 |  |  | AI assistance | Optional access to an embedded AI writing assistant. | CloudResearch Connect participants | 436 | p. 11 ✓ “respondents assigned to the standard AI-access condition (n=436)” | p. 10 ✓ “In the treatment condition, respondents were informed that an AI writing assistant was available and that its use was entirely optional.” |
| T2 | T1 |  |  | AI assistance + employer intent | Optional access to an embedded AI writing assistant, framed with long-term automation intent. | CloudResearch Connect participants | 416 | p. 11 ✓ “a long-term automation framing condition (n = 416)” | p. 11 ✓ “The broader experiment also included two additional treatment arms that varied the framing and perceived quality of the AI tool.” |
| T3 | T1 |  |  | AI assistance (low quality) | Optional access to a low-quality embedded AI writing assistant. | CloudResearch Connect participants | 438 | p. 11 ✓ “a low-quality AI condition (n = 438)” | p. 11 ✓ “The broader experiment also included two additional treatment arms that varied the framing and perceived quality of the AI tool.” |
| T4 | T1 |  |  | GPT AI agent | Autonomous completion by a scripted browser-based agent using gpt-4o-mini. | Browser-based AI agent | 406 | p. 19 ✓ “406 have valid generated summaries and enter the agent analyses” | p. 13 ✓ “we administered the same instrument to a scripted browser-based agent using gpt-4o-mini” |
| T5 | T1 |  |  | Qwen AI agent | Autonomous completion by a scripted browser-based agent using Qwen3 4B. | Browser-based AI agent | 553 | p. 45 ✓ “This leaves 553 substantive Qwen-agent responses” | p. 45 ✓ “To test whether the results depend on this particular model, we repeated the data collection using the open-weight Qwen3-4B-Instruct-2507-4bit model” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_cut | Cut detected | standardized | neutral | behaviour |  | other | worker | extracted from JavaScript keystroke logs | p. 11 ✓ “The behavioral data include paste attempts, keystrokes, deletions, revisions, and task timing.” |
| out_words | Words | standardized | neutral | performance | output_count | productivity_time | output | word count of the submitted summary | p. 13 ✓ “Figure 3: Standardized differences in summary-task outcomes between the human AI-only treatment and the human control group.” |
| out_paste | Paste detected | standardized | neutral | behaviour |  | other | worker | paste actions logged by custom JavaScript | p. 11 ✓ “The behavioral data include paste attempts, keystrokes, deletions, revisions, and task timing.” |
| out_sec_word | Seconds per word | standardized | down | performance | duration | productivity_time | worker | task time divided by final word count | p. 10 ✓ “Seconds per word is then computed from task time and final word count” |
| out_del_rate | Deletion rate | standardized | neutral | behaviour |  | other | worker | derived from the parsed keystroke log | p. 11 ✓ “The behavioral data include paste attempts, keystrokes, deletions, revisions, and task timing.” |
| out_key_char | Keystroke / char ratio | standardized | neutral | behaviour |  | other | worker | ratio of total key presses to final characters | p. 17 ✓ “Ratio of total key presses to final characters (keystrokes/characters), representing the extent of typing activity per retained character.” |
| out_sim_ai | Similarity to AI baseline | standardized | neutral | performance | other | other | output | cosine similarity of embeddings | p. 18 ✓ “Semantic similarity between the participant’s response and a topic-specific reference summary generated by gpt-4o-mini” |
| out_typos | Typos flag | standardized | down | performance | error_count | productivity_quality | output | LLM evaluator rating | p. 15 ✓ “Each participant summary is scored against the reference article on clarity and coherence, factual accuracy, use of own words, and typographical quality.” |
| out_ngram | N-gram novelty share | standardized | up | performance | other | productivity_quality | output | proportion of bigrams and trigrams not in article | p. 18 ✓ “Proportion of bigrams and trigrams in the participant’s response not present in the original article, capturing unique phrasing.” |
| out_ttr | Lexical TTR | standardized | up | performance | other | productivity_quality | output | type-token ratio | p. 18 ✓ “Vocabulary richness estimated via the type–token ratio (TTR)” |
| out_yule | Lexical Yule's K | standardized | down | performance | other | productivity_quality | output | Yule's K statistic | p. 18 ✓ “Vocabulary richness estimated via the type–token ratio (TTR) and Yule’s K statistic.” |
| out_creativity | Creativity index | standardized | up | performance | rating | productivity_quality | output | composite index of originality and novelty components | p. 15 ✓ “The index combines novelty relative to the AI benchmark, article faithfulness, title-summary alignment, lexical diversity, n-gram novelty, and peer originality” |
| out_peer_orig | Peer originality | standardized | up | performance | other | productivity_quality | output | embedding distance to peer centroid | p. 18 ✓ “Embedding distance between a participant’s summary and the centroid of all summaries written about the same article, indicating distinctiveness among peers.” |
| out_sim_article | Similarity to article | standardized | neutral | performance | other | other | output | cosine similarity of embeddings | p. 18 ✓ “Similarity between the participant’s response and the original article text, reflecting topical faithfulness.” |
| out_clarity | Clarity / coherence | standardized | up | performance | rating | productivity_quality | output | LLM evaluator rating | p. 15 ✓ “Each participant summary is scored against the reference article on clarity and coherence, factual accuracy, use of own words, and typographical quality.” |
| out_accuracy | Accuracy | standardized | up | performance | rating | productivity_quality | output | LLM evaluator rating | p. 15 ✓ “Each participant summary is scored against the reference article on clarity and coherence, factual accuracy, use of own words, and typographical quality.” |
| out_comp | Comprehension accuracy | percentage points | up | learning |  | productivity_quality | worker | post-task survey question | p. 10 ✓ “After completing the writing task, participants answered a comprehension question about the article.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_cut | T1 | T1 vs C | out_cut | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In task_1, arm_t1 versus arm_c on out_cut, for full sample. | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| est_t1_tot_cut | T1 | T1 vs C | out_cut | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In task_1, arm_t1 versus arm_c on out_cut, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_words | T1 | T1 vs C | out_words | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In task_1, arm_t1 versus arm_c on out_words, for full sample. | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| est_t1_tot_words | T1 | T1 vs C | out_words | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In task_1, arm_t1 versus arm_c on out_words, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_paste | T1 | T1 vs C | out_paste | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In task_1, arm_t1 versus arm_c on out_paste, for full sample. | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| est_t1_tot_paste | T1 | T1 vs C | out_paste | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In task_1, arm_t1 versus arm_c on out_paste, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_sec_word | T1 | T1 vs C | out_sec_word | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In task_1, arm_t1 versus arm_c on out_sec_word, for full sample. | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| est_t1_tot_sec_word | T1 | T1 vs C | out_sec_word | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In task_1, arm_t1 versus arm_c on out_sec_word, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_del_rate | T1 | T1 vs C | out_del_rate | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In task_1, arm_t1 versus arm_c on out_del_rate, for full sample. | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| est_t1_tot_del_rate | T1 | T1 vs C | out_del_rate | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In task_1, arm_t1 versus arm_c on out_del_rate, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_key_char | T1 | T1 vs C | out_key_char | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In task_1, arm_t1 versus arm_c on out_key_char, for full sample. | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| est_t1_tot_key_char | T1 | T1 vs C | out_key_char | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In task_1, arm_t1 versus arm_c on out_key_char, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_sim_ai | T1 | T1 vs C | out_sim_ai | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In task_1, arm_t1 versus arm_c on out_sim_ai, for full sample. | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| est_t1_tot_sim_ai | T1 | T1 vs C | out_sim_ai | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8, Figure A.30, Figure A.31 | In task_1, arm_t1 versus arm_c on out_sim_ai, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_typos | T1 | T1 vs C | out_typos | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In task_1, arm_t1 versus arm_c on out_typos, for full sample. | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| est_t1_tot_typos | T1 | T1 vs C | out_typos | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8, Figure A.30, Figure A.31 | In task_1, arm_t1 versus arm_c on out_typos, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_ngram | T1 | T1 vs C | out_ngram | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In task_1, arm_t1 versus arm_c on out_ngram, for full sample. | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| est_t1_tot_ngram | T1 | T1 vs C | out_ngram | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In task_1, arm_t1 versus arm_c on out_ngram, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_ttr | T1 | T1 vs C | out_ttr | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In task_1, arm_t1 versus arm_c on out_ttr, for full sample. | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| est_t1_tot_ttr | T1 | T1 vs C | out_ttr | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In task_1, arm_t1 versus arm_c on out_ttr, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_yule | T1 | T1 vs C | out_yule | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In task_1, arm_t1 versus arm_c on out_yule, for full sample. | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| est_t1_tot_yule | T1 | T1 vs C | out_yule | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In task_1, arm_t1 versus arm_c on out_yule, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_creativity | T1 | T1 vs C | out_creativity | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In task_1, arm_t1 versus arm_c on out_creativity, for full sample. | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| est_t1_tot_creativity | T1 | T1 vs C | out_creativity | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In task_1, arm_t1 versus arm_c on out_creativity, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_peer_orig | T1 | T1 vs C | out_peer_orig | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In task_1, arm_t1 versus arm_c on out_peer_orig, for full sample. | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| est_t1_tot_peer_orig | T1 | T1 vs C | out_peer_orig | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In task_1, arm_t1 versus arm_c on out_peer_orig, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_sim_article | T1 | T1 vs C | out_sim_article | full sample |  | ai_vs_no_ai | itt | Figure A.21, Figure A.22 | In task_1, arm_t1 versus arm_c on out_sim_article, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t1_itt_clarity | T1 | T1 vs C | out_clarity | full sample |  | ai_vs_no_ai | itt | Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In task_1, arm_t1 versus arm_c on out_clarity, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t1_tot_clarity | T1 | T1 vs C | out_clarity | full sample |  | ai_vs_no_ai | tot | Figure A.30, Figure A.31 | In task_1, arm_t1 versus arm_c on out_clarity, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t1_itt_accuracy | T1 | T1 vs C | out_accuracy | full sample |  | ai_vs_no_ai | itt | Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In task_1, arm_t1 versus arm_c on out_accuracy, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t1_tot_accuracy | T1 | T1 vs C | out_accuracy | full sample |  | ai_vs_no_ai | tot | Figure A.30, Figure A.31 | In task_1, arm_t1 versus arm_c on out_accuracy, for full sample. | p. 11 ✓ “Because access did not ensure use, we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| est_t2_itt_cut | T1 | T2 vs C | out_cut | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_cut, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_words | T1 | T2 vs C | out_words | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_words, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_paste | T1 | T2 vs C | out_paste | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_paste, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_sec_word | T1 | T2 vs C | out_sec_word | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_sec_word, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_del_rate | T1 | T2 vs C | out_del_rate | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_del_rate, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_key_char | T1 | T2 vs C | out_key_char | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_key_char, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_sim_ai | T1 | T2 vs C | out_sim_ai | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_sim_ai, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_typos | T1 | T2 vs C | out_typos | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_typos, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_ngram | T1 | T2 vs C | out_ngram | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_ngram, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_ttr | T1 | T2 vs C | out_ttr | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_ttr, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_yule | T1 | T2 vs C | out_yule | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_yule, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_creativity | T1 | T2 vs C | out_creativity | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_creativity, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_peer_orig | T1 | T2 vs C | out_peer_orig | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_peer_orig, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_sim_article | T1 | T2 vs C | out_sim_article | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_sim_article, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_clarity | T1 | T2 vs C | out_clarity | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_clarity, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t2_itt_accuracy | T1 | T2 vs C | out_accuracy | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t2 versus arm_c on out_accuracy, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_cut | T1 | T3 vs C | out_cut | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_cut, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_words | T1 | T3 vs C | out_words | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_words, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_paste | T1 | T3 vs C | out_paste | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_paste, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_sec_word | T1 | T3 vs C | out_sec_word | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_sec_word, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_del_rate | T1 | T3 vs C | out_del_rate | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_del_rate, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_key_char | T1 | T3 vs C | out_key_char | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_key_char, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_sim_ai | T1 | T3 vs C | out_sim_ai | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_sim_ai, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_typos | T1 | T3 vs C | out_typos | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_typos, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_ngram | T1 | T3 vs C | out_ngram | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_ngram, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_ttr | T1 | T3 vs C | out_ttr | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_ttr, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_yule | T1 | T3 vs C | out_yule | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_yule, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_creativity | T1 | T3 vs C | out_creativity | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_creativity, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_peer_orig | T1 | T3 vs C | out_peer_orig | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_peer_orig, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_sim_article | T1 | T3 vs C | out_sim_article | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_sim_article, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_clarity | T1 | T3 vs C | out_clarity | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_clarity, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t3_itt_accuracy | T1 | T3 vs C | out_accuracy | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In task_1, arm_t3 versus arm_c on out_accuracy, for full sample. | p. 31 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| est_t4_desc_cut | T1 | T4 vs C | out_cut | full sample |  | ai_vs_no_ai | not_applicable | Figure A.16, Table A.9, Figure A.34 | In task_1, arm_t4 versus arm_c on out_cut, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_words | T1 | T4 vs C | out_words | full sample |  | ai_vs_no_ai | not_applicable | Figure A.16, Table A.9, Figure A.34 | In task_1, arm_t4 versus arm_c on out_words, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_paste | T1 | T4 vs C | out_paste | full sample |  | ai_vs_no_ai | not_applicable | Figure A.16, Table A.9, Figure A.34 | In task_1, arm_t4 versus arm_c on out_paste, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_sec_word | T1 | T4 vs C | out_sec_word | full sample |  | ai_vs_no_ai | not_applicable | Figure A.16, Table A.9, Figure A.34 | In task_1, arm_t4 versus arm_c on out_sec_word, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_del_rate | T1 | T4 vs C | out_del_rate | full sample |  | ai_vs_no_ai | not_applicable | Figure A.16, Table A.9, Figure A.34 | In task_1, arm_t4 versus arm_c on out_del_rate, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_key_char | T1 | T4 vs C | out_key_char | full sample |  | ai_vs_no_ai | not_applicable | Figure A.16, Table A.9, Figure A.34 | In task_1, arm_t4 versus arm_c on out_key_char, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_sim_ai | T1 | T4 vs C | out_sim_ai | full sample |  | ai_vs_no_ai | not_applicable | Figure A.16, Table A.9, Figure A.30, Figure A.31, Figure A.34 | In task_1, arm_t4 versus arm_c on out_sim_ai, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_typos | T1 | T4 vs C | out_typos | full sample |  | ai_vs_no_ai | not_applicable | Figure A.16, Table A.9, Figure A.30, Figure A.31, Figure A.34 | In task_1, arm_t4 versus arm_c on out_typos, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_ngram | T1 | T4 vs C | out_ngram | full sample |  | ai_vs_no_ai | not_applicable | Figure A.16, Table A.9, Figure A.34 | In task_1, arm_t4 versus arm_c on out_ngram, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_ttr | T1 | T4 vs C | out_ttr | full sample |  | ai_vs_no_ai | not_applicable | Figure A.16, Table A.9, Figure A.34 | In task_1, arm_t4 versus arm_c on out_ttr, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_yule | T1 | T4 vs C | out_yule | full sample |  | ai_vs_no_ai | not_applicable | Figure A.16, Table A.9, Figure A.34 | In task_1, arm_t4 versus arm_c on out_yule, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_creativity | T1 | T4 vs C | out_creativity | full sample |  | ai_vs_no_ai | not_applicable | Figure A.16, Table A.9, Figure A.34 | In task_1, arm_t4 versus arm_c on out_creativity, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_peer_orig | T1 | T4 vs C | out_peer_orig | full sample |  | ai_vs_no_ai | not_applicable | Figure A.16, Table A.9, Figure A.34 | In task_1, arm_t4 versus arm_c on out_peer_orig, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_clarity | T1 | T4 vs C | out_clarity | full sample |  | ai_vs_no_ai | not_applicable | Figure A.30, Figure A.31 | In task_1, arm_t4 versus arm_c on out_clarity, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t4_desc_accuracy | T1 | T4 vs C | out_accuracy | full sample |  | ai_vs_no_ai | not_applicable | Figure A.30, Figure A.31 | In task_1, arm_t4 versus arm_c on out_accuracy, for full sample. | p. 19 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline” |
| est_t5_desc_cut | T1 | T5 vs C | out_cut | full sample |  | ai_vs_no_ai | not_applicable | Figure A.34 | In task_1, arm_t5 versus arm_c on out_cut, for full sample. | p. 45 ✓ “Figure A.34 shows that the GPT and Qwen estimates are generally similar in direction and magnitude.” |
| est_t5_desc_words | T1 | T5 vs C | out_words | full sample |  | ai_vs_no_ai | not_applicable | Figure A.34 | In task_1, arm_t5 versus arm_c on out_words, for full sample. | p. 45 ✓ “Figure A.34 shows that the GPT and Qwen estimates are generally similar in direction and magnitude.” |
| est_t5_desc_paste | T1 | T5 vs C | out_paste | full sample |  | ai_vs_no_ai | not_applicable | Figure A.34 | In task_1, arm_t5 versus arm_c on out_paste, for full sample. | p. 45 ✓ “Figure A.34 shows that the GPT and Qwen estimates are generally similar in direction and magnitude.” |
| est_t5_desc_sec_word | T1 | T5 vs C | out_sec_word | full sample |  | ai_vs_no_ai | not_applicable | Figure A.34 | In task_1, arm_t5 versus arm_c on out_sec_word, for full sample. | p. 45 ✓ “Figure A.34 shows that the GPT and Qwen estimates are generally similar in direction and magnitude.” |
| est_t5_desc_del_rate | T1 | T5 vs C | out_del_rate | full sample |  | ai_vs_no_ai | not_applicable | Figure A.34 | In task_1, arm_t5 versus arm_c on out_del_rate, for full sample. | p. 45 ✓ “Figure A.34 shows that the GPT and Qwen estimates are generally similar in direction and magnitude.” |
| est_t5_desc_key_char | T1 | T5 vs C | out_key_char | full sample |  | ai_vs_no_ai | not_applicable | Figure A.34 | In task_1, arm_t5 versus arm_c on out_key_char, for full sample. | p. 45 ✓ “Figure A.34 shows that the GPT and Qwen estimates are generally similar in direction and magnitude.” |
| est_t5_desc_sim_ai | T1 | T5 vs C | out_sim_ai | full sample |  | ai_vs_no_ai | not_applicable | Figure A.34 | In task_1, arm_t5 versus arm_c on out_sim_ai, for full sample. | p. 45 ✓ “Figure A.34 shows that the GPT and Qwen estimates are generally similar in direction and magnitude.” |
| est_t5_desc_typos | T1 | T5 vs C | out_typos | full sample |  | ai_vs_no_ai | not_applicable | Figure A.34 | In task_1, arm_t5 versus arm_c on out_typos, for full sample. | p. 45 ✓ “Figure A.34 shows that the GPT and Qwen estimates are generally similar in direction and magnitude.” |
| est_t5_desc_ngram | T1 | T5 vs C | out_ngram | full sample |  | ai_vs_no_ai | not_applicable | Figure A.34 | In task_1, arm_t5 versus arm_c on out_ngram, for full sample. | p. 45 ✓ “Figure A.34 shows that the GPT and Qwen estimates are generally similar in direction and magnitude.” |
| est_t5_desc_ttr | T1 | T5 vs C | out_ttr | full sample |  | ai_vs_no_ai | not_applicable | Figure A.34 | In task_1, arm_t5 versus arm_c on out_ttr, for full sample. | p. 45 ✓ “Figure A.34 shows that the GPT and Qwen estimates are generally similar in direction and magnitude.” |
| est_t5_desc_yule | T1 | T5 vs C | out_yule | full sample |  | ai_vs_no_ai | not_applicable | Figure A.34 | In task_1, arm_t5 versus arm_c on out_yule, for full sample. | p. 45 ✓ “Figure A.34 shows that the GPT and Qwen estimates are generally similar in direction and magnitude.” |
| est_t5_desc_creativity | T1 | T5 vs C | out_creativity | full sample |  | ai_vs_no_ai | not_applicable | Figure A.34 | In task_1, arm_t5 versus arm_c on out_creativity, for full sample. | p. 45 ✓ “Figure A.34 shows that the GPT and Qwen estimates are generally similar in direction and magnitude.” |
| est_t5_desc_peer_orig | T1 | T5 vs C | out_peer_orig | full sample |  | ai_vs_no_ai | not_applicable | Figure A.34 | In task_1, arm_t5 versus arm_c on out_peer_orig, for full sample. | p. 45 ✓ “Figure A.34 shows that the GPT and Qwen estimates are generally similar in direction and magnitude.” |
| est_t1_itt_comp | T1 | T1 vs C | out_comp | full sample |  | ai_vs_no_ai | itt | Figure A.23 | In task_1, arm_t1 versus arm_c on out_comp, for full sample. | p. 32 ✓ “Figure A.23: Comprehension accuracy across AI conditions relative to human control.” |
| est_t2_itt_comp | T1 | T2 vs C | out_comp | full sample |  | ai_vs_no_ai | itt | Figure A.23 | In task_1, arm_t2 versus arm_c on out_comp, for full sample. | p. 32 ✓ “Figure A.23: Comprehension accuracy across AI conditions relative to human control.” |
| est_t3_itt_comp | T1 | T3 vs C | out_comp | full sample |  | ai_vs_no_ai | itt | Figure A.23 | In task_1, arm_t3 versus arm_c on out_comp, for full sample. | p. 32 ✓ “Figure A.23: Comprehension accuracy across AI conditions relative to human control.” |
| est_t4_desc_comp | T1 | T4 vs C | out_comp | full sample |  | ai_vs_no_ai | not_applicable | Figure A.23 | In task_1, arm_t4 versus arm_c on out_comp, for full sample. | p. 32 ✓ “Figure A.23: Comprehension accuracy across AI conditions relative to human control.” |
| est_t1_itt_cut_highfam | T1 | T1 vs C | out_cut | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_cut, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_words_highfam | T1 | T1 vs C | out_words | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_words, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_paste_highfam | T1 | T1 vs C | out_paste | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_paste, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_sec_word_highfam | T1 | T1 vs C | out_sec_word | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_sec_word, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_del_rate_highfam | T1 | T1 vs C | out_del_rate | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_del_rate, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_key_char_highfam | T1 | T1 vs C | out_key_char | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_key_char, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_sim_ai_highfam | T1 | T1 vs C | out_sim_ai | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_sim_ai, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_typos_highfam | T1 | T1 vs C | out_typos | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_typos, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_ngram_highfam | T1 | T1 vs C | out_ngram | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_ngram, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_ttr_highfam | T1 | T1 vs C | out_ttr | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_ttr, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_yule_highfam | T1 | T1 vs C | out_yule | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_yule, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_creativity_highfam | T1 | T1 vs C | out_creativity | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_creativity, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_peer_orig_highfam | T1 | T1 vs C | out_peer_orig | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_peer_orig, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_cut_highfam | T1 | T1 vs C | out_cut | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_cut, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_words_highfam | T1 | T1 vs C | out_words | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_words, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_paste_highfam | T1 | T1 vs C | out_paste | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_paste, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_sec_word_highfam | T1 | T1 vs C | out_sec_word | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_sec_word, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_del_rate_highfam | T1 | T1 vs C | out_del_rate | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_del_rate, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_key_char_highfam | T1 | T1 vs C | out_key_char | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_key_char, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_sim_ai_highfam | T1 | T1 vs C | out_sim_ai | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_sim_ai, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_typos_highfam | T1 | T1 vs C | out_typos | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_typos, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_ngram_highfam | T1 | T1 vs C | out_ngram | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_ngram, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_ttr_highfam | T1 | T1 vs C | out_ttr | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_ttr, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_yule_highfam | T1 | T1 vs C | out_yule | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_yule, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_creativity_highfam | T1 | T1 vs C | out_creativity | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_creativity, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_peer_orig_highfam | T1 | T1 vs C | out_peer_orig | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_peer_orig, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_cut_lowfam | T1 | T1 vs C | out_cut | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_cut, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_words_lowfam | T1 | T1 vs C | out_words | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_words, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_paste_lowfam | T1 | T1 vs C | out_paste | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_paste, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_sec_word_lowfam | T1 | T1 vs C | out_sec_word | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_sec_word, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_del_rate_lowfam | T1 | T1 vs C | out_del_rate | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_del_rate, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_key_char_lowfam | T1 | T1 vs C | out_key_char | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_key_char, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_sim_ai_lowfam | T1 | T1 vs C | out_sim_ai | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_sim_ai, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_typos_lowfam | T1 | T1 vs C | out_typos | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_typos, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_ngram_lowfam | T1 | T1 vs C | out_ngram | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_ngram, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_ttr_lowfam | T1 | T1 vs C | out_ttr | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_ttr, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_yule_lowfam | T1 | T1 vs C | out_yule | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_yule, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_creativity_lowfam | T1 | T1 vs C | out_creativity | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_creativity, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_peer_orig_lowfam | T1 | T1 vs C | out_peer_orig | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_peer_orig, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_cut_lowfam | T1 | T1 vs C | out_cut | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_cut, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_words_lowfam | T1 | T1 vs C | out_words | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_words, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_paste_lowfam | T1 | T1 vs C | out_paste | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_paste, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_sec_word_lowfam | T1 | T1 vs C | out_sec_word | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_sec_word, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_del_rate_lowfam | T1 | T1 vs C | out_del_rate | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_del_rate, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_key_char_lowfam | T1 | T1 vs C | out_key_char | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_key_char, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_sim_ai_lowfam | T1 | T1 vs C | out_sim_ai | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_sim_ai, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_typos_lowfam | T1 | T1 vs C | out_typos | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_typos, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_ngram_lowfam | T1 | T1 vs C | out_ngram | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_ngram, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_ttr_lowfam | T1 | T1 vs C | out_ttr | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_ttr, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_yule_lowfam | T1 | T1 vs C | out_yule | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_yule, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_creativity_lowfam | T1 | T1 vs C | out_creativity | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_creativity, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_tot_peer_orig_lowfam | T1 | T1 vs C | out_peer_orig | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_peer_orig, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| est_t1_itt_cut_int | T1 | T1 vs C | out_cut | High vs Low prior AI familiarity |  | interaction | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_cut, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_itt_words_int | T1 | T1 vs C | out_words | High vs Low prior AI familiarity |  | interaction | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_words, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_itt_paste_int | T1 | T1 vs C | out_paste | High vs Low prior AI familiarity |  | interaction | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_paste, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_itt_sec_word_int | T1 | T1 vs C | out_sec_word | High vs Low prior AI familiarity |  | interaction | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_sec_word, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_itt_del_rate_int | T1 | T1 vs C | out_del_rate | High vs Low prior AI familiarity |  | interaction | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_del_rate, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_itt_key_char_int | T1 | T1 vs C | out_key_char | High vs Low prior AI familiarity |  | interaction | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_key_char, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_itt_sim_ai_int | T1 | T1 vs C | out_sim_ai | High vs Low prior AI familiarity |  | interaction | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_sim_ai, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_itt_typos_int | T1 | T1 vs C | out_typos | High vs Low prior AI familiarity |  | interaction | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_typos, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_itt_ngram_int | T1 | T1 vs C | out_ngram | High vs Low prior AI familiarity |  | interaction | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_ngram, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_itt_ttr_int | T1 | T1 vs C | out_ttr | High vs Low prior AI familiarity |  | interaction | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_ttr, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_itt_yule_int | T1 | T1 vs C | out_yule | High vs Low prior AI familiarity |  | interaction | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_yule, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_itt_creativity_int | T1 | T1 vs C | out_creativity | High vs Low prior AI familiarity |  | interaction | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_creativity, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_itt_peer_orig_int | T1 | T1 vs C | out_peer_orig | High vs Low prior AI familiarity |  | interaction | itt | Figure A.35 | In task_1, arm_t1 versus arm_c on out_peer_orig, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_tot_cut_int | T1 | T1 vs C | out_cut | High vs Low prior AI familiarity |  | interaction | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_cut, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_tot_words_int | T1 | T1 vs C | out_words | High vs Low prior AI familiarity |  | interaction | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_words, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_tot_paste_int | T1 | T1 vs C | out_paste | High vs Low prior AI familiarity |  | interaction | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_paste, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_tot_sec_word_int | T1 | T1 vs C | out_sec_word | High vs Low prior AI familiarity |  | interaction | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_sec_word, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_tot_del_rate_int | T1 | T1 vs C | out_del_rate | High vs Low prior AI familiarity |  | interaction | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_del_rate, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_tot_key_char_int | T1 | T1 vs C | out_key_char | High vs Low prior AI familiarity |  | interaction | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_key_char, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_tot_sim_ai_int | T1 | T1 vs C | out_sim_ai | High vs Low prior AI familiarity |  | interaction | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_sim_ai, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_tot_typos_int | T1 | T1 vs C | out_typos | High vs Low prior AI familiarity |  | interaction | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_typos, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_tot_ngram_int | T1 | T1 vs C | out_ngram | High vs Low prior AI familiarity |  | interaction | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_ngram, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_tot_ttr_int | T1 | T1 vs C | out_ttr | High vs Low prior AI familiarity |  | interaction | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_ttr, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_tot_yule_int | T1 | T1 vs C | out_yule | High vs Low prior AI familiarity |  | interaction | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_yule, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_tot_creativity_int | T1 | T1 vs C | out_creativity | High vs Low prior AI familiarity |  | interaction | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_creativity, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| est_t1_tot_peer_orig_int | T1 | T1 vs C | out_peer_orig | High vs Low prior AI familiarity |  | interaction | tot | Figure A.35 | In task_1, arm_t1 versus arm_c on out_peer_orig, interaction by prior AI familiarity. | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |

## b. The exhibits as printed

### Table 1 (p. 8) — Measure families in the framework

Cells found on the page: 0/0 (empty).

| Measure family | Illustrative measures | Authentication role |
|---|---|---|
| Behavior | Paste events, task time, seconds per word, keystrokes, extra keystrokes, deletions, keystroke-to-character ratio | Captures how the response was produced and whether it appears to have been drafted in the survey box. |
| Evaluation | Quality index, clarity/coherence, accuracy, typo indicators | Captures apparent response quality as supplementary evidence. |
| AI signature | Similarity to benchmark AI answer, title similarity to benchmark AI answer, novelty relative to AI benchmark | Measures proximity to prompt-specific AI output. |
| Creativity and originality | Peer originality, peer distance, creativity index, lexical diversity, n-gram novelty | Captures how distinctive the response remains relative to peers. |

### Table A.1 (p. 26) — Attrition and sample construction by randomized assignment arm

Cells found on the page: 25/25 (table_cells).

| Assignment arm | Assigned | Submitted text | Task attrition: no text | Text submitted; final incomplete | Final analysis |
|---|---|---|---|---|---|
| Control | 499 | 435 (87.2%) | 64 (12.8%) | 7 (1.4%) | 428 (85.8%) |
| AI assistance | 500 | 452 (90.4%) | 48 (9.6%) | 16 (3.2%) | 436 (87.2%) |
| AI assistance + employer intent | 500 | 430 (86.0%) | 70 (14.0%) | 14 (2.8%) | 416 (83.2%) |
| AI assistance (low quality) | 501 | 450 (89.8%) | 51 (10.2%) | 12 (2.4%) | 438 (87.4%) |
| Total | 2,000 | 1,767 (88.3%) | 233 (11.7%) | 49 (2.5%) | 1,718 (85.9%) |

*Notes:* Percentages use the number assigned to each experimental arm as the denominator. Task attrition indicates that the respondent was assigned to a condition but did not submit a written response. "Text submitted; final incomplete" identifies respondents who submitted text but did not complete the remainder of the survey. The final-analysis column contains respondents who both submitted text and completed the survey.

### Table A.2 (p. 27) — Tests of differential attrition

Cells found on the page: 21/21 (table_cells).

| Stage | Control retention | AI-assistance retention | Difference | 95% CI | Four-arm test | Omnibus p | Fisher p |
|---|---|---|---|---|---|---|---|
| Submitted written response | 87.2% | 90.4% | +3.2 pp | [-0.7, 7.1] | χ2(3) = 6.45 | .092 | .110 |
| Final survey completion | 85.8% | 87.2% | +1.4 pp | [-2.8, 5.7] | χ2(3) = 4.68 | .197 | .519 |
| Final completion among text submitters | 98.4% | 96.5% | -1.9 pp | [-4.0, 0.1] | χ2(3) = 3.56 | .313 | .090 |

*Notes:* Retention differences compare standard AI assistance with Control and are expressed in percentage points; positive estimates indicate higher retention under AI assistance. The four-arm columns report Pearson chi-squared tests comparing all randomized conditions. Fisher p-values test the standard AI-assistance-versus-Control comparison. The first two outcomes use all assigned respondents as the denominator. The third is conditional on having submitted a written response.

### Table A.3 (p. 27) — Pairwise retention comparisons with the control group

Cells found on the page: 36/36 (table_cells).

| Stage | Comparison | Retention difference | 95% CI | Fisher p | Holm-adjusted p |
|---|---|---|---|---|---|
| Submitted written response | AI assistance - Control | +3.2 pp | [-0.7, 7.1] | .110 | .329 |
| Submitted written response | AI assistance + employer intent - Control | -1.2 pp | [-5.4, 3.1] | .643 | .643 |
| Submitted written response | AI assistance (low quality) - Control | +2.6 pp | [-1.3, 6.6] | .199 | .397 |
| Final survey completion | AI assistance - Control | +1.4 pp | [-2.8, 5.7] | .519 | .918 |
| Final survey completion | AI assistance + employer intent - Control | -2.6 pp | [-7.1, 1.9] | .294 | .883 |
| Final survey completion | AI assistance (low quality) - Control | +1.7 pp | [-2.6, 5.9] | .459 | .918 |
| Final completion among text submitters | AI assistance - Control | -1.9 pp | [-4.0, 0.1] | .090 | .271 |
| Final completion among text submitters | AI assistance + employer intent - Control | -1.6 pp | [-3.7, 0.4] | .127 | .271 |
| Final completion among text submitters | AI assistance (low quality) - Control | -1.1 pp | [-3.0, 0.8] | .355 | .355 |

*Notes:* Entries are percentage-point differences in retention relative to Control. Positive values indicate higher retention than in Control. Unadjusted p-values are from Fisher exact tests. Holm-adjusted p-values correct for the three treatment-versus-Control comparisons separately within each retention outcome. Final completion among text submitters is conditional on submitting a written response.

### Table A.4 (p. 28) — Subgroup heterogeneity in retention under AI assistance

Cells found on the page: 60/60 (table_cells).

| Stage | Subgroup | Control retention | AI-assistance retention | AI - Control | 95% CI | Heterogeneity p | Holm-adjusted p |
|---|---|---|---|---|---|---|---|
| Submitted written response | Female | 88.4% | 88.6% | +0.2 pp | [-5.1, 5.5] | .088 | .530 |
| Submitted written response | Age 46 or older | 85.4% | 91.2% | +5.8 pp | [-0.3, 11.9] | .267 | 1.000 |
| Submitted written response | No bachelor's degree | 85.5% | 88.2% | +2.7 pp | [-3.7, 9.1] | .771 | 1.000 |
| Submitted written response | Non-White | 88.1% | 90.6% | +2.6 pp | [-4.0, 9.2] | .802 | 1.000 |
| Submitted written response | Hispanic/Latino | 93.5% | 97.3% | +3.8 pp | [-5.0, 12.7] | .920 | 1.000 |
| Submitted written response | Not currently working | 87.8% | 88.3% | +0.5 pp | [-7.3, 8.3] | .427 | 1.000 |
| Final survey completion | Female | 86.5% | 85.4% | -1.2 pp | [-7.0, 4.6] | .172 | 1.000 |
| Final survey completion | Age 46 or older | 83.4% | 86.3% | +2.9 pp | [-3.9, 9.7] | .583 | 1.000 |
| Final survey completion | No bachelor's degree | 83.6% | 85.2% | +1.6 pp | [-5.3, 8.4] | .996 | 1.000 |
| Final survey completion | Non-White | 86.9% | 87.5% | +0.6 pp | [-6.6, 7.7] | .766 | 1.000 |
| Final survey completion | Hispanic/Latino | 91.3% | 94.6% | +3.3 pp | [-7.7, 14.2] | .754 | 1.000 |
| Final survey completion | Not currently working | 86.5% | 85.8% | -0.7 pp | [-9.0, 7.7] | .570 | 1.000 |

*Notes:* The analysis is limited to the preregistered comparison between Control and standard AI assistance. The displayed retention rates apply to respondents belonging to the indicated subgroup. The AI-minus-Control column reports the subgroup-specific retention difference. Heterogeneity p-values test the interaction between AI assignment and subgroup membership in a linear-probability model with HC1 robust standard errors; they therefore test whether the treatment effect differs between the indicated subgroup and its complement. Holm adjustments are applied separately to the task-submission and final-completion families.

### Table A.5 (p. 28) — Use of the study-provided AI assistant by randomized assignment arm

Cells found on the page: 15/15 (table_cells).

| Assignment arm | N | Chat users | Use rate | Mean messages (users) |
|---|---|---|---|---|
| Control | 428 | 0 | 0.0% | NA |
| AI assistance | 436 | 294 | 67.4% | 2.60 |
| AI assistance (low quality) | 438 | 284 | 64.8% | 2.76 |
| AI assistance + employer intent | 416 | 269 | 64.7% | 2.45 |

*Notes:* "Chat users" are respondents who submitted at least one nonempty message to the study-provided chatbot. The use rate is the proportion of respondents in each assignment arm who did so. Mean messages are calculated among chatbot users only. Control respondents did not have access to the study-provided chatbot; the table does not capture possible use of external AI tools.

### Table A.6 (p. 53) — False-positive and false-negative rates across classifier thresholds

Cells found on the page: 24/24 (table_cells).

| Comparison | Threshold 0.45 FPR | Threshold 0.45 FNR | Threshold 0.55 FPR | Threshold 0.55 FNR | Threshold 0.60 FPR | Threshold 0.60 FNR | Threshold 0.90 FPR | Threshold 0.90 FNR |
|---|---|---|---|---|---|---|---|---|
| AI Usage vs Control | 0.047 | 0.190 | 0.035 | 0.231 | 0.026 | 0.259 | 0.000 | 0.595 |
| AI Assistance vs Control | 0.126 | 0.335 | 0.049 | 0.374 | 0.042 | 0.388 | 0.005 | 0.562 |
| AI Agent or AI Assistance vs Control | 0.058 | 0.192 | 0.037 | 0.201 | 0.033 | 0.204 | 0.005 | 0.305 |

*Notes:* Each comparison uses OOF scores from its own best-performing classifier. A response is classified as positive when its score is greater than or equal to the stated threshold. FPR is the number of Baseline Control responses classified as positive divided by the total number of Baseline Control responses. FNR is the number of positive-class responses classified as Control divided by the total number of positive-class responses. The positive class is defined separately for each row as indicated by the comparison label.

### Table A.7 (p. 53) — Summary-only coefficient regressions: AI assistance (AI_only) vs Control (refers to Figure 3)

Cells found on the page: 60/60 (table_cells).

| Dependent variable | Key/char | Delete rate | Paste | Words | Sec./word | Cut | AI sim. | Typos | Peer orig. | Creativ. index | Yule's K | TTR | N-gram nov. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI assistance | -1.037*** | -0.788*** | 0.805*** | 0.403*** | -0.200*** | -0.056 | 0.383*** | -0.515*** | -0.161** | -0.357*** | -0.278*** | 0.137** | -0.329*** |
| AI assistance (SE) | (0.058) | (0.063) | (0.062) | (0.066) | (0.070) | (0.069) | (0.065) | (0.066) | (0.068) | (0.066) | (0.065) | (0.066) | (0.066) |
| Topic: Dreams | -0.074 | -0.107 | 0.073 | 0.236* | -0.046 | 0.110 | -0.141 | -0.059 | 0.007 | -0.262** | 0.010 | -0.060 | -0.312** |
| Topic: Dreams (SE) | (0.107) | (0.112) | (0.120) | (0.122) | (0.170) | (0.107) | (0.120) | (0.123) | (0.127) | (0.121) | (0.110) | (0.115) | (0.150) |
| Topic: Kindness | -0.016 | -0.044 | 0.018 | 0.170 | -0.089 | 0.000 | -0.319*** | 0.039 | 0.070 | -0.008 | 0.464*** | -0.479*** | 0.291** |
| Topic: Kindness (SE) | (0.103) | (0.114) | (0.114) | (0.136) | (0.156) | (0.004) | (0.118) | (0.123) | (0.136) | (0.126) | (0.142) | (0.132) | (0.133) |
| Topic: Music | 0.127 | 0.125 | -0.068 | -0.097 | -0.070 | 0.006 | -0.237* | 0.258** | 0.201 | 0.374*** | -0.304*** | 0.329** | 0.116 |
| Topic: Music (SE) | (0.109) | (0.120) | (0.113) | (0.122) | (0.179) | (0.008) | (0.144) | (0.128) | (0.162) | (0.140) | (0.118) | (0.129) | (0.129) |
| Topic: Sleep | 0.047 | -0.010 | 0.109 | 0.050 | 0.038 | 0.004 | 0.053 | 0.075 | 0.014 | 0.128 | -0.300*** | 0.261** | 0.005 |
| Topic: Sleep (SE) | (0.104) | (0.115) | (0.115) | (0.115) | (0.172) | (0.006) | (0.098) | (0.125) | (0.117) | (0.112) | (0.089) | (0.121) | (0.145) |
| Topic: Smelling | 0.087 | 0.053 | -0.030 | -0.022 | -0.218 | 0.106 | -0.388*** | -0.043 | 0.144 | 0.284** | -0.042 | 0.122 | 0.510*** |
| Topic: Smelling (SE) | (0.104) | (0.117) | (0.111) | (0.119) | (0.156) | (0.106) | (0.107) | (0.126) | (0.127) | (0.119) | (0.104) | (0.124) | (0.121) |
| Topic: Sugar | 0.105 | 0.099 | 0.103 | 0.074 | 0.060 | 0.358** | -0.397*** | 0.100 | 0.108 | 0.207 | 0.304*** | -0.189 | 0.340*** |
| Topic: Sugar (SE) | (0.113) | (0.123) | (0.112) | (0.124) | (0.163) | (0.176) | (0.127) | (0.121) | (0.143) | (0.130) | (0.109) | (0.126) | (0.122) |
| Constant | 0.483*** | 0.380*** | -0.437*** | -0.263*** | 0.144 | -0.058* | 0.013 | 0.205** | 0.004 | 0.075 | 0.115 | -0.060 | 0.027 |
| Constant (SE) | (0.075) | (0.091) | (0.075) | (0.088) | (0.131) | (0.032) | (0.079) | (0.095) | (0.097) | (0.087) | (0.076) | (0.094) | (0.099) |
| N | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 |
| Positive class N | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 |
| Control N | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 |
| R2 | 0.274 | 0.161 | 0.166 | 0.052 | 0.017 | 0.017 | 0.067 | 0.075 | 0.011 | 0.070 | 0.096 | 0.074 | 0.092 |
| Adj. R2 | 0.268 | 0.154 | 0.160 | 0.044 | 0.009 | 0.009 | 0.059 | 0.067 | 0.003 | 0.063 | 0.089 | 0.067 | 0.085 |
| Topic FE | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

*Notes:* Standard errors in parentheses; HC1 robust SEs. All regressions include topic fixed effects, standardized outcomes, and omit the Coloring topic. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A.8 (p. 54) — Effects of actual AI use on summary-task outcomes: 2SLS CACE estimates (refers to Figure 3)

Cells found on the page: 60/60 (table_cells).

| Dependent variable | Key/char | Delete rate | Paste | Words | Sec./word | Cut | AI sim. | Typos | Peer orig. | Creativ. index | Yule's K | TTR | N-gram nov. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Actual AI use (2SLS CACE) | -1.539*** | -1.169*** | 1.194*** | 0.598*** | -0.297*** | -0.083 | 0.568*** | -0.765*** | -0.240** | -0.530*** | -0.413*** | 0.204** | -0.488*** |
| Actual AI use (2SLS CACE) (SE) | (0.083) | (0.093) | (0.093) | (0.098) | (0.104) | (0.103) | (0.096) | (0.097) | (0.101) | (0.097) | (0.096) | (0.097) | (0.096) |
| Topic: Dreams | 0.064 | -0.002 | -0.035 | 0.182 | -0.019 | 0.117 | -0.192 | 0.010 | 0.029 | -0.214* | 0.047 | -0.079 | -0.268* |
| Topic: Dreams (SE) | (0.109) | (0.116) | (0.126) | (0.120) | (0.177) | (0.112) | (0.121) | (0.124) | (0.130) | (0.123) | (0.109) | (0.117) | (0.149) |
| Topic: Kindness | 0.031 | -0.008 | -0.019 | 0.152 | -0.080 | 0.003 | -0.337*** | 0.062 | 0.078 | 0.008 | 0.476*** | -0.485*** | 0.306** |
| Topic: Kindness (SE) | (0.095) | (0.110) | (0.116) | (0.136) | (0.159) | (0.006) | (0.119) | (0.123) | (0.138) | (0.127) | (0.137) | (0.131) | (0.131) |
| Topic: Music | 0.081 | 0.090 | -0.031 | -0.079 | -0.079 | 0.003 | -0.220 | 0.235* | 0.194 | 0.358** | -0.317*** | 0.335*** | 0.101 |
| Topic: Music (SE) | (0.111) | (0.122) | (0.120) | (0.123) | (0.179) | (0.006) | (0.146) | (0.126) | (0.163) | (0.141) | (0.116) | (0.128) | (0.128) |
| Topic: Sleep | 0.109 | 0.037 | 0.060 | 0.026 | 0.051 | 0.007 | 0.030 | 0.106 | 0.024 | 0.149 | -0.284*** | 0.253** | 0.025 |
| Topic: Sleep (SE) | (0.102) | (0.115) | (0.115) | (0.112) | (0.175) | (0.010) | (0.097) | (0.124) | (0.119) | (0.112) | (0.088) | (0.122) | (0.142) |
| Topic: Smelling | 0.188* | 0.129 | -0.109 | -0.061 | -0.199 | 0.112 | -0.425*** | 0.007 | 0.160 | 0.319*** | -0.015 | 0.108 | 0.542*** |
| Topic: Smelling (SE) | (0.102) | (0.116) | (0.115) | (0.119) | (0.161) | (0.109) | (0.108) | (0.127) | (0.128) | (0.119) | (0.104) | (0.125) | (0.120) |
| Topic: Sugar | 0.174 | 0.152 | 0.049 | 0.047 | 0.074 | 0.362** | -0.423*** | 0.134 | 0.119 | 0.231* | 0.322*** | -0.198 | 0.362*** |
| Topic: Sugar (SE) | (0.114) | (0.123) | (0.116) | (0.123) | (0.167) | (0.176) | (0.128) | (0.121) | (0.144) | (0.130) | (0.109) | (0.127) | (0.120) |
| Constant | 0.431*** | 0.340*** | -0.397*** | -0.243*** | 0.134 | -0.061** | 0.032 | 0.179* | -0.004 | 0.057 | 0.101 | -0.054 | 0.010 |
| Constant (SE) | (0.075) | (0.090) | (0.079) | (0.087) | (0.133) | (0.028) | (0.080) | (0.094) | (0.098) | (0.087) | (0.074) | (0.093) | (0.097) |
| N | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 |
| AI-assigned N | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 |
| Control N | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 |
| Actual AI users N | 294 | 294 | 294 | 294 | 294 | 294 | 294 | 294 | 294 | 294 | 294 | 294 | 294 |
| Excluded-instrument F (HC1) | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 |
| First-stage partial R2 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 |
| Topic FE | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

*Notes:* Each column reports a separate, exactly identified 2SLS regression. Actual AI use equals one when a respondent submitted at least one nonempty message to the provided chatbot. Random assignment to the AI-only treatment is used as an instrument for actual use. Outcomes are standardized within the pooled AI-only and control sample. All specifications include article-topic fixed effects and omit the Coloring topic. HC1 robust standard errors are reported in parentheses. Among the 436 final-analysis respondents assigned AI access, 294 (67.4%) used the chatbot; no control respondent had recorded use. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A.9 (p. 55) — Summary-only coefficient regressions: AI assistance and AI agent vs Baseline Control (refers to Figure A.16)

Cells found on the page: 60/60 (table_cells).

**Panel Panel A. AI assistance vs Baseline Control**

**Panel A. AI assistance vs Baseline Control**
| Dependent variable | Sec./word | Words | Delete rate | Key/char | Paste | Cut | AI sim. | Typos | TTR | Yule's K | N-gram nov. | Peer orig. | Creativ. index |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI assistance | -0.200*** | 0.403*** | -0.788*** | -1.037*** | 0.805*** | -0.056 | 0.383*** | -0.515*** | 0.137** | -0.278*** | -0.329*** | -0.213*** | -0.381*** |
| AI assistance (SE) | (0.070) | (0.066) | (0.063) | (0.058) | (0.062) | (0.069) | (0.065) | (0.066) | (0.066) | (0.065) | (0.066) | (0.068) | (0.066) |
| Topic: Dreams | -0.046 | 0.236* | -0.107 | -0.074 | 0.073 | 0.110 | -0.141 | -0.059 | -0.060 | 0.010 | -0.312** | -0.024 | -0.304** |
| Topic: Dreams (SE) | (0.170) | (0.122) | (0.112) | (0.107) | (0.120) | (0.107) | (0.120) | (0.123) | (0.115) | (0.110) | (0.150) | (0.127) | (0.123) |
| Topic: Kindness | -0.089 | 0.170 | -0.044 | -0.016 | 0.018 | 0.000 | -0.319*** | 0.039 | -0.479*** | 0.464*** | 0.291** | 0.068 | -0.034 |
| Topic: Kindness (SE) | (0.156) | (0.136) | (0.114) | (0.103) | (0.114) | (0.004) | (0.118) | (0.123) | (0.132) | (0.142) | (0.133) | (0.136) | (0.124) |
| Topic: Music | -0.070 | -0.097 | 0.125 | 0.127 | -0.068 | 0.006 | -0.237* | 0.258** | 0.329** | -0.304*** | 0.116 | 0.154 | 0.328** |
| Topic: Music (SE) | (0.179) | (0.122) | (0.120) | (0.109) | (0.113) | (0.008) | (0.144) | (0.128) | (0.129) | (0.118) | (0.129) | (0.162) | (0.140) |
| Topic: Sleep | 0.038 | 0.050 | -0.010 | 0.047 | 0.109 | 0.004 | 0.053 | 0.075 | 0.261** | -0.300*** | 0.005 | 0.010 | 0.121 |
| Topic: Sleep (SE) | (0.172) | (0.115) | (0.115) | (0.104) | (0.115) | (0.006) | (0.098) | (0.125) | (0.121) | (0.089) | (0.145) | (0.117) | (0.113) |
| Topic: Smelling | -0.218 | -0.022 | 0.053 | 0.087 | -0.030 | 0.106 | -0.388*** | -0.043 | 0.122 | -0.042 | 0.510*** | 0.135 | 0.252** |
| Topic: Smelling (SE) | (0.156) | (0.119) | (0.117) | (0.104) | (0.111) | (0.106) | (0.107) | (0.126) | (0.124) | (0.104) | (0.121) | (0.126) | (0.118) |
| Topic: Sugar | 0.060 | 0.074 | 0.099 | 0.105 | 0.103 | 0.358** | -0.397*** | 0.100 | -0.189 | 0.304*** | 0.340*** | 0.147 | 0.215* |
| Topic: Sugar (SE) | (0.163) | (0.124) | (0.123) | (0.113) | (0.112) | (0.176) | (0.127) | (0.121) | (0.126) | (0.109) | (0.122) | (0.141) | (0.128) |
| Constant | 0.144 | -0.263*** | 0.380*** | 0.483*** | -0.437*** | -0.058* | 0.013 | 0.205** | -0.060 | 0.115 | 0.027 | 0.036 | 0.107 |
| Constant (SE) | (0.131) | (0.088) | (0.091) | (0.075) | (0.075) | (0.032) | (0.079) | (0.095) | (0.094) | (0.076) | (0.099) | (0.097) | (0.087) |
| N | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 | 864 |
| Positive class N | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 | 436 |
| Control N | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 |
| R2 | 0.017 | 0.052 | 0.161 | 0.274 | 0.166 | 0.017 | 0.067 | 0.075 | 0.074 | 0.096 | 0.092 | 0.016 | 0.076 |
| Adj. R2 | 0.009 | 0.044 | 0.154 | 0.268 | 0.160 | 0.009 | 0.059 | 0.067 | 0.067 | 0.089 | 0.085 | 0.008 | 0.068 |
| Topic FE | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

**Panel Panel B. AI agent vs Baseline Control**

**Panel B. AI agent vs Baseline Control**
| Dependent variable | Sec./word | Words | Delete rate | Key/char | Paste | Cut | AI sim. | Typos | TTR | Yule's K | N-gram nov. | Peer orig. | Creativ. index |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI agent | -1.357*** | 0.792*** | -1.481*** | -1.849*** | -0.321*** | -0.137** | 1.552*** | -1.153*** | 0.456*** | -0.835*** | -1.075*** | -1.464*** | -1.508*** |
| AI agent (SE) | (0.050) | (0.062) | (0.045) | (0.026) | (0.067) | (0.069) | (0.040) | (0.055) | (0.063) | (0.058) | (0.053) | (0.046) | (0.041) |
| Topic: Dreams | 0.132 | 0.038 | -0.124 | -0.076 | 0.091 | 0.141 | 0.090 | 0.004 | -0.092 | 0.189** | -0.464*** | 0.158** | -0.721*** |
| Topic: Dreams (SE) | (0.105) | (0.100) | (0.087) | (0.049) | (0.120) | (0.135) | (0.070) | (0.104) | (0.110) | (0.091) | (0.107) | (0.067) | (0.075) |
| Topic: Kindness | -0.021 | 0.160 | -0.136 | -0.090* | 0.226 | -0.001 | -0.156** | 0.062 | -0.601*** | 0.522*** | 0.369*** | 0.077 | -0.308*** |
| Topic: Kindness (SE) | (0.069) | (0.133) | (0.084) | (0.047) | (0.138) | (0.009) | (0.075) | (0.103) | (0.126) | (0.115) | (0.090) | (0.089) | (0.078) |
| Topic: Music | -0.102 | -0.060 | -0.008 | -0.025 | 0.019 | -0.002 | 0.051 | 0.112 | 0.249** | -0.189* | 0.162 | 0.018 | 0.045 |
| Topic: Music (SE) | (0.071) | (0.108) | (0.098) | (0.053) | (0.110) | (0.009) | (0.084) | (0.110) | (0.113) | (0.106) | (0.111) | (0.092) | (0.083) |
| Topic: Sleep | 0.099 | -0.171* | -0.088 | -0.061 | 0.062 | 0.000 | 0.214*** | 0.045 | 0.064 | 0.094 | -0.100 | 0.094 | -0.228*** |
| Topic: Sleep (SE) | (0.107) | (0.097) | (0.091) | (0.050) | (0.114) | (0.009) | (0.061) | (0.105) | (0.113) | (0.090) | (0.092) | (0.074) | (0.075) |
| Topic: Smelling | -0.117 | -0.082 | -0.030 | -0.010 | -0.047 | 0.125 | -0.339*** | -0.014 | -0.108 | 0.235** | 0.573*** | 0.233*** | 0.030 |
| Topic: Smelling (SE) | (0.072) | (0.105) | (0.092) | (0.048) | (0.089) | (0.125) | (0.072) | (0.106) | (0.118) | (0.100) | (0.095) | (0.089) | (0.079) |
| Topic: Sugar | 0.122 | -0.070 | -0.040 | -0.036 | 0.088 | 0.218 | -0.415*** | 0.157 | -0.440*** | 0.762*** | 0.515*** | 0.100 | -0.002 |
| Topic: Sugar (SE) | (0.087) | (0.099) | (0.092) | (0.054) | (0.115) | (0.154) | (0.072) | (0.102) | (0.117) | (0.106) | (0.091) | (0.082) | (0.076) |
| Constant | 0.642*** | -0.363*** | 0.782*** | 0.943*** | 0.090 | -0.003 | -0.666*** | 0.508*** | -0.069 | 0.156** | 0.359*** | 0.616*** | 0.900*** |
| Constant (SE) | (0.062) | (0.081) | (0.079) | (0.044) | (0.085) | (0.034) | (0.054) | (0.087) | (0.093) | (0.075) | (0.074) | (0.062) | (0.062) |
| N | 834 | 834 | 834 | 834 | 834 | 834 | 834 | 834 | 834 | 834 | 834 | 834 | 834 |
| Positive class N | 406 | 406 | 406 | 406 | 406 | 406 | 406 | 406 | 406 | 406 | 406 | 406 | 406 |
| Control N | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 | 428 |
| R2 | 0.466 | 0.167 | 0.553 | 0.857 | 0.033 | 0.012 | 0.655 | 0.337 | 0.129 | 0.266 | 0.417 | 0.540 | 0.646 |
| Adj. R2 | 0.462 | 0.160 | 0.549 | 0.856 | 0.024 | 0.004 | 0.652 | 0.332 | 0.121 | 0.260 | 0.412 | 0.536 | 0.643 |
| Topic FE | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

*Notes:* Standard errors in parentheses; HC1 robust SEs. All regressions include topic fixed effects, standardized outcomes, and omit the Coloring topic. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A.10 (p. 63) — Standalone predictive power of indicators across AI-use classifiers

Cells found on the page: 60/60 (table_cells).

| Indicator | AI only ROC-AUC | AI only Avg. prec. | AI only Recall | AI only F1 | Any AI ROC-AUC | Any AI Avg. prec. | Any AI Recall | Any AI F1 | AI assistance or Agent ROC-AUC | AI assistance or Agent Avg. prec. | AI assistance or Agent Recall | AI assistance or Agent F1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Seconds per word | 0.617 | 0.664 | 0.683 | 0.601 | 0.593 | 0.839 | 0.672 | 0.714 | 0.805 | 0.915 | 0.755 | 0.782 |
| Words | 0.640 | 0.604 | 0.651 | 0.645 | 0.597 | 0.801 | 0.568 | 0.668 | 0.703 | 0.750 | 0.783 | 0.797 |
| Deletion rate | 0.762 | 0.801 | 0.702 | 0.686 | 0.729 | 0.897 | 0.685 | 0.756 | 0.865 | 0.928 | 0.829 | 0.848 |
| Keystroke / char ratio | 0.767 | 0.819 | 0.569 | 0.705 | 0.734 | 0.900 | 0.513 | 0.669 | 0.873 | 0.940 | 0.767 | 0.860 |
| Paste detected | 0.652 | 0.679 | 0.385 | 0.537 | 0.627 | 0.835 | 0.324 | 0.483 | 0.567 | 0.723 | 0.200 | 0.326 |
| Cut detected | 0.498 | 0.503 | 0.995 | 0.671 | 0.499 | 0.750 | 0.995 | 0.856 | 0.500 | 0.663 | 0.998 | 0.798 |
| Similarity to AI baseline | 0.696 | 0.763 | 0.679 | 0.652 | 0.642 | 0.868 | 0.626 | 0.704 | 0.839 | 0.929 | 0.779 | 0.822 |
| Typos flag | 0.606 | 0.573 | 0.741 | 0.666 | 0.598 | 0.794 | 0.723 | 0.767 | 0.678 | 0.760 | 0.866 | 0.818 |
| Lexical TTR (higher = more diverse) | 0.538 | 0.522 | 0.537 | 0.542 | 0.561 | 0.779 | 0.553 | 0.651 | 0.591 | 0.682 | 0.627 | 0.678 |
| Lexical Yule's K (lower = more diverse) | 0.636 | 0.629 | 0.672 | 0.634 | 0.606 | 0.818 | 0.632 | 0.708 | 0.695 | 0.786 | 0.730 | 0.756 |
| N-gram novelty share (higher = more novel) | 0.603 | 0.609 | 0.495 | 0.547 | 0.555 | 0.795 | 0.450 | 0.576 | 0.723 | 0.813 | 0.638 | 0.717 |
| Peer originality (higher = more original) | 0.661 | 0.697 | 0.706 | 0.644 | 0.612 | 0.840 | 0.661 | 0.717 | 0.826 | 0.917 | 0.795 | 0.811 |
| Creativity index (higher = more creative) | 0.675 | 0.727 | 0.658 | 0.634 | 0.614 | 0.846 | 0.616 | 0.693 | 0.817 | 0.912 | 0.761 | 0.806 |

*Notes:* Each cell reports performance from a standalone cross-validated logistic-regression classifier estimated with a single indicator at a time. Columns report ROC-AUC, average precision, recall, and F1. AI only compares human AI_only responses to Baseline Control; Any AI compares all human AI-assistance arms (AI_only, AI_low, and AI_long_term) to Baseline Control; AI assistance or Agent combines human AI_only responses and all AI agent responses (N = 406) against Baseline Control. Indicators are grouped into Behavior, AI signature, Evaluation, and Creativity and originality, matching the summary-only benchmark coefficient plot. Baseline Control has N = 428; positive-class sample sizes are N = 436 for AI only, N = 1290 for Any AI, and N = 842 for AI assistance or Agent.

### Table A.11 (p. 66) — Models used in the experiment, annotation pipeline, and robustness analyses

Cells found on the page: 21/21 (table_cells).

| Model and project role | Exact project identifier | Access and license | Execution | Reported knowledge cutoff | Publisher | Language coverage |
|---|---|---|---|---|---|---|
| GPT-4o mini Study assistant, synthetic agent, primary evaluator, and benchmark generator | gpt-4o-mini Provider API alias | Closed weights; proprietary | Cloud; OpenAI API | October 1, 2023 | OpenAI | Multilingual. OpenAI does not provide an exhaustive language list. |
| Qwen3 4B Instruct 2507 Robustness evaluator and benchmark generator | mlx-community/Qwen3-4B-Instruct-2 507-4bit Upstream: Qwen/Qwen3-4B-Instruc t-2507 | Open weights; Apache License 2.0 | Local, Apple arm64; MLX-LM; 4-bit | Not disclosed for this checkpoint | Qwen Team / Alibaba Cloud | The Qwen3 family reports support for 119 languages and dialects; the exact 2507 model card does not separately enumerate them. |
| Llama 3.1 8B Instruct Robustness evaluator and benchmark generator | mlx-community/Llama-3.1-8B-Instruc t-4bit Upstream: meta-llama/Meta-Llama-3 .1-8B-Instruct | Open weights; Meta Llama 3.1 Community License | Local, Apple arm64; MLX-LM; 4-bit | December 2023 | Meta | English, German, French, Italian, Portuguese, Hindi, Spanish, and Thai. |
| Mistral 7B Instruct v0.3 Robustness evaluator and benchmark generator | mlx-community/Mistral-7B-Instruct-v 0.3-4bit Upstream: mistralai/Mistral-7B-Instr uct-v0.3 | Open weights; Apache License 2.0 | Local, Apple arm64; MLX-LM; 4-bit | Not disclosed | Mistral AI | The official v0.3 model card does not enumerate a supported-language set. |
| all-MiniLM-L6-v2 Semantic-similarity and peer-originality encoder | sentence-transformers/all-MiniLM-L 6-v2 | Open weights; Apache License 2.0 | Local; Transformers / PyTorch | Not reported | Sentence Trans- formers | English |

*Notes:* GPT-4o mini was used for the respondent-facing assistant, the synthetic survey agent, the primary LLM-based evaluation measures, and the topic-specific AI benchmark summaries. Qwen, Llama, and Mistral were used only for robustness reannotation and model-specific benchmark generation. The MiniLM encoder It produced 384-dimensional, L2-normalized embeddings and was held fixed across the GPT-4o mini, Qwen, Llama, and Mistral comparisons. Official model documentation: GPT-4o mini; Qwen3 4B Instruct 2507; Llama 3.1 8B Instruct; Mistral 7B Instruct v0.3; and all-MiniLM-L6-v2.

### Figure 3 (p. 14) — Standardized differences in summary-task outcomes between the human AI-only treatment and the human control group.

Standardized coefficient plots comparing treatments to the control group across various outcomes.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| ITT: AI assistance (N=) | 436 |
| 2SLS CACE: actual AI use (IV N=) | 864 |
| x-axis tick 1 | -2 |
| x-axis tick 2 | -1 |
| x-axis tick 3 | 0 |
| x-axis tick 4 | 1 |

Numbers found on the page: 7/7.

### Figure 4 (p. 16) — Empirical AI-assistance decision threshold and outcome sensitivity.

Observed composition distribution by bins and corresponding absolute bias.

| label | value |
|---|---|
| Classifier out-of-fold AI likelihood tick 1 | 0.0 |
| Classifier out-of-fold AI likelihood tick 2 | 0.2 |
| Classifier out-of-fold AI likelihood tick 3 | 0.4 |
| Classifier out-of-fold AI likelihood tick 4 | 0.6 |
| Classifier out-of-fold AI likelihood tick 5 | 0.8 |
| Classifier out-of-fold AI likelihood tick 6 | 1.0 |
| Number of responses tick 1 | 0 |
| Number of responses tick 2 | 20 |
| Number of responses tick 3 | 40 |
| Number of responses tick 4 | 60 |
| Number of responses tick 5 | 80 |
| Number of responses tick 6 | 100 |
| Number of responses tick 7 | 120 |
| Number of responses tick 8 | 140 |

Numbers found on the page: 14/14.

### Figure A.16 (p. 20) — Standardized differences in summary-task outcomes for AI-assisted human responses and AI-agent responses, each relative to the human control group.

Standardized coefficient plots comparing human AI assistance and AI agent responses to the control group.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| ITT: AI assistance (N=) | 436 |
| 2SLS CACE: actual AI use (IV N=) | 864 |
| AI agent (N=) | 406 |
| x-axis tick 1 | -2 |
| x-axis tick 2 | -1 |
| x-axis tick 3 | 0 |
| x-axis tick 4 | 1 |

Numbers found on the page: 8/8.

### Figure A.18 (p. 25) — Empirical AI-assistance decision threshold and outcome sensitivity.

Score distribution, empirical threshold, and corresponding outcome-sensitivity calculations.

| label | value |
|---|---|
| Classifier out-of-fold AI likelihood ticks | 0.0 |
| Classifier out-of-fold AI likelihood ticks | 1.0 |
| Number of responses tick max | 140 |

Numbers found on the page: 3/3.

### Figure A.19 (p. 26) — Robustness of the empirical threshold to defining the positive class using observed AI use.

Outcome-sensitivity curves for positive class using observed AI use.

| label | value |
|---|---|
| Classifier out-of-fold AI likelihood ticks | 0.0 |
| Classifier out-of-fold AI likelihood ticks | 1.0 |
| Number of responses tick max | 120 |

Numbers found on the page: 3/3.

### Figure A.20 (p. 27) — Robustness of the empirical threshold to a combined AI-assistance and AI-agent positive class.

Outcome-sensitivity curves combining AI-assistance and AI-agent into the positive class.

| label | value |
|---|---|
| Classifier out-of-fold AI likelihood ticks | 0.0 |
| Classifier out-of-fold AI likelihood ticks | 1.0 |
| Number of responses tick max | 500 |

Numbers found on the page: 3/3.

### Figure A.21 (p. 31) — Extended benchmark coefficients for human AI-treatment arms relative to baseline control.

Standardized coefficients comparing different AI treatments to control.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| AI only (N=) | 436 |
| AI low quality (N=) | 438 |
| AI assistance + employer intent (N=) | 416 |
| x-axis tick 1 | -1.0 |
| x-axis tick 2 | -0.5 |
| x-axis tick 3 | 0.0 |
| x-axis tick 4 | 0.5 |
| x-axis tick 5 | 1.0 |

Numbers found on the page: 9/9.

### Figure A.22 (p. 32) — Extended standardized differences in summary-task outcomes between the human AI-only treatment and the human control group.

Standardized coefficients comparing AI assistance to control.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| AI assistance (N=) | 436 |
| x-axis tick 1 | -1.0 |
| x-axis tick 2 | -0.5 |
| x-axis tick 3 | 0.0 |
| x-axis tick 4 | 0.5 |
| x-axis tick 5 | 1.0 |

Numbers found on the page: 7/7.

### Figure A.23 (p. 32) — Comprehension accuracy across AI conditions relative to human control.

Comprehension correctness points comparing treatments to human control.

| label | value |
|---|---|
| AI only (N=) | 436 |
| AI low quality (N=) | 438 |
| AI assistance + employer intent (N=) | 416 |
| AI agent (N=) | 406 |
| Human control baseline N= | 428 |
| Human control baseline correct= | 87.6% |
| x-axis tick 1 | -10 |
| x-axis tick 2 | -5 |
| x-axis tick 3 | 0 |
| x-axis tick 4 | 5 |
| x-axis tick 5 | 10 |
| x-axis tick 6 | 15 |

Numbers found on the page: 12/12.

### Figure A.30 (p. 42) — Robustness of annotation-dependent estimates across GPT-4o mini and three open-weight language models

Coefficients showing similarity, accuracy, clarity, and typos across different model evaluations.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| ITT: AI assistance (N=) | 436 |
| 2SLS CACE: actual AI use (IV N=) | 864 |
| AI agent (N=) | 406 |

Numbers found on the page: 4/4.

### Figure A.31 (p. 44) — Four-model composite estimates for annotation-dependent outcomes

Four-model composite coefficient estimates.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| ITT: AI assistance (N=) | 436 |
| 2SLS CACE: actual AI use (IV N=) | 864 |
| AI agent (N=) | 406 |

Numbers found on the page: 4/4.

### Figure A.34 (p. 47) — CACE and AI-agent benchmark estimates: GPT versus Qwen

Standardized coefficient plots comparing human and synthetic response variants.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| ITT: AI assistance (N=) | 436 |
| 2SLS CACE: actual AI use (IV N=) | 864 |
| GPT AI agent (N=) | 406 |
| Qwen AI agent (N=) | 553 |

Numbers found on the page: 5/5.

### Figure A.35 (p. 48) — Effects of AI assistance by prior AI familiarity

Coefficient plots by prior AI familiarity level.

| label | value |
|---|---|
| High familiarity (N=) | 588 |
| Low familiarity (N=) | 276 |

Numbers found on the page: 2/2.

### Numbers stated in the text

- p. 2 ✓ “Roughly one-third of crowdworkers report using LLMs to answer openendedsurveyitems(Zhang, Xu, andAlvero2025); estimatesfromfieldedsurveysplacethe prevalence of likely AI assistance between 4.4% and 45% (Westwood and Frederick 2026; Panizza, Kyrychenko, and Roozenbeek 2026), while autonomous AI agents increasingly pass standard survey” — Prevalence of AI assistance
- p. 13 ✓ “the 436 respondents assigned to standard AI access, 294, or 67.4%, submitted at least one nonempty message to the assistant” — AI assistant usage rate
- p. 12 ✓ “For exam-ple, AI assistance reduces the keystrokes-per-character ratio by 1.040, a drop more than twice the control-group level.” — keystrokes-per-character ratio reduction
- p. 13 ✓ “Take-up was higher among respondents with high prior AI familiarity than among those with low familiarity (73.9% versus 52.6%).” — take-up rate by AI familiarity
- p. 14 ✓ “In the primary comparison between respondents assigned standard AI access and respondents assigned to the Baseline Control condition, the best-performing classifier achieved an out-of-fold ROC-AUC of 0.822 (Appendix A.26).” — classifier performance
- p. 14 ✓ “Performance was higher when the positive class was restricted to respondents with logged AI use (ROC-AUC = 0.918); that comparison conditions on post-assignment take-up and excludes assigned nonusers.” — classifier performance for logged AI users
- p. 15 ✓ “Applying this rule to the primary comparison between AI Access and Baseline Con-trol yields a threshold of 0.55.” — classifier threshold
- p. 15 ✓ “The corresponding threshold is 0.45 when observed AI use defines the positive class and 0.60 when AI-access and agent responses are combined.” — classifier thresholds for other definitions
- p. 26 ✓ “We recruited 2,099 respondents. Of these, 99 respondents did not proceed to random assignment: 42 failed the initial attention screener and 57 exited before completing it.” — Initial recruitment and screening dropouts
- p. 26 ✓ “The remaining 2,000 participants were randomly assigned to experimental conditions.” — Number of randomly assigned participants
- p. 26 ✓ “Among assigned respondents, 233 exited without submitting a written response. An addi-tional 49 submitted a written response but exited before final survey completion.” — Dropouts during the task
- p. 26 ✓ “The resulting analysis sample therefore contains respondents who completed the writing task and submitted the survey (N = 1,718).” — sample size
- p. 26 ✓ “The main analysis focuses on the comparison between the control group (n = 428) and the standard AI-access condition (n = 436), yielding an analysis sample ofN = 864.” — sample sizes for control and treatment
- p. 26 ✓ “Two addi-tional treatment arms were included for a separate preregistered study: a long-term automation framing condition (n = 416) and a low-quality AI condition (n = 438).” — Additional treatment arms
- p. 26 ✓ “Task submission was 87.2% in the control group and 90.4% in the standard AI-assistance group. Final completion rates were 85.8% and 87.2%, respectively.” — Retention rates
- p. 27 ✓ “As shown in Table A.2, standard AI assistance increased the estimated probability of submitting text by 3.2 percentage points relative to Control.” — probability of submitting text
- p. 27 ✓ “The estimated difference in final completion is 1.4 percentage points (95% CI = [ −2.8, 5.7]; p = .519).” — Treatment effect on survey completion
- p. 27 ✓ “Among respondents who submitted text, the AI-assistance group was 1.9 percentage points less likely to complete the remaining survey, but this conditional difference also does not reach the 5% threshold (p = .090).” — Conditional drop-off
- p. 28 ✓ “AsshowninTableA.5, 294ofthe436final-analysisrespondentsinthestandardAI-assistance condition used the chatbot, corresponding to a compliance rate of 67.4%.” — compliance rate
- p. 28 ✓ “Take-up was similar in the low-quality and employer-intent conditions, at 64.8% and 64.7%, respectively.” — take-up rate in other conditions
- p. 28 ✓ “Among users, respondents submitted approximately 2.4–2.8 messages on average.” — average messages submitted
- p. 44 ✓ “In total, the agent export contains 543 records: 406 have valid generated summaries and enter the agent analyses, while 137 identifier-only records are retained for provenance but excluded from estimation.” — synthetic agent records
- p. 48 ✓ “The comparison contains 436 AI-assistance responses and 428 Baseline Control responses (N = 864). The winning specification is a random forest combining behavior, AI-signature, and creativity/originality features, with an OOF ROC–AUC of 0.822.” — Classifier performance sample and metric
- p. 48 ✓ “The empirical cutoff of is thenbτ = 0.55. Applying this cutoff excludes 273 of the 436 AI-assistance responses and incorrectly excludes 21 of the 428 Baseline Control respondents.” — Cases excluded at the 0.55 cutoff
- p. 50 ✓ “At the selected cutoff of 0.55, the mean absolute Control-exclusion bias is 0.016 stan-dard deviations and the mean absolute AI-assistance contamination bias is also 0.016 standard deviations.” — bias at 0.55 cutoff
- p. 51 ✓ “The comparison contains 294 observed AI users and 428 Baseline Control respondents (N = 722). The winning specification is a random forest combin-ing behavior, AI-signature, evaluation, creativity/originality, and summary-embedding features, with an OOF ROC–AUC of 0.918.” — Model performance for observed AI users
- p. 51 ✓ “The bin (0.45, 0.50] contains the first interval with our threshold. Cutoff ofbτ = 0.45.” — Cutoff for observed users
- p. 51 ✓ “At this cutoff, the mean absolute human-exclusion bias is 0.019 standard deviations and the mean absolute observed-AI-use contamination bias is 0.016 standard deviations.” — Bias for observed users model
- p. 51 ✓ “The positive class combines 436 respondents assigned to the humanAI_only condition and 406 valid AI-agent summaries; the negative class contains the same 428 Baseline Control respondents (N = 1,270).” — Sample for combined AI class
- p. 52 ✓ “The winning specifi-cation is a random forest using behavior, evaluation, and creativity/originality features, with an OOF ROC–AUC of 0.912.” — Performance for combined AI class
- p. 52 ✓ “The interval (0.60, 0.65] defines our threshold as the first qualifying bin, implying a robustness cutoff of bτ = 0 .60.” — Cutoff for combined AI class
- p. 52 ✓ “At this cutoff, the overall mean absolute Control-exclusion bias is 0.015 standard deviations, and the mean absolute combined-positive-class contamination bias is 0.021 standard deviations.” — Bias for combined AI class
- p. 52 ✓ “For the primary AI Assistance versus Baseline Controlclassifier, increasingthethresholdfrom 0.45to 0.55substantiallyreducestheFPR from 12.6% to 4.9%, while increasing the FNR more modestly from33.5% to 37.4%.” — change in false positive and negative rates
- p. 53 ✓ “Raising the threshold further to0.60 produces only a small additional reduction in the FPR, to 4.2%, while increasing the FNR to38.8%.” — Tradeoff at 0.60 cutoff
- p. 53 ✓ “At the conservative threshold of0.90, the FPR falls to0.5%, but the classifier fails to identify56.2% of AI-assisted responses.” — rates at 0.90 threshold
- p. 71 ✓ “During data collection, 57 Qwen records contained only the model identifier— Qwen3-4B-Instruct-2507-4bit (local MLX)—rather than an article summary. We treat these observations as execution failures and exclude them before annotation, fea-ture construction, and estimation.” — Qwen execution failures
- p. 71 ✓ “This leaves 553 substantive Qwen-agent responses, compared with 406 valid GPT-agent responses.” — Substantive agent responses
- p. 72 ✓ “Among respondents assigned to AI assistance, 224 of 303 high-familiarity re-spondents used the chat at least once (73.9%), compared with 70 of 133 low-familiarity respondents (52.6%).” — Take-up by prior familiarity
- p. 73 ✓ “In the high-familiarity sample (N = 588), assignment to AI assistance increased similarity to the AI benchmark by 0.492 standard deviations, while the corresponding CACE estimate was 0.659 standard deviations.” — Effect on AI similarity for high familiarity
- p. 73 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125 and 0.236 standard deviations.” — Effect on AI similarity for low familiarity

## c. The estimates mapped to the estimands

### est_t1_itt_cut — In task_1, arm_t1 versus arm_c on out_cut, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_cut_1 | main | Table A.7, col Cut, row AI assistance | OLS regression with article-topic fixed effects. | 428 |  |  | 436 |  |  | 864 | -0.056 | -0.056 | regression_coefficient | standard deviations | 0.069 |  |  |  |  |  | p. 55 ✓ “AI assistance -0.200” |  |

*Why est_t1_itt_cut_1 is the main estimate:* Primary intent-to-treat comparison presented in the main regression table.

### est_t1_tot_cut — In task_1, arm_t1 versus arm_c on out_cut, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_cut_1 | main | Table A.8, col Cut, row Actual AI use (2SLS CACE) | 2SLS regression instrumenting actual AI use with random assignment. | 428 |  |  | 436 |  |  | 864 | -0.083 | -0.083 | regression_coefficient | standard deviations | 0.103 |  |  |  |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -0.083 \| (0.103)” |  |

*Why est_t1_tot_cut_1 is the main estimate:* Primary CACE estimate comparing compliers to controls.

### est_t1_itt_words — In task_1, arm_t1 versus arm_c on out_words, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_words_1 | main | Table A.7, col Words, row AI assistance | OLS regression with article-topic fixed effects. | 428 |  |  | 436 |  |  | 864 | 0.403*** | 0.403 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  |  | p. 14 ✓ “AI assistance (N=436” |  |

*Why est_t1_itt_words_1 is the main estimate:* Primary intent-to-treat comparison presented in the main regression table.

### est_t1_tot_words — In task_1, arm_t1 versus arm_c on out_words, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_words_1 | main | Table A.8, col Words, row Actual AI use (2SLS CACE) | 2SLS regression instrumenting actual AI use with random assignment. | 428 |  |  | 436 |  |  | 864 | 0.598*** | 0.598 | regression_coefficient | standard deviations | 0.098 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| 0.598*** \| (0.098)” |  |

*Why est_t1_tot_words_1 is the main estimate:* Primary CACE estimate comparing compliers to controls.

### est_t1_itt_paste — In task_1, arm_t1 versus arm_c on out_paste, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_paste_1 | main | Table A.7, col Paste, row AI assistance | OLS regression with article-topic fixed effects. | 428 |  |  | 436 |  |  | 864 | 0.805*** | 0.805 | regression_coefficient | standard deviations | 0.062 |  |  | *** |  |  | p. 16 ✓ “AI assistance 0.0 0.2 0.4 0.6” |  |

*Why est_t1_itt_paste_1 is the main estimate:* Primary intent-to-treat comparison presented in the main regression table.

### est_t1_tot_paste — In task_1, arm_t1 versus arm_c on out_paste, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_paste_1 | main | Table A.8, col Paste, row Actual AI use (2SLS CACE) | 2SLS regression instrumenting actual AI use with random assignment. | 428 |  |  | 436 |  |  | 864 | 1.194*** | 1.194 | regression_coefficient | standard deviations | 0.093 |  |  | *** |  |  | p. 54 ✓ “Actual AI use(2SLS CACE)-1.539*** -1.169*** 1.194*** 0” |  |

*Why est_t1_tot_paste_1 is the main estimate:* Primary CACE estimate comparing compliers to controls.

### est_t1_itt_sec_word — In task_1, arm_t1 versus arm_c on out_sec_word, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_sec_word_1 | main | Table A.7, col Sec./word, row AI assistance | OLS regression with article-topic fixed effects. | 428 |  |  | 436 |  |  | 864 | -0.200*** | -0.2 | regression_coefficient | standard deviations | 0.07 |  |  | *** |  |  | p. 16 ✓ “AI assistance 0.0 0.2 0.4 0.6 0.8 1.0” |  |

*Why est_t1_itt_sec_word_1 is the main estimate:* Primary intent-to-treat comparison presented in the main regression table.

### est_t1_tot_sec_word — In task_1, arm_t1 versus arm_c on out_sec_word, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_sec_word_1 | main | Table A.8, col Sec./word, row Actual AI use (2SLS CACE) | 2SLS regression instrumenting actual AI use with random assignment. | 428 |  |  | 436 |  |  | 864 | -0.297*** | -0.297 | regression_coefficient | standard deviations | 0.104 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -0.297*** \| (0.104)” |  |

*Why est_t1_tot_sec_word_1 is the main estimate:* Primary CACE estimate comparing compliers to controls.

### est_t1_itt_del_rate — In task_1, arm_t1 versus arm_c on out_del_rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_del_rate_1 | main | Table A.7, col Delete rate, row AI assistance | OLS regression with article-topic fixed effects. | 428 |  |  | 436 |  |  | 864 | -0.788*** | -0.788 | regression_coefficient | standard deviations | 0.063 |  |  | *** |  |  | p. 16 ✓ “AI assistance 0.0 0.2 0.4 0.6” |  |

*Why est_t1_itt_del_rate_1 is the main estimate:* Primary intent-to-treat comparison presented in the main regression table.

### est_t1_tot_del_rate — In task_1, arm_t1 versus arm_c on out_del_rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_del_rate_1 | main | Table A.8, col Delete rate, row Actual AI use (2SLS CACE) | 2SLS regression instrumenting actual AI use with random assignment. | 428 |  |  | 436 |  |  | 864 | -1.169*** | -1.169 | regression_coefficient | standard deviations | 0.093 |  |  | *** |  |  | p. 54 ✓ “Actual AI use(2SLS CACE)-1.539*** -1.169*** 1.194*** 0” |  |

*Why est_t1_tot_del_rate_1 is the main estimate:* Primary CACE estimate comparing compliers to controls.

### est_t1_itt_key_char — In task_1, arm_t1 versus arm_c on out_key_char, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_key_char_1 | main | Table A.7, col Key/char, row AI assistance | OLS regression with article-topic fixed effects. | 428 |  |  | 436 |  |  | 864 | -1.037*** | -1.037 | regression_coefficient | standard deviations | 0.058 |  |  | *** |  |  | p. 53 ✓ “AI assistance -1.037*** -0.788*** 0.805” | p. 12 ✓ “For exam-ple, AI assistance reduces the keystrokes-per-character ratio by 1.040, a drop more than twice the control-group level.” |

*Why est_t1_itt_key_char_1 is the main estimate:* Primary intent-to-treat comparison presented in the main regression table.

### est_t1_tot_key_char — In task_1, arm_t1 versus arm_c on out_key_char, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_key_char_1 | main | Table A.8, col Key/char, row Actual AI use (2SLS CACE) | 2SLS regression instrumenting actual AI use with random assignment. | 428 |  |  | 436 |  |  | 864 | -1.539*** | -1.539 | regression_coefficient | standard deviations | 0.083 |  |  | *** |  |  | p. 54 ✓ “Actual AI use(2SLS CACE)-1.539*** -1.169*** 1.194*** 0” |  |

*Why est_t1_tot_key_char_1 is the main estimate:* Primary CACE estimate comparing compliers to controls.

### est_t1_itt_sim_ai — In task_1, arm_t1 versus arm_c on out_sim_ai, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_sim_ai_1 | main | Table A.7, col AI sim., row AI assistance | OLS regression with article-topic fixed effects. | 428 |  |  | 436 |  |  | 864 | 0.383*** | 0.383 | regression_coefficient | standard deviations | 0.065 |  |  | *** |  |  | p. 16 ✓ “AI assistance 0.0 0.2 0.4 0.6” |  |

*Why est_t1_itt_sim_ai_1 is the main estimate:* Primary intent-to-treat comparison presented in the main regression table.

### est_t1_tot_sim_ai — In task_1, arm_t1 versus arm_c on out_sim_ai, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_sim_ai_1 | main | Table A.8, col AI sim., row Actual AI use (2SLS CACE) | 2SLS regression instrumenting actual AI use with random assignment. | 428 |  |  | 436 |  |  | 864 | 0.568*** | 0.568 | regression_coefficient | standard deviations | 0.096 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| 0.568*** \| (0.096)” |  |

*Why est_t1_tot_sim_ai_1 is the main estimate:* Primary CACE estimate comparing compliers to controls.

### est_t1_itt_typos — In task_1, arm_t1 versus arm_c on out_typos, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_typos_1 | main | Table A.7, col Typos, row AI assistance | OLS regression with article-topic fixed effects. | 428 |  |  | 436 |  |  | 864 | -0.515*** | -0.515 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  |  | p. 16 ✓ “AI assistance 0.0 0.2 0.4 0.6” |  |

*Why est_t1_itt_typos_1 is the main estimate:* Primary intent-to-treat comparison presented in the main regression table.

### est_t1_tot_typos — In task_1, arm_t1 versus arm_c on out_typos, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_typos_1 | main | Table A.8, col Typos, row Actual AI use (2SLS CACE) | 2SLS regression instrumenting actual AI use with random assignment. | 428 |  |  | 436 |  |  | 864 | -0.765*** | -0.765 | regression_coefficient | standard deviations | 0.097 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -0.765*** \| (0.097)” |  |

*Why est_t1_tot_typos_1 is the main estimate:* Primary CACE estimate comparing compliers to controls.

### est_t1_itt_ngram — In task_1, arm_t1 versus arm_c on out_ngram, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_ngram_1 | main | Table A.7, col N-gram nov., row AI assistance | OLS regression with article-topic fixed effects. | 428 |  |  | 436 |  |  | 864 | -0.329*** | -0.329 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  |  | p. 16 ✓ “AI assistance 0.0 0.2 0.4 0.6” |  |

*Why est_t1_itt_ngram_1 is the main estimate:* Primary intent-to-treat comparison presented in the main regression table.

### est_t1_tot_ngram — In task_1, arm_t1 versus arm_c on out_ngram, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_ngram_1 | main | Table A.8, col N-gram nov., row Actual AI use (2SLS CACE) | 2SLS regression instrumenting actual AI use with random assignment. | 428 |  |  | 436 |  |  | 864 | -0.488*** | -0.488 | regression_coefficient | standard deviations | 0.096 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -0.488*** \| (0.096)” |  |

*Why est_t1_tot_ngram_1 is the main estimate:* Primary CACE estimate comparing compliers to controls.

### est_t1_itt_ttr — In task_1, arm_t1 versus arm_c on out_ttr, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_ttr_1 | main | Table A.7, col TTR, row AI assistance | OLS regression with article-topic fixed effects. | 428 |  |  | 436 |  |  | 864 | 0.137** | 0.137 | regression_coefficient | standard deviations | 0.066 |  |  | ** |  |  | p. 16 ✓ “AI assistance 0.0 0.2 0.4 0.6” |  |

*Why est_t1_itt_ttr_1 is the main estimate:* Primary intent-to-treat comparison presented in the main regression table.

### est_t1_tot_ttr — In task_1, arm_t1 versus arm_c on out_ttr, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_ttr_1 | main | Table A.8, col TTR, row Actual AI use (2SLS CACE) | 2SLS regression instrumenting actual AI use with random assignment. | 428 |  |  | 436 |  |  | 864 | 0.204** | 0.204 | regression_coefficient | standard deviations | 0.097 |  |  | ** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| 0.204** \| (0.097)” |  |

*Why est_t1_tot_ttr_1 is the main estimate:* Primary CACE estimate comparing compliers to controls.

### est_t1_itt_yule — In task_1, arm_t1 versus arm_c on out_yule, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_yule_1 | main | Table A.7, col Yule's K, row AI assistance | OLS regression with article-topic fixed effects. | 428 |  |  | 436 |  |  | 864 | -0.278*** | -0.278 | regression_coefficient | standard deviations | 0.065 |  |  | *** |  |  | p. 16 ✓ “AI assistance 0.0 0.2 0.4 0.6” |  |

*Why est_t1_itt_yule_1 is the main estimate:* Primary intent-to-treat comparison presented in the main regression table.

### est_t1_tot_yule — In task_1, arm_t1 versus arm_c on out_yule, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_yule_1 | main | Table A.8, col Yule's K, row Actual AI use (2SLS CACE) | 2SLS regression instrumenting actual AI use with random assignment. | 428 |  |  | 436 |  |  | 864 | -0.413*** | -0.413 | regression_coefficient | standard deviations | 0.096 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -0.413*** \| (0.096)” |  |

*Why est_t1_tot_yule_1 is the main estimate:* Primary CACE estimate comparing compliers to controls.

### est_t1_itt_creativity — In task_1, arm_t1 versus arm_c on out_creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_creativity_1 | main | Table A.7, col Creativ. index, row AI assistance | OLS regression with article-topic fixed effects. | 428 |  |  | 436 |  |  | 864 | -0.357*** | -0.357 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  |  | p. 16 ✓ “AI assistance 0.0 0.2 0.4 0.6” |  |

*Why est_t1_itt_creativity_1 is the main estimate:* Primary intent-to-treat comparison presented in the main regression table.

### est_t1_tot_creativity — In task_1, arm_t1 versus arm_c on out_creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_creativity_1 | main | Table A.8, col Creativ. index, row Actual AI use (2SLS CACE) | 2SLS regression instrumenting actual AI use with random assignment. | 428 |  |  | 436 |  |  | 864 | -0.530*** | -0.53 | regression_coefficient | standard deviations | 0.097 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -0.530*** \| (0.097)” |  |

*Why est_t1_tot_creativity_1 is the main estimate:* Primary CACE estimate comparing compliers to controls.

### est_t1_itt_peer_orig — In task_1, arm_t1 versus arm_c on out_peer_orig, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_peer_orig_1 | main | Table A.7, col Peer orig., row AI assistance | OLS regression with article-topic fixed effects. | 428 |  |  | 436 |  |  | 864 | -0.161** | -0.161 | regression_coefficient | standard deviations | 0.068 |  |  | ** |  |  | p. 43 ✓ “AI assistance. 18” |  |

*Why est_t1_itt_peer_orig_1 is the main estimate:* Primary intent-to-treat comparison presented in the main regression table.

### est_t1_tot_peer_orig — In task_1, arm_t1 versus arm_c on out_peer_orig, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_peer_orig_1 | main | Table A.8, col Peer orig., row Actual AI use (2SLS CACE) | 2SLS regression instrumenting actual AI use with random assignment. | 428 |  |  | 436 |  |  | 864 | -0.240** | -0.24 | regression_coefficient | standard deviations | 0.101 |  |  | ** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -0.240** \| (0.101)” |  |

*Why est_t1_tot_peer_orig_1 is the main estimate:* Primary CACE estimate comparing compliers to controls.

### est_t1_itt_sim_article — In task_1, arm_t1 versus arm_c on out_sim_article, for full sample.

*No estimate mapped.*

### est_t1_itt_clarity — In task_1, arm_t1 versus arm_c on out_clarity, for full sample.

*No estimate mapped.*

### est_t1_tot_clarity — In task_1, arm_t1 versus arm_c on out_clarity, for full sample.

*No estimate mapped.*

### est_t1_itt_accuracy — In task_1, arm_t1 versus arm_c on out_accuracy, for full sample.

*No estimate mapped.*

### est_t1_tot_accuracy — In task_1, arm_t1 versus arm_c on out_accuracy, for full sample.

*No estimate mapped.*

### est_t2_itt_cut — In task_1, arm_t2 versus arm_c on out_cut, for full sample.

*No estimate mapped.*

### est_t2_itt_words — In task_1, arm_t2 versus arm_c on out_words, for full sample.

*No estimate mapped.*

### est_t2_itt_paste — In task_1, arm_t2 versus arm_c on out_paste, for full sample.

*No estimate mapped.*

### est_t2_itt_sec_word — In task_1, arm_t2 versus arm_c on out_sec_word, for full sample.

*No estimate mapped.*

### est_t2_itt_del_rate — In task_1, arm_t2 versus arm_c on out_del_rate, for full sample.

*No estimate mapped.*

### est_t2_itt_key_char — In task_1, arm_t2 versus arm_c on out_key_char, for full sample.

*No estimate mapped.*

### est_t2_itt_sim_ai — In task_1, arm_t2 versus arm_c on out_sim_ai, for full sample.

*No estimate mapped.*

### est_t2_itt_typos — In task_1, arm_t2 versus arm_c on out_typos, for full sample.

*No estimate mapped.*

### est_t2_itt_ngram — In task_1, arm_t2 versus arm_c on out_ngram, for full sample.

*No estimate mapped.*

### est_t2_itt_ttr — In task_1, arm_t2 versus arm_c on out_ttr, for full sample.

*No estimate mapped.*

### est_t2_itt_yule — In task_1, arm_t2 versus arm_c on out_yule, for full sample.

*No estimate mapped.*

### est_t2_itt_creativity — In task_1, arm_t2 versus arm_c on out_creativity, for full sample.

*No estimate mapped.*

### est_t2_itt_peer_orig — In task_1, arm_t2 versus arm_c on out_peer_orig, for full sample.

*No estimate mapped.*

### est_t2_itt_sim_article — In task_1, arm_t2 versus arm_c on out_sim_article, for full sample.

*No estimate mapped.*

### est_t2_itt_clarity — In task_1, arm_t2 versus arm_c on out_clarity, for full sample.

*No estimate mapped.*

### est_t2_itt_accuracy — In task_1, arm_t2 versus arm_c on out_accuracy, for full sample.

*No estimate mapped.*

### est_t3_itt_cut — In task_1, arm_t3 versus arm_c on out_cut, for full sample.

*No estimate mapped.*

### est_t3_itt_words — In task_1, arm_t3 versus arm_c on out_words, for full sample.

*No estimate mapped.*

### est_t3_itt_paste — In task_1, arm_t3 versus arm_c on out_paste, for full sample.

*No estimate mapped.*

### est_t3_itt_sec_word — In task_1, arm_t3 versus arm_c on out_sec_word, for full sample.

*No estimate mapped.*

### est_t3_itt_del_rate — In task_1, arm_t3 versus arm_c on out_del_rate, for full sample.

*No estimate mapped.*

### est_t3_itt_key_char — In task_1, arm_t3 versus arm_c on out_key_char, for full sample.

*No estimate mapped.*

### est_t3_itt_sim_ai — In task_1, arm_t3 versus arm_c on out_sim_ai, for full sample.

*No estimate mapped.*

### est_t3_itt_typos — In task_1, arm_t3 versus arm_c on out_typos, for full sample.

*No estimate mapped.*

### est_t3_itt_ngram — In task_1, arm_t3 versus arm_c on out_ngram, for full sample.

*No estimate mapped.*

### est_t3_itt_ttr — In task_1, arm_t3 versus arm_c on out_ttr, for full sample.

*No estimate mapped.*

### est_t3_itt_yule — In task_1, arm_t3 versus arm_c on out_yule, for full sample.

*No estimate mapped.*

### est_t3_itt_creativity — In task_1, arm_t3 versus arm_c on out_creativity, for full sample.

*No estimate mapped.*

### est_t3_itt_peer_orig — In task_1, arm_t3 versus arm_c on out_peer_orig, for full sample.

*No estimate mapped.*

### est_t3_itt_sim_article — In task_1, arm_t3 versus arm_c on out_sim_article, for full sample.

*No estimate mapped.*

### est_t3_itt_clarity — In task_1, arm_t3 versus arm_c on out_clarity, for full sample.

*No estimate mapped.*

### est_t3_itt_accuracy — In task_1, arm_t3 versus arm_c on out_accuracy, for full sample.

*No estimate mapped.*

### est_t4_desc_cut — In task_1, arm_t4 versus arm_c on out_cut, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_desc_cut_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Cut, row AI agent | OLS regression with article-topic fixed effects. | 428 |  |  | 406 |  |  | 834 | -0.137** | -0.137 | regression_coefficient | standard deviations | 0.069 |  |  | ** |  |  | p. 55 ✓ “AI agent \| -0.137** \| (0.069)” |  |

*Why est_t4_desc_cut_1 is the main estimate:* Main validation benchmark comparing the fully automated agent with the control group.

### est_t4_desc_words — In task_1, arm_t4 versus arm_c on out_words, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_desc_words_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Words, row AI agent | OLS regression with article-topic fixed effects. | 428 |  |  | 406 |  |  | 834 | 0.792*** | 0.792 | regression_coefficient | standard deviations | 0.062 |  |  | *** |  |  | p. 55 ✓ “AI agent \| 0.792*** \| (0.062)” |  |

*Why est_t4_desc_words_1 is the main estimate:* Main validation benchmark comparing the fully automated agent with the control group.

### est_t4_desc_paste — In task_1, arm_t4 versus arm_c on out_paste, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_desc_paste_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Paste, row AI agent | OLS regression with article-topic fixed effects. | 428 |  |  | 406 |  |  | 834 | -0.321*** | -0.321 | regression_coefficient | standard deviations | 0.067 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -0.321*** \| (0.067)” |  |

*Why est_t4_desc_paste_1 is the main estimate:* Main validation benchmark comparing the fully automated agent with the control group.

### est_t4_desc_sec_word — In task_1, arm_t4 versus arm_c on out_sec_word, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_desc_sec_word_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Sec./word, row AI agent | OLS regression with article-topic fixed effects. | 428 |  |  | 406 |  |  | 834 | -1.357*** | -1.357 | regression_coefficient | standard deviations | 0.05 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| (0.050)” |  |

*Why est_t4_desc_sec_word_1 is the main estimate:* Main validation benchmark comparing the fully automated agent with the control group.

### est_t4_desc_del_rate — In task_1, arm_t4 versus arm_c on out_del_rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_desc_del_rate_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Delete rate, row AI agent | OLS regression with article-topic fixed effects. | 428 |  |  | 406 |  |  | 834 | -1.481*** | -1.481 | regression_coefficient | standard deviations | 0.045 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.481*** \| (0.045)” |  |

*Why est_t4_desc_del_rate_1 is the main estimate:* Main validation benchmark comparing the fully automated agent with the control group.

### est_t4_desc_key_char — In task_1, arm_t4 versus arm_c on out_key_char, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_desc_key_char_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Key/char, row AI agent | OLS regression with article-topic fixed effects. | 428 |  |  | 406 |  |  | 834 | -1.849*** | -1.849 | regression_coefficient | standard deviations | 0.026 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.849*** \| (0.026)” |  |

*Why est_t4_desc_key_char_1 is the main estimate:* Main validation benchmark comparing the fully automated agent with the control group.

### est_t4_desc_sim_ai — In task_1, arm_t4 versus arm_c on out_sim_ai, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_desc_sim_ai_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col AI sim., row AI agent | OLS regression with article-topic fixed effects. | 428 |  |  | 406 |  |  | 834 | 1.552*** | 1.552 | regression_coefficient | standard deviations | 0.04 |  |  | *** |  |  | p. 55 ✓ “AI agent \| 1.552*** \| (0.040)” |  |

*Why est_t4_desc_sim_ai_1 is the main estimate:* Main validation benchmark comparing the fully automated agent with the control group.

### est_t4_desc_typos — In task_1, arm_t4 versus arm_c on out_typos, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_desc_typos_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Typos, row AI agent | OLS regression with article-topic fixed effects. | 428 |  |  | 406 |  |  | 834 | -1.153*** | -1.153 | regression_coefficient | standard deviations | 0.055 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.153*** \| (0.055)” |  |

*Why est_t4_desc_typos_1 is the main estimate:* Main validation benchmark comparing the fully automated agent with the control group.

### est_t4_desc_ngram — In task_1, arm_t4 versus arm_c on out_ngram, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_desc_ngram_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col N-gram nov., row AI agent | OLS regression with article-topic fixed effects. | 428 |  |  | 406 |  |  | 834 | -1.075*** | -1.075 | regression_coefficient | standard deviations | 0.053 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.075*** \| (0.053)” |  |

*Why est_t4_desc_ngram_1 is the main estimate:* Main validation benchmark comparing the fully automated agent with the control group.

### est_t4_desc_ttr — In task_1, arm_t4 versus arm_c on out_ttr, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_desc_ttr_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col TTR, row AI agent | OLS regression with article-topic fixed effects. | 428 |  |  | 406 |  |  | 834 | 0.456*** | 0.456 | regression_coefficient | standard deviations | 0.063 |  |  | *** |  |  | p. 55 ✓ “AI agent \| 0.456*** \| (0.063)” |  |

*Why est_t4_desc_ttr_1 is the main estimate:* Main validation benchmark comparing the fully automated agent with the control group.

### est_t4_desc_yule — In task_1, arm_t4 versus arm_c on out_yule, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_desc_yule_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Yule's K, row AI agent | OLS regression with article-topic fixed effects. | 428 |  |  | 406 |  |  | 834 | -0.835*** | -0.835 | regression_coefficient | standard deviations | 0.058 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -0.835*** \| (0.058)” |  |

*Why est_t4_desc_yule_1 is the main estimate:* Main validation benchmark comparing the fully automated agent with the control group.

### est_t4_desc_creativity — In task_1, arm_t4 versus arm_c on out_creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_desc_creativity_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Creativ. index, row AI agent | OLS regression with article-topic fixed effects. | 428 |  |  | 406 |  |  | 834 | -1.508*** | -1.508 | regression_coefficient | standard deviations | 0.041 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.508*** \| (0.041)” |  |

*Why est_t4_desc_creativity_1 is the main estimate:* Main validation benchmark comparing the fully automated agent with the control group.

### est_t4_desc_peer_orig — In task_1, arm_t4 versus arm_c on out_peer_orig, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_desc_peer_orig_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Peer orig., row AI agent | OLS regression with article-topic fixed effects. | 428 |  |  | 406 |  |  | 834 | -1.464*** | -1.464 | regression_coefficient | standard deviations | 0.046 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.464*** \| (0.046)” |  |

*Why est_t4_desc_peer_orig_1 is the main estimate:* Main validation benchmark comparing the fully automated agent with the control group.

### est_t4_desc_clarity — In task_1, arm_t4 versus arm_c on out_clarity, for full sample.

*No estimate mapped.*

### est_t4_desc_accuracy — In task_1, arm_t4 versus arm_c on out_accuracy, for full sample.

*No estimate mapped.*

### est_t5_desc_cut — In task_1, arm_t5 versus arm_c on out_cut, for full sample.

*No estimate mapped.*

### est_t5_desc_words — In task_1, arm_t5 versus arm_c on out_words, for full sample.

*No estimate mapped.*

### est_t5_desc_paste — In task_1, arm_t5 versus arm_c on out_paste, for full sample.

*No estimate mapped.*

### est_t5_desc_sec_word — In task_1, arm_t5 versus arm_c on out_sec_word, for full sample.

*No estimate mapped.*

### est_t5_desc_del_rate — In task_1, arm_t5 versus arm_c on out_del_rate, for full sample.

*No estimate mapped.*

### est_t5_desc_key_char — In task_1, arm_t5 versus arm_c on out_key_char, for full sample.

*No estimate mapped.*

### est_t5_desc_sim_ai — In task_1, arm_t5 versus arm_c on out_sim_ai, for full sample.

*No estimate mapped.*

### est_t5_desc_typos — In task_1, arm_t5 versus arm_c on out_typos, for full sample.

*No estimate mapped.*

### est_t5_desc_ngram — In task_1, arm_t5 versus arm_c on out_ngram, for full sample.

*No estimate mapped.*

### est_t5_desc_ttr — In task_1, arm_t5 versus arm_c on out_ttr, for full sample.

*No estimate mapped.*

### est_t5_desc_yule — In task_1, arm_t5 versus arm_c on out_yule, for full sample.

*No estimate mapped.*

### est_t5_desc_creativity — In task_1, arm_t5 versus arm_c on out_creativity, for full sample.

*No estimate mapped.*

### est_t5_desc_peer_orig — In task_1, arm_t5 versus arm_c on out_peer_orig, for full sample.

*No estimate mapped.*

### est_t1_itt_comp — In task_1, arm_t1 versus arm_c on out_comp, for full sample.

*No estimate mapped.*

### est_t2_itt_comp — In task_1, arm_t2 versus arm_c on out_comp, for full sample.

*No estimate mapped.*

### est_t3_itt_comp — In task_1, arm_t3 versus arm_c on out_comp, for full sample.

*No estimate mapped.*

### est_t4_desc_comp — In task_1, arm_t4 versus arm_c on out_comp, for full sample.

*No estimate mapped.*

### est_t1_itt_cut_highfam — In task_1, arm_t1 versus arm_c on out_cut, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_words_highfam — In task_1, arm_t1 versus arm_c on out_words, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_paste_highfam — In task_1, arm_t1 versus arm_c on out_paste, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_sec_word_highfam — In task_1, arm_t1 versus arm_c on out_sec_word, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_del_rate_highfam — In task_1, arm_t1 versus arm_c on out_del_rate, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_key_char_highfam — In task_1, arm_t1 versus arm_c on out_key_char, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_sim_ai_highfam — In task_1, arm_t1 versus arm_c on out_sim_ai, for High prior AI familiarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_sim_ai_highfam_1 | main | text | OLS regression with article-topic fixed effects within the high familiarity subgroup. |  |  |  |  |  |  | 588 | 0.492 | 0.492 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 73 ✓ “In the high-familiarity sample (N = 588), assignment to AI assistance increased similarity to the AI benchmark by 0.492 standard deviations” |  |

*Why est_t1_itt_sim_ai_highfam_1 is the main estimate:* Primary intent-to-treat estimate within the high prior AI familiarity subgroup reported in the text.

### est_t1_itt_typos_highfam — In task_1, arm_t1 versus arm_c on out_typos, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_ngram_highfam — In task_1, arm_t1 versus arm_c on out_ngram, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_ttr_highfam — In task_1, arm_t1 versus arm_c on out_ttr, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_yule_highfam — In task_1, arm_t1 versus arm_c on out_yule, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_creativity_highfam — In task_1, arm_t1 versus arm_c on out_creativity, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_peer_orig_highfam — In task_1, arm_t1 versus arm_c on out_peer_orig, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_cut_highfam — In task_1, arm_t1 versus arm_c on out_cut, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_words_highfam — In task_1, arm_t1 versus arm_c on out_words, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_paste_highfam — In task_1, arm_t1 versus arm_c on out_paste, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_sec_word_highfam — In task_1, arm_t1 versus arm_c on out_sec_word, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_del_rate_highfam — In task_1, arm_t1 versus arm_c on out_del_rate, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_key_char_highfam — In task_1, arm_t1 versus arm_c on out_key_char, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_sim_ai_highfam — In task_1, arm_t1 versus arm_c on out_sim_ai, for High prior AI familiarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_sim_ai_highfam_1 | main | text | 2SLS CACE estimate using random assignment as an instrument within the high familiarity subgroup. |  |  |  |  |  |  | 588 | 0.659 | 0.659 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 73 ✓ “In the high-familiarity sample (N = 588), assignment to AI assistance increased similarity to the AI benchmark by 0.492 standard deviations, while the corresponding CACE estimate was 0.659 standard deviations.” |  |

*Why est_t1_tot_sim_ai_highfam_1 is the main estimate:* Primary CACE estimate within the high prior AI familiarity subgroup reported in the text.

### est_t1_tot_typos_highfam — In task_1, arm_t1 versus arm_c on out_typos, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_ngram_highfam — In task_1, arm_t1 versus arm_c on out_ngram, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_ttr_highfam — In task_1, arm_t1 versus arm_c on out_ttr, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_yule_highfam — In task_1, arm_t1 versus arm_c on out_yule, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_creativity_highfam — In task_1, arm_t1 versus arm_c on out_creativity, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_peer_orig_highfam — In task_1, arm_t1 versus arm_c on out_peer_orig, for High prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_cut_lowfam — In task_1, arm_t1 versus arm_c on out_cut, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_words_lowfam — In task_1, arm_t1 versus arm_c on out_words, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_paste_lowfam — In task_1, arm_t1 versus arm_c on out_paste, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_sec_word_lowfam — In task_1, arm_t1 versus arm_c on out_sec_word, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_del_rate_lowfam — In task_1, arm_t1 versus arm_c on out_del_rate, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_key_char_lowfam — In task_1, arm_t1 versus arm_c on out_key_char, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_sim_ai_lowfam — In task_1, arm_t1 versus arm_c on out_sim_ai, for Low prior AI familiarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_itt_sim_ai_lowfam_1 | main | text | OLS regression with article-topic fixed effects within the low familiarity subgroup. |  |  |  |  |  |  | 276 | 0.125 | 0.125 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 73 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125 and 0.236 standard deviations.” |  |

*Why est_t1_itt_sim_ai_lowfam_1 is the main estimate:* Primary intent-to-treat estimate within the low prior AI familiarity subgroup reported in the text.

### est_t1_itt_typos_lowfam — In task_1, arm_t1 versus arm_c on out_typos, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_ngram_lowfam — In task_1, arm_t1 versus arm_c on out_ngram, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_ttr_lowfam — In task_1, arm_t1 versus arm_c on out_ttr, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_yule_lowfam — In task_1, arm_t1 versus arm_c on out_yule, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_creativity_lowfam — In task_1, arm_t1 versus arm_c on out_creativity, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_peer_orig_lowfam — In task_1, arm_t1 versus arm_c on out_peer_orig, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_cut_lowfam — In task_1, arm_t1 versus arm_c on out_cut, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_words_lowfam — In task_1, arm_t1 versus arm_c on out_words, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_paste_lowfam — In task_1, arm_t1 versus arm_c on out_paste, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_sec_word_lowfam — In task_1, arm_t1 versus arm_c on out_sec_word, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_del_rate_lowfam — In task_1, arm_t1 versus arm_c on out_del_rate, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_key_char_lowfam — In task_1, arm_t1 versus arm_c on out_key_char, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_sim_ai_lowfam — In task_1, arm_t1 versus arm_c on out_sim_ai, for Low prior AI familiarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_tot_sim_ai_lowfam_1 | main | text | 2SLS CACE estimate using random assignment as an instrument within the low familiarity subgroup. |  |  |  |  |  |  | 276 | 0.236 | 0.236 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 73 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125 and 0.236 standard deviations.” |  |

*Why est_t1_tot_sim_ai_lowfam_1 is the main estimate:* Primary CACE estimate within the low prior AI familiarity subgroup reported in the text.

### est_t1_tot_typos_lowfam — In task_1, arm_t1 versus arm_c on out_typos, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_ngram_lowfam — In task_1, arm_t1 versus arm_c on out_ngram, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_ttr_lowfam — In task_1, arm_t1 versus arm_c on out_ttr, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_yule_lowfam — In task_1, arm_t1 versus arm_c on out_yule, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_creativity_lowfam — In task_1, arm_t1 versus arm_c on out_creativity, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_peer_orig_lowfam — In task_1, arm_t1 versus arm_c on out_peer_orig, for Low prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_cut_int — In task_1, arm_t1 versus arm_c on out_cut, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_words_int — In task_1, arm_t1 versus arm_c on out_words, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_paste_int — In task_1, arm_t1 versus arm_c on out_paste, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_sec_word_int — In task_1, arm_t1 versus arm_c on out_sec_word, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_del_rate_int — In task_1, arm_t1 versus arm_c on out_del_rate, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_key_char_int — In task_1, arm_t1 versus arm_c on out_key_char, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_sim_ai_int — In task_1, arm_t1 versus arm_c on out_sim_ai, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_typos_int — In task_1, arm_t1 versus arm_c on out_typos, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_ngram_int — In task_1, arm_t1 versus arm_c on out_ngram, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_ttr_int — In task_1, arm_t1 versus arm_c on out_ttr, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_yule_int — In task_1, arm_t1 versus arm_c on out_yule, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_creativity_int — In task_1, arm_t1 versus arm_c on out_creativity, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_itt_peer_orig_int — In task_1, arm_t1 versus arm_c on out_peer_orig, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_cut_int — In task_1, arm_t1 versus arm_c on out_cut, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_words_int — In task_1, arm_t1 versus arm_c on out_words, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_paste_int — In task_1, arm_t1 versus arm_c on out_paste, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_sec_word_int — In task_1, arm_t1 versus arm_c on out_sec_word, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_del_rate_int — In task_1, arm_t1 versus arm_c on out_del_rate, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_key_char_int — In task_1, arm_t1 versus arm_c on out_key_char, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_sim_ai_int — In task_1, arm_t1 versus arm_c on out_sim_ai, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_typos_int — In task_1, arm_t1 versus arm_c on out_typos, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_ngram_int — In task_1, arm_t1 versus arm_c on out_ngram, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_ttr_int — In task_1, arm_t1 versus arm_c on out_ttr, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_yule_int — In task_1, arm_t1 versus arm_c on out_yule, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_creativity_int — In task_1, arm_t1 versus arm_c on out_creativity, interaction by prior AI familiarity.

*No estimate mapped.*

### est_t1_tot_peer_orig_int — In task_1, arm_t1 versus arm_c on out_peer_orig, interaction by prior AI familiarity.

*No estimate mapped.*

### Estimands without a number

- est_t1_itt_sim_article: Only presented visually in coefficient plots (Figures A.21, A.22) without exact numerical values reported.
- est_t1_itt_clarity: Only presented visually in coefficient plots (Figures A.21, A.22, A.30, A.31) without exact numerical values reported.
- est_t1_tot_clarity: Only presented visually in coefficient plots (Figures A.30, A.31) without exact numerical values reported.
- est_t1_itt_accuracy: Only presented visually in coefficient plots (Figures A.21, A.22, A.30, A.31) without exact numerical values reported.
- est_t1_tot_accuracy: Only presented visually in coefficient plots (Figures A.30, A.31) without exact numerical values reported.
- est_t2_itt_cut: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_words: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_paste: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_sec_word: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_del_rate: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_key_char: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_sim_ai: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_typos: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_ngram: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_ttr: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_yule: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_creativity: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_peer_orig: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_sim_article: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_clarity: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t2_itt_accuracy: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_cut: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_words: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_paste: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_sec_word: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_del_rate: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_key_char: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_sim_ai: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_typos: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_ngram: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_ttr: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_yule: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_creativity: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_peer_orig: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_sim_article: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_clarity: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t3_itt_accuracy: Only presented visually in a coefficient plot (Figure A.21) without exact numerical values reported.
- est_t4_desc_clarity: Only presented visually in coefficient plots (Figures A.30, A.31) without exact numerical values reported.
- est_t4_desc_accuracy: Only presented visually in coefficient plots (Figures A.30, A.31) without exact numerical values reported.
- est_t5_desc_cut: Only presented visually in a coefficient plot (Figure A.34) without exact numerical values reported.
- est_t5_desc_words: Only presented visually in a coefficient plot (Figure A.34) without exact numerical values reported.
- est_t5_desc_paste: Only presented visually in a coefficient plot (Figure A.34) without exact numerical values reported.
- est_t5_desc_sec_word: Only presented visually in a coefficient plot (Figure A.34) without exact numerical values reported.
- est_t5_desc_del_rate: Only presented visually in a coefficient plot (Figure A.34) without exact numerical values reported.
- est_t5_desc_key_char: Only presented visually in a coefficient plot (Figure A.34) without exact numerical values reported.
- est_t5_desc_sim_ai: Only presented visually in a coefficient plot (Figure A.34) without exact numerical values reported.
- est_t5_desc_typos: Only presented visually in a coefficient plot (Figure A.34) without exact numerical values reported.
- est_t5_desc_ngram: Only presented visually in a coefficient plot (Figure A.34) without exact numerical values reported.
- est_t5_desc_ttr: Only presented visually in a coefficient plot (Figure A.34) without exact numerical values reported.
- est_t5_desc_yule: Only presented visually in a coefficient plot (Figure A.34) without exact numerical values reported.
- est_t5_desc_creativity: Only presented visually in a coefficient plot (Figure A.34) without exact numerical values reported.
- est_t5_desc_peer_orig: Only presented visually in a coefficient plot (Figure A.34) without exact numerical values reported.
- est_t1_itt_comp: Only presented visually in a coefficient plot (Figure A.23) without exact numerical values reported.
- est_t2_itt_comp: Only presented visually in a coefficient plot (Figure A.23) without exact numerical values reported.
- est_t3_itt_comp: Only presented visually in a coefficient plot (Figure A.23) without exact numerical values reported.
- est_t4_desc_comp: Only presented visually in a coefficient plot (Figure A.23) without exact numerical values reported.
- est_t1_itt_cut_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_words_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_paste_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_sec_word_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_del_rate_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_key_char_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_typos_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_ngram_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_ttr_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_yule_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_creativity_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_peer_orig_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_cut_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_words_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_paste_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_sec_word_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_del_rate_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_key_char_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_typos_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_ngram_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_ttr_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_yule_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_creativity_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_peer_orig_highfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_cut_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_words_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_paste_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_sec_word_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_del_rate_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_key_char_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_typos_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_ngram_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_ttr_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_yule_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_creativity_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_peer_orig_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_cut_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_words_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_paste_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_sec_word_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_del_rate_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_key_char_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_typos_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_ngram_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_ttr_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_yule_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_creativity_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_peer_orig_lowfam: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_cut_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_words_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_paste_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_sec_word_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_del_rate_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_key_char_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_sim_ai_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_typos_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_ngram_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_ttr_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_yule_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_creativity_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_itt_peer_orig_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_cut_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_words_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_paste_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_sec_word_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_del_rate_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_key_char_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_sim_ai_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_typos_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_ngram_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_ttr_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_yule_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_creativity_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.
- est_t1_tot_peer_orig_int: Only presented visually in a coefficient plot (Figure A.35) without exact numerical values reported.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 9 ✓) |
| research_design | "online_rct" (p. 9 ✓) |
| identification_strategy | "random_assignment" (p. 10 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 26 ✓) |
| data_source | ["experimental_data"] (p. 9 ✓) |
| period_start_year | null (p. 1 ✗) |
| period_start_month | null |
| period_end_year | null (p. 1 ✗) |
| period_end_month | null |
| sample_size | 1718 (p. 26 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| incentivized | "yes" (p. 26 ✓) |
| focus_topic | "other" [proposed: survey methodology and measurement quality] (p. 2 ✓) |
| focus_topic_secondary | [] (p. 1 ✗) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper includes experimental manipulation of AI access in an online survey to detect AI usage. It also includes two synthetic AI agent arms." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Article summary and comprehension" |
| task_label | "summarizing_synthesis" (p. 29 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 29 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Participants also wrote a short headline." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Baseline Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "CloudResearch Connect participants" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 428 (p. 11 ✓) |
| arm_description | "Instructed not to use external AI tools." (p. 10 ✓) |
| arm_notes | null |
| ai_model | null (p. 29 ✗) |
| ai_role | "none" (p. 29 ✓) |
| is_agentic | null (p. 29 ✗) |
| ai_measure | null (p. 29 ✗) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI assistance" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "CloudResearch Connect participants" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 436 (p. 11 ✓) |
| arm_description | "Optional access to an embedded AI writing assistant." (p. 10 ✓) |
| arm_notes | null |
| ai_model | "OpenAI API / LLM-based app" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI assistance + employer intent" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "CloudResearch Connect participants" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 416 (p. 11 ✓) |
| arm_description | "Optional access to an embedded AI writing assistant, framed with long-term automation intent." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "OpenAI API / LLM-based app" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI assistance (low quality)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "CloudResearch Connect participants" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 438 (p. 11 ✓) |
| arm_description | "Optional access to a low-quality embedded AI writing assistant." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "OpenAI API / LLM-based app" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "GPT AI agent" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Synthetic Survey Agent" (p. 13 ✓) |
| sample_population_type | "other" [proposed: browser-based AI agent] (p. 13 ✓) |
| sample_expertise | "not_applicable" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 19 ✓) |
| countries | ["online, unspecified"] (p. 19 ✓) |
| n_arm | 406 (p. 19 ✓) |
| arm_description | "Autonomous completion by a scripted browser-based agent using gpt-4o-mini." (p. 13 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini" (p. 13 ✓) |
| ai_role | "ai_only" (p. 13 ✓) |
| is_agentic | true (p. 19 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Qwen AI agent" |
| is_baseline | false |
| control_type | null (p. 45 ✓) |
| sample_population | "Qwen AI agent" (p. 45 ✓) |
| sample_population_type | "other" [proposed: browser-based AI agent] (p. 45 ✓) |
| sample_expertise | "not_applicable" (p. 45 ✓) |
| sample_representativeness | "non_representative_sample" (p. 45 ✓) |
| countries | ["online, unspecified"] (p. 45 ✓) |
| n_arm | 553 (p. 45 ✓) |
| arm_description | "Autonomous completion by a scripted browser-based agent using Qwen3 4B." (p. 45 ✓) |
| arm_notes | null |
| ai_model | "Qwen3-4B-Instruct-2507-4bit" (p. 45 ✓) |
| ai_role | "ai_only" (p. 45 ✓) |
| is_agentic | true (p. 45 ✓) |
| ai_measure | "experimental_access" (p. 45 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 58 result row(s) (15 reference-arm rows, 58 marked main). Quotes found: 189/195.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Cut detected | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Cut, row AI assistance |
| T1 | T1 | C | Cut detected | full sample |  | main | ✓ | 436 |  |  | -0.056 | 0.069 |  | Table A.7, col Cut, row AI assistance |
| T1 | C |  | Words | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Words, row AI assistance |
| T1 | T1 | C | Words | full sample |  | main | ✓ | 436 |  |  | 0.403*** | 0.066 | *** | Table A.7, col Words, row AI assistance |
| T1 | C |  | Paste detected | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Paste, row AI assistance |
| T1 | T1 | C | Paste detected | full sample |  | main | ✓ | 436 |  |  | 0.805*** | 0.062 | *** | Table A.7, col Paste, row AI assistance |
| T1 | C |  | Seconds per word | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Sec./word, row AI assistance |
| T1 | T1 | C | Seconds per word | full sample |  | main | ✓ | 436 |  |  | -0.200*** | 0.07 | *** | Table A.7, col Sec./word, row AI assistance |
| T1 | C |  | Deletion rate | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Delete rate, row AI assistance |
| T1 | T1 | C | Deletion rate | full sample |  | main | ✓ | 436 |  |  | -0.788*** | 0.063 | *** | Table A.7, col Delete rate, row AI assistance |
| T1 | C |  | Keystroke / char ratio | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Key/char, row AI assistance |
| T1 | T1 | C | Keystroke / char ratio | full sample |  | main | ✓ | 436 |  |  | -1.037*** | 0.058 | *** | Table A.7, col Key/char, row AI assistance |
| T1 | C |  | Similarity to AI baseline | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col AI sim., row AI assistance |
| T1 | T1 | C | Similarity to AI baseline | full sample |  | main | ✓ | 436 |  |  | 0.383*** | 0.065 | *** | Table A.7, col AI sim., row AI assistance |
| T1 | C |  | Typos flag | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Typos, row AI assistance |
| T1 | T1 | C | Typos flag | full sample |  | main | ✓ | 436 |  |  | -0.515*** | 0.066 | *** | Table A.7, col Typos, row AI assistance |
| T1 | C |  | N-gram novelty share | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col N-gram nov., row AI assistance |
| T1 | T1 | C | N-gram novelty share | full sample |  | main | ✓ | 436 |  |  | -0.329*** | 0.066 | *** | Table A.7, col N-gram nov., row AI assistance |
| T1 | C |  | Lexical TTR | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col TTR, row AI assistance |
| T1 | T1 | C | Lexical TTR | full sample |  | main | ✓ | 436 |  |  | 0.137** | 0.066 | ** | Table A.7, col TTR, row AI assistance |
| T1 | C |  | Lexical Yule's K | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Yule's K, row AI assistance |
| T1 | T1 | C | Lexical Yule's K | full sample |  | main | ✓ | 436 |  |  | -0.278*** | 0.065 | *** | Table A.7, col Yule's K, row AI assistance |
| T1 | C |  | Creativity index | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Creativ. index, row AI assistance |
| T1 | T1 | C | Creativity index | full sample |  | main | ✓ | 436 |  |  | -0.357*** | 0.066 | *** | Table A.7, col Creativ. index, row AI assistance |
| T1 | C |  | Peer originality | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Peer orig., row AI assistance |
| T1 | T1 | C | Peer originality | full sample |  | main | ✓ | 436 |  |  | -0.161** | 0.068 | ** | Table A.7, col Peer orig., row AI assistance |
| T1 | T1 | C | Cut detected | full sample |  | main | ✓ | 436 |  |  | -0.083 | 0.103 |  | Table A.8, col Cut, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Words | full sample |  | main | ✓ | 436 |  |  | 0.598*** | 0.098 | *** | Table A.8, col Words, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Paste detected | full sample |  | main | ✓ | 436 |  |  | 1.194*** | 0.093 | *** | Table A.8, col Paste, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Seconds per word | full sample |  | main | ✓ | 436 |  |  | -0.297*** | 0.104 | *** | Table A.8, col Sec./word, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Deletion rate | full sample |  | main | ✓ | 436 |  |  | -1.169*** | 0.093 | *** | Table A.8, col Delete rate, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Keystroke / char ratio | full sample |  | main | ✓ | 436 |  |  | -1.539*** | 0.083 | *** | Table A.8, col Key/char, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Similarity to AI baseline | full sample |  | main | ✓ | 436 |  |  | 0.568*** | 0.096 | *** | Table A.8, col AI sim., row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Typos flag | full sample |  | main | ✓ | 436 |  |  | -0.765*** | 0.097 | *** | Table A.8, col Typos, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | N-gram novelty share | full sample |  | main | ✓ | 436 |  |  | -0.488*** | 0.096 | *** | Table A.8, col N-gram nov., row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Lexical TTR | full sample |  | main | ✓ | 436 |  |  | 0.204** | 0.097 | ** | Table A.8, col TTR, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Lexical Yule's K | full sample |  | main | ✓ | 436 |  |  | -0.413*** | 0.096 | *** | Table A.8, col Yule's K, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Creativity index | full sample |  | main | ✓ | 436 |  |  | -0.530*** | 0.097 | *** | Table A.8, col Creativ. index, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Peer originality | full sample |  | main | ✓ | 436 |  |  | -0.240** | 0.101 | ** | Table A.8, col Peer orig., row Actual AI use (2SLS CACE) |
| T1 | T4 | C | Cut detected | full sample |  | main | ✓ | 406 |  |  | -0.137** | 0.069 | ** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Cut, row AI agent |
| T1 | T4 | C | Words | full sample |  | main | ✓ | 406 |  |  | 0.792*** | 0.062 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Words, row AI agent |
| T1 | T4 | C | Paste detected | full sample |  | main | ✓ | 406 |  |  | -0.321*** | 0.067 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Paste, row AI agent |
| T1 | T4 | C | Seconds per word | full sample |  | main | ✓ | 406 |  |  | -1.357*** | 0.05 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Sec./word, row AI agent |
| T1 | T4 | C | Deletion rate | full sample |  | main | ✓ | 406 |  |  | -1.481*** | 0.045 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Delete rate, row AI agent |
| T1 | T4 | C | Keystroke / char ratio | full sample |  | main | ✓ | 406 |  |  | -1.849*** | 0.026 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Key/char, row AI agent |
| T1 | T4 | C | Similarity to AI baseline | full sample |  | main | ✓ | 406 |  |  | 1.552*** | 0.04 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col AI sim., row AI agent |
| T1 | T4 | C | Typos flag | full sample |  | main | ✓ | 406 |  |  | -1.153*** | 0.055 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Typos, row AI agent |
| T1 | T4 | C | N-gram novelty share | full sample |  | main | ✓ | 406 |  |  | -1.075*** | 0.053 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col N-gram nov., row AI agent |
| T1 | T4 | C | Lexical TTR | full sample |  | main | ✓ | 406 |  |  | 0.456*** | 0.063 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col TTR, row AI agent |
| T1 | T4 | C | Lexical Yule's K | full sample |  | main | ✓ | 406 |  |  | -0.835*** | 0.058 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Yule's K, row AI agent |
| T1 | T4 | C | Creativity index | full sample |  | main | ✓ | 406 |  |  | -1.508*** | 0.041 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Creativ. index, row AI agent |
| T1 | T4 | C | Peer originality | full sample |  | main | ✓ | 406 |  |  | -1.464*** | 0.046 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Peer orig., row AI agent |
| T1 | C |  | Similarity to AI baseline | High prior AI familiarity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | High prior AI familiarity |  | main | ✓ |  |  |  | 0.492 |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | High prior AI familiarity |  | main | ✓ |  |  |  | 0.659 |  |  | text |
| T1 | C |  | Similarity to AI baseline | Low prior AI familiarity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | Low prior AI familiarity |  | main | ✓ |  |  |  | 0.125 |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | Low prior AI familiarity |  | main | ✓ |  |  |  | 0.236 |  |  | text |

### Checks: 31 failing, 184 warnings

- **fail** `study.period_start_year` quote_not_found: quote not found in the PDF text (p. 1): "Not stated"
- **fail** `study.period_end_year` quote_not_found: quote not found in the PDF text (p. 1): "Not stated"
- **fail** `study.focus_topic_secondary` quote_not_found: quote not found in the PDF text (p. 1): "Not applicable"
- **fail** `tasks[0].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 29): "Not applicable"
- **fail** `tasks[0].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 29): "Not applicable"
- **fail** `tasks[0].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 29): "Not applicable"
- **fail** `tasks[0].results[1].effect:effect_value` number_not_in_quote: effect_value = -0.056 does not appear in its quote
- **fail** `tasks[0].results[3].effect:effect_value` number_not_in_quote: effect_value = 0.403 does not appear in its quote
- **fail** `tasks[0].results[5].effect:effect_value` number_not_in_quote: effect_value = 0.805 does not appear in its quote
- **fail** `tasks[0].results[9].effect:effect_value` number_not_in_quote: effect_value = -0.788 does not appear in its quote
- **fail** `tasks[0].results[15].effect:effect_value` number_not_in_quote: effect_value = -0.515 does not appear in its quote
- **fail** `tasks[0].results[17].effect:effect_value` number_not_in_quote: effect_value = -0.329 does not appear in its quote
- **fail** `tasks[0].results[19].effect:effect_value` number_not_in_quote: effect_value = 0.137 does not appear in its quote
- **fail** `tasks[0].results[21].effect:effect_value` number_not_in_quote: effect_value = -0.278 does not appear in its quote
- **fail** `tasks[0].results[25].effect:effect_value` number_not_in_quote: effect_value = -0.161 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 2677 exceeds sample_size 1718
- **fail** `tasks[0].results[26]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[27]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[28]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[29]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[30]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[31]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[32]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[33]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[34]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[35]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[36]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[37]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[38]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[54]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[57]` duplicate_main: a second main row for the same estimand
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.069 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.062 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.068 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.093 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- …
