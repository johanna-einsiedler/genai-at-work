# Split extraction, a trial — Tracing AI Assistance and AI Agents in Survey Research (12a1cd676850)

Four passes run 2026-11-17 05:04 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 396,447 input and 163,063 output tokens, about $2.75. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Human respondent summary task | Participants read a short article and wrote a brief summary in their own words, followed by a comprehension question. | Participants recruited through CloudResearch Connect | p. 11 ✓ “In the survey, respondents completed a short survey that included an open-ended task: they read a brief article and then wrote a short summary in their own words.” |
| T2 | Synthetic AI agent summary task | Browser-based AI agents completed the same survey instrument and summary task as human respondents to benchmark fully automated responding. | Scripted browser-based agents using language models | p. 14 ✓ “we administered the same instrument to a scripted browser-based agent using gpt-4o-mini and, separately, the open-weight Qwen3 4B model” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | Control | Instructed not to use external AI tools | Human respondents | 428 | p. 12 ✓ “respondents assigned to the blocked-AI control condition (n=428)” | p. 11 ✓ “In the control condition, respondents were instructed not to use external AI tools.” |
| T1 | T1 |  |  | AI assistance | Provided with an optional embedded AI writing assistant | Human respondents | 436 | p. 12 ✓ “respondents assigned to the standard AI-access condition (n=436)” | p. 11 ✓ “In the treatment condition, respondents were informed that an AI writing assistant was available and that its use was entirely optional.” |
| T2 | T1 |  |  | AI assistance (low quality) | Provided with an embedded AI writing assistant that produced low quality summaries | Human respondents | 438 | p. 12 ✓ “a low-quality AI condition (n = 438)” | p. 12 ✓ “two additional treatment arms that varied the framing and perceived quality of the AI tool.” |
| T3 | T1 |  |  | AI assistance + employer intent | Provided with AI assistance framed with long-term automation employer intent | Human respondents | 416 | p. 12 ✓ “a long-term automation framing condition (n = 416)” | p. 12 ✓ “two additional treatment arms that varied the framing and perceived quality of the AI tool.” |
| T4 | T2 |  |  | AI agent (GPT) | Fully automated survey completion using a browser-based agent driven by GPT-4o-mini | Scripted browser-based agents | 406 | p. 19 ✓ “406 have valid generated summaries and enter the agent analyses” | p. 14 ✓ “we administered the same instrument to a scripted browser-based agent using gpt-4o-mini” |
| T5 | T2 |  |  | Qwen AI agent | Fully automated survey completion using a browser-based agent driven by Qwen3 4B | Scripted browser-based agents | 553 | p. 46 ✓ “This leaves 553 substantive Qwen-agent responses” | p. 46 ✓ “we repeated the data collection using the open-weight Qwen3-4B-Instruct-2507-4bit model” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_sub_resp | Submitted written response | percentage points | up | behaviour |  | other | worker | Survey completion log recording presence of text | p. 26 ✓ “Task submission was 87.2% in the control group and 90.4% in the standard AI-assistance group.” |
| o_fin_comp | Final survey completion | percentage points | up | behaviour |  | other | worker | Survey completion log tracking final submission | p. 26 ✓ “Final completion rates were 85.8% and 87.2%, respectively.” |
| o_fin_comp_text | Final completion among text submitters | percentage points | up | behaviour |  | other | worker | Survey completion log conditional on text submission | p. 27 ✓ “Among respondents who submitted text, the AI-assistance group was 1.9 percentage points less likely to complete the remaining survey” |
| o_chat_users | Chat users / Use rate | % | up | behaviour |  | adoption_usage | worker | Interaction log tracking nonempty messages to chatbot | p. 28 ✓ “A respondent is classified as an AI user if they submitted at least one nonempty message to the study-provided chatbot.” |
| o_mean_msg | Mean messages (users) | count | up | behaviour |  | adoption_usage | worker | Interaction log tracking messages to chatbot | p. 28 ✓ “Among users, respondents submitted approximately 2.4–2.8 messages on average.” |
| o_words | Words | Standardized count | neutral | performance | output_count | productivity_time | output | Word count of the final submitted summary | p. 3 ✓ “The behavioral measures draw on response-process paradata, including keystrokes, revisions, paste activity, and task timing.” |
| o_sec_word | Seconds per word | Standardized seconds | down | performance | duration | productivity_time | worker | Task time divided by final word count | p. 3 ✓ “The behavioral measures draw on response-process paradata, including keystrokes, revisions, paste activity, and task timing.” |
| o_key_char | Keystroke / char ratio | Standardized ratio | neutral | behaviour |  | other | worker | Ratio of total key presses to final characters | p. 3 ✓ “The behavioral measures draw on response-process paradata, including keystrokes, revisions, paste activity, and task timing.” |
| o_del_rate | Deletion rate | Standardized rate | neutral | behaviour |  | other | worker | Derived from parsed keystroke log measuring deletion keys | p. 3 ✓ “The behavioral measures draw on response-process paradata, including keystrokes, revisions, paste activity, and task timing.” |
| o_paste | Paste detected | Standardized flag | neutral | behaviour |  | other | worker | Indicator denoting whether a paste action occurred | p. 3 ✓ “The behavioral measures draw on response-process paradata, including keystrokes, revisions, paste activity, and task timing.” |
| o_cut | Cut detected | Standardized flag | neutral | behaviour |  | other | worker | Indicator denoting whether a cut action occurred | p. 3 ✓ “The behavioral measures draw on response-process paradata, including keystrokes, revisions, paste activity, and task timing.” |
| o_sim_ai | Similarity to AI baseline | Standardized cosine similarity | neutral | performance | other | other | output | Semantic similarity between response and AI benchmark embeddings | p. 7 ✓ “The AI signature category measures how closely a respondent’s answer resembles benchmark AI output for the same prompt.” |
| o_typos | Typos flag | Standardized flag | down | performance | error_count | productivity_quality | output | Evaluator identified typos via LLM judge | p. 7 ✓ “We then assess the apparent quality of the final response—including its clarity, accuracy, and presence of typographical errors” |
| o_peer_orig | Peer originality | Standardized cosine distance | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Embedding distance between response and centroid of peer summaries | p. 8 ✓ “peer originality, defined as the cosine distance—one minus cosine similarity—between each response’s embedding and the centroid of the embeddings for eligible responses.” |
| o_creativity | Creativity index | Standardized index | up | performance | rating | productivity_quality | output | Composite score aggregating novelty, faithfulness, lexical diversity, etc. | p. 39 ✓ “These originality components are aggregated into a composite Creativity Index after topic-specific standardization.” |
| o_ttr | Lexical TTR | Standardized ratio | up | performance | other | output_diversity | output | Type-token ratio calculated from text | p. 8 ✓ “Measures such as the type-token ratio, Yule’s K, and n-gram novelty capture how varied or formulaic the writing is.” |
| o_yules_k | Lexical Yule's K | Standardized statistic | down | performance | other | output_diversity | output | Yule's K statistic calculated from text | p. 8 ✓ “Measures such as the type-token ratio, Yule’s K, and n-gram novelty capture how varied or formulaic the writing is.” |
| o_ngram_nov | N-gram novelty share | Standardized share | up | performance | other | output_diversity | output | Proportion of bigrams/trigrams not present in original article | p. 8 ✓ “Measures such as the type-token ratio, Yule’s K, and n-gram novelty capture how varied or formulaic the writing is.” |
| o_sim_art | Similarity to article | Standardized cosine similarity | up | performance | other | other | output | Similarity between response and original article text | p. 8 ✓ “We additionally measure each response’s similarity to the original article, a task-specific proxy for source alignment enabled by the common source text.” |
| o_clarity | Clarity / coherence | Standardized score | up | performance | rating | productivity_quality | output | Structured 1-5 ratings provided by an LLM judge | p. 40 ✓ “Each participant summary is scored against the reference article on clarity and coherence, factual accuracy, use of own words, and typographical quality.” |
| o_accuracy | Accuracy | Standardized score | up | performance | rating | productivity_quality | output | Structured 1-5 ratings provided by an LLM judge | p. 40 ✓ “Each participant summary is scored against the reference article on clarity and coherence, factual accuracy, use of own words, and typographical quality.” |
| o_comp_acc | Comprehension accuracy | Percentage points | up | performance | pass_rate | productivity_quality | worker | Correct response to post-task comprehension question | p. 30 ✓ “After completing the writing task, participants answered a comprehension question about the article.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o_sub_resp | full sample |  | ai_vs_no_ai |  | Table A.2, Table A.3 | In Human respondent summary task, AI assistance versus Control on Submitted written response, for full sample. | p. 12 ✓ “Text-submission and final-completion rates did not differ significantly between the Control and the AI-access condition” |
| e2 | T1 | T1 vs C | o_fin_comp | full sample |  | ai_vs_no_ai |  | Table A.2, Table A.3 | In Human respondent summary task, AI assistance versus Control on Final survey completion, for full sample. | p. 12 ✓ “Text-submission and final-completion rates did not differ significantly between the Control and the AI-access condition” |
| e3 | T1 | T1 vs C | o_fin_comp_text | full sample |  | ai_vs_no_ai |  | Table A.2, Table A.3 | In Human respondent summary task, AI assistance versus Control on Final completion among text submitters, for full sample. | p. 27 ✓ “Among respondents who submitted text, the AI-assistance group was 1.9 percentage points less likely to complete the remaining survey” |
| e4 | T1 | T2 vs C | o_sub_resp | full sample |  | ai_vs_no_ai |  | Table A.3 | In Human respondent summary task, AI assistance (low quality) versus Control on Submitted written response, for full sample. | p. 27 ✓ “Pairwise retention comparisons with the control group” |
| e5 | T1 | T2 vs C | o_fin_comp | full sample |  | ai_vs_no_ai |  | Table A.3 | In Human respondent summary task, AI assistance (low quality) versus Control on Final survey completion, for full sample. | p. 27 ✓ “Pairwise retention comparisons with the control group” |
| e6 | T1 | T2 vs C | o_fin_comp_text | full sample |  | ai_vs_no_ai |  | Table A.3 | In Human respondent summary task, AI assistance (low quality) versus Control on Final completion among text submitters, for full sample. | p. 27 ✓ “Pairwise retention comparisons with the control group” |
| e7 | T1 | T3 vs C | o_sub_resp | full sample |  | ai_vs_no_ai |  | Table A.3 | In Human respondent summary task, AI assistance + employer intent versus Control on Submitted written response, for full sample. | p. 27 ✓ “Pairwise retention comparisons with the control group” |
| e8 | T1 | T3 vs C | o_fin_comp | full sample |  | ai_vs_no_ai |  | Table A.3 | In Human respondent summary task, AI assistance + employer intent versus Control on Final survey completion, for full sample. | p. 27 ✓ “Pairwise retention comparisons with the control group” |
| e9 | T1 | T3 vs C | o_fin_comp_text | full sample |  | ai_vs_no_ai |  | Table A.3 | In Human respondent summary task, AI assistance + employer intent versus Control on Final completion among text submitters, for full sample. | p. 27 ✓ “Pairwise retention comparisons with the control group” |
| e10 | T1 | T1 vs C | o_sub_resp | Female vs complement |  | interaction |  | Table A.4 | In Human respondent summary task, AI assistance versus Control on Submitted written response, for Female vs complement. | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| e11 | T1 | T1 vs C | o_fin_comp | Female vs complement |  | interaction |  | Table A.4 | In Human respondent summary task, AI assistance versus Control on Final survey completion, for Female vs complement. | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| e12 | T1 | T1 vs C | o_sub_resp | Age 46 or older vs complement |  | interaction |  | Table A.4 | In Human respondent summary task, AI assistance versus Control on Submitted written response, for Age 46 or older vs complement. | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| e13 | T1 | T1 vs C | o_fin_comp | Age 46 or older vs complement |  | interaction |  | Table A.4 | In Human respondent summary task, AI assistance versus Control on Final survey completion, for Age 46 or older vs complement. | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| e14 | T1 | T1 vs C | o_sub_resp | No bachelor's degree vs complement |  | interaction |  | Table A.4 | In Human respondent summary task, AI assistance versus Control on Submitted written response, for No bachelor's degree vs complement. | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| e15 | T1 | T1 vs C | o_fin_comp | No bachelor's degree vs complement |  | interaction |  | Table A.4 | In Human respondent summary task, AI assistance versus Control on Final survey completion, for No bachelor's degree vs complement. | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| e16 | T1 | T1 vs C | o_sub_resp | Non-White vs complement |  | interaction |  | Table A.4 | In Human respondent summary task, AI assistance versus Control on Submitted written response, for Non-White vs complement. | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| e17 | T1 | T1 vs C | o_fin_comp | Non-White vs complement |  | interaction |  | Table A.4 | In Human respondent summary task, AI assistance versus Control on Final survey completion, for Non-White vs complement. | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| e18 | T1 | T1 vs C | o_sub_resp | Hispanic/Latino vs complement |  | interaction |  | Table A.4 | In Human respondent summary task, AI assistance versus Control on Submitted written response, for Hispanic/Latino vs complement. | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| e19 | T1 | T1 vs C | o_fin_comp | Hispanic/Latino vs complement |  | interaction |  | Table A.4 | In Human respondent summary task, AI assistance versus Control on Final survey completion, for Hispanic/Latino vs complement. | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| e20 | T1 | T1 vs C | o_sub_resp | Not currently working vs complement |  | interaction |  | Table A.4 | In Human respondent summary task, AI assistance versus Control on Submitted written response, for Not currently working vs complement. | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| e21 | T1 | T1 vs C | o_fin_comp | Not currently working vs complement |  | interaction |  | Table A.4 | In Human respondent summary task, AI assistance versus Control on Final survey completion, for Not currently working vs complement. | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| e22 | T1 | T1 vs C | o_chat_users | full sample |  | ai_vs_no_ai |  | Table A.5 | In Human respondent summary task, AI assistance versus Control on Chat users / Use rate, for full sample. | p. 28 ✓ “Use of the study-provided AI assistant by randomized assignment arm” |
| e23 | T1 | T1 vs C | o_mean_msg | full sample |  | ai_vs_no_ai |  | Table A.5 | In Human respondent summary task, AI assistance versus Control on Mean messages (users), for full sample. | p. 28 ✓ “Use of the study-provided AI assistant by randomized assignment arm” |
| e24 | T1 | T2 vs C | o_chat_users | full sample |  | ai_vs_no_ai |  | Table A.5 | In Human respondent summary task, AI assistance (low quality) versus Control on Chat users / Use rate, for full sample. | p. 28 ✓ “Use of the study-provided AI assistant by randomized assignment arm” |
| e25 | T1 | T2 vs C | o_mean_msg | full sample |  | ai_vs_no_ai |  | Table A.5 | In Human respondent summary task, AI assistance (low quality) versus Control on Mean messages (users), for full sample. | p. 28 ✓ “Use of the study-provided AI assistant by randomized assignment arm” |
| e26 | T1 | T3 vs C | o_chat_users | full sample |  | ai_vs_no_ai |  | Table A.5 | In Human respondent summary task, AI assistance + employer intent versus Control on Chat users / Use rate, for full sample. | p. 28 ✓ “Use of the study-provided AI assistant by randomized assignment arm” |
| e27 | T1 | T3 vs C | o_mean_msg | full sample |  | ai_vs_no_ai |  | Table A.5 | In Human respondent summary task, AI assistance + employer intent versus Control on Mean messages (users), for full sample. | p. 28 ✓ “Use of the study-provided AI assistant by randomized assignment arm” |
| e28 | T1 | T1 vs C | o_words | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Words, for full sample. | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| e29 | T1 | T1 vs C | o_sec_word | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Seconds per word, for full sample. | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| e30 | T1 | T1 vs C | o_key_char | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Keystroke / char ratio, for full sample. | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| e31 | T1 | T1 vs C | o_del_rate | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Deletion rate, for full sample. | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| e32 | T1 | T1 vs C | o_paste | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Paste detected, for full sample. | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| e33 | T1 | T1 vs C | o_cut | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Cut detected, for full sample. | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| e34 | T1 | T1 vs C | o_sim_ai | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.30, Figure A.31, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Similarity to AI baseline, for full sample. | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| e35 | T1 | T1 vs C | o_typos | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.30, Figure A.31, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Typos flag, for full sample. | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| e36 | T1 | T1 vs C | o_peer_orig | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Peer originality, for full sample. | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| e37 | T1 | T1 vs C | o_creativity | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Creativity index, for full sample. | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| e38 | T1 | T1 vs C | o_ttr | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Lexical TTR, for full sample. | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| e39 | T1 | T1 vs C | o_yules_k | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Lexical Yule's K, for full sample. | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| e40 | T1 | T1 vs C | o_ngram_nov | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Human respondent summary task, AI assistance versus Control on N-gram novelty share, for full sample. | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| e41 | T1 | T1 vs C | o_words | Compliers (actual AI use) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Words, for Compliers (actual AI use). | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| e42 | T1 | T1 vs C | o_sec_word | Compliers (actual AI use) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Seconds per word, for Compliers (actual AI use). | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| e43 | T1 | T1 vs C | o_key_char | Compliers (actual AI use) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Keystroke / char ratio, for Compliers (actual AI use). | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| e44 | T1 | T1 vs C | o_del_rate | Compliers (actual AI use) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Deletion rate, for Compliers (actual AI use). | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| e45 | T1 | T1 vs C | o_paste | Compliers (actual AI use) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Paste detected, for Compliers (actual AI use). | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| e46 | T1 | T1 vs C | o_cut | Compliers (actual AI use) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Cut detected, for Compliers (actual AI use). | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| e47 | T1 | T1 vs C | o_sim_ai | Compliers (actual AI use) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.30, Figure A.31, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Similarity to AI baseline, for Compliers (actual AI use). | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| e48 | T1 | T1 vs C | o_typos | Compliers (actual AI use) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.30, Figure A.31, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Typos flag, for Compliers (actual AI use). | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| e49 | T1 | T1 vs C | o_peer_orig | Compliers (actual AI use) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Peer originality, for Compliers (actual AI use). | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| e50 | T1 | T1 vs C | o_creativity | Compliers (actual AI use) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Creativity index, for Compliers (actual AI use). | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| e51 | T1 | T1 vs C | o_ttr | Compliers (actual AI use) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Lexical TTR, for Compliers (actual AI use). | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| e52 | T1 | T1 vs C | o_yules_k | Compliers (actual AI use) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.34 | In Human respondent summary task, AI assistance versus Control on Lexical Yule's K, for Compliers (actual AI use). | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| e53 | T1 | T1 vs C | o_ngram_nov | Compliers (actual AI use) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.34 | In Human respondent summary task, AI assistance versus Control on N-gram novelty share, for Compliers (actual AI use). | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| e54 | T1 | T1 vs C | o_sim_art | full sample |  | ai_vs_no_ai |  | Figure A.21, Figure A.22 | In Human respondent summary task, AI assistance versus Control on Similarity to article, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e55 | T1 | T1 vs C | o_clarity | full sample |  | ai_vs_no_ai |  | Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In Human respondent summary task, AI assistance versus Control on Clarity / coherence, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e56 | T1 | T1 vs C | o_accuracy | full sample |  | ai_vs_no_ai |  | Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In Human respondent summary task, AI assistance versus Control on Accuracy, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e57 | T1 | T2 vs C | o_words | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Words, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e58 | T1 | T2 vs C | o_sec_word | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Seconds per word, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e59 | T1 | T2 vs C | o_key_char | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Keystroke / char ratio, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e60 | T1 | T2 vs C | o_del_rate | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Deletion rate, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e61 | T1 | T2 vs C | o_paste | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Paste detected, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e62 | T1 | T2 vs C | o_cut | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Cut detected, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e63 | T1 | T2 vs C | o_sim_ai | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Similarity to AI baseline, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e64 | T1 | T2 vs C | o_typos | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Typos flag, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e65 | T1 | T2 vs C | o_peer_orig | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Peer originality, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e66 | T1 | T2 vs C | o_creativity | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Creativity index, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e67 | T1 | T2 vs C | o_ttr | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Lexical TTR, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e68 | T1 | T2 vs C | o_yules_k | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Lexical Yule's K, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e69 | T1 | T2 vs C | o_ngram_nov | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on N-gram novelty share, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e70 | T1 | T2 vs C | o_sim_art | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Similarity to article, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e71 | T1 | T2 vs C | o_clarity | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Clarity / coherence, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e72 | T1 | T2 vs C | o_accuracy | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance (low quality) versus Control on Accuracy, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e73 | T1 | T3 vs C | o_words | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Words, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e74 | T1 | T3 vs C | o_sec_word | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Seconds per word, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e75 | T1 | T3 vs C | o_key_char | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Keystroke / char ratio, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e76 | T1 | T3 vs C | o_del_rate | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Deletion rate, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e77 | T1 | T3 vs C | o_paste | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Paste detected, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e78 | T1 | T3 vs C | o_cut | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Cut detected, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e79 | T1 | T3 vs C | o_sim_ai | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Similarity to AI baseline, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e80 | T1 | T3 vs C | o_typos | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Typos flag, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e81 | T1 | T3 vs C | o_peer_orig | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Peer originality, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e82 | T1 | T3 vs C | o_creativity | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Creativity index, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e83 | T1 | T3 vs C | o_ttr | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Lexical TTR, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e84 | T1 | T3 vs C | o_yules_k | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Lexical Yule's K, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e85 | T1 | T3 vs C | o_ngram_nov | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on N-gram novelty share, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e86 | T1 | T3 vs C | o_sim_art | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Similarity to article, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e87 | T1 | T3 vs C | o_clarity | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Clarity / coherence, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e88 | T1 | T3 vs C | o_accuracy | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Human respondent summary task, AI assistance + employer intent versus Control on Accuracy, for full sample. | p. 31 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| e89 | T1 | T1 vs C | o_comp_acc | full sample |  | ai_vs_no_ai |  | Figure A.23 | In Human respondent summary task, AI assistance versus Control on Comprehension accuracy, for full sample. | p. 32 ✓ “Each point compares one AI condition with the shared human control baseline in a separate linear probability model” |
| e90 | T1 | T2 vs C | o_comp_acc | full sample |  | ai_vs_no_ai |  | Figure A.23 | In Human respondent summary task, AI assistance (low quality) versus Control on Comprehension accuracy, for full sample. | p. 32 ✓ “Each point compares one AI condition with the shared human control baseline in a separate linear probability model” |
| e91 | T1 | T3 vs C | o_comp_acc | full sample |  | ai_vs_no_ai |  | Figure A.23 | In Human respondent summary task, AI assistance + employer intent versus Control on Comprehension accuracy, for full sample. | p. 32 ✓ “Each point compares one AI condition with the shared human control baseline in a separate linear probability model” |
| e92 | T2 | T4 vs C | o_comp_acc | full sample |  | ai_vs_no_ai |  | Figure A.23 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Comprehension accuracy, for full sample. | p. 32 ✓ “Each point compares one AI condition with the shared human control baseline in a separate linear probability model” |
| e93 | T2 | T4 vs C | o_words | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.34 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Words, for full sample. | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| e94 | T2 | T4 vs C | o_sec_word | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.34 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Seconds per word, for full sample. | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| e95 | T2 | T4 vs C | o_key_char | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.34 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Keystroke / char ratio, for full sample. | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| e96 | T2 | T4 vs C | o_del_rate | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.34 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Deletion rate, for full sample. | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| e97 | T2 | T4 vs C | o_paste | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.34 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Paste detected, for full sample. | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| e98 | T2 | T4 vs C | o_cut | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.34 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Cut detected, for full sample. | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| e99 | T2 | T4 vs C | o_sim_ai | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.30, Figure A.31, Figure A.34 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Similarity to AI baseline, for full sample. | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| e100 | T2 | T4 vs C | o_typos | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.30, Figure A.31, Figure A.34 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Typos flag, for full sample. | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| e101 | T2 | T4 vs C | o_peer_orig | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.34 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Peer originality, for full sample. | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| e102 | T2 | T4 vs C | o_creativity | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.34 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Creativity index, for full sample. | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| e103 | T2 | T4 vs C | o_ttr | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.34 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Lexical TTR, for full sample. | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| e104 | T2 | T4 vs C | o_yules_k | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.34 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Lexical Yule's K, for full sample. | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| e105 | T2 | T4 vs C | o_ngram_nov | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.34 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on N-gram novelty share, for full sample. | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| e106 | T2 | T4 vs C | o_clarity | full sample |  | ai_vs_no_ai |  | Figure A.30, Figure A.31 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Clarity / coherence, for full sample. | p. 43 ✓ “Blue triangles compare valid AI-agent responses with the Baseline Control group.” |
| e107 | T2 | T4 vs C | o_accuracy | full sample |  | ai_vs_no_ai |  | Figure A.30, Figure A.31 | In Synthetic AI agent summary task, AI agent (GPT) versus Control on Accuracy, for full sample. | p. 43 ✓ “Blue triangles compare valid AI-agent responses with the Baseline Control group.” |
| e108 | T2 | T5 vs C | o_words | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Synthetic AI agent summary task, Qwen AI agent versus Control on Words, for full sample. | p. 46 ✓ “The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| e109 | T2 | T5 vs C | o_sec_word | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Synthetic AI agent summary task, Qwen AI agent versus Control on Seconds per word, for full sample. | p. 46 ✓ “The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| e110 | T2 | T5 vs C | o_key_char | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Synthetic AI agent summary task, Qwen AI agent versus Control on Keystroke / char ratio, for full sample. | p. 46 ✓ “The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| e111 | T2 | T5 vs C | o_del_rate | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Synthetic AI agent summary task, Qwen AI agent versus Control on Deletion rate, for full sample. | p. 46 ✓ “The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| e112 | T2 | T5 vs C | o_paste | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Synthetic AI agent summary task, Qwen AI agent versus Control on Paste detected, for full sample. | p. 46 ✓ “The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| e113 | T2 | T5 vs C | o_cut | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Synthetic AI agent summary task, Qwen AI agent versus Control on Cut detected, for full sample. | p. 46 ✓ “The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| e114 | T2 | T5 vs C | o_sim_ai | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Synthetic AI agent summary task, Qwen AI agent versus Control on Similarity to AI baseline, for full sample. | p. 46 ✓ “The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| e115 | T2 | T5 vs C | o_typos | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Synthetic AI agent summary task, Qwen AI agent versus Control on Typos flag, for full sample. | p. 46 ✓ “The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| e116 | T2 | T5 vs C | o_peer_orig | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Synthetic AI agent summary task, Qwen AI agent versus Control on Peer originality, for full sample. | p. 46 ✓ “The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| e117 | T2 | T5 vs C | o_creativity | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Synthetic AI agent summary task, Qwen AI agent versus Control on Creativity index, for full sample. | p. 46 ✓ “The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| e118 | T2 | T5 vs C | o_ttr | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Synthetic AI agent summary task, Qwen AI agent versus Control on Lexical TTR, for full sample. | p. 46 ✓ “The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| e119 | T2 | T5 vs C | o_yules_k | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Synthetic AI agent summary task, Qwen AI agent versus Control on Lexical Yule's K, for full sample. | p. 46 ✓ “The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| e120 | T2 | T5 vs C | o_ngram_nov | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Synthetic AI agent summary task, Qwen AI agent versus Control on N-gram novelty share, for full sample. | p. 46 ✓ “The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| e121 | T1 | T1 vs C | o_words | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Words, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e122 | T1 | T1 vs C | o_words | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Words, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e123 | T1 | T1 vs C | o_sec_word | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Seconds per word, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e124 | T1 | T1 vs C | o_sec_word | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Seconds per word, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e125 | T1 | T1 vs C | o_key_char | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Keystroke / char ratio, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e126 | T1 | T1 vs C | o_key_char | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Keystroke / char ratio, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e127 | T1 | T1 vs C | o_del_rate | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Deletion rate, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e128 | T1 | T1 vs C | o_del_rate | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Deletion rate, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e129 | T1 | T1 vs C | o_paste | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Paste detected, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e130 | T1 | T1 vs C | o_paste | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Paste detected, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e131 | T1 | T1 vs C | o_cut | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Cut detected, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e132 | T1 | T1 vs C | o_cut | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Cut detected, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e133 | T1 | T1 vs C | o_sim_ai | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Similarity to AI baseline, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e134 | T1 | T1 vs C | o_sim_ai | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Similarity to AI baseline, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e135 | T1 | T1 vs C | o_typos | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Typos flag, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e136 | T1 | T1 vs C | o_typos | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Typos flag, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e137 | T1 | T1 vs C | o_peer_orig | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Peer originality, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e138 | T1 | T1 vs C | o_peer_orig | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Peer originality, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e139 | T1 | T1 vs C | o_creativity | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Creativity index, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e140 | T1 | T1 vs C | o_creativity | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Creativity index, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e141 | T1 | T1 vs C | o_ttr | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Lexical TTR, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e142 | T1 | T1 vs C | o_ttr | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Lexical TTR, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e143 | T1 | T1 vs C | o_yules_k | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Lexical Yule's K, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e144 | T1 | T1 vs C | o_yules_k | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Lexical Yule's K, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e145 | T1 | T1 vs C | o_ngram_nov | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on N-gram novelty share, for High prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e146 | T1 | T1 vs C | o_ngram_nov | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on N-gram novelty share, for Low prior AI familiarity. | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e147 | T1 | T1 vs C | o_words | High prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Words, for High prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e148 | T1 | T1 vs C | o_words | Low prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Words, for Low prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e149 | T1 | T1 vs C | o_sec_word | High prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Seconds per word, for High prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e150 | T1 | T1 vs C | o_sec_word | Low prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Seconds per word, for Low prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e151 | T1 | T1 vs C | o_key_char | High prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Keystroke / char ratio, for High prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e152 | T1 | T1 vs C | o_key_char | Low prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Keystroke / char ratio, for Low prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e153 | T1 | T1 vs C | o_del_rate | High prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Deletion rate, for High prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e154 | T1 | T1 vs C | o_del_rate | Low prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Deletion rate, for Low prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e155 | T1 | T1 vs C | o_paste | High prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Paste detected, for High prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e156 | T1 | T1 vs C | o_paste | Low prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Paste detected, for Low prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e157 | T1 | T1 vs C | o_cut | High prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Cut detected, for High prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e158 | T1 | T1 vs C | o_cut | Low prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Cut detected, for Low prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e159 | T1 | T1 vs C | o_sim_ai | High prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Similarity to AI baseline, for High prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e160 | T1 | T1 vs C | o_sim_ai | Low prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Similarity to AI baseline, for Low prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e161 | T1 | T1 vs C | o_typos | High prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Typos flag, for High prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e162 | T1 | T1 vs C | o_typos | Low prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Typos flag, for Low prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e163 | T1 | T1 vs C | o_peer_orig | High prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Peer originality, for High prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e164 | T1 | T1 vs C | o_peer_orig | Low prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Peer originality, for Low prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e165 | T1 | T1 vs C | o_creativity | High prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Creativity index, for High prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e166 | T1 | T1 vs C | o_creativity | Low prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Creativity index, for Low prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e167 | T1 | T1 vs C | o_ttr | High prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Lexical TTR, for High prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e168 | T1 | T1 vs C | o_ttr | Low prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Lexical TTR, for Low prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e169 | T1 | T1 vs C | o_yules_k | High prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Lexical Yule's K, for High prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e170 | T1 | T1 vs C | o_yules_k | Low prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on Lexical Yule's K, for Low prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e171 | T1 | T1 vs C | o_ngram_nov | High prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on N-gram novelty share, for High prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| e172 | T1 | T1 vs C | o_ngram_nov | Low prior AI familiarity compliers (actual AI use) |  | ai_vs_no_ai |  | Figure A.35 | In Human respondent summary task, AI assistance versus Control on N-gram novelty share, for Low prior AI familiarity compliers (actual AI use). | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |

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

*Notes:* Notes: Percentages use the number assigned to each experimental arm as the denominator. Task attrition indicates that the respondent was assigned to a condition but did not submit a written response. "Text submitted; final incomplete" identifies respondents who submitted text but did not complete the remainder of the survey. The final-analysis column contains respondents who both submitted text and completed the survey.

### Table A.2 (p. 27) — Tests of differential attrition

Cells found on the page: 21/21 (table_cells).

| Stage | Control retention | AI-assistance retention | Difference | 95% CI | Four-arm test | Omnibus p | Fisher p |
|---|---|---|---|---|---|---|---|
| Submitted written response | 87.2% | 90.4% | +3.2 pp | [-0.7, 7.1] | χ2(3) = 6.45 | .092 | .110 |
| Final survey completion | 85.8% | 87.2% | +1.4 pp | [-2.8, 5.7] | χ2(3) = 4.68 | .197 | .519 |
| Final completion among text submitters | 98.4% | 96.5% | -1.9 pp | [-4.0, 0.1] | χ2(3) = 3.56 | .313 | .090 |

*Notes:* Notes: Retention differences compare standard AI assistance with Control and are expressed in percentage points; positive estimates indicate higher retention under AI assistance. The four-arm columns report Pearson chi-squared tests comparing all randomized conditions. Fisher p-values test the standard AI-assistance-versus-Control comparison. The first two outcomes use all assigned respondents as the denominator. The third is conditional on having submitted a written response.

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

*Notes:* Notes: Entries are percentage-point differences in retention relative to Control. Positive values indicate higher retention than in Control. Unadjusted p-values are from Fisher exact tests. Holm-adjusted p-values correct for the three treatment-versus-Control comparisons separately within each retention outcome. Final completion among text submitters is conditional on submitting a written response.

### Table A.4 (p. 28) — Subgroup heterogeneity in retention under AI assistance

Cells found on the page: 60/60 (table_cells).

| Stage | Subgroup | Control retention | AI-assistance retention | AI - Control | 95% CI | Heterogeneity p | Holm-adjusted p |
|---|---|---|---|---|---|---|---|
| Submitted written response | Female | 88.4% | 88.6% | +0.2 pp | [-5.1, 5.5] | .088 | .530 |
| Submitted written response | Age 46 or older | 85.4% | 91.2% | +5.8 pp | [-0.3, 11.9] | .267 | 1.000 |
| Submitted written response | No bachelor’s degree | 85.5% | 88.2% | +2.7 pp | [-3.7, 9.1] | .771 | 1.000 |
| Submitted written response | Non-White | 88.1% | 90.6% | +2.6 pp | [-4.0, 9.2] | .802 | 1.000 |
| Submitted written response | Hispanic/Latino | 93.5% | 97.3% | +3.8 pp | [-5.0, 12.7] | .920 | 1.000 |
| Submitted written response | Not currently working | 87.8% | 88.3% | +0.5 pp | [-7.3, 8.3] | .427 | 1.000 |
| Final survey completion | Female | 86.5% | 85.4% | -1.2 pp | [-7.0, 4.6] | .172 | 1.000 |
| Final survey completion | Age 46 or older | 83.4% | 86.3% | +2.9 pp | [-3.9, 9.7] | .583 | 1.000 |
| Final survey completion | No bachelor’s degree | 83.6% | 85.2% | +1.6 pp | [-5.3, 8.4] | .996 | 1.000 |
| Final survey completion | Non-White | 86.9% | 87.5% | +0.6 pp | [-6.6, 7.7] | .766 | 1.000 |
| Final survey completion | Hispanic/Latino | 91.3% | 94.6% | +3.3 pp | [-7.7, 14.2] | .754 | 1.000 |
| Final survey completion | Not currently working | 86.5% | 85.8% | -0.7 pp | [-9.0, 7.7] | .570 | 1.000 |

*Notes:* Notes: The analysis is limited to the preregistered comparison between Control and standard AI assistance. The displayed retention rates apply to respondents belonging to the indicated subgroup. The AI-minus-Control column reports the subgroup-specific retention difference. Heterogeneity p-values test the interaction between AI assignment and subgroup membership in a linear-probability model with HC1 robust standard errors; they therefore test whether the treatment effect differs between the indicated subgroup and its complement. Holm adjustments are applied separately to the task-submission and final-completion families.

### Table A.5 (p. 28) — Use of the study-provided AI assistant by randomized assignment arm

Cells found on the page: 15/15 (table_cells).

| Assignment arm | N | Chat users | Use rate | Mean messages (users) |
|---|---|---|---|---|
| Control | 428 | 0 | 0.0% | NA |
| AI assistance | 436 | 294 | 67.4% | 2.60 |
| AI assistance (low quality) | 438 | 284 | 64.8% | 2.76 |
| AI assistance + employer intent | 416 | 269 | 64.7% | 2.45 |

*Notes:* Notes: "Chat users" are respondents who submitted at least one nonempty message to the study-provided chatbot. The use rate is the proportion of respondents in each assignment arm who did so. Mean messages are calculated among chatbot users only. Control respondents did not have access to the study-provided chatbot; the table does not capture possible use of external AI tools.

### Table A.6 (p. 53) — False-positive and false-negative rates across classifier thresholds

Cells found on the page: 24/24 (table_cells).

| Comparison | Threshold 0.45 FPR | Threshold 0.45 FNR | Threshold 0.55 FPR | Threshold 0.55 FNR | Threshold 0.60 FPR | Threshold 0.60 FNR | Threshold 0.90 FPR | Threshold 0.90 FNR |
|---|---|---|---|---|---|---|---|---|
| AI Usage vs Control | 0.047 | 0.190 | 0.035 | 0.231 | 0.026 | 0.259 | 0.000 | 0.595 |
| AI Assistance vs Control | 0.126 | 0.335 | 0.049 | 0.374 | 0.042 | 0.388 | 0.005 | 0.562 |
| AI Agent or AI Assistance vs Control | 0.058 | 0.192 | 0.037 | 0.201 | 0.033 | 0.204 | 0.005 | 0.305 |

*Notes:* Notes: Each comparison uses OOF scores from its own best-performing classifier. A response is classified as positive when its score is greater than or equal to the stated threshold. FPR is the number of Baseline Control responses classified as positive divided by the total number of Baseline Control responses. FNR is the number of positive-class responses classified as Control divided by the total number of positive-class responses. The positive class is defined separately for each row as indicated by the comparison label.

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

*Notes:* Notes: Standard errors in parentheses; HC1 robust SEs. All regressions include topic fixed effects, standardized outcomes, and omit the Coloring topic. * p < 0.1, ** p < 0.05, *** p < 0.01.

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

*Notes:* Notes: Each column reports a separate, exactly identified 2SLS regression. Actual AI use equals one when a respondent submitted at least one nonempty message to the provided chatbot. Random assignment to the AI-only treatment is used as an instrument for actual use. Outcomes are standardized within the pooled AI-only and control sample. All specifications include article-topic fixed effects and omit the Coloring topic. HC1 robust standard errors are reported in parentheses. Among the 436 final-analysis respondents assigned AI access, 294 (67.4%) used the chatbot; no control respondent had recorded use. * p < 0.1, ** p < 0.05, *** p < 0.01.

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

*Notes:* Notes: Standard errors in parentheses; HC1 robust SEs. All regressions include topic fixed effects, standardized outcomes, and omit the Coloring topic. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A.10 (p. 63) — Standalone predictive power of indicators across AI-use classifiers

Cells found on the page: 60/60 (table_cells).

| Indicator | AI only ROC-AUC | AI only Avg. prec. | AI only Recall | AI only F1 | Any AI ROC-AUC | Any AI Avg. prec. | Any AI Recall | Any AI F1 | AI assistance or Agent ROC-AUC | AI assistance or Agent Avg. prec. | AI assistance or Agent Recall | AI assistance or Agent F1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Behavior |  |  |  |  |  |  |  |  |  |  |  |  |
| Seconds per word | 0.617 | 0.664 | 0.683 | 0.601 | 0.593 | 0.839 | 0.672 | 0.714 | 0.805 | 0.915 | 0.755 | 0.782 |
| Words | 0.640 | 0.604 | 0.651 | 0.645 | 0.597 | 0.801 | 0.568 | 0.668 | 0.703 | 0.750 | 0.783 | 0.797 |
| Deletion rate | 0.762 | 0.801 | 0.702 | 0.686 | 0.729 | 0.897 | 0.685 | 0.756 | 0.865 | 0.928 | 0.829 | 0.848 |
| Keystroke / char ratio | 0.767 | 0.819 | 0.569 | 0.705 | 0.734 | 0.900 | 0.513 | 0.669 | 0.873 | 0.940 | 0.767 | 0.860 |
| Paste detected | 0.652 | 0.679 | 0.385 | 0.537 | 0.627 | 0.835 | 0.324 | 0.483 | 0.567 | 0.723 | 0.200 | 0.326 |
| Cut detected | 0.498 | 0.503 | 0.995 | 0.671 | 0.499 | 0.750 | 0.995 | 0.856 | 0.500 | 0.663 | 0.998 | 0.798 |
| AI signature |  |  |  |  |  |  |  |  |  |  |  |  |
| Similarity to AI baseline | 0.696 | 0.763 | 0.679 | 0.652 | 0.642 | 0.868 | 0.626 | 0.704 | 0.839 | 0.929 | 0.779 | 0.822 |
| Evaluation |  |  |  |  |  |  |  |  |  |  |  |  |
| Typos flag | 0.606 | 0.573 | 0.741 | 0.666 | 0.598 | 0.794 | 0.723 | 0.767 | 0.678 | 0.760 | 0.866 | 0.818 |
| Creativity and originality |  |  |  |  |  |  |  |  |  |  |  |  |
| Lexical TTR (higher = more diverse) | 0.538 | 0.522 | 0.537 | 0.542 | 0.561 | 0.779 | 0.553 | 0.651 | 0.591 | 0.682 | 0.627 | 0.678 |
| Lexical Yule's K (lower = more diverse) | 0.636 | 0.629 | 0.672 | 0.634 | 0.606 | 0.818 | 0.632 | 0.708 | 0.695 | 0.786 | 0.730 | 0.756 |
| N-gram novelty share (higher = more novel) | 0.603 | 0.609 | 0.495 | 0.547 | 0.555 | 0.795 | 0.450 | 0.576 | 0.723 | 0.813 | 0.638 | 0.717 |
| Peer originality (higher = more original) | 0.661 | 0.697 | 0.706 | 0.644 | 0.612 | 0.840 | 0.661 | 0.717 | 0.826 | 0.917 | 0.795 | 0.811 |
| Creativity index (higher = more creative) | 0.675 | 0.727 | 0.658 | 0.634 | 0.614 | 0.846 | 0.616 | 0.693 | 0.817 | 0.912 | 0.761 | 0.806 |

*Notes:* Notes: Each cell reports performance from a standalone cross-validated logistic-regression classifier estimated with a single indicator at a time. Columns report ROC-AUC, average precision, recall, and F1. AI only compares human AI_only responses to Baseline Control; Any AI compares all human AI-assistance arms (AI_only, AI_low, and AI_long_term) to Baseline Control; AI assistance or Agent combines human AI_only responses and all AI agent responses (N = 406) against Baseline Control. Indicators are grouped into Behavior, AI signature, Evaluation, and Creativity and originality, matching the summary-only benchmark coefficient plot. Baseline Control has N = 428; positive-class sample sizes are N = 436 for AI only, N = 1290 for Any AI, and N = 842 for AI assistance or Agent.

### Table A.11 (p. 66) — Models used in the experiment, annotation pipeline, and robustness analyses

Cells found on the page: 21/21 (table_cells).

| Model and project role | Exact project identifier | Access and license | Execution | Reported knowledge cutoff | Publisher | Language coverage |
|---|---|---|---|---|---|---|
| Generative models |  |  |  |  |  |  |
| GPT-4o mini
Study assistant, synthetic agent, primary evaluator, and benchmark generator | gpt-4o-mini
Provider API alias | Closed weights; proprietary | Cloud; OpenAI API | October 1, 2023 | OpenAI | Multilingual.
OpenAI does not provide an exhaustive language list. |
| Qwen3 4B Instruct 2507
Robustness evaluator and benchmark generator | mlx-community/Qwen3-4B-Instruct-2507-4bit
Upstream: Qwen/Qwen3-4B-Instruct-2507 | Open weights; Apache License 2.0 | Local, Apple arm64; MLX-LM; 4-bit | Not disclosed for this checkpoint | Qwen Team / Alibaba Cloud | The Qwen3 family reports support for 119 languages and dialects; the exact 2507 model card does not separately enumerate them. |
| Llama 3.1 8B Instruct
Robustness evaluator and benchmark generator | mlx-community/Llama-3.1-8B-Instruct-4bit
Upstream: meta-llama/Meta-Llama-3.1-8B-Instruct | Open weights; Meta Llama 3.1 Community License | Local, Apple arm64; MLX-LM; 4-bit | December 2023 | Meta | English, German, French, Italian, Portuguese, Hindi, Spanish, and Thai. |
| Mistral 7B Instruct v0.3
Robustness evaluator and benchmark generator | mlx-community/Mistral-7B-Instruct-v0.3-4bit
Upstream: mistralai/Mistral-7B-Instruct-v0.3 | Open weights; Apache License 2.0 | Local, Apple arm64; MLX-LM; 4-bit | Not disclosed | Mistral AI | The official v0.3 model card does not enumerate a supported-language set. |
| Shared embedding encoder (not an LLM) |  |  |  |  |  |  |
| all-MiniLM-L6-v2
Semantic-similarity and peer-originality encoder | sentence-transformers/all-MiniLM-L6-v2 | Open weights; Apache License 2.0 | Local; Transformers / PyTorch | Not reported | Sentence Transformers | English |

*Notes:* Notes: GPT-4o mini was used for the respondent-facing assistant, the synthetic survey agent, the primary LLM-based evaluation measures, and the topic-specific AI benchmark summaries. Qwen, Llama, and Mistral were used only for robustness reannotation and model-specific benchmark generation. The MiniLM encoder It produced 384-dimensional, L2-normalized embeddings and was held fixed across the GPT-4o mini, Qwen, Llama, and Mistral comparisons. Official model documentation: GPT-4o mini; Qwen3 4B Instruct 2507; Llama 3.1 8B Instruct; Mistral 7B Instruct v0.3; and all-MiniLM-L6-v2.

### Figure 1 (p. 7) — Survey-embedded pipeline for measuring AI involvement in open-ended responses.

Flowchart showing 5 stages of the pipeline: Research design, Survey-embedded calibration, Evidence from the same task, Auditable indicators, Validation and application.

### Figure 2 (p. 9) — Embedding-based measures of AI proximity and response distinctiveness.

Diagram showing the computation of AI signature (cosine similarity to generic AI answer) and Peer originality (leave-one-out peer centroid distance).

### Figure 3 (p. 13) — Standardized differences in summary-task outcomes between the human AI-only treatment and the human control group.

Coefficient plot showing standardized differences in various outcomes (Behavior, AI signature, Evaluation, Creativity and originality) for Baseline Control, ITT: AI assistance, and 2SLS CACE: actual AI use.

### Figure 4 (p. 15) — Empirical AI-assistance decision threshold and outcome sensitivity.

Charts showing classifier out-of-fold AI likelihood distribution and mean absolute bias across indicator categories for AI-assistance and control groups.

### Figure A.16 (p. 45) — Standardized differences in summary-task outcomes for AI-assisted human responses and AI-agent responses, each relative to the human control group.

Coefficient plot showing standardized differences in outcomes between the AI-assisted human responses, AI-agent responses, and the human control group.

### Figure A.18 (p. 50) — Empirical AI-assistance decision threshold and outcome sensitivity.

Four charts tracking out-of-fold AI likelihood, AI-assistance share within bins, and sensitivity (mean absolute bias) across behaviors and categories.

### Figure A.19 (p. 51) — Robustness of the empirical threshold to defining the positive class using observed AI use.

Four charts illustrating the empirical threshold when observed AI use represents the positive class, measuring sensitivity and biases.

### Figure A.20 (p. 52) — Robustness of the empirical threshold to a combined AI-assistance and AI-agent positive class.

Four charts tracking composition, positive-class share, and sensitivity for a combined AI-assistance and AI-agent test group vs control.

### Figure A.21 (p. 56) — Extended benchmark coefficients for human AI-treatment arms relative to baseline control.

Coefficient plot for specific extended measures for three AI-treatment arms (AI only, AI low quality, AI assistance + employer intent).

### Figure A.22 (p. 57) — Extended standardized differences in summary-task outcomes between the human AI-only treatment and the human control group.

Coefficient plot showing extended behavioral and text alignment outcomes standardized differences.

### Figure A.23 (p. 57) — Comprehension accuracy across AI conditions relative to human control.

Plot comparing difference in correct-comprehension probability percentage points for various AI conditions vs human baseline.

### Figure A.24 (p. 58) — Top classifier combinations: AI assistance or AI agent vs. Baseline Control

Grid reporting classifier performance (ROC-AUC, Average precision, Recall, F1) for various feature sets.

### Figure A.25 (p. 59) — Classifier performance for actual AI usage versus Control

Grid comparing logistic regression, random forest, and PyTorch MLP classifier performance on 63 feature sets.

### Figure A.26 (p. 60) — AI-only assistance versus baseline control: classifier performance across feature-family combinations.

Grid comparing classification algorithms for multiple feature bundles distinguishing AI-only vs baseline control.

### Figure A.27 (p. 61) — Any AI assistance versus baseline control: classifier performance across feature-family combinations.

Grid comparing classification algorithms for distinguishing any AI-assisted human response vs baseline control.

### Figure A.28 (p. 62) — Classifier performance across feature-family combinations: AI assistance or AI agent vs. Baseline Control

Grid comparing algorithms on distinguishing the combined human AI-assistance/AI-agent class from Baseline Control.

### Figure A.29 (p. 64) — AI agent versus human collected survey responses (sensitivity analysis excluding behavior features): classifier performance across feature-family combinations.

Grid tracking classification performance separating AI agent responses from humans strictly without using behavior features.

### Figure A.30 (p. 67) — Robustness of annotation-dependent estimates across GPT-4o mini and three open-weight language models

Four coefficient plots comparing outcomes scored by GPT-4o mini, Qwen3-4B Instruct, Llama 3.1 8B, and Mistral 7B.

### Figure A.31 (p. 69) — Four-model composite estimates for annotation-dependent outcomes

Coefficient plot showing composite standardized estimates using an average derived from four distinct LLM evaluators.

### Figure A.32 (p. 69) — Classification performance across LLM measurement branches

Heatmap grids showing ROC-AUC, Average precision, Recall, and F1 across five LLM measurement branches over 31 feature sets.

### Figure A.33 (p. 70) — Five-branch classifier performance for actual AI usage versus Control

Heatmap grids analyzing the performance of five LLM scoring models on actual AI users.

### Figure A.34 (p. 71) — CACE and AI-agent benchmark estimates: GPT versus Qwen

Coefficient plot comparing standardized differences produced by a GPT-driven agent against those from a Qwen-driven agent.

### Figure A.35 (p. 72) — Effects of AI assistance by prior AI familiarity

Coefficient plot checking subset effects where respondents are split into high and low prior AI familiarity.

### Numbers stated in the text

- p. 2 ✓ “Roughly one-third of crowdworkers report using LLMs to answer open-endedsurveyitems(Zhang, Xu, andAlvero2025);” — Proportion of crowdworkers reporting LLM use for surveys.
- p. 2 ✓ “estimatesfromfieldedsurveysplacethe prevalence of likely AI assistance between 4.4% and 45% (Westwood and Frederick 2026; Panizza, Kyrychenko, and Roozenbeek 2026)” — Prevalence of likely AI assistance in fielded surveys.
- p. 11 ✓ “respondents assigned to the blocked-AI control condition (n=428) and respondents assigned to the standard AI-access condition (n=436).” — Sample sizes for control and standard AI-access conditions.
- p. 11 ✓ “results for the full sample (n=1,718), controlling for the additional treatment arms” — Size of the full analysis sample.
- p. 12 ✓ “We also randomized the topic of the article to be summarized, assigning each respondent to one of seven short texts.” — Number of randomized article topics.
- p. 13 ✓ “the 436 respondents assigned to standard AI access, 294, or 67.4%, submitted at least one nonempty message to the assistant” — Number and rate of standard AI access respondents using the chatbot.
- p. 12 ✓ “Take-up was higher among respondents with high prior AI familiarity than among those with low familiarity (73.9% versus 52.6%).” — Chatbot take-up rates by prior AI familiarity.
- p. 13 ✓ “For example, AI assistance reduces the keystrokes-per-character ratio by 1.040, a drop more than twice the control-group level.” — Effect of AI assistance on the keystrokes-per-character ratio.
- p. 14 ✓ “In the primary comparison between respondents assigned standard AI access and respondents assigned to the Baseline Control condition, the best-performing classifier achieved an out-of-fold ROC-AUC of 0.822 (Appendix A.26).” — Out-of-fold ROC-AUC for primary classifier distinguishing AI access from controls.
- p. 14 ✓ “Performance was higher when the positive class was restricted to respondents with logged AI use (ROC-AUC = 0.918)” — Out-of-fold ROC-AUC when restricted to respondents with logged AI use.
- p. 15 ✓ “Applying this rule to the primary comparison between AI Access and Baseline Control yields a threshold of 0.55.” — Empirical threshold derived for the primary comparison.
- p. 15 ✓ “The corresponding threshold is 0.45 when observed AI use defines the positive class and 0.60 when AI-access and agent responses are combined.” — Empirical thresholds for alternative positive class definitions.
- p. 26 ✓ “We recruited 2,099 respondents. Of these, 99 respondents did not proceed to random assignment: 42 failed the initial attention screener and 57 exited before completing it.” — Initial recruitment numbers and pre-assignment exclusions.
- p. 26 ✓ “The remaining 2,000 participants were randomly assigned to experimental conditions.” — Number of participants assigned to experimental conditions.
- p. 26 ✓ “Among assigned respondents, 233 exited without submitting a written response. An additional 49 submitted a written response but exited before final survey completion.” — Number of respondents exiting the survey at different stages.
- p. 26 ✓ “The resulting analysis sample therefore contains respondents who completed the writing task and submitted the survey (N = 1,718).” — Final analysis sample size.
- p. 26 ✓ “The main analysis focuses on the comparison between the control group (n = 428) and the standard AI-access condition (n = 436), yielding an analysis sample of N = 864.” — Sample sizes for main control and standard AI-access analysis.
- p. 26 ✓ “Two additional treatment arms were included for a separate preregistered study: a long-term automation framing condition (n = 416) and a low-quality AI condition (n = 438).” — Sample sizes for the two additional treatment conditions.
- p. 26 ✓ “Task submission was 87.2% in the control group and 90.4% in the standard AI-assistance group.” — Task submission rates by condition.
- p. 26 ✓ “Final completion rates were 85.8% and 87.2%, respectively.” — Final survey completion rates for control and AI-assistance groups.
- p. 26 ✓ “The complete three-stage distribution—no written response, text submitted but final survey incomplete, and final survey completed—does not differ significantly across the four experimental arms (χ2(6) = 9.99, p = .125).” — Chi-squared test results for the three-stage retention distribution.
- p. 27 ✓ “The four-arm test for submission of a written response is marginal at the 10% level but does not reach the conventional 5% threshold (χ2(3) = 6.45, p = .092).” — Chi-squared test results for submission of a written response.
- p. 27 ✓ “The corresponding test for final survey completion is also not statistically significant (χ2(3) = 4.68, p = .197).” — Chi-squared test results for final survey completion.
- p. 27 ✓ “As shown in Table A.2, standard AI assistance increased the estimated probability of submitting text by 3.2 percentage points relative to Control.” — Estimated difference in text submission probability for standard AI assistance.
- p. 27 ✓ “However, the 95% confidence interval includes zero ([−0.7, 7.1] percentage points), and the pairwise Fisher exact test is not statistically significant (p = .110).” — Confidence interval and p-value for text submission difference.
- p. 27 ✓ “The estimated difference in final completion is 1.4 percentage points (95% CI = [ −2.8, 5.7]; p = .519).” — Estimated difference and p-value for final completion.
- p. 27 ✓ “Among respondents who submitted text, the AI-assistance group was 1.9 percentage points less likely to complete the remaining survey, but this conditional difference also does not reach the 5% threshold (p = .090).” — Difference in conditional survey completion for AI-assistance group.
- p. 28 ✓ “The smallest unadjusted interaction p-value concerns gender and task submission (p = .088), but it becomes p = .530 after Holm adjustment.” — Unadjusted and adjusted p-values for gender and task submission interaction.
- p. 28 ✓ “As shown in Table A.5, 294 of the 436 final-analysis respondents in the standard AI-assistance condition used the chatbot, corresponding to a compliance rate of 67.4%.” — Number of users and compliance rate for the standard AI-assistance condition.
- p. 28 ✓ “Take-up was similar in the low-quality and employer-intent conditions, at 64.8% and 64.7%, respectively.” — Chatbot take-up rates for low-quality and employer-intent conditions.
- p. 28 ✓ “Among users, respondents submitted approximately 2.4–2.8 messages on average.” — Average number of messages submitted by chatbot users.
- p. 29 ✓ “Your task is to write a clear and concise summary of approximately 150 words.” — Instructed word count for the written summary task.
- p. 44 ✓ “In total, the agent export contains 543 records: 406 have valid generated summaries and enter the agent analyses, while 137 identifier-only records are retained for provenance but excluded from estimation.” — Number of total agent records and valid generated summaries.
- p. 48 ✓ “The comparison contains 436 AI-assistance responses and 428 Baseline Control responses (N = 864).” — Number of responses forming the primary comparison.
- p. 48 ✓ “The winning specification is a random forest combining behavior, AI-signature, and creativity/originality features, with an OOF ROC–AUC of 0.822.” — Out-of-fold ROC-AUC for the best-performing specification.
- p. 48 ✓ “The empirical cutoff of is then bτ = 0.55. Applying this cutoff excludes 273 of the 436 AI-assistance responses and incorrectly excludes 21 of the 428 Baseline Control respondents.” — Effects of applying the 0.55 empirical threshold.
- p. 49 ✓ “and163AI-assistanceresponses. Thecorrespondingfalse-positiveandfalse-negativerates are FPR = 21 428 = 0.049, (6) FNR = 163 436 = 0.374. (7” — Retained responses, false-positive, and false-negative rates at the 0.55 cutoff.
- p. 50 ✓ “At the selected cutoff of 0.55, the mean absolute Control-exclusion bias is 0.016 standard deviations and the mean absolute AI-assistance contamination bias is also 0.016 standard deviations.” — Mean absolute biases observed at the 0.55 decision cutoff.
- p. 50 ✓ “At t = 0.55, the Control-exclusion MABs are 0.030 for behavior, 0.002 for AI signature, 0.012 for evaluation, and 0.003 for creativity/originality.” — Control-exclusion biases broken down by indicator family at 0.55 cutoff.
- p. 50 ✓ “The corresponding AI-assistance contamination MABs are 0.004, 0.032, 0.021, and 0.026 standard deviations, respectively.” — AI-assistance contamination biases broken down by indicator family.
- p. 51 ✓ “The comparison contains 294 observed AI users and 428 Baseline Control respondents (N = 722).” — Sample size for the comparison based on observed AI usage.
- p. 51 ✓ “The winning specification is a random forest combining behavior, AI-signature, evaluation, creativity/originality, and summary-embedding features, with an OOF ROC–AUC of 0.918.” — Out-of-fold ROC-AUC for the best model using observed AI usage.
- p. 51 ✓ “At this cutoff, the mean absolute human-exclusion bias is 0.019 standard deviations and the mean absolute observed-AI-use contamination bias is 0.016 standard deviations.” — Bias quantities calculated at the 0.45 empirical cutoff.
- p. 51 ✓ “The positive class combines 436 respondents assigned to the human AI_only condition and 406 valid AI-agent summaries; the negative class contains the same 428 Baseline Control respondents (N = 1,270).” — Sample composition for the combined AI assistance/AI agent classifier.
- p. 52 ✓ “The winning specification is a random forest using behavior, evaluation, and creativity/originality features, with an OOF ROC–AUC of 0.912.” — Out-of-fold ROC-AUC for the combined AI class vs Control classifier.
- p. 52 ✓ “At this cutoff, the overall mean absolute Control-exclusion bias is 0.015 standard deviations, and the mean absolute combined-positive-class contamination bias is 0.021 standard deviations.” — Overall biases at the 0.60 combined-class decision cutoff.
- p. 53 ✓ “For the primary AI Assistance versus Baseline Control classifier, increasing the threshold from 0.45 to 0.55 substantially reduces the FPR from 12.6% to 4.9%, while increasing the FNR more modestly from 33.5% to 37.4%.” — Trade-offs in error rates when increasing the threshold from 0.45 to 0.55.
- p. 53 ✓ “Raising the threshold further to 0.60 produces only a small additional reduction in the FPR, to 4.2%, while increasing the FNR to 38.8%.” — Impact on error rates of raising the threshold to 0.60.
- p. 53 ✓ “At the conservative threshold of 0.90, the FPR falls to 0.5%, but the classifier fails to identify 56.2% of AI-assisted responses.” — Error rates produced by a highly conservative threshold of 0.90.
- p. 68 ✓ “Across the four models, the estimated CACE ranges from 0.230 to 0.568 standard deviations for similarity to the AI benchmark, from 0.588 to 1.018 for clarity/coherence, and from 0.592 to 0.972 for accuracy.” — Range of CACE estimates across four different measurement models.
- p. 68 ✓ “The typo CACE is negative under every evaluator, ranging from −0.765 to −0.172.” — Range of CACE estimates for the typo indicator across evaluators.
- p. 69 ✓ “Behavior combined with creativity and originality produces an ROC-AUC of 0.806 and average precision of 0.853 in every branch. Adding the model-specific AI-signature measure changes ROC-AUC only modestly, from 0.803 to 0.809.” — ROC-AUC and average precision for behavior combined with originality, and the impact of adding AI-signature.
- p. 71 ✓ “During data collection, 57 Qwen records contained only the model identifier... we treat these observations as execution failures and exclude them... This leaves 553 substantive Qwen-agent responses, compared with 406 valid GPT-agent responses.” — Number of valid Qwen-agent responses following exclusion of execution failures.
- p. 72 ✓ “We classify respondents who reported using these tools “often” or “a lot” as having high prior AI familiarity (N = 588).” — Number of respondents classified with high prior AI familiarity.
- p. 72 ✓ “Respondents who had used them only once or twice, or never, are classified as having low prior familiarity (N = 276).” — Number of respondents classified with low prior AI familiarity.
- p. 72 ✓ “Among respondents assigned to AI assistance, 224 of 303 high-familiarity respondents used the chat at least once (73.9%), compared with 70 of 133 low-familiarity respondents (52.6%).” — Chatbot take-up rates broken down by prior AI familiarity.
- p. 72 ✓ “The topic-adjusted first stage was 0.747 among high-familiarity respondents (HC1 SE= 0.025, F = 894.6) and 0.532 among low-familiarity respondents (HC1 SE = 0.044, F = 146.7).” — Topic-adjusted first stage statistics for high and low familiarity respondents.
- p. 72 ✓ “The difference between these first stages was 0.214 (HC1 SE = 0.050, p < .001).” — Statistical difference between first stages of the high and low familiarity groups.
- p. 73 ✓ “In the high-familiarity sample (N = 588), assignment to AI assistance increased similarity to the AI benchmark by 0.492 standard deviations, while the corresponding CACE estimate was 0.659 standard deviations.” — Estimated effects of AI assistance in the high-familiarity sample.
- p. 73 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125 and 0.236 standard deviations.” — Estimated effects of AI assistance in the low-familiarity sample.

## c. The estimates mapped to the estimands

### e1 — In Human respondent summary task, AI assistance versus Control on Submitted written response, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e1_1 | main | Table A.2, col Difference, row Submitted written response | Difference in proportions |  | 87.2 |  |  | 90.4 |  |  | +3.2 pp | 3.2 | mean_difference | percentage points |  | [-0.7, 7.1] | 0.11 | .110 |  |  | p. 27 ✓ “Submitted written response \| 87.2% \| 90.4% \| +3.2 pp \| [-0.7, 7.1] \| χ2(3) = 6.45 \| .092 \| .110” | p. 27 ✓ “As shown in Table A.2, standard AI assistance increased the estimated probability of submitting text by 3.2 percentage points relative to Control.” |

*Why est_e1_1 is the main estimate:* Primary attrition analysis for the main treatment arm.

### e2 — In Human respondent summary task, AI assistance versus Control on Final survey completion, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e2_1 | main | Table A.2, col Difference, row Final survey completion | Difference in proportions |  | 85.8 |  |  | 87.2 |  |  | +1.4 pp | 1.4 | mean_difference | percentage points |  | [-2.8, 5.7] | 0.519 | .519 |  |  | p. 27 ✓ “Final survey completion \| 85.8% \| 87.2% \| +1.4 pp \| [-2.8, 5.7] \| χ2(3) = 4.68 \| .197 \| .519” | p. 27 ✓ “The estimated difference in final completion is 1.4 percentage points (95% CI = [ −2.8, 5.7]; p = .519).” |

*Why est_e2_1 is the main estimate:* Primary attrition analysis for the main treatment arm.

### e3 — In Human respondent summary task, AI assistance versus Control on Final completion among text submitters, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e3_1 | main | Table A.2, col Difference, row Final completion among text submitters | Difference in proportions |  | 98.4 |  |  | 96.5 |  |  | -1.9 pp | -1.9 | mean_difference | percentage points |  | [-4.0, 0.1] | 0.09 | .090 |  |  | p. 27 ✓ “Final completion among text submitters \| 98.4% \| 96.5% \| -1.9 pp \| [-4.0, 0.1] \| χ2(3) = 3.56 \| .313 \| .090” | p. 27 ✓ “Among respondents who submitted text, the AI-assistance group was 1.9 percentage points less likely to complete the remaining survey, but this conditional difference also does not reach the 5% threshold (p = .090).” |

*Why est_e3_1 is the main estimate:* Primary conditional completion analysis for the main treatment arm.

### e4 — In Human respondent summary task, AI assistance (low quality) versus Control on Submitted written response, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e4_1 | robustness | Table A.3, col Retention difference, row Submitted written response | Difference in proportions |  |  |  |  |  |  |  | +2.6 pp | 2.6 | mean_difference | percentage points |  | [-1.3, 6.6] | 0.199 | .199 |  |  | p. 27 ✓ “Submitted written response \| AI assistance (low quality) - Control \| +2.6 pp \| [-1.3, 6.6] \| .199 \| .397” |  |

### e5 — In Human respondent summary task, AI assistance (low quality) versus Control on Final survey completion, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e5_1 | robustness | Table A.3, col Retention difference, row Final survey completion | Difference in proportions |  |  |  |  |  |  |  | +1.7 pp | 1.7 | mean_difference | percentage points |  | [-2.6, 5.9] | 0.459 | .459 |  |  | p. 27 ✓ “Final survey completion \| AI assistance (low quality) - Control \| +1.7 pp \| [-2.6, 5.9] \| .459 \| .918” |  |

### e6 — In Human respondent summary task, AI assistance (low quality) versus Control on Final completion among text submitters, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e6_1 | robustness | Table A.3, col Retention difference, row Final completion among text submitters | Difference in proportions |  |  |  |  |  |  |  | -1.1 pp | -1.1 | mean_difference | percentage points |  | [-3.0, 0.8] | 0.355 | .355 |  |  | p. 27 ✓ “Final completion among text submitters \| AI assistance (low quality) - Control \| -1.1 pp \| [-3.0, 0.8] \| .355 \| .355” |  |

### e7 — In Human respondent summary task, AI assistance + employer intent versus Control on Submitted written response, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e7_1 | robustness | Table A.3, col Retention difference, row Submitted written response | Difference in proportions |  |  |  |  |  |  |  | -1.2 pp | -1.2 | mean_difference | percentage points |  | [-5.4, 3.1] | 0.643 | .643 |  |  | p. 27 ✓ “Submitted written response \| AI assistance + employer intent - Control \| -1.2 pp \| [-5.4, 3.1] \| .643 \| .643” |  |

### e8 — In Human respondent summary task, AI assistance + employer intent versus Control on Final survey completion, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e8_1 | robustness | Table A.3, col Retention difference, row Final survey completion | Difference in proportions |  |  |  |  |  |  |  | -2.6 pp | -2.6 | mean_difference | percentage points |  | [-7.1, 1.9] | 0.294 | .294 |  |  | p. 27 ✓ “Final survey completion \| AI assistance + employer intent - Control \| -2.6 pp \| [-7.1, 1.9] \| .294 \| .883” |  |

### e9 — In Human respondent summary task, AI assistance + employer intent versus Control on Final completion among text submitters, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e9_1 | robustness | Table A.3, col Retention difference, row Final completion among text submitters | Difference in proportions |  |  |  |  |  |  |  | -1.6 pp | -1.6 | mean_difference | percentage points |  | [-3.7, 0.4] | 0.127 | .127 |  |  | p. 27 ✓ “Final completion among text submitters \| AI assistance + employer intent - Control \| -1.6 pp \| [-3.7, 0.4] \| .127 \| .271” |  |

### e10 — In Human respondent summary task, AI assistance versus Control on Submitted written response, for Female vs complement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e10_1 | robustness | Table A.4, col AI - Control, row Female | Difference in proportions and interaction model |  | 88.4 |  |  | 88.6 |  |  | +0.2 pp | 0.2 | mean_difference | percentage points |  | [-5.1, 5.5] | 0.088 | .088 |  |  | p. 28 ✓ “Submitted written response \| Female \| 88.4% \| 88.6% \| +0.2 pp \| [-5.1, 5.5] \| .088 \| .530” | p. 28 ✓ “The smallest unadjusted interaction p-value concerns gender and task submission (p = .088), but it becomes p = .530 after Holm adjustment.” |

### e11 — In Human respondent summary task, AI assistance versus Control on Final survey completion, for Female vs complement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e11_1 | robustness | Table A.4, col AI - Control, row Female | Difference in proportions and interaction model |  | 86.5 |  |  | 85.4 |  |  | -1.2 pp | -1.2 | mean_difference | percentage points |  | [-7.0, 4.6] | 0.172 | .172 |  |  | p. 28 ✓ “Final survey completion \| Female \| 86.5% \| 85.4% \| -1.2 pp \| [-7.0, 4.6] \| .172 \| 1.000” |  |

### e12 — In Human respondent summary task, AI assistance versus Control on Submitted written response, for Age 46 or older vs complement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e12_1 | robustness | Table A.4, col AI - Control, row Age 46 or older | Difference in proportions and interaction model |  | 85.4 |  |  | 91.2 |  |  | +5.8 pp | 5.8 | mean_difference | percentage points |  | [-0.3, 11.9] | 0.267 | .267 |  |  | p. 28 ✓ “Submitted written response \| Age 46 or older \| 85.4% \| 91.2% \| +5.8 pp \| [-0.3, 11.9] \| .267 \| 1.000” |  |

### e13 — In Human respondent summary task, AI assistance versus Control on Final survey completion, for Age 46 or older vs complement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e13_1 | robustness | Table A.4, col AI - Control, row Age 46 or older | Difference in proportions and interaction model |  | 83.4 |  |  | 86.3 |  |  | +2.9 pp | 2.9 | mean_difference | percentage points |  | [-3.9, 9.7] | 0.583 | .583 |  |  | p. 28 ✓ “Final survey completion \| Age 46 or older \| 83.4% \| 86.3% \| +2.9 pp \| [-3.9, 9.7] \| .583 \| 1.000” |  |

### e14 — In Human respondent summary task, AI assistance versus Control on Submitted written response, for No bachelor's degree vs complement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e14_1 | robustness | Table A.4, col AI - Control, row No bachelor’s degree | Difference in proportions and interaction model |  | 85.5 |  |  | 88.2 |  |  | +2.7 pp | 2.7 | mean_difference | percentage points |  | [-3.7, 9.1] | 0.771 | .771 |  |  | p. 28 ✓ “Submitted written response \| No bachelor’s degree \| 85.5% \| 88.2% \| +2.7 pp \| [-3.7, 9.1] \| .771 \| 1.000” |  |

### e15 — In Human respondent summary task, AI assistance versus Control on Final survey completion, for No bachelor's degree vs complement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e15_1 | robustness | Table A.4, col AI - Control, row No bachelor’s degree | Difference in proportions and interaction model |  | 83.6 |  |  | 85.2 |  |  | +1.6 pp | 1.6 | mean_difference | percentage points |  | [-5.3, 8.4] | 0.996 | .996 |  |  | p. 28 ✓ “Final survey completion \| No bachelor’s degree \| 83.6% \| 85.2% \| +1.6 pp \| [-5.3, 8.4] \| .996 \| 1.000” |  |

### e16 — In Human respondent summary task, AI assistance versus Control on Submitted written response, for Non-White vs complement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e16_1 | robustness | Table A.4, col AI - Control, row Non-White | Difference in proportions and interaction model |  | 88.1 |  |  | 90.6 |  |  | +2.6 pp | 2.6 | mean_difference | percentage points |  | [-4.0, 9.2] | 0.802 | .802 |  |  | p. 28 ✓ “Submitted written response \| Non-White \| 88.1% \| 90.6% \| +2.6 pp \| [-4.0, 9.2] \| .802 \| 1.000” |  |

### e17 — In Human respondent summary task, AI assistance versus Control on Final survey completion, for Non-White vs complement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e17_1 | robustness | Table A.4, col AI - Control, row Non-White | Difference in proportions and interaction model |  | 86.9 |  |  | 87.5 |  |  | +0.6 pp | 0.6 | mean_difference | percentage points |  | [-6.6, 7.7] | 0.766 | .766 |  |  | p. 28 ✓ “Final survey completion \| Non-White \| 86.9% \| 87.5% \| +0.6 pp \| [-6.6, 7.7] \| .766 \| 1.000” |  |

### e18 — In Human respondent summary task, AI assistance versus Control on Submitted written response, for Hispanic/Latino vs complement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e18_1 | robustness | Table A.4, col AI - Control, row Hispanic/Latino | Difference in proportions and interaction model |  | 93.5 |  |  | 97.3 |  |  | +3.8 pp | 3.8 | mean_difference | percentage points |  | [-5.0, 12.7] | 0.92 | .920 |  |  | p. 28 ✓ “Submitted written response \| Hispanic/Latino \| 93.5% \| 97.3% \| +3.8 pp \| [-5.0, 12.7] \| .920 \| 1.000” |  |

### e19 — In Human respondent summary task, AI assistance versus Control on Final survey completion, for Hispanic/Latino vs complement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e19_1 | robustness | Table A.4, col AI - Control, row Hispanic/Latino | Difference in proportions and interaction model |  | 91.3 |  |  | 94.6 |  |  | +3.3 pp | 3.3 | mean_difference | percentage points |  | [-7.7, 14.2] | 0.754 | .754 |  |  | p. 28 ✓ “Final survey completion \| Hispanic/Latino \| 91.3% \| 94.6% \| +3.3 pp \| [-7.7, 14.2] \| .754 \| 1.000” |  |

### e20 — In Human respondent summary task, AI assistance versus Control on Submitted written response, for Not currently working vs complement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e20_1 | robustness | Table A.4, col AI - Control, row Not currently working | Difference in proportions and interaction model |  | 87.8 |  |  | 88.3 |  |  | +0.5 pp | 0.5 | mean_difference | percentage points |  | [-7.3, 8.3] | 0.427 | .427 |  |  | p. 28 ✓ “Submitted written response \| Not currently working \| 87.8% \| 88.3% \| +0.5 pp \| [-7.3, 8.3] \| .427 \| 1.000” |  |

### e21 — In Human respondent summary task, AI assistance versus Control on Final survey completion, for Not currently working vs complement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e21_1 | robustness | Table A.4, col AI - Control, row Not currently working | Difference in proportions and interaction model |  | 86.5 |  |  | 85.8 |  |  | -0.7 pp | -0.7 | mean_difference | percentage points |  | [-9.0, 7.7] | 0.57 | .570 |  |  | p. 28 ✓ “Final survey completion \| Not currently working \| 86.5% \| 85.8% \| -0.7 pp \| [-9.0, 7.7] \| .570 \| 1.000” |  |

### e22 — In Human respondent summary task, AI assistance versus Control on Chat users / Use rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e22_1 | main | Table A.5, col Use rate, row AI assistance | Per-arm level | 428 | 0.0 |  | 436 | 67.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “AI assistance \| 436 \| 294 \| 67.4% \| 2.60” | p. 28 ✓ “As shown in Table A.5, 294 of the 436 final-analysis respondents in the standard AI-assistance condition used the chatbot, corresponding to a compliance rate of 67.4%.” |

*Why est_e22_1 is the main estimate:* Main compliance rate printed in the text and table.

### e23 — In Human respondent summary task, AI assistance versus Control on Mean messages (users), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e23_1 | main | Table A.5, col Mean messages (users), row AI assistance | Per-arm level |  |  |  |  | 2.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “AI assistance \| 436 \| 294 \| 67.4% \| 2.60” | p. 28 ✓ “Among users, respondents submitted approximately 2.4–2.8 messages on average.” |

*Why est_e23_1 is the main estimate:* Main compliance intensity metric printed in text and table.

### e24 — In Human respondent summary task, AI assistance (low quality) versus Control on Chat users / Use rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e24_1 | robustness | Table A.5, col Use rate, row AI assistance (low quality) | Per-arm level |  |  |  | 438 | 64.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “AI assistance (low quality) \| 438 \| 284 \| 64.8% \| 2.76” | p. 28 ✓ “Take-up was similar in the low-quality and employer-intent conditions, at 64.8% and 64.7%, respectively.” |

### e25 — In Human respondent summary task, AI assistance (low quality) versus Control on Mean messages (users), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e25_1 | robustness | Table A.5, col Mean messages (users), row AI assistance (low quality) | Per-arm level |  |  |  |  | 2.76 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “AI assistance (low quality) \| 438 \| 284 \| 64.8% \| 2.76” |  |

### e26 — In Human respondent summary task, AI assistance + employer intent versus Control on Chat users / Use rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e26_1 | robustness | Table A.5, col Use rate, row AI assistance + employer intent | Per-arm level |  |  |  | 416 | 64.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “AI assistance + employer intent \| 416 \| 269 \| 64.7% \| 2.45” | p. 28 ✓ “Take-up was similar in the low-quality and employer-intent conditions, at 64.8% and 64.7%, respectively.” |

### e27 — In Human respondent summary task, AI assistance + employer intent versus Control on Mean messages (users), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e27_1 | robustness | Table A.5, col Mean messages (users), row AI assistance + employer intent | Per-arm level |  |  |  |  | 2.45 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “AI assistance + employer intent \| 416 \| 269 \| 64.7% \| 2.45” |  |

### e28 — In Human respondent summary task, AI assistance versus Control on Words, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e28_1 | main | Table A.7, col Words, row AI assistance | Summary-only coefficient regressions: AI assistance (AI_only) vs Control | 428 |  |  | 436 |  |  | 864 | 0.403*** | 0.403 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  |  | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why est_e28_1 is the main estimate:* Main ITT regression effect presented in the benchmark plots.

### e29 — In Human respondent summary task, AI assistance versus Control on Seconds per word, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e29_1 | main | Table A.7, col Sec./word, row AI assistance | Summary-only coefficient regressions: AI assistance (AI_only) vs Control | 428 |  |  | 436 |  |  | 864 | -0.200*** | -0.2 | regression_coefficient | standard deviations | 0.07 |  |  | *** |  |  | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why est_e29_1 is the main estimate:* Main ITT regression effect presented in the benchmark plots.

### e30 — In Human respondent summary task, AI assistance versus Control on Keystroke / char ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e30_1 | main | Table A.7, col Key/char, row AI assistance | Summary-only coefficient regressions: AI assistance (AI_only) vs Control | 428 |  |  | 436 |  |  | 864 | -1.037*** | -1.037 | regression_coefficient | standard deviations | 0.058 |  |  | *** |  |  | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” | p. 14 ✓ “For example, AI assistance reduces the keystrokes-per-character ratio by 1.040, a drop more than twice the control-group level.” |

*Why est_e30_1 is the main estimate:* Main ITT regression effect presented in the benchmark plots.

### e31 — In Human respondent summary task, AI assistance versus Control on Deletion rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e31_1 | main | Table A.7, col Delete rate, row AI assistance | Summary-only coefficient regressions: AI assistance (AI_only) vs Control | 428 |  |  | 436 |  |  | 864 | -0.788*** | -0.788 | regression_coefficient | standard deviations | 0.063 |  |  | *** |  |  | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why est_e31_1 is the main estimate:* Main ITT regression effect presented in the benchmark plots.

### e32 — In Human respondent summary task, AI assistance versus Control on Paste detected, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e32_1 | main | Table A.7, col Paste, row AI assistance | Summary-only coefficient regressions: AI assistance (AI_only) vs Control | 428 |  |  | 436 |  |  | 864 | 0.805*** | 0.805 | regression_coefficient | standard deviations | 0.062 |  |  | *** |  |  | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why est_e32_1 is the main estimate:* Main ITT regression effect presented in the benchmark plots.

### e33 — In Human respondent summary task, AI assistance versus Control on Cut detected, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e33_1 | main | Table A.7, col Cut, row AI assistance | Summary-only coefficient regressions: AI assistance (AI_only) vs Control | 428 |  |  | 436 |  |  | 864 | -0.056 | -0.056 | regression_coefficient | standard deviations | 0.069 |  |  |  |  |  | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why est_e33_1 is the main estimate:* Main ITT regression effect presented in the benchmark plots.

### e34 — In Human respondent summary task, AI assistance versus Control on Similarity to AI baseline, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e34_1 | main | Table A.7, col AI sim., row AI assistance | Summary-only coefficient regressions: AI assistance (AI_only) vs Control | 428 |  |  | 436 |  |  | 864 | 0.383*** | 0.383 | regression_coefficient | standard deviations | 0.065 |  |  | *** |  |  | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why est_e34_1 is the main estimate:* Main ITT regression effect presented in the benchmark plots.

### e35 — In Human respondent summary task, AI assistance versus Control on Typos flag, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e35_1 | main | Table A.7, col Typos, row AI assistance | Summary-only coefficient regressions: AI assistance (AI_only) vs Control | 428 |  |  | 436 |  |  | 864 | -0.515*** | -0.515 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  |  | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why est_e35_1 is the main estimate:* Main ITT regression effect presented in the benchmark plots.

### e36 — In Human respondent summary task, AI assistance versus Control on Peer originality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e36_1 | main | Table A.7, col Peer orig., row AI assistance | Summary-only coefficient regressions: AI assistance (AI_only) vs Control | 428 |  |  | 436 |  |  | 864 | -0.161** | -0.161 | regression_coefficient | standard deviations | 0.068 |  |  | ** |  |  | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why est_e36_1 is the main estimate:* Main ITT regression effect presented in the benchmark plots.

### e37 — In Human respondent summary task, AI assistance versus Control on Creativity index, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e37_1 | main | Table A.7, col Creativ. index, row AI assistance | Summary-only coefficient regressions: AI assistance (AI_only) vs Control | 428 |  |  | 436 |  |  | 864 | -0.357*** | -0.357 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  |  | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why est_e37_1 is the main estimate:* Main ITT regression effect presented in the benchmark plots.

### e38 — In Human respondent summary task, AI assistance versus Control on Lexical TTR, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e38_1 | main | Table A.7, col TTR, row AI assistance | Summary-only coefficient regressions: AI assistance (AI_only) vs Control | 428 |  |  | 436 |  |  | 864 | 0.137** | 0.137 | regression_coefficient | standard deviations | 0.066 |  |  | ** |  |  | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why est_e38_1 is the main estimate:* Main ITT regression effect presented in the benchmark plots.

### e39 — In Human respondent summary task, AI assistance versus Control on Lexical Yule's K, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e39_1 | main | Table A.7, col Yule's K, row AI assistance | Summary-only coefficient regressions: AI assistance (AI_only) vs Control | 428 |  |  | 436 |  |  | 864 | -0.278*** | -0.278 | regression_coefficient | standard deviations | 0.065 |  |  | *** |  |  | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why est_e39_1 is the main estimate:* Main ITT regression effect presented in the benchmark plots.

### e40 — In Human respondent summary task, AI assistance versus Control on N-gram novelty share, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e40_1 | main | Table A.7, col N-gram nov., row AI assistance | Summary-only coefficient regressions: AI assistance (AI_only) vs Control | 428 |  |  | 436 |  |  | 864 | -0.329*** | -0.329 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  |  | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why est_e40_1 is the main estimate:* Main ITT regression effect presented in the benchmark plots.

### e41 — In Human respondent summary task, AI assistance versus Control on Words, for Compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e41_1 | main | Table A.8, col Words, row Actual AI use (2SLS CACE) | 2SLS CACE estimates | 428 |  |  | 294 |  |  | 864 | 0.598*** | 0.598 | regression_coefficient | standard deviations | 0.098 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_e41_1 is the main estimate:* Main CACE model for actual usage presented alongside the ITT.

### e42 — In Human respondent summary task, AI assistance versus Control on Seconds per word, for Compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e42_1 | main | Table A.8, col Sec./word, row Actual AI use (2SLS CACE) | 2SLS CACE estimates | 428 |  |  | 294 |  |  | 864 | -0.297*** | -0.297 | regression_coefficient | standard deviations | 0.104 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_e42_1 is the main estimate:* Main CACE model for actual usage presented alongside the ITT.

### e43 — In Human respondent summary task, AI assistance versus Control on Keystroke / char ratio, for Compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e43_1 | main | Table A.8, col Key/char, row Actual AI use (2SLS CACE) | 2SLS CACE estimates | 428 |  |  | 294 |  |  | 864 | -1.539*** | -1.539 | regression_coefficient | standard deviations | 0.083 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_e43_1 is the main estimate:* Main CACE model for actual usage presented alongside the ITT.

### e44 — In Human respondent summary task, AI assistance versus Control on Deletion rate, for Compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e44_1 | main | Table A.8, col Delete rate, row Actual AI use (2SLS CACE) | 2SLS CACE estimates | 428 |  |  | 294 |  |  | 864 | -1.169*** | -1.169 | regression_coefficient | standard deviations | 0.093 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_e44_1 is the main estimate:* Main CACE model for actual usage presented alongside the ITT.

### e45 — In Human respondent summary task, AI assistance versus Control on Paste detected, for Compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e45_1 | main | Table A.8, col Paste, row Actual AI use (2SLS CACE) | 2SLS CACE estimates | 428 |  |  | 294 |  |  | 864 | 1.194*** | 1.194 | regression_coefficient | standard deviations | 0.093 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_e45_1 is the main estimate:* Main CACE model for actual usage presented alongside the ITT.

### e46 — In Human respondent summary task, AI assistance versus Control on Cut detected, for Compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e46_1 | main | Table A.8, col Cut, row Actual AI use (2SLS CACE) | 2SLS CACE estimates | 428 |  |  | 294 |  |  | 864 | -0.083 | -0.083 | regression_coefficient | standard deviations | 0.103 |  |  |  |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_e46_1 is the main estimate:* Main CACE model for actual usage presented alongside the ITT.

### e47 — In Human respondent summary task, AI assistance versus Control on Similarity to AI baseline, for Compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e47_1 | main | Table A.8, col AI sim., row Actual AI use (2SLS CACE) | 2SLS CACE estimates | 428 |  |  | 294 |  |  | 864 | 0.568*** | 0.568 | regression_coefficient | standard deviations | 0.096 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_e47_1 is the main estimate:* Main CACE model for actual usage presented alongside the ITT.

### e48 — In Human respondent summary task, AI assistance versus Control on Typos flag, for Compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e48_1 | main | Table A.8, col Typos, row Actual AI use (2SLS CACE) | 2SLS CACE estimates | 428 |  |  | 294 |  |  | 864 | -0.765*** | -0.765 | regression_coefficient | standard deviations | 0.097 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_e48_1 is the main estimate:* Main CACE model for actual usage presented alongside the ITT.

### e49 — In Human respondent summary task, AI assistance versus Control on Peer originality, for Compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e49_1 | main | Table A.8, col Peer orig., row Actual AI use (2SLS CACE) | 2SLS CACE estimates | 428 |  |  | 294 |  |  | 864 | -0.240** | -0.24 | regression_coefficient | standard deviations | 0.101 |  |  | ** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_e49_1 is the main estimate:* Main CACE model for actual usage presented alongside the ITT.

### e50 — In Human respondent summary task, AI assistance versus Control on Creativity index, for Compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e50_1 | main | Table A.8, col Creativ. index, row Actual AI use (2SLS CACE) | 2SLS CACE estimates | 428 |  |  | 294 |  |  | 864 | -0.530*** | -0.53 | regression_coefficient | standard deviations | 0.097 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_e50_1 is the main estimate:* Main CACE model for actual usage presented alongside the ITT.

### e51 — In Human respondent summary task, AI assistance versus Control on Lexical TTR, for Compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e51_1 | main | Table A.8, col TTR, row Actual AI use (2SLS CACE) | 2SLS CACE estimates | 428 |  |  | 294 |  |  | 864 | 0.204** | 0.204 | regression_coefficient | standard deviations | 0.097 |  |  | ** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_e51_1 is the main estimate:* Main CACE model for actual usage presented alongside the ITT.

### e52 — In Human respondent summary task, AI assistance versus Control on Lexical Yule's K, for Compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e52_1 | main | Table A.8, col Yule's K, row Actual AI use (2SLS CACE) | 2SLS CACE estimates | 428 |  |  | 294 |  |  | 864 | -0.413*** | -0.413 | regression_coefficient | standard deviations | 0.096 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_e52_1 is the main estimate:* Main CACE model for actual usage presented alongside the ITT.

### e53 — In Human respondent summary task, AI assistance versus Control on N-gram novelty share, for Compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e53_1 | main | Table A.8, col N-gram nov., row Actual AI use (2SLS CACE) | 2SLS CACE estimates | 428 |  |  | 294 |  |  | 864 | -0.488*** | -0.488 | regression_coefficient | standard deviations | 0.096 |  |  | *** |  |  | p. 54 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_e53_1 is the main estimate:* Main CACE model for actual usage presented alongside the ITT.

### e54 — In Human respondent summary task, AI assistance versus Control on Similarity to article, for full sample.

*No estimate mapped.*

### e55 — In Human respondent summary task, AI assistance versus Control on Clarity / coherence, for full sample.

*No estimate mapped.*

### e56 — In Human respondent summary task, AI assistance versus Control on Accuracy, for full sample.

*No estimate mapped.*

### e57 — In Human respondent summary task, AI assistance (low quality) versus Control on Words, for full sample.

*No estimate mapped.*

### e58 — In Human respondent summary task, AI assistance (low quality) versus Control on Seconds per word, for full sample.

*No estimate mapped.*

### e59 — In Human respondent summary task, AI assistance (low quality) versus Control on Keystroke / char ratio, for full sample.

*No estimate mapped.*

### e60 — In Human respondent summary task, AI assistance (low quality) versus Control on Deletion rate, for full sample.

*No estimate mapped.*

### e61 — In Human respondent summary task, AI assistance (low quality) versus Control on Paste detected, for full sample.

*No estimate mapped.*

### e62 — In Human respondent summary task, AI assistance (low quality) versus Control on Cut detected, for full sample.

*No estimate mapped.*

### e63 — In Human respondent summary task, AI assistance (low quality) versus Control on Similarity to AI baseline, for full sample.

*No estimate mapped.*

### e64 — In Human respondent summary task, AI assistance (low quality) versus Control on Typos flag, for full sample.

*No estimate mapped.*

### e65 — In Human respondent summary task, AI assistance (low quality) versus Control on Peer originality, for full sample.

*No estimate mapped.*

### e66 — In Human respondent summary task, AI assistance (low quality) versus Control on Creativity index, for full sample.

*No estimate mapped.*

### e67 — In Human respondent summary task, AI assistance (low quality) versus Control on Lexical TTR, for full sample.

*No estimate mapped.*

### e68 — In Human respondent summary task, AI assistance (low quality) versus Control on Lexical Yule's K, for full sample.

*No estimate mapped.*

### e69 — In Human respondent summary task, AI assistance (low quality) versus Control on N-gram novelty share, for full sample.

*No estimate mapped.*

### e70 — In Human respondent summary task, AI assistance (low quality) versus Control on Similarity to article, for full sample.

*No estimate mapped.*

### e71 — In Human respondent summary task, AI assistance (low quality) versus Control on Clarity / coherence, for full sample.

*No estimate mapped.*

### e72 — In Human respondent summary task, AI assistance (low quality) versus Control on Accuracy, for full sample.

*No estimate mapped.*

### e73 — In Human respondent summary task, AI assistance + employer intent versus Control on Words, for full sample.

*No estimate mapped.*

### e74 — In Human respondent summary task, AI assistance + employer intent versus Control on Seconds per word, for full sample.

*No estimate mapped.*

### e75 — In Human respondent summary task, AI assistance + employer intent versus Control on Keystroke / char ratio, for full sample.

*No estimate mapped.*

### e76 — In Human respondent summary task, AI assistance + employer intent versus Control on Deletion rate, for full sample.

*No estimate mapped.*

### e77 — In Human respondent summary task, AI assistance + employer intent versus Control on Paste detected, for full sample.

*No estimate mapped.*

### e78 — In Human respondent summary task, AI assistance + employer intent versus Control on Cut detected, for full sample.

*No estimate mapped.*

### e79 — In Human respondent summary task, AI assistance + employer intent versus Control on Similarity to AI baseline, for full sample.

*No estimate mapped.*

### e80 — In Human respondent summary task, AI assistance + employer intent versus Control on Typos flag, for full sample.

*No estimate mapped.*

### e81 — In Human respondent summary task, AI assistance + employer intent versus Control on Peer originality, for full sample.

*No estimate mapped.*

### e82 — In Human respondent summary task, AI assistance + employer intent versus Control on Creativity index, for full sample.

*No estimate mapped.*

### e83 — In Human respondent summary task, AI assistance + employer intent versus Control on Lexical TTR, for full sample.

*No estimate mapped.*

### e84 — In Human respondent summary task, AI assistance + employer intent versus Control on Lexical Yule's K, for full sample.

*No estimate mapped.*

### e85 — In Human respondent summary task, AI assistance + employer intent versus Control on N-gram novelty share, for full sample.

*No estimate mapped.*

### e86 — In Human respondent summary task, AI assistance + employer intent versus Control on Similarity to article, for full sample.

*No estimate mapped.*

### e87 — In Human respondent summary task, AI assistance + employer intent versus Control on Clarity / coherence, for full sample.

*No estimate mapped.*

### e88 — In Human respondent summary task, AI assistance + employer intent versus Control on Accuracy, for full sample.

*No estimate mapped.*

### e89 — In Human respondent summary task, AI assistance versus Control on Comprehension accuracy, for full sample.

*No estimate mapped.*

### e90 — In Human respondent summary task, AI assistance (low quality) versus Control on Comprehension accuracy, for full sample.

*No estimate mapped.*

### e91 — In Human respondent summary task, AI assistance + employer intent versus Control on Comprehension accuracy, for full sample.

*No estimate mapped.*

### e92 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Comprehension accuracy, for full sample.

*No estimate mapped.*

### e93 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Words, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e93_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Words, row AI agent | Summary-only coefficient regressions: AI agent vs Baseline Control | 428 |  |  | 406 |  |  | 834 | 0.792*** | 0.792 | regression_coefficient | standard deviations | 0.062 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why est_e93_1 is the main estimate:* Main agent comparison against baseline control.

### e94 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Seconds per word, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e94_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Sec./word, row AI agent | Summary-only coefficient regressions: AI agent vs Baseline Control | 428 |  |  | 406 |  |  | 834 | -1.357*** | -1.357 | regression_coefficient | standard deviations | 0.05 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why est_e94_1 is the main estimate:* Main agent comparison against baseline control.

### e95 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Keystroke / char ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e95_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Key/char, row AI agent | Summary-only coefficient regressions: AI agent vs Baseline Control | 428 |  |  | 406 |  |  | 834 | -1.849*** | -1.849 | regression_coefficient | standard deviations | 0.026 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why est_e95_1 is the main estimate:* Main agent comparison against baseline control.

### e96 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Deletion rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e96_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Delete rate, row AI agent | Summary-only coefficient regressions: AI agent vs Baseline Control | 428 |  |  | 406 |  |  | 834 | -1.481*** | -1.481 | regression_coefficient | standard deviations | 0.045 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why est_e96_1 is the main estimate:* Main agent comparison against baseline control.

### e97 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Paste detected, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e97_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Paste, row AI agent | Summary-only coefficient regressions: AI agent vs Baseline Control | 428 |  |  | 406 |  |  | 834 | -0.321*** | -0.321 | regression_coefficient | standard deviations | 0.067 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why est_e97_1 is the main estimate:* Main agent comparison against baseline control.

### e98 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Cut detected, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e98_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Cut, row AI agent | Summary-only coefficient regressions: AI agent vs Baseline Control | 428 |  |  | 406 |  |  | 834 | -0.137** | -0.137 | regression_coefficient | standard deviations | 0.069 |  |  | ** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why est_e98_1 is the main estimate:* Main agent comparison against baseline control.

### e99 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Similarity to AI baseline, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e99_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col AI sim., row AI agent | Summary-only coefficient regressions: AI agent vs Baseline Control | 428 |  |  | 406 |  |  | 834 | 1.552*** | 1.552 | regression_coefficient | standard deviations | 0.04 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why est_e99_1 is the main estimate:* Main agent comparison against baseline control.

### e100 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Typos flag, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e100_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Typos, row AI agent | Summary-only coefficient regressions: AI agent vs Baseline Control | 428 |  |  | 406 |  |  | 834 | -1.153*** | -1.153 | regression_coefficient | standard deviations | 0.055 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why est_e100_1 is the main estimate:* Main agent comparison against baseline control.

### e101 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Peer originality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e101_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Peer orig., row AI agent | Summary-only coefficient regressions: AI agent vs Baseline Control | 428 |  |  | 406 |  |  | 834 | -1.464*** | -1.464 | regression_coefficient | standard deviations | 0.046 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why est_e101_1 is the main estimate:* Main agent comparison against baseline control.

### e102 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Creativity index, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e102_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Creativ. index, row AI agent | Summary-only coefficient regressions: AI agent vs Baseline Control | 428 |  |  | 406 |  |  | 834 | -1.508*** | -1.508 | regression_coefficient | standard deviations | 0.041 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why est_e102_1 is the main estimate:* Main agent comparison against baseline control.

### e103 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Lexical TTR, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e103_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col TTR, row AI agent | Summary-only coefficient regressions: AI agent vs Baseline Control | 428 |  |  | 406 |  |  | 834 | 0.456*** | 0.456 | regression_coefficient | standard deviations | 0.063 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why est_e103_1 is the main estimate:* Main agent comparison against baseline control.

### e104 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Lexical Yule's K, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e104_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Yule's K, row AI agent | Summary-only coefficient regressions: AI agent vs Baseline Control | 428 |  |  | 406 |  |  | 834 | -0.835*** | -0.835 | regression_coefficient | standard deviations | 0.058 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why est_e104_1 is the main estimate:* Main agent comparison against baseline control.

### e105 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on N-gram novelty share, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e105_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col N-gram nov., row AI agent | Summary-only coefficient regressions: AI agent vs Baseline Control | 428 |  |  | 406 |  |  | 834 | -1.075*** | -1.075 | regression_coefficient | standard deviations | 0.053 |  |  | *** |  |  | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why est_e105_1 is the main estimate:* Main agent comparison against baseline control.

### e106 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Clarity / coherence, for full sample.

*No estimate mapped.*

### e107 — In Synthetic AI agent summary task, AI agent (GPT) versus Control on Accuracy, for full sample.

*No estimate mapped.*

### e108 — In Synthetic AI agent summary task, Qwen AI agent versus Control on Words, for full sample.

*No estimate mapped.*

### e109 — In Synthetic AI agent summary task, Qwen AI agent versus Control on Seconds per word, for full sample.

*No estimate mapped.*

### e110 — In Synthetic AI agent summary task, Qwen AI agent versus Control on Keystroke / char ratio, for full sample.

*No estimate mapped.*

### e111 — In Synthetic AI agent summary task, Qwen AI agent versus Control on Deletion rate, for full sample.

*No estimate mapped.*

### e112 — In Synthetic AI agent summary task, Qwen AI agent versus Control on Paste detected, for full sample.

*No estimate mapped.*

### e113 — In Synthetic AI agent summary task, Qwen AI agent versus Control on Cut detected, for full sample.

*No estimate mapped.*

### e114 — In Synthetic AI agent summary task, Qwen AI agent versus Control on Similarity to AI baseline, for full sample.

*No estimate mapped.*

### e115 — In Synthetic AI agent summary task, Qwen AI agent versus Control on Typos flag, for full sample.

*No estimate mapped.*

### e116 — In Synthetic AI agent summary task, Qwen AI agent versus Control on Peer originality, for full sample.

*No estimate mapped.*

### e117 — In Synthetic AI agent summary task, Qwen AI agent versus Control on Creativity index, for full sample.

*No estimate mapped.*

### e118 — In Synthetic AI agent summary task, Qwen AI agent versus Control on Lexical TTR, for full sample.

*No estimate mapped.*

### e119 — In Synthetic AI agent summary task, Qwen AI agent versus Control on Lexical Yule's K, for full sample.

*No estimate mapped.*

### e120 — In Synthetic AI agent summary task, Qwen AI agent versus Control on N-gram novelty share, for full sample.

*No estimate mapped.*

### e121 — In Human respondent summary task, AI assistance versus Control on Words, for High prior AI familiarity.

*No estimate mapped.*

### e122 — In Human respondent summary task, AI assistance versus Control on Words, for Low prior AI familiarity.

*No estimate mapped.*

### e123 — In Human respondent summary task, AI assistance versus Control on Seconds per word, for High prior AI familiarity.

*No estimate mapped.*

### e124 — In Human respondent summary task, AI assistance versus Control on Seconds per word, for Low prior AI familiarity.

*No estimate mapped.*

### e125 — In Human respondent summary task, AI assistance versus Control on Keystroke / char ratio, for High prior AI familiarity.

*No estimate mapped.*

### e126 — In Human respondent summary task, AI assistance versus Control on Keystroke / char ratio, for Low prior AI familiarity.

*No estimate mapped.*

### e127 — In Human respondent summary task, AI assistance versus Control on Deletion rate, for High prior AI familiarity.

*No estimate mapped.*

### e128 — In Human respondent summary task, AI assistance versus Control on Deletion rate, for Low prior AI familiarity.

*No estimate mapped.*

### e129 — In Human respondent summary task, AI assistance versus Control on Paste detected, for High prior AI familiarity.

*No estimate mapped.*

### e130 — In Human respondent summary task, AI assistance versus Control on Paste detected, for Low prior AI familiarity.

*No estimate mapped.*

### e131 — In Human respondent summary task, AI assistance versus Control on Cut detected, for High prior AI familiarity.

*No estimate mapped.*

### e132 — In Human respondent summary task, AI assistance versus Control on Cut detected, for Low prior AI familiarity.

*No estimate mapped.*

### e133 — In Human respondent summary task, AI assistance versus Control on Similarity to AI baseline, for High prior AI familiarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e133_1 | supporting | text | ITT for high AI familiarity subset |  |  |  |  |  |  | 588 | 0.492 | 0.492 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 73 ✓ “In the high-familiarity sample (N = 588), assignment to AI assistance increased similarity to the AI benchmark by 0.492 standard deviations” |  |

### e134 — In Human respondent summary task, AI assistance versus Control on Similarity to AI baseline, for Low prior AI familiarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e134_1 | supporting | text | ITT for low AI familiarity subset |  |  |  |  |  |  | 276 | 0.125 | 0.125 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 73 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125 and 0.236 standard deviations.” |  |

### e135 — In Human respondent summary task, AI assistance versus Control on Typos flag, for High prior AI familiarity.

*No estimate mapped.*

### e136 — In Human respondent summary task, AI assistance versus Control on Typos flag, for Low prior AI familiarity.

*No estimate mapped.*

### e137 — In Human respondent summary task, AI assistance versus Control on Peer originality, for High prior AI familiarity.

*No estimate mapped.*

### e138 — In Human respondent summary task, AI assistance versus Control on Peer originality, for Low prior AI familiarity.

*No estimate mapped.*

### e139 — In Human respondent summary task, AI assistance versus Control on Creativity index, for High prior AI familiarity.

*No estimate mapped.*

### e140 — In Human respondent summary task, AI assistance versus Control on Creativity index, for Low prior AI familiarity.

*No estimate mapped.*

### e141 — In Human respondent summary task, AI assistance versus Control on Lexical TTR, for High prior AI familiarity.

*No estimate mapped.*

### e142 — In Human respondent summary task, AI assistance versus Control on Lexical TTR, for Low prior AI familiarity.

*No estimate mapped.*

### e143 — In Human respondent summary task, AI assistance versus Control on Lexical Yule's K, for High prior AI familiarity.

*No estimate mapped.*

### e144 — In Human respondent summary task, AI assistance versus Control on Lexical Yule's K, for Low prior AI familiarity.

*No estimate mapped.*

### e145 — In Human respondent summary task, AI assistance versus Control on N-gram novelty share, for High prior AI familiarity.

*No estimate mapped.*

### e146 — In Human respondent summary task, AI assistance versus Control on N-gram novelty share, for Low prior AI familiarity.

*No estimate mapped.*

### e147 — In Human respondent summary task, AI assistance versus Control on Words, for High prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e148 — In Human respondent summary task, AI assistance versus Control on Words, for Low prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e149 — In Human respondent summary task, AI assistance versus Control on Seconds per word, for High prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e150 — In Human respondent summary task, AI assistance versus Control on Seconds per word, for Low prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e151 — In Human respondent summary task, AI assistance versus Control on Keystroke / char ratio, for High prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e152 — In Human respondent summary task, AI assistance versus Control on Keystroke / char ratio, for Low prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e153 — In Human respondent summary task, AI assistance versus Control on Deletion rate, for High prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e154 — In Human respondent summary task, AI assistance versus Control on Deletion rate, for Low prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e155 — In Human respondent summary task, AI assistance versus Control on Paste detected, for High prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e156 — In Human respondent summary task, AI assistance versus Control on Paste detected, for Low prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e157 — In Human respondent summary task, AI assistance versus Control on Cut detected, for High prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e158 — In Human respondent summary task, AI assistance versus Control on Cut detected, for Low prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e159 — In Human respondent summary task, AI assistance versus Control on Similarity to AI baseline, for High prior AI familiarity compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e159_1 | supporting | text | CACE for high AI familiarity subset |  |  |  |  |  |  | 588 | 0.659 | 0.659 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 73 ✓ “In the high-familiarity sample (N = 588), assignment to AI assistance increased similarity to the AI benchmark by 0.492 standard deviations, while the corresponding CACE estimate was 0.659 standard deviations.” |  |

### e160 — In Human respondent summary task, AI assistance versus Control on Similarity to AI baseline, for Low prior AI familiarity compliers (actual AI use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e160_1 | supporting | text | CACE for low AI familiarity subset |  |  |  |  |  |  | 276 | 0.236 | 0.236 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 73 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125 and 0.236 standard deviations.” |  |

### e161 — In Human respondent summary task, AI assistance versus Control on Typos flag, for High prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e162 — In Human respondent summary task, AI assistance versus Control on Typos flag, for Low prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e163 — In Human respondent summary task, AI assistance versus Control on Peer originality, for High prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e164 — In Human respondent summary task, AI assistance versus Control on Peer originality, for Low prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e165 — In Human respondent summary task, AI assistance versus Control on Creativity index, for High prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e166 — In Human respondent summary task, AI assistance versus Control on Creativity index, for Low prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e167 — In Human respondent summary task, AI assistance versus Control on Lexical TTR, for High prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e168 — In Human respondent summary task, AI assistance versus Control on Lexical TTR, for Low prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e169 — In Human respondent summary task, AI assistance versus Control on Lexical Yule's K, for High prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e170 — In Human respondent summary task, AI assistance versus Control on Lexical Yule's K, for Low prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e171 — In Human respondent summary task, AI assistance versus Control on N-gram novelty share, for High prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### e172 — In Human respondent summary task, AI assistance versus Control on N-gram novelty share, for Low prior AI familiarity compliers (actual AI use).

*No estimate mapped.*

### Estimands without a number

- e54: The outcome is presented in Figure A.21/A.22 which prints no numerical values.
- e55: The outcome is presented in Figure A.21/A.22 which prints no numerical values.
- e56: The outcome is presented in Figure A.21/A.22 which prints no numerical values.
- e57: The outcome is presented in Figure A.21 which prints no numerical values.
- e58: The outcome is presented in Figure A.21 which prints no numerical values.
- e59: The outcome is presented in Figure A.21 which prints no numerical values.
- e60: The outcome is presented in Figure A.21 which prints no numerical values.
- e61: The outcome is presented in Figure A.21 which prints no numerical values.
- e62: The outcome is presented in Figure A.21 which prints no numerical values.
- e63: The outcome is presented in Figure A.21 which prints no numerical values.
- e64: The outcome is presented in Figure A.21 which prints no numerical values.
- e65: The outcome is presented in Figure A.21 which prints no numerical values.
- e66: The outcome is presented in Figure A.21 which prints no numerical values.
- e67: The outcome is presented in Figure A.21 which prints no numerical values.
- e68: The outcome is presented in Figure A.21 which prints no numerical values.
- e69: The outcome is presented in Figure A.21 which prints no numerical values.
- e70: The outcome is presented in Figure A.21 which prints no numerical values.
- e71: The outcome is presented in Figure A.21 which prints no numerical values.
- e72: The outcome is presented in Figure A.21 which prints no numerical values.
- e73: The outcome is presented in Figure A.21 which prints no numerical values.
- e74: The outcome is presented in Figure A.21 which prints no numerical values.
- e75: The outcome is presented in Figure A.21 which prints no numerical values.
- e76: The outcome is presented in Figure A.21 which prints no numerical values.
- e77: The outcome is presented in Figure A.21 which prints no numerical values.
- e78: The outcome is presented in Figure A.21 which prints no numerical values.
- e79: The outcome is presented in Figure A.21 which prints no numerical values.
- e80: The outcome is presented in Figure A.21 which prints no numerical values.
- e81: The outcome is presented in Figure A.21 which prints no numerical values.
- e82: The outcome is presented in Figure A.21 which prints no numerical values.
- e83: The outcome is presented in Figure A.21 which prints no numerical values.
- e84: The outcome is presented in Figure A.21 which prints no numerical values.
- e85: The outcome is presented in Figure A.21 which prints no numerical values.
- e86: The outcome is presented in Figure A.21 which prints no numerical values.
- e87: The outcome is presented in Figure A.21 which prints no numerical values.
- e88: The outcome is presented in Figure A.21 which prints no numerical values.
- e89: The outcome is presented in Figure A.23 which prints no numerical values.
- e90: The outcome is presented in Figure A.23 which prints no numerical values.
- e91: The outcome is presented in Figure A.23 which prints no numerical values.
- e92: The outcome is presented in Figure A.23 which prints no numerical values.
- e106: The outcome is presented in Figure A.30/A.31 which prints no numerical values.
- e107: The outcome is presented in Figure A.30/A.31 which prints no numerical values.
- e108: The outcome is presented in Figure A.34 which prints no numerical values.
- e109: The outcome is presented in Figure A.34 which prints no numerical values.
- e110: The outcome is presented in Figure A.34 which prints no numerical values.
- e111: The outcome is presented in Figure A.34 which prints no numerical values.
- e112: The outcome is presented in Figure A.34 which prints no numerical values.
- e113: The outcome is presented in Figure A.34 which prints no numerical values.
- e114: The outcome is presented in Figure A.34 which prints no numerical values.
- e115: The outcome is presented in Figure A.34 which prints no numerical values.
- e116: The outcome is presented in Figure A.34 which prints no numerical values.
- e117: The outcome is presented in Figure A.34 which prints no numerical values.
- e118: The outcome is presented in Figure A.34 which prints no numerical values.
- e119: The outcome is presented in Figure A.34 which prints no numerical values.
- e120: The outcome is presented in Figure A.34 which prints no numerical values.
- e121: The outcome is presented in Figure A.35 which prints no numerical values.
- e122: The outcome is presented in Figure A.35 which prints no numerical values.
- e123: The outcome is presented in Figure A.35 which prints no numerical values.
- e124: The outcome is presented in Figure A.35 which prints no numerical values.
- e125: The outcome is presented in Figure A.35 which prints no numerical values.
- e126: The outcome is presented in Figure A.35 which prints no numerical values.
- e127: The outcome is presented in Figure A.35 which prints no numerical values.
- e128: The outcome is presented in Figure A.35 which prints no numerical values.
- e129: The outcome is presented in Figure A.35 which prints no numerical values.
- e130: The outcome is presented in Figure A.35 which prints no numerical values.
- e131: The outcome is presented in Figure A.35 which prints no numerical values.
- e132: The outcome is presented in Figure A.35 which prints no numerical values.
- e135: The outcome is presented in Figure A.35 which prints no numerical values.
- e136: The outcome is presented in Figure A.35 which prints no numerical values.
- e137: The outcome is presented in Figure A.35 which prints no numerical values.
- e138: The outcome is presented in Figure A.35 which prints no numerical values.
- e139: The outcome is presented in Figure A.35 which prints no numerical values.
- e140: The outcome is presented in Figure A.35 which prints no numerical values.
- e141: The outcome is presented in Figure A.35 which prints no numerical values.
- e142: The outcome is presented in Figure A.35 which prints no numerical values.
- e143: The outcome is presented in Figure A.35 which prints no numerical values.
- e144: The outcome is presented in Figure A.35 which prints no numerical values.
- e145: The outcome is presented in Figure A.35 which prints no numerical values.
- e146: The outcome is presented in Figure A.35 which prints no numerical values.
- e147: The outcome is presented in Figure A.35 which prints no numerical values.
- e148: The outcome is presented in Figure A.35 which prints no numerical values.
- e149: The outcome is presented in Figure A.35 which prints no numerical values.
- e150: The outcome is presented in Figure A.35 which prints no numerical values.
- e151: The outcome is presented in Figure A.35 which prints no numerical values.
- e152: The outcome is presented in Figure A.35 which prints no numerical values.
- e153: The outcome is presented in Figure A.35 which prints no numerical values.
- e154: The outcome is presented in Figure A.35 which prints no numerical values.
- e155: The outcome is presented in Figure A.35 which prints no numerical values.
- e156: The outcome is presented in Figure A.35 which prints no numerical values.
- e157: The outcome is presented in Figure A.35 which prints no numerical values.
- e158: The outcome is presented in Figure A.35 which prints no numerical values.
- e161: The outcome is presented in Figure A.35 which prints no numerical values.
- e162: The outcome is presented in Figure A.35 which prints no numerical values.
- e163: The outcome is presented in Figure A.35 which prints no numerical values.
- e164: The outcome is presented in Figure A.35 which prints no numerical values.
- e165: The outcome is presented in Figure A.35 which prints no numerical values.
- e166: The outcome is presented in Figure A.35 which prints no numerical values.
- e167: The outcome is presented in Figure A.35 which prints no numerical values.
- e168: The outcome is presented in Figure A.35 which prints no numerical values.
- e169: The outcome is presented in Figure A.35 which prints no numerical values.
- e170: The outcome is presented in Figure A.35 which prints no numerical values.
- e171: The outcome is presented in Figure A.35 which prints no numerical values.
- e172: The outcome is presented in Figure A.35 which prints no numerical values.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 10 ✓) |
| research_design | "online_rct" (p. 10 ✓) |
| identification_strategy | "random_assignment" (p. 11 ✓) |
| experimental_design | "across_person" (p. 27 ✓) |
| unit_of_analysis | "individual" (p. 27 ✓) |
| data_source | ["experimental_data"] (p. 10 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 1718 (p. 27 ✓) |
| preregistered | "yes" (p. 12 ✓) |
| incentivized | "not_stated" (p. 27 ✓) |
| focus_topic | "other" [proposed: survey measurement methodology] (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper embeds validation metrics to measure AI use in surveys." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "writing a short summary of a short article" |
| task_label | "summarizing_synthesis" (p. 29 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "participants recruited through CloudResearch Connect" (p. 10 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 10 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 428 (p. 12 ✓) |
| arm_description | "Instructed not to use external AI tools" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI assistance" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "participants recruited through CloudResearch Connect" (p. 10 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 10 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 436 (p. 12 ✓) |
| arm_description | "Provided with an optional embedded AI writing assistant" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "OpenAI API" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI assistance (low quality)" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "participants recruited through CloudResearch Connect" (p. 10 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 10 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 438 (p. 12 ✓) |
| arm_description | "Provided with an embedded AI writing assistant that produced low quality summaries" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "OpenAI API" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI assistance + employer intent" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "participants recruited through CloudResearch Connect" (p. 10 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 10 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 416 (p. 12 ✓) |
| arm_description | "Provided with AI assistance framed with long-term automation employer intent" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "OpenAI API" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "writing a short summary of a short article" |
| task_label | "summarizing_synthesis" (p. 29 ✓) |
| soc_major_group | "not_applicable" (p. 14 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 14 ✓) |
| task_notes | "Browser-based AI agents completed the same survey instrument and summary task as human respondents to benchmark fully automated responding." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "participants recruited through CloudResearch Connect" (p. 10 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 10 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 428 (p. 12 ✓) |
| arm_description | "Instructed not to use external AI tools" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "AI agent (GPT)" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "scripted browser-based agent" (p. 14 ✓) |
| sample_population_type | "other" [proposed: synthetic AI agents] (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 406 (p. 19 ✓) |
| arm_description | "Fully automated survey completion using a browser-based agent driven by GPT-4o-mini" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini" (p. 14 ✓) |
| ai_role | "ai_only" (p. 14 ✓) |
| is_agentic | true (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Qwen AI agent" |
| is_baseline | false |
| control_type | null (p. 46 ✓) |
| sample_population | "scripted browser-based agent" (p. 14 ✓) |
| sample_population_type | "other" [proposed: synthetic AI agents] (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 553 (p. 46 ✓) |
| arm_description | "Fully automated survey completion using a browser-based agent driven by Qwen3 4B" (p. 46 ✓) |
| arm_notes | null |
| ai_model | "Qwen3 4B" (p. 14 ✓) |
| ai_role | "ai_only" (p. 14 ✓) |
| is_agentic | true (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

## The assembled record and its checks

2 task(s), 7 arm(s), 126 result row(s) (56 reference-arm rows, 88 marked main). Quotes found: 301/301.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Submitted written response | full sample |  | reference | ✓ |  | 87.2 |  |  |  |  | Table A.2, col Difference, row Submitted written response |
| T1 | T1 | C | Submitted written response | full sample |  | main | ✓ |  | 90.4 |  | +3.2 pp |  | 0.11 | Table A.2, col Difference, row Submitted written response |
| T1 | C |  | Final survey completion | full sample |  | reference | ✓ |  | 85.8 |  |  |  |  | Table A.2, col Difference, row Final survey completion |
| T1 | T1 | C | Final survey completion | full sample |  | main | ✓ |  | 87.2 |  | +1.4 pp |  | 0.519 | Table A.2, col Difference, row Final survey completion |
| T1 | C |  | Final completion among text submitters | full sample |  | reference | ✓ |  | 98.4 |  |  |  |  | Table A.2, col Difference, row Final completion among text submitters |
| T1 | T1 | C | Final completion among text submitters | full sample |  | main | ✓ |  | 96.5 |  | -1.9 pp |  | 0.09 | Table A.2, col Difference, row Final completion among text submitters |
| T1 | T2 | C | Submitted written response | full sample |  | robustness |  |  |  |  | +2.6 pp |  | 0.199 | Table A.3, col Retention difference, row Submitted written response |
| T1 | T2 | C | Final survey completion | full sample |  | robustness |  |  |  |  | +1.7 pp |  | 0.459 | Table A.3, col Retention difference, row Final survey completion |
| T1 | T2 | C | Final completion among text submitters | full sample |  | robustness |  |  |  |  | -1.1 pp |  | 0.355 | Table A.3, col Retention difference, row Final completion among text submitters |
| T1 | T3 | C | Submitted written response | full sample |  | robustness |  |  |  |  | -1.2 pp |  | 0.643 | Table A.3, col Retention difference, row Submitted written response |
| T1 | T3 | C | Final survey completion | full sample |  | robustness |  |  |  |  | -2.6 pp |  | 0.294 | Table A.3, col Retention difference, row Final survey completion |
| T1 | T3 | C | Final completion among text submitters | full sample |  | robustness |  |  |  |  | -1.6 pp |  | 0.127 | Table A.3, col Retention difference, row Final completion among text submitters |
| T1 | C |  | Submitted written response | Female vs complement |  | reference |  |  | 88.4 |  |  |  |  | Table A.4, col AI - Control, row Female |
| T1 | T1 | C | Submitted written response | Female vs complement |  | robustness |  |  | 88.6 |  | +0.2 pp |  | 0.088 | Table A.4, col AI - Control, row Female |
| T1 | C |  | Final survey completion | Female vs complement |  | reference |  |  | 86.5 |  |  |  |  | Table A.4, col AI - Control, row Female |
| T1 | T1 | C | Final survey completion | Female vs complement |  | robustness |  |  | 85.4 |  | -1.2 pp |  | 0.172 | Table A.4, col AI - Control, row Female |
| T1 | C |  | Submitted written response | Age 46 or older vs complement |  | reference |  |  | 85.4 |  |  |  |  | Table A.4, col AI - Control, row Age 46 or older |
| T1 | T1 | C | Submitted written response | Age 46 or older vs complement |  | robustness |  |  | 91.2 |  | +5.8 pp |  | 0.267 | Table A.4, col AI - Control, row Age 46 or older |
| T1 | C |  | Final survey completion | Age 46 or older vs complement |  | reference |  |  | 83.4 |  |  |  |  | Table A.4, col AI - Control, row Age 46 or older |
| T1 | T1 | C | Final survey completion | Age 46 or older vs complement |  | robustness |  |  | 86.3 |  | +2.9 pp |  | 0.583 | Table A.4, col AI - Control, row Age 46 or older |
| T1 | C |  | Submitted written response | No bachelor's degree vs complement |  | reference |  |  | 85.5 |  |  |  |  | Table A.4, col AI - Control, row No bachelor’s degree |
| T1 | T1 | C | Submitted written response | No bachelor's degree vs complement |  | robustness |  |  | 88.2 |  | +2.7 pp |  | 0.771 | Table A.4, col AI - Control, row No bachelor’s degree |
| T1 | C |  | Final survey completion | No bachelor's degree vs complement |  | reference |  |  | 83.6 |  |  |  |  | Table A.4, col AI - Control, row No bachelor’s degree |
| T1 | T1 | C | Final survey completion | No bachelor's degree vs complement |  | robustness |  |  | 85.2 |  | +1.6 pp |  | 0.996 | Table A.4, col AI - Control, row No bachelor’s degree |
| T1 | C |  | Submitted written response | Non-White vs complement |  | reference |  |  | 88.1 |  |  |  |  | Table A.4, col AI - Control, row Non-White |
| T1 | T1 | C | Submitted written response | Non-White vs complement |  | robustness |  |  | 90.6 |  | +2.6 pp |  | 0.802 | Table A.4, col AI - Control, row Non-White |
| T1 | C |  | Final survey completion | Non-White vs complement |  | reference |  |  | 86.9 |  |  |  |  | Table A.4, col AI - Control, row Non-White |
| T1 | T1 | C | Final survey completion | Non-White vs complement |  | robustness |  |  | 87.5 |  | +0.6 pp |  | 0.766 | Table A.4, col AI - Control, row Non-White |
| T1 | C |  | Submitted written response | Hispanic/Latino vs complement |  | reference |  |  | 93.5 |  |  |  |  | Table A.4, col AI - Control, row Hispanic/Latino |
| T1 | T1 | C | Submitted written response | Hispanic/Latino vs complement |  | robustness |  |  | 97.3 |  | +3.8 pp |  | 0.92 | Table A.4, col AI - Control, row Hispanic/Latino |
| T1 | C |  | Final survey completion | Hispanic/Latino vs complement |  | reference |  |  | 91.3 |  |  |  |  | Table A.4, col AI - Control, row Hispanic/Latino |
| T1 | T1 | C | Final survey completion | Hispanic/Latino vs complement |  | robustness |  |  | 94.6 |  | +3.3 pp |  | 0.754 | Table A.4, col AI - Control, row Hispanic/Latino |
| T1 | C |  | Submitted written response | Not currently working vs complement |  | reference |  |  | 87.8 |  |  |  |  | Table A.4, col AI - Control, row Not currently working |
| T1 | T1 | C | Submitted written response | Not currently working vs complement |  | robustness |  |  | 88.3 |  | +0.5 pp |  | 0.427 | Table A.4, col AI - Control, row Not currently working |
| T1 | C |  | Final survey completion | Not currently working vs complement |  | reference |  |  | 86.5 |  |  |  |  | Table A.4, col AI - Control, row Not currently working |
| T1 | T1 | C | Final survey completion | Not currently working vs complement |  | robustness |  |  | 85.8 |  | -0.7 pp |  | 0.57 | Table A.4, col AI - Control, row Not currently working |
| T1 | C |  | Chat users / Use rate | full sample |  | reference | ✓ | 428 | 0.0 |  |  |  |  | Table A.5, col Use rate, row AI assistance |
| T1 | T1 | C | Chat users / Use rate | full sample |  | main | ✓ | 436 | 67.4 |  |  |  |  | Table A.5, col Use rate, row AI assistance |
| T1 | C |  | Mean messages (users) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A.5, col Mean messages (users), row AI assistance |
| T1 | T1 | C | Mean messages (users) | full sample |  | main | ✓ |  | 2.6 |  |  |  |  | Table A.5, col Mean messages (users), row AI assistance |
| T1 | T2 | C | Chat users / Use rate | full sample |  | robustness |  | 438 | 64.8 |  |  |  |  | Table A.5, col Use rate, row AI assistance (low quality) |
| T1 | T2 | C | Mean messages (users) | full sample |  | robustness |  |  | 2.76 |  |  |  |  | Table A.5, col Mean messages (users), row AI assistance (low quality) |
| T1 | T3 | C | Chat users / Use rate | full sample |  | robustness |  | 416 | 64.7 |  |  |  |  | Table A.5, col Use rate, row AI assistance + employer intent |
| T1 | T3 | C | Mean messages (users) | full sample |  | robustness |  |  | 2.45 |  |  |  |  | Table A.5, col Mean messages (users), row AI assistance + employer intent |
| T1 | C |  | Words | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Words, row AI assistance |
| T1 | T1 | C | Words | full sample |  | main | ✓ | 436 |  |  | 0.403*** | 0.066 | *** | Table A.7, col Words, row AI assistance |
| T1 | C |  | Seconds per word | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Sec./word, row AI assistance |
| T1 | T1 | C | Seconds per word | full sample |  | main | ✓ | 436 |  |  | -0.200*** | 0.07 | *** | Table A.7, col Sec./word, row AI assistance |
| T1 | C |  | Keystroke / char ratio | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Key/char, row AI assistance |
| T1 | T1 | C | Keystroke / char ratio | full sample |  | main | ✓ | 436 |  |  | -1.037*** | 0.058 | *** | Table A.7, col Key/char, row AI assistance |
| T1 | C |  | Deletion rate | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Delete rate, row AI assistance |
| T1 | T1 | C | Deletion rate | full sample |  | main | ✓ | 436 |  |  | -0.788*** | 0.063 | *** | Table A.7, col Delete rate, row AI assistance |
| T1 | C |  | Paste detected | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Paste, row AI assistance |
| T1 | T1 | C | Paste detected | full sample |  | main | ✓ | 436 |  |  | 0.805*** | 0.062 | *** | Table A.7, col Paste, row AI assistance |
| T1 | C |  | Cut detected | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Cut, row AI assistance |
| T1 | T1 | C | Cut detected | full sample |  | main | ✓ | 436 |  |  | -0.056 | 0.069 |  | Table A.7, col Cut, row AI assistance |
| T1 | C |  | Similarity to AI baseline | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col AI sim., row AI assistance |
| T1 | T1 | C | Similarity to AI baseline | full sample |  | main | ✓ | 436 |  |  | 0.383*** | 0.065 | *** | Table A.7, col AI sim., row AI assistance |
| T1 | C |  | Typos flag | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Typos, row AI assistance |
| T1 | T1 | C | Typos flag | full sample |  | main | ✓ | 436 |  |  | -0.515*** | 0.066 | *** | Table A.7, col Typos, row AI assistance |
| T1 | C |  | Peer originality | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Peer orig., row AI assistance |
| T1 | T1 | C | Peer originality | full sample |  | main | ✓ | 436 |  |  | -0.161** | 0.068 | ** | Table A.7, col Peer orig., row AI assistance |
| T1 | C |  | Creativity index | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Creativ. index, row AI assistance |
| T1 | T1 | C | Creativity index | full sample |  | main | ✓ | 436 |  |  | -0.357*** | 0.066 | *** | Table A.7, col Creativ. index, row AI assistance |
| T1 | C |  | Lexical TTR | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col TTR, row AI assistance |
| T1 | T1 | C | Lexical TTR | full sample |  | main | ✓ | 436 |  |  | 0.137** | 0.066 | ** | Table A.7, col TTR, row AI assistance |
| T1 | C |  | Lexical Yule's K | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Yule's K, row AI assistance |
| T1 | T1 | C | Lexical Yule's K | full sample |  | main | ✓ | 436 |  |  | -0.278*** | 0.065 | *** | Table A.7, col Yule's K, row AI assistance |
| T1 | C |  | N-gram novelty share | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col N-gram nov., row AI assistance |
| T1 | T1 | C | N-gram novelty share | full sample |  | main | ✓ | 436 |  |  | -0.329*** | 0.066 | *** | Table A.7, col N-gram nov., row AI assistance |
| T1 | C |  | Words | Compliers (actual AI use) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Words, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Words | Compliers (actual AI use) |  | main | ✓ | 294 |  |  | 0.598*** | 0.098 | *** | Table A.8, col Words, row Actual AI use (2SLS CACE) |
| T1 | C |  | Seconds per word | Compliers (actual AI use) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Sec./word, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Seconds per word | Compliers (actual AI use) |  | main | ✓ | 294 |  |  | -0.297*** | 0.104 | *** | Table A.8, col Sec./word, row Actual AI use (2SLS CACE) |
| T1 | C |  | Keystroke / char ratio | Compliers (actual AI use) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Key/char, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Keystroke / char ratio | Compliers (actual AI use) |  | main | ✓ | 294 |  |  | -1.539*** | 0.083 | *** | Table A.8, col Key/char, row Actual AI use (2SLS CACE) |
| T1 | C |  | Deletion rate | Compliers (actual AI use) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Delete rate, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Deletion rate | Compliers (actual AI use) |  | main | ✓ | 294 |  |  | -1.169*** | 0.093 | *** | Table A.8, col Delete rate, row Actual AI use (2SLS CACE) |
| T1 | C |  | Paste detected | Compliers (actual AI use) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Paste, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Paste detected | Compliers (actual AI use) |  | main | ✓ | 294 |  |  | 1.194*** | 0.093 | *** | Table A.8, col Paste, row Actual AI use (2SLS CACE) |
| T1 | C |  | Cut detected | Compliers (actual AI use) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Cut, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Cut detected | Compliers (actual AI use) |  | main | ✓ | 294 |  |  | -0.083 | 0.103 |  | Table A.8, col Cut, row Actual AI use (2SLS CACE) |
| T1 | C |  | Similarity to AI baseline | Compliers (actual AI use) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col AI sim., row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Similarity to AI baseline | Compliers (actual AI use) |  | main | ✓ | 294 |  |  | 0.568*** | 0.096 | *** | Table A.8, col AI sim., row Actual AI use (2SLS CACE) |
| T1 | C |  | Typos flag | Compliers (actual AI use) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Typos, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Typos flag | Compliers (actual AI use) |  | main | ✓ | 294 |  |  | -0.765*** | 0.097 | *** | Table A.8, col Typos, row Actual AI use (2SLS CACE) |
| T1 | C |  | Peer originality | Compliers (actual AI use) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Peer orig., row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Peer originality | Compliers (actual AI use) |  | main | ✓ | 294 |  |  | -0.240** | 0.101 | ** | Table A.8, col Peer orig., row Actual AI use (2SLS CACE) |
| T1 | C |  | Creativity index | Compliers (actual AI use) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Creativ. index, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Creativity index | Compliers (actual AI use) |  | main | ✓ | 294 |  |  | -0.530*** | 0.097 | *** | Table A.8, col Creativ. index, row Actual AI use (2SLS CACE) |
| T1 | C |  | Lexical TTR | Compliers (actual AI use) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col TTR, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Lexical TTR | Compliers (actual AI use) |  | main | ✓ | 294 |  |  | 0.204** | 0.097 | ** | Table A.8, col TTR, row Actual AI use (2SLS CACE) |
| T1 | C |  | Lexical Yule's K | Compliers (actual AI use) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Yule's K, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Lexical Yule's K | Compliers (actual AI use) |  | main | ✓ | 294 |  |  | -0.413*** | 0.096 | *** | Table A.8, col Yule's K, row Actual AI use (2SLS CACE) |
| T1 | C |  | N-gram novelty share | Compliers (actual AI use) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col N-gram nov., row Actual AI use (2SLS CACE) |
| T1 | T1 | C | N-gram novelty share | Compliers (actual AI use) |  | main | ✓ | 294 |  |  | -0.488*** | 0.096 | *** | Table A.8, col N-gram nov., row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Similarity to AI baseline | High prior AI familiarity |  | supporting |  |  |  |  | 0.492 |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | Low prior AI familiarity |  | supporting |  |  |  |  | 0.125 |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | High prior AI familiarity compliers (actual AI use) |  | supporting |  |  |  |  | 0.659 |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | Low prior AI familiarity compliers (actual AI use) |  | supporting |  |  |  |  | 0.236 |  |  | text |
| T2 | C |  | Words | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.9, panel Panel B. AI agent vs Baseline Control, col Words, row AI agent |
| T2 | T4 | C | Words | full sample |  | main | ✓ | 406 |  |  | 0.792*** | 0.062 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Words, row AI agent |
| T2 | C |  | Seconds per word | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.9, panel Panel B. AI agent vs Baseline Control, col Sec./word, row AI agent |
| T2 | T4 | C | Seconds per word | full sample |  | main | ✓ | 406 |  |  | -1.357*** | 0.05 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Sec./word, row AI agent |
| T2 | C |  | Keystroke / char ratio | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.9, panel Panel B. AI agent vs Baseline Control, col Key/char, row AI agent |
| T2 | T4 | C | Keystroke / char ratio | full sample |  | main | ✓ | 406 |  |  | -1.849*** | 0.026 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Key/char, row AI agent |
| T2 | C |  | Deletion rate | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.9, panel Panel B. AI agent vs Baseline Control, col Delete rate, row AI agent |
| T2 | T4 | C | Deletion rate | full sample |  | main | ✓ | 406 |  |  | -1.481*** | 0.045 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Delete rate, row AI agent |
| T2 | C |  | Paste detected | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.9, panel Panel B. AI agent vs Baseline Control, col Paste, row AI agent |
| T2 | T4 | C | Paste detected | full sample |  | main | ✓ | 406 |  |  | -0.321*** | 0.067 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Paste, row AI agent |
| T2 | C |  | Cut detected | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.9, panel Panel B. AI agent vs Baseline Control, col Cut, row AI agent |
| T2 | T4 | C | Cut detected | full sample |  | main | ✓ | 406 |  |  | -0.137** | 0.069 | ** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Cut, row AI agent |
| T2 | C |  | Similarity to AI baseline | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.9, panel Panel B. AI agent vs Baseline Control, col AI sim., row AI agent |
| T2 | T4 | C | Similarity to AI baseline | full sample |  | main | ✓ | 406 |  |  | 1.552*** | 0.04 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col AI sim., row AI agent |
| T2 | C |  | Typos flag | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.9, panel Panel B. AI agent vs Baseline Control, col Typos, row AI agent |
| T2 | T4 | C | Typos flag | full sample |  | main | ✓ | 406 |  |  | -1.153*** | 0.055 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Typos, row AI agent |
| T2 | C |  | Peer originality | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.9, panel Panel B. AI agent vs Baseline Control, col Peer orig., row AI agent |
| T2 | T4 | C | Peer originality | full sample |  | main | ✓ | 406 |  |  | -1.464*** | 0.046 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Peer orig., row AI agent |
| T2 | C |  | Creativity index | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.9, panel Panel B. AI agent vs Baseline Control, col Creativ. index, row AI agent |
| T2 | T4 | C | Creativity index | full sample |  | main | ✓ | 406 |  |  | -1.508*** | 0.041 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Creativ. index, row AI agent |
| T2 | C |  | Lexical TTR | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.9, panel Panel B. AI agent vs Baseline Control, col TTR, row AI agent |
| T2 | T4 | C | Lexical TTR | full sample |  | main | ✓ | 406 |  |  | 0.456*** | 0.063 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col TTR, row AI agent |
| T2 | C |  | Lexical Yule's K | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.9, panel Panel B. AI agent vs Baseline Control, col Yule's K, row AI agent |
| T2 | T4 | C | Lexical Yule's K | full sample |  | main | ✓ | 406 |  |  | -0.835*** | 0.058 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Yule's K, row AI agent |
| T2 | C |  | N-gram novelty share | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.9, panel Panel B. AI agent vs Baseline Control, col N-gram nov., row AI agent |
| T2 | T4 | C | N-gram novelty share | full sample |  | main | ✓ | 406 |  |  | -1.075*** | 0.053 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col N-gram nov., row AI agent |

### Checks: 10 failing, 257 warnings

- **fail** `tasks[0].results[36].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `estimates[est_e4_1]` source_cell_mismatch: effect 2.6 is not printed in the cited cell “+3.2 pp” (Table A.3, row “Submitted written response”, column “Retention difference”)
- **fail** `estimates[est_e5_1]` source_cell_mismatch: effect 1.7 is not printed in the cited cell “+1.4 pp” (Table A.3, row “Final survey completion”, column “Retention difference”)
- **fail** `estimates[est_e6_1]` source_cell_mismatch: effect -1.1 is not printed in the cited cell “-1.9 pp” (Table A.3, row “Final completion among text submitters”, column “Retention difference”)
- **fail** `estimates[est_e7_1]` source_cell_mismatch: effect -1.2 is not printed in the cited cell “+3.2 pp” (Table A.3, row “Submitted written response”, column “Retention difference”)
- **fail** `estimates[est_e8_1]` source_cell_mismatch: effect -2.6 is not printed in the cited cell “+1.4 pp” (Table A.3, row “Final survey completion”, column “Retention difference”)
- **fail** `estimates[est_e9_1]` source_cell_mismatch: effect -1.6 is not printed in the cited cell “-1.9 pp” (Table A.3, row “Final completion among text submitters”, column “Retention difference”)
- **fail** `estimates[est_e4_1]` duplicate_source_cell: 2 estimates cite the same cell (Table A.3, row 0, column 2): est_e4_1, est_e7_1
- **fail** `estimates[est_e5_1]` duplicate_source_cell: 2 estimates cite the same cell (Table A.3, row 3, column 2): est_e5_1, est_e8_1
- **fail** `estimates[est_e6_1]` duplicate_source_cell: 2 estimates cite the same cell (Table A.3, row 6, column 2): est_e6_1, est_e9_1
- **warn** `tasks[0].results[36].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.062 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.069 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 0.068 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].stats:n` number_on_page_not_in_quote: n = 294 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:se` number_on_page_not_in_quote: se = 0.098 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].stats:n` number_on_page_not_in_quote: n = 294 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- …
