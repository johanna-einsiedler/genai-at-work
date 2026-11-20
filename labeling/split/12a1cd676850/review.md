# Split extraction, a trial — Tracing AI Assistance and AI Agents in Survey Research (12a1cd676850)

Four passes run 2026-11-20 03:26 with gemini-3.1-pro-preview, prompt version 2b9af957a9+c10c2460c9; 392,088 input and 140,040 output tokens, about $2.46. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Summary task | Participants read a short article, wrote a brief summary and a headline, and then answered a comprehension question about the article. | 1,718 human participants recruited through CloudResearch Connect and synthetic browser-based AI agents | p. 29 ✓ “-ended task. They read one of seven short articles, each assigned at random, and then wrote a brief summary of the article and a short headline” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Baseline Control | Instructed not to use external AI tools | Human respondents | 428 | p. 11 ✓ “respondents assigned to the blocked-AI control condition (n=428)” | p. 11 ✓ “In the control condition, respondents were instructed not to use external AI tools.” |
| T1 | T1 |  |  | AI assistance | Provided with an optional embedded AI writing assistant | Human respondents | 436 | p. 11 ✓ “respondents assigned to the standard AI-access condition (n=436)” | p. 11 ✓ “In the treatment condition, respondents were informed that an AI writing assistant was available and that its use was entirely optional.” |
| T2 | T1 |  |  | AI assistance + employer intent | Provided with an optional embedded AI writing assistant with a long-term automation framing | Human respondents | 416 | p. 11 ✓ “a long-term automation framing condition (n = 416)” | p. 11 ✓ “a long-term automation framing condition (n = 416)” |
| T3 | T1 |  |  | AI assistance (low quality) | Provided with an optional embedded AI writing assistant presented as low quality | Human respondents | 438 | p. 11 ✓ “and a low-quality AI condition (n = 438).” | p. 11 ✓ “and a low-quality AI condition (n = 438).” |
| T4 | T1 |  |  | Actual AI users | Submitted at least one nonempty message to the provided chatbot | Human respondents assigned to standard AI assistance | 294 | p. 29 ✓ “Among the 436 final-analysis respondents assigned AI access, 294 (67.4%) used the chatbot” | p. 13 ✓ “Actual use is defined as submitting at least one nonempty message to the study-provided chatbot.” |
| T5 | T1 |  |  | AI agent (GPT) | Survey completed autonomously by a browser-based agent using gpt-4o-mini | Synthetic AI agent | 406 | p. 43 ✓ “The AI-agent comparison uses N = 834 observations (406 valid AI agents and 428 controls).” | p. 13 ✓ “we administered the same instrument to a scripted browser-based agent using gpt-4o-mini” |
| T6 | T1 |  |  | AI agent (Qwen) | Survey completed autonomously by a browser-based agent using the Qwen3-4B model | Synthetic AI agent | 553 | p. 45 ✓ “This leaves 553 substantive Qwen-agent responses” | p. 45 ✓ “we repeated the data collection using the open-weight Qwen3-4B-Instruct-2507-4bit model” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Submitted written response | percentage points | neutral | behaviour |  | other | worker | Recorded retention stage in survey platform | p. 26 ✓ “The four-arm test for submission of a written response is marginal at the 1” |
| O2 | Final survey completion | percentage points | neutral | behaviour |  | other | worker | Recorded retention stage in survey platform | p. 27 ✓ “The corresponding test for final survey completion is also not statistically significant” |
| O3 | Final completion among text submitters | percentage points | neutral | behaviour |  | other | worker | Recorded retention stage in survey platform | p. 27 ✓ “Among respondents who submitted text, the AI-assistance group was 1.9 percentage points less likely to complete the remaining survey” |
| O4 | Keystroke / char ratio | ratio | neutral | behaviour |  | other | worker | Derived from the parsed keystroke log recorded by custom JavaScript | p. 17 ✓ “Keystroke–Character Ratio: Ratio of total key presses to final characters (keystrokes/characters)” |
| O5 | Deletion rate | rate | neutral | behaviour |  | other | worker | Calculated from keystroke log as excess keystrokes over character count divided by total keystrokes | p. 10 ✓ “deletion rate are constructed as shown in Figure A.6.” |
| O6 | Paste detected | binary indicator | neutral | behaviour |  | other | worker | Captured by custom JavaScript keydown event listeners | p. 17 ✓ “Paste Event: Binary indicator denoting whether a paste action (Ctrl/Command+V) occurred during text entry.” |
| O7 | Words | word count | neutral | performance | other | other | output | Calculated from the final submitted text string | p. 17 ✓ “Character Count: Total number of characters in the final submitted response.” |
| O8 | Seconds per word | seconds | down | performance | duration | productivity_time | worker | Calculated by dividing total task time by word count | p. 10 ✓ “Seconds per word is then computed from task time and final word count, as shown in Figure A.7.” |
| O9 | Cut detected | binary indicator | neutral | behaviour |  | other | worker | Captured by custom JavaScript checking key modifiers | p. 10 ✓ “cut detection, delete counts, and longest delete runs are derived from the parsed keystroke log as shown in Figure A.5.” |
| O10 | Similarity to AI baseline | cosine similarity | neutral | performance | other | other | output | Calculated using sentence-transformers/all-MiniLM-L6-v2 embeddings compared to a model-generated benchmark | p. 18 ✓ “Cosine Similarity to AI Answer: Semantic similarity between the participant’s response and a topic-specific reference summary” |
| O11 | Typos flag | binary indicator | down | performance | error_count | productivity_quality | output | Flagged by gpt-4o-mini as an LLM judge based on spelling and grammar pass | p. 13 ✓ “Typos flag indicates whether evaluators identified typos.” |
| O12 | Peer originality | cosine distance | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Calculated as topic-standardized cosine distance to the peer centroid in the embedding space | p. 18 ✓ “Peer Originality: Embedding distance between a participant’s summary and the centroid of all summaries written about the same article” |
| O13 | Creativity index | standardized index | up | performance | rating | productivity_quality | output | Composite index of novelty, faithfulness, alignment, lexical diversity, and peer originality | p. 15 ✓ “The index combines novelty relative to the AI benchmark, article faithfulness, title-summary alignment, lexical diversity, n-gram novelty, and peer originality” |
| O14 | Lexical Yule's K | statistic | neutral | performance | other | output_diversity | output | Calculated from word token frequencies in the submitted text | p. 18 ✓ “Lexical Diversity: Vocabulary richness estimated via the type–token ratio (TTR) and Yule’s K statistic.” |
| O15 | Lexical TTR | ratio | up | performance | other | output_diversity | output | Calculated as unique tokens divided by total tokens | p. 8 ✓ “Measures such as the type-token ratio, Yule’s K, and n-gram novelty capture how varied or formulaic the writing is.” |
| O16 | N-gram novelty share | proportion | up | performance | other | output_diversity | output | Calculated by extracting n-grams and comparing with those in the source article text | p. 18 ✓ “N-gram Novelty: Proportion of bigrams and trigrams in the participant’s response not present in the original article” |
| O17 | Similarity to article | cosine similarity | neutral | performance | other | productivity_quality | output | Calculated using sentence-transformers embeddings compared to the source article | p. 18 ✓ “Cosine Similarity to Article: Similarity between the participant’s response and the original article text, reflecting topical faithfulness.” |
| O18 | Clarity / coherence | 1 to 5 scale | up | performance | rating | productivity_quality | output | Rated on a 1-5 scale by gpt-4o-mini as an LLM judge based on a provided rubric | p. 15 ✓ “Each participant summary is scored against the reference article on clarity and coherence, factual accuracy, use of own words, and typographical quality.” |
| O19 | Accuracy | 1 to 5 scale | up | performance | rating | productivity_quality | output | Rated on a 1-5 scale by gpt-4o-mini as an LLM judge based on the reference article | p. 16 ✓ “Accuracy (faithfulness to the article’s main idea, key points, and significance)” |
| O20 | Comprehension accuracy | percentage points | up | performance | pass_rate | productivity_quality | worker | Binary correctness of the answer to a multiple choice comprehension question | p. 10 ✓ “After completing the writing task, participants answered a comprehension question about the article.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table A.2, Table A.3 | In Summary task, AI assistance versus Baseline Control on Submitted written response, for full sample | p. 1 ✓ “Task submission was 87.2% in the control group and 90.4% in the standard AI-assistance group.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table A.2, Table A.3 | In Summary task, AI assistance versus Baseline Control on Final survey completion, for full sample | p. 2 ✓ “The corresponding test for final survey completion is also not statistically significant” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table A.2, Table A.3 | In Summary task, AI assistance versus Baseline Control on Final completion among text submitters, for full sample | p. 2 ✓ “Among respondents who submitted text, the AI-assistance group was 1.9 percentage points less likely to complete the remaining survey” |
| E4 | T1 | T1 vs C | O1 | Female |  | ai_vs_no_ai |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Submitted written response, for Female | p. 3 ✓ “The analysis is limited to the preregistered comparison between Control and standard AI assistance.” |
| E5 | T1 | T1 vs C | O1 | Age 46 or older |  | ai_vs_no_ai |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Submitted written response, for Age 46 or older | p. 3 ✓ “The displayed retention rates apply to respondents belonging to the indicated subgroup.” |
| E6 | T1 | T1 vs C | O1 | No bachelor's degree |  | ai_vs_no_ai |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Submitted written response, for No bachelor's degree | p. 3 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership in a linear-probability model” |
| E7 | T1 | T1 vs C | O1 | Non-White |  | ai_vs_no_ai |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Submitted written response, for Non-White | p. 3 ✓ “they therefore test whether the treatment effect differs between the indicated subgroup and its complement.” |
| E8 | T1 | T1 vs C | O1 | Hispanic/Latino |  | ai_vs_no_ai |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Submitted written response, for Hispanic/Latino | p. 3 ✓ “Holm adjustments are applied separately to the task-submission and final-completion families.” |
| E9 | T1 | T1 vs C | O1 | Not currently working |  | ai_vs_no_ai |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Submitted written response, for Not currently working | p. 3 ✓ “The AI-minus-Control column reports the subgroup-specific retention difference.” |
| E10 | T1 | T1 vs C | O2 | Female |  | ai_vs_no_ai |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Final survey completion, for Female | p. 3 ✓ “Final survey completion Female” |
| E11 | T1 | T1 vs C | O2 | Age 46 or older |  | ai_vs_no_ai |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Final survey completion, for Age 46 or older | p. 3 ✓ “Final survey completion Age 46 or older” |
| E12 | T1 | T1 vs C | O2 | No bachelor's degree |  | ai_vs_no_ai |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Final survey completion, for No bachelor's degree | p. 3 ✓ “Final survey completion No bachelor’s degree” |
| E13 | T1 | T1 vs C | O2 | Non-White |  | ai_vs_no_ai |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Final survey completion, for Non-White | p. 3 ✓ “Final survey completion Non-White” |
| E14 | T1 | T1 vs C | O2 | Hispanic/Latino |  | ai_vs_no_ai |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Final survey completion, for Hispanic/Latino | p. 3 ✓ “Final survey completion Hispanic/Latino” |
| E15 | T1 | T1 vs C | O2 | Not currently working |  | ai_vs_no_ai |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Final survey completion, for Not currently working | p. 3 ✓ “Final survey completion Not currently working” |
| E16 | T1 | T1 vs C | O1 | Female vs complement |  | interaction |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Submitted written response, for Female vs complement | p. 2 ✓ “The smallest unadjusted interaction p-value concerns gender and task submission” |
| E17 | T1 | T1 vs C | O1 | Age 46 or older vs complement |  | interaction |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Submitted written response, for Age 46 or older vs complement | p. 3 ✓ “Table A.4:Subgroup heterogeneity in retention under AI assistance” |
| E18 | T1 | T1 vs C | O1 | No bachelor's degree vs complement |  | interaction |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Submitted written response, for No bachelor's degree vs complement | p. 3 ✓ “Heterogeneity p Holm-adjusted p” |
| E19 | T1 | T1 vs C | O1 | Non-White vs complement |  | interaction |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Submitted written response, for Non-White vs complement | p. 3 ✓ “Submitted written response Non-White” |
| E20 | T1 | T1 vs C | O1 | Hispanic/Latino vs complement |  | interaction |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Submitted written response, for Hispanic/Latino vs complement | p. 3 ✓ “Submitted written response Hispanic/Latino” |
| E21 | T1 | T1 vs C | O1 | Not currently working vs complement |  | interaction |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Submitted written response, for Not currently working vs complement | p. 3 ✓ “Submitted written response Not currently working” |
| E22 | T1 | T1 vs C | O2 | Female vs complement |  | interaction |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Final survey completion, for Female vs complement | p. 3 ✓ “Final survey completion Female 86.5%” |
| E23 | T1 | T1 vs C | O2 | Age 46 or older vs complement |  | interaction |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Final survey completion, for Age 46 or older vs complement | p. 3 ✓ “Final survey completion Age 46 or older 83.4%” |
| E24 | T1 | T1 vs C | O2 | No bachelor's degree vs complement |  | interaction |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Final survey completion, for No bachelor's degree vs complement | p. 3 ✓ “Final survey completion No bachelor’s degree 83.6%” |
| E25 | T1 | T1 vs C | O2 | Non-White vs complement |  | interaction |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Final survey completion, for Non-White vs complement | p. 3 ✓ “Final survey completion Non-White 86.9%” |
| E26 | T1 | T1 vs C | O2 | Hispanic/Latino vs complement |  | interaction |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Final survey completion, for Hispanic/Latino vs complement | p. 3 ✓ “Final survey completion Hispanic/Latino 91.3%” |
| E27 | T1 | T1 vs C | O2 | Not currently working vs complement |  | interaction |  | Table A.4 | In Summary task, AI assistance versus Baseline Control on Final survey completion, for Not currently working vs complement | p. 3 ✓ “Final survey completion Not currently working 86.5%” |
| E28 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Summary task, AI assistance versus Baseline Control on Keystroke / char ratio, for full sample | p. 12 ✓ “AI assistance reduces the keystrokes-per-character ratio by 1.040, a drop more than twice the control-group level.” |
| E29 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Summary task, AI assistance versus Baseline Control on Deletion rate, for full sample | p. 13 ✓ “Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group.” |
| E30 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Summary task, AI assistance versus Baseline Control on Paste detected, for full sample | p. 13 ✓ “Positive coefficients indicate higher values relative to the control group.” |
| E31 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Summary task, AI assistance versus Baseline Control on Words, for full sample | p. 12 ✓ “Across these outcomes, AI access is associated with longer submitted text” |
| E32 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Summary task, AI assistance versus Baseline Control on Seconds per word, for full sample | p. 12 ✓ “and shorter completion times.” |
| E33 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Summary task, AI assistance versus Baseline Control on Cut detected, for full sample | p. 13 ✓ “Points report standardized coefficients from separate models with article-topic fixed effects.” |
| E34 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.30, Figure A.31, Figure A.34 | In Summary task, AI assistance versus Baseline Control on Similarity to AI baseline, for full sample | p. 12 ✓ “Figure 3 shows that AI-assisted responses move closer to the study-specific AI benchmark” |
| E35 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.30, Figure A.31, Figure A.34 | In Summary task, AI assistance versus Baseline Control on Typos flag, for full sample | p. 12 ✓ “Furthermore, the evaluator identifies fewer typos in AI-assisted answers relative to the control.” |
| E36 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Summary task, AI assistance versus Baseline Control on Peer originality, for full sample | p. 4 ✓ “and peer distinctiveness falls. Non-adversarial” |
| E37 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Summary task, AI assistance versus Baseline Control on Creativity index, for full sample | p. 13 ✓ “Bars show 95% confidence intervals based on HC1 robust standard errors.” |
| E38 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Summary task, AI assistance versus Baseline Control on Lexical Yule's K, for full sample | p. 13 ✓ “Creativity and originality includes peer originality, creativity, lexical diversity, and n-gram novelty.” |
| E39 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Summary task, AI assistance versus Baseline Control on Lexical TTR, for full sample | p. 13 ✓ “Full estimates appear in Tables Table A.7 and Table A.8.” |
| E40 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.34 | In Summary task, AI assistance versus Baseline Control on N-gram novelty share, for full sample | p. 13 ✓ “Additional measures appear in Figure A.22” |
| E41 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure A.21, Figure A.22 | In Summary task, AI assistance versus Baseline Control on Similarity to article, for full sample | p. 32 ✓ “Relative to Figure 3, this extended specification adds a Text alignment category” |
| E42 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In Summary task, AI assistance versus Baseline Control on Clarity / coherence, for full sample | p. 32 ✓ “and expands the Evaluation category to include Clarity / coherence and Accuracy” |
| E43 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai |  | Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In Summary task, AI assistance versus Baseline Control on Accuracy, for full sample | p. 32 ✓ “where higher values indicate better evaluator assessments.” |
| E44 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai |  | Figure A.23 | In Summary task, AI assistance versus Baseline Control on Comprehension accuracy, for full sample | p. 32 ✓ “Each point compares one AI condition with the shared human control baseline in a separate linear probability model” |
| E45 | T1 | T1 vs C | O4 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Keystroke / char ratio, for High prior AI familiarity | p. 47 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E46 | T1 | T1 vs C | O5 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Deletion rate, for High prior AI familiarity | p. 47 ✓ “Full-opacity estimates correspond to high familiarity” |
| E47 | T1 | T1 vs C | O6 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Paste detected, for High prior AI familiarity | p. 47 ✓ “while transparent estimates correspond to low familiarity.” |
| E48 | T1 | T1 vs C | O7 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Words, for High prior AI familiarity | p. 47 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E49 | T1 | T1 vs C | O8 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Seconds per word, for High prior AI familiarity | p. 47 ✓ “Thick inner intervals are 90% confidence intervals” |
| E50 | T1 | T1 vs C | O9 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Cut detected, for High prior AI familiarity | p. 47 ✓ “and thin outer intervals are 95% confidence intervals.” |
| E51 | T1 | T1 vs C | O10 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Similarity to AI baseline, for High prior AI familiarity | p. 47 ✓ “Outcomes are standardized using the pooled AI-assistance-versus-Control sample.” |
| E52 | T1 | T1 vs C | O11 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Typos flag, for High prior AI familiarity | p. 47 ✓ “All models include familiarity-specific article-topic fixed effects and use HC1 robust standard errors.” |
| E53 | T1 | T1 vs C | O12 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Peer originality, for High prior AI familiarity | p. 47 ✓ “In the high-familiarity sample (N = 588)” |
| E54 | T1 | T1 vs C | O13 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Creativity index, for High prior AI familiarity | p. 47 ✓ “assignment to AI assistance increased similarity to the AI benchmark” |
| E55 | T1 | T1 vs C | O14 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Lexical Yule's K, for High prior AI familiarity | p. 47 ✓ “by 0.492 standard deviations” |
| E56 | T1 | T1 vs C | O15 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Lexical TTR, for High prior AI familiarity | p. 47 ✓ “while the corresponding CACE estimate was 0.659 standard deviations.” |
| E57 | T1 | T1 vs C | O16 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on N-gram novelty share, for High prior AI familiarity | p. 47 ✓ “In the low-familiarity sample (N = 276)” |
| E58 | T1 | T1 vs C | O4 | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Keystroke / char ratio, for Low prior AI familiarity | p. 47 ✓ “the analogous estimates were 0.125 and 0.236 standard deviations.” |
| E59 | T1 | T1 vs C | O5 | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Deletion rate, for Low prior AI familiarity | p. 47 ✓ “Because outcomes are standardized separately within each subgroup” |
| E60 | T1 | T1 vs C | O6 | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Paste detected, for Low prior AI familiarity | p. 47 ✓ “these coefficients represent within-group standardized effects.” |
| E61 | T1 | T1 vs C | O7 | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Words, for Low prior AI familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models” |
| E62 | T1 | T1 vs C | O8 | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Seconds per word, for Low prior AI familiarity | p. 47 ✓ “only the ITT interaction for the typo indicator remains statistically significant after Holm adjustment” |
| E63 | T1 | T1 vs C | O9 | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Cut detected, for Low prior AI familiarity | p. 73 ✓ “CACE interaction remains significant after adjustment” |
| E64 | T1 | T1 vs C | O10 | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Similarity to AI baseline, for Low prior AI familiarity | p. 48 ✓ “Taken together, the subset and interaction results provide no general evidence” |
| E65 | T1 | T1 vs C | O11 | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Typos flag, for Low prior AI familiarity | p. 48 ✓ “that the observable effects of AI assistance are weaker among respondents with greater prior AI experience.” |
| E66 | T1 | T1 vs C | O12 | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Peer originality, for Low prior AI familiarity | p. 47 ✓ “Effects of AI assistance by prior AI familiarity” |
| E67 | T1 | T1 vs C | O13 | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Creativity index, for Low prior AI familiarity | p. 47 ✓ “High prior familiarity includes respondents who reported using AI tools often or a lot” |
| E68 | T1 | T1 vs C | O14 | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Lexical Yule's K, for Low prior AI familiarity | p. 47 ✓ “low prior familiarity includes respondents who had tried them only once or twice or had never used them.” |
| E69 | T1 | T1 vs C | O15 | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Lexical TTR, for Low prior AI familiarity | p. 47 ✓ “Estimand ITT: AI assistance assignment” |
| E70 | T1 | T1 vs C | O16 | Low prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on N-gram novelty share, for Low prior AI familiarity | p. 47 ✓ “Separate familiarity subsets High familiarity” |
| E71 | T1 | T1 vs C | O4 | High vs Low prior AI familiarity |  | interaction |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Keystroke / char ratio, for High vs Low prior AI familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models...” |
| E72 | T1 | T1 vs C | O11 | High vs Low prior AI familiarity |  | interaction |  | Figure A.35 | In Summary task, AI assistance versus Baseline Control on Typos flag, for High vs Low prior AI familiarity | p. 47 ✓ “only the ITT interaction for the typo indicator remains statistically significant” |
| E73 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table A.3 | In Summary task, AI assistance + employer intent versus Baseline Control on Submitted written response, for full sample | p. 2 ✓ “Submitted written response AI assistance + employer intent - Control” |
| E74 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table A.3 | In Summary task, AI assistance + employer intent versus Baseline Control on Final survey completion, for full sample | p. 2 ✓ “Final survey completion AI assistance + employer intent - Control” |
| E75 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table A.3 | In Summary task, AI assistance + employer intent versus Baseline Control on Final completion among text submitters, for full sample | p. 2 ✓ “Final completion among text submitters AI assistance + employer intent - Control” |
| E76 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Summary task, AI assistance + employer intent versus Baseline Control on Keystroke / char ratio, for full sample | p. 31 ✓ “The three series correspond to AI_only (n = 436), AI_low (n = 438), and AI_long_term (n = 416)” |
| E77 | T1 | T2 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Summary task, AI assistance + employer intent versus Baseline Control on Similarity to article, for full sample | p. 31 ✓ “each compared against baseline control (n = 428 ).” |
| E78 | T1 | T2 vs C | O20 | full sample |  | ai_vs_no_ai |  | Figure A.23 | In Summary task, AI assistance + employer intent versus Baseline Control on Comprehension accuracy, for full sample | p. 32 ✓ “The four contrasts are AI_only, AI_low, AI_long_term, and the AI-agent benchmark.” |
| E79 | T1 | T3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table A.3 | In Summary task, AI assistance (low quality) versus Baseline Control on Submitted written response, for full sample | p. 2 ✓ “Submitted written response AI assistance (low quality) - Control” |
| E80 | T1 | T3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table A.3 | In Summary task, AI assistance (low quality) versus Baseline Control on Final survey completion, for full sample | p. 2 ✓ “Final survey completion AI assistance (low quality) - Control” |
| E81 | T1 | T3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table A.3 | In Summary task, AI assistance (low quality) versus Baseline Control on Final completion among text submitters, for full sample | p. 2 ✓ “Final completion among text submitters AI assistance (low quality) - Control” |
| E82 | T1 | T3 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Summary task, AI assistance (low quality) versus Baseline Control on Seconds per word, for full sample | p. 31 ✓ “The extended specification includes Seconds per word in Behavior” |
| E83 | T1 | T3 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In Summary task, AI assistance (low quality) versus Baseline Control on Similarity to article, for full sample | p. 31 ✓ “Similarity to article in Text alignment, and Clarity / coherence and Accuracy in Evaluation.” |
| E84 | T1 | T3 vs C | O20 | full sample |  | ai_vs_no_ai |  | Figure A.23 | In Summary task, AI assistance (low quality) versus Baseline Control on Comprehension accuracy, for full sample | p. 32 ✓ “Horizontal bars show 95% HC1 confidence intervals.” |
| E85 | T1 | T4 vs C | O4 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.34 | In Summary task, Actual AI users versus Baseline Control on Keystroke / char ratio, for full sample | p. 13 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E86 | T1 | T4 vs C | O5 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.34 | In Summary task, Actual AI users versus Baseline Control on Deletion rate, for full sample | p. 29 ✓ “Actual AI use (2SLS CACE)” |
| E87 | T1 | T4 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.30, Figure A.31, Figure A.34 | In Summary task, Actual AI users versus Baseline Control on Similarity to AI baseline, for full sample | p. 29 ✓ “Each column reports a separate, exactly identified 2SLS regression.” |
| E88 | T1 | T4 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure A.30, Figure A.31 | In Summary task, Actual AI users versus Baseline Control on Clarity / coherence, for full sample | p. 42 ✓ “red squares report 2SLS CACE estimates of actual AI use instrumented by randomized assignment” |
| E89 | T1 | T4 vs C | O19 | full sample |  | ai_vs_no_ai |  | Figure A.30, Figure A.31 | In Summary task, Actual AI users versus Baseline Control on Accuracy, for full sample | p. 42 ✓ “A CACE interpretation requires the standard instrumental-variable assumptions.” |
| E90 | T1 | T4 vs C | O4 | High prior AI familiarity |  | ai_vs_no_ai |  | Figure A.35 | In Summary task, Actual AI users versus Baseline Control on Keystroke / char ratio, for High prior AI familiarity | p. 47 ✓ “and red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E91 | T1 | T5 vs C | O4 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.34 | In Summary task, AI agent (GPT) versus Baseline Control on Keystroke / char ratio, for full sample | p. 19 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E92 | T1 | T5 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.30, Figure A.31, Figure A.34 | In Summary task, AI agent (GPT) versus Baseline Control on Similarity to AI baseline, for full sample | p. 42 ✓ “blue triangles compare valid AI-agent summaries with human Control summaries.” |
| E93 | T1 | T5 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure A.30, Figure A.31 | In Summary task, AI agent (GPT) versus Baseline Control on Clarity / coherence, for full sample | p. 42 ✓ “The AI-agent estimates compare the same 428 Control respondents with 406 valid AI-agent summaries” |
| E94 | T1 | T5 vs C | O20 | full sample |  | ai_vs_no_ai |  | Figure A.23 | In Summary task, AI agent (GPT) versus Baseline Control on Comprehension accuracy, for full sample | p. 32 ✓ “Coefficients are reported in percentage points, so positive values indicate higher probability” |
| E95 | T1 | T6 vs C | O4 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Summary task, AI agent (Qwen) versus Baseline Control on Keystroke / char ratio, for full sample | p. 46 ✓ “and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E96 | T1 | T6 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In Summary task, AI agent (Qwen) versus Baseline Control on Similarity to AI baseline, for full sample | p. 46 ✓ “All models include article-topic fixed effects and HC1 standard errors.” |

## b. The exhibits as printed

### Table 1 (p. 7) — Table 1:Measure families in the framework

Cells found on the page: 0/0 (empty).

| Measure family | Illustrative measures | Authentication role |
|---|---|---|
| Behavior | Paste events, task time, seconds per word, keystrokes, extra keystrokes, deletions, keystroke-to-character ratio | Captures how the response was produced and whether it appears to have been drafted in the survey box. |
| Evaluation | Quality index, clarity/coherence, accuracy, typo indicators | Captures apparent response quality as supplementary evidence. |
| AI signature | Similarity to benchmark AI answer, title similarity to benchmark AI answer, novelty relative to AI benchmark | Measures proximity to prompt-specific AI output. |
| Creativity and originality | Peer originality, peer distance, creativity index, lexical diversity, n-gram novelty | Captures how distinctive the response remains relative to peers. |

### Table A.1 (p. 26) — Table A.1:Attrition and sample construction by randomized assignment arm

Cells found on the page: 25/25 (table_cells).

| Assignment arm | Assigned | Submitted text | Task attrition: no text | Text submitted; final incomplete | Final analysis |
|---|---|---|---|---|---|
| Control | 499 | 435 (87.2%) | 64 (12.8%) | 7 (1.4%) | 428 (85.8%) |
| AI assistance | 500 | 452 (90.4%) | 48 (9.6%) | 16 (3.2%) | 436 (87.2%) |
| AI assistance + employer intent | 500 | 430 (86.0%) | 70 (14.0%) | 14 (2.8%) | 416 (83.2%) |
| AI assistance (low quality) | 501 | 450 (89.8%) | 51 (10.2%) | 12 (2.4%) | 438 (87.4%) |
| Total | 2,000 | 1,767 (88.3%) | 233 (11.7%) | 49 (2.5%) | 1,718 (85.9%) |

*Notes:* Notes: Percentages use the number assigned to each experimental arm as the denominator. Task attrition indicates that the respondent was assigned to a condition but did not submit a written response. “Text submitted; final incomplete” identifies respondents who submitted text but did not complete the remainder of the survey. The final-analysis column contains respondents who both submitted text and completed the survey.

### Table A.2 (p. 27) — Table A.2:Tests of differential attrition

Cells found on the page: 21/21 (table_cells).

| Stage | Control retention | AI-assistance retention | Difference | 95% CI | Four-arm test | Omnibus p | Fisher p |
|---|---|---|---|---|---|---|---|
| Submitted written response | 87.2% | 90.4% | +3.2 pp | [-0.7, 7.1] | χ2(3) = 6.45 | .092 | .110 |
| Final survey completion | 85.8% | 87.2% | +1.4 pp | [-2.8, 5.7] | χ2(3) = 4.68 | .197 | .519 |
| Final completion among text submitters | 98.4% | 96.5% | -1.9 pp | [-4.0, 0.1] | χ2(3) = 3.56 | .313 | .090 |

*Notes:* Notes: Retention differences compare standard AI assistance with Control and are expressed in percentage points; positive estimates indicate higher retention under AI assistance. The four-arm columns report Pearson chi-squared tests comparing all randomized conditions. Fisherp-values test the standard AI-assistance-versus-Control comparison. The first two outcomes use all assigned respondents as the denominator. The third is conditional on having submitted a written response.

### Table A.3 (p. 27) — Table A.3:Pairwise retention comparisons with the control group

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

*Notes:* Notes: Entries are percentage-point differences in retention relative to Control. Positive values indicate higher retention than in Control. Unadjustedp-values are from Fisher exact tests. Holm-adjustedp-values correct for the three treatment-versus-Control comparisons separately within each retention outcome. Final completion among text submitters is conditional on submitting a written response.

### Table A.4 (p. 28) — Table A.4:Subgroup heterogeneity in retention under AI assistance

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

*Notes:* Notes: The analysis is limited to the preregistered comparison between Control and standard AI assistance. The displayed retention rates apply to respondents belonging to the indicated subgroup. The AI-minus-Control column reports the subgroup-specific retention difference. Heterogeneityp-values test the interaction between AI assignment and subgroup membership in a linear-probability model with HC1 robust standard errors; they therefore test whether the treatment effect differs between the indicated subgroup and its complement. Holm adjustments are applied separately to the task-submission and final-completion families.

### Table A.5 (p. 28) — Table A.5:Use of the study-provided AI assistant by randomized assignment arm

Cells found on the page: 15/15 (table_cells).

| Assignment arm | N | Chat users | Use rate | Mean messages (users) |
|---|---|---|---|---|
| Control | 428 | 0 | 0.0% | NA |
| AI assistance | 436 | 294 | 67.4% | 2.60 |
| AI assistance (low quality) | 438 | 284 | 64.8% | 2.76 |
| AI assistance + employer intent | 416 | 269 | 64.7% | 2.45 |

*Notes:* Notes: “Chat users” are respondents who submitted at least one nonempty message to the study-provided chatbot. The use rate is the proportion of respondents in each assignment arm who did so. Mean messages are calculated among chatbot users only. Control respondents did not have access to the study-provided chatbot; the table does not capture possible use of external AI tools.

### Table A.6 (p. 28) — Table A.6:False-positive and false-negative rates across classifier thresholds

Cells found on the page: 24/24 (table_cells).

| Comparison | Threshold 0.45 FPR | Threshold 0.45 FNR | Threshold 0.55 FPR | Threshold 0.55 FNR | Threshold 0.60 FPR | Threshold 0.60 FNR | Threshold 0.90 FPR | Threshold 0.90 FNR |
|---|---|---|---|---|---|---|---|---|
| AI Usage vs Control | 0.047 | 0.190 | 0.035 | 0.231 | 0.026 | 0.259 | 0.000 | 0.595 |
| AI Assistance vs Control | 0.126 | 0.335 | 0.049 | 0.374 | 0.042 | 0.388 | 0.005 | 0.562 |
| AI Agent or AI Assistance vs Control | 0.058 | 0.192 | 0.037 | 0.201 | 0.033 | 0.204 | 0.005 | 0.305 |

*Notes:* Notes: Each comparison uses OOF scores from its own best-performing classifier. A response is classified as positive when its score is greater than or equal to the stated threshold. FPR is the number of Baseline Control responses classified as positive divided by the total number of Baseline Control responses. FNR is the number of positive-class responses classified as Control divided by the total number of positive-class responses. The positive class is defined separately for each row as indicated by the comparison label.

### Table A.7 (p. 28) — Table A.7: Summary-only coefficient regressions: AI assistance (AI_only) vs Control (refers to Figure 3)

Cells found on the page: 60/60 (table_cells).

| Dependent variable | Key/char | Delete rate | Paste | Words | Sec./word | Cut | AI sim. | Typos | Peer orig. | Creativ. index | Yule’s K | TTR | N-gram nov. |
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

*Notes:* Notes: Standard errors in parentheses; HC1 robust SEs. All regressions include topic fixed effects, standardized outcomes, and omit the Coloring topic. *p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A.8 (p. 29) — Table A.8:Effects of actual AI use on summary-task outcomes: 2SLS CACE estimates (refers to Figure 3)

Cells found on the page: 60/60 (table_cells).

| Dependent variable | Key/char | Delete rate | Paste | Words | Sec./word | Cut | AI sim. | Typos | Peer orig. | Creativ. index | Yule’s K | TTR | N-gram nov. |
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
| Excluded-instrument F(HC1) | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 |
| First-stage partial R2 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 |
| Topic FE | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

*Notes:* Notes: Each column reports a separate, exactly identified 2SLS regression. Actual AI use equals one when a respondent submitted at least one nonempty message to the provided chatbot. Random assignment to the AI-only treatment is used as an instrument for actual use. Outcomes are standardized within the pooled AI-only and control sample. All specifications include article-topic fixed effects and omit the Coloring topic. HC1 robust standard errors are reported in parentheses. Among the 436 final-analysis respondents assigned AI access, 294 (67.4%) used the chatbot; no control respondent had recorded use. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A.9 (p. 30) — Table A.9:Summary-only coefficient regressions: AI assistance and AI agent vs Baseline Control (refers to Figure A.16)

Cells found on the page: 60/60 (table_cells).

**Panel Panel A. AI assistance vs Baseline Control**

**Panel A. AI assistance vs Baseline Control**
| Dependent variable | Sec./word | Words | Delete rate | Key/char | Paste | Cut | AI sim. | Typos | TTR | Yule’s K | N-gram nov. | Peer orig. | Creativ. index |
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
| Dependent variable | Sec./word | Words | Delete rate | Key/char | Paste | Cut | AI sim. | Typos | TTR | Yule’s K | N-gram nov. | Peer orig. | Creativ. index |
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

*Notes:* Notes: Standard errors in parentheses; HC1 robust SEs. All regressions include topic fixed effects, standardized outcomes, and omit the Coloring topic. *p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A.10 (p. 38) — Table A.10:Standalone predictive power of indicators across AI-use classifiers

Cells found on the page: 60/60 (table_cells).

| Indicator | AI only ROC-AUC | AI only Avg. prec. | AI only Recall | AI only F1 | Any AI ROC-AUC | Any AI Avg. prec. | Any AI Recall | Any AI F1 | AI assistance or Agent ROC-AUC | AI assistance or Agent Avg. prec. | AI assistance or Agent Recall | AI assistance or Agent F1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Behavior Seconds per word | 0.617 | 0.664 | 0.683 | 0.601 | 0.593 | 0.839 | 0.672 | 0.714 | 0.805 | 0.915 | 0.755 | 0.782 |
| Behavior Words | 0.640 | 0.604 | 0.651 | 0.645 | 0.597 | 0.801 | 0.568 | 0.668 | 0.703 | 0.750 | 0.783 | 0.797 |
| Behavior Deletion rate | 0.762 | 0.801 | 0.702 | 0.686 | 0.729 | 0.897 | 0.685 | 0.756 | 0.865 | 0.928 | 0.829 | 0.848 |
| Behavior Keystroke / char ratio | 0.767 | 0.819 | 0.569 | 0.705 | 0.734 | 0.900 | 0.513 | 0.669 | 0.873 | 0.940 | 0.767 | 0.860 |
| Behavior Paste detected | 0.652 | 0.679 | 0.385 | 0.537 | 0.627 | 0.835 | 0.324 | 0.483 | 0.567 | 0.723 | 0.200 | 0.326 |
| Behavior Cut detected | 0.498 | 0.503 | 0.995 | 0.671 | 0.499 | 0.750 | 0.995 | 0.856 | 0.500 | 0.663 | 0.998 | 0.798 |
| AI signature Similarity to AI baseline | 0.696 | 0.763 | 0.679 | 0.652 | 0.642 | 0.868 | 0.626 | 0.704 | 0.839 | 0.929 | 0.779 | 0.822 |
| Evaluation Typos flag | 0.606 | 0.573 | 0.741 | 0.666 | 0.598 | 0.794 | 0.723 | 0.767 | 0.678 | 0.760 | 0.866 | 0.818 |
| Creativity and originality Lexical TTR (higher = more diverse) | 0.538 | 0.522 | 0.537 | 0.542 | 0.561 | 0.779 | 0.553 | 0.651 | 0.591 | 0.682 | 0.627 | 0.678 |
| Creativity and originality Lexical Yule’s K (lower = more diverse) | 0.636 | 0.629 | 0.672 | 0.634 | 0.606 | 0.818 | 0.632 | 0.708 | 0.695 | 0.786 | 0.730 | 0.756 |
| Creativity and originality N-gram novelty share (higher = more novel) | 0.603 | 0.609 | 0.495 | 0.547 | 0.555 | 0.795 | 0.450 | 0.576 | 0.723 | 0.813 | 0.638 | 0.717 |
| Creativity and originality Peer originality (higher = more original) | 0.661 | 0.697 | 0.706 | 0.644 | 0.612 | 0.840 | 0.661 | 0.717 | 0.826 | 0.917 | 0.795 | 0.811 |
| Creativity and originality Creativity index (higher = more creative) | 0.675 | 0.727 | 0.658 | 0.634 | 0.614 | 0.846 | 0.616 | 0.693 | 0.817 | 0.912 | 0.761 | 0.806 |

*Notes:* Notes: Each cell reports performance from a standalone cross-validated logistic-regression classifier estimated with a single indicator at a time. Columns report ROC-AUC, average precision, recall, and F1. AI only compares human AI_only responses to Baseline Control;Any AI compares all human AI-assistance arms (AI_only, AI_low, and AI_long_term) to Baseline Control;AI assistance or Agentcombines humanAI_only responses and all AI agent responses (N = 406) against Baseline Control. Indicators are grouped intoBehavior, AI signature, Evaluation, andCreativity and originality, matching the summary-only benchmark coefficient plot. Baseline Control hasN = 428; positive-class sample sizes areN = 436 for AI only,N = 1290 for Any AI, andN = 842 for AI assistance or Agent.

### Table A.11 (p. 41) — Table A.11:Models used in the experiment, annotation pipeline, and robustness analyses

Cells found on the page: 21/21 (table_cells).

| Model and project role | Exact project identifier | Access and license | Execution | Reported knowledge cutoff | Publisher | Language coverage |
|---|---|---|---|---|---|---|
| GPT-4o mini Study assistant, synthetic agent, primary evaluator, and benchmark generator | gpt-4o-mini Provider API alias | Closed weights; proprietary | Cloud; OpenAI API | October 1, 2023 | OpenAI | Multilingual. OpenAI does not provide an exhaustive language list. |
| Qwen3 4B Instruct 2507 Robustness evaluator and benchmark generator | mlx-community/Qwen3-4B-Instruct-2507-4bit Upstream: Qwen/Qwen3-4B-Instruct-2507 | Open weights; Apache License 2.0 | Local, Apple arm64; MLX-LM; 4-bit | Not disclosed for this checkpoint | Qwen Team / Alibaba Cloud | The Qwen3 family reports support for 119 languages and dialects; the exact 2507 model card does not separately enumerate them. |
| Llama 3.1 8B Instruct Robustness evaluator and benchmark generator | mlx-community/Llama-3.1-8B-Instruct-4bit Upstream: meta-llama/Meta-Llama-3.1-8B-Instruct | Open weights; Meta Llama 3.1 Community License | Local, Apple arm64; MLX-LM; 4-bit | December 2023 | Meta | English, German, French, Italian, Portuguese, Hindi, Spanish, and Thai. |
| Mistral 7B Instruct v0.3 Robustness evaluator and benchmark generator | mlx-community/Mistral-7B-Instruct-v0.3-4bit Upstream: mistralai/Mistral-7B-Instruct-v0.3 | Open weights; Apache License 2.0 | Local, Apple arm64; MLX-LM; 4-bit | Not disclosed | Mistral AI | The official v0.3 model card does not enumerate a supported-language set. |
| all-MiniLM-L6-v2 Semantic-similarity and peer-originality encoder | sentence-transformers/all-MiniLM-L6-v2 | Open weights; Apache License 2.0 | Local; Transformers / PyTorch | Not reported | Sentence Transformers | English |

*Notes:* Notes: GPT-4o mini was used for the respondent-facing assistant, the synthetic survey agent, the primary LLM-based evaluation measures, and the topic-specific AI benchmark summaries. Qwen, Llama, and Mistral were used only for robustness reannotation and model-specific benchmark generation. The MiniLM encoder It produced 384-dimensional, L2-normalized embeddings and was held fixed across the GPT-4o mini, Qwen, Llama, and Mistral comparisons. Official model documentation:GPT-4o mini; Qwen3 4B Instruct 2507; Llama 3.1 8B Instruct; Mistral 7B Instruct v0.3; and all-MiniLM-L6-v2.

### Figure 1 (p. 6) — Figure 1: Survey-embedded pipeline for measuring AI involvement in open-ended responses.

pipeline overview

### Figure 2 (p. 9) — Figure 2: Embedding-based measures of AI proximity and response distinctiveness.

Notes: The left panel compares a response to benchmark AI output for the same prompt, yielding AI signature. The right panel compares the same response to the leave-one-out centroid of peer responses, yielding peer originality, defined as one minus cosine similarity. Both measures are computed in a shared semantic space and distinguish AI similarity from peer distinctiveness.

### Figure 3 (p. 13) — Figure 3: Standardized differences in summary-task outcomes between the human AI-only treatment and the human control group.

Notes: Points report standardized coefficients from separate models with article-topic fixed effects. Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group. Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment. Actual use is defined as submitting at least one nonempty message to the study-provided chatbot. Bars show 95% confidence intervals based on HC1 robust standard errors. Positive coefficients indicate higher values relative to the control group.Behavior includes summary length, production speed, revisionintensity, andcut/pasteactivity. AI signaturecapturessimilaritytoabenchmarkAIsummary. Typos flagindicates whether evaluators identified typos. Creativity and originalityincludes peer originality, creativity, lexical diversity, and n-gram novelty. Full estimates appear in Tables Table A.7 and Table A.8. Additional measures appear in Figure A.22; results for the other AI arms, including low-quality AI, appear in Figure A.21.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| ITT: AI assistance (N=) | 436 |
| 2SLS CACE: actual AI use (IV N=) | 864 |

Numbers found on the page: 3/3.

### Figure 4 (p. 15) — Figure 4: Empirical AI-assistance decision threshold and outcome sensitivity.

Notes: The positive class contains 436 respondents assigned to theAI_only condition, and the negative class contains 428 Baseline Control respondents. The horizontal axis reports five-fold OOF classifier scores. The left panel displays observed counts in 20 equal-width bins, and the bottom-right panel reports the mean absolute Control-exclusion and AI-assistance contamination by indicator family. Solid lines denote Control-exclusion bias; dotted lines denote AI-assistance contamination bias.

| label | value |
|---|---|
| Observed composition (bins) | 20 |

Numbers found on the page: 1/1.

### Figure A.16 (p. 19) — Figure A.16: Standardized differences in summary-task outcomes for AI-assisted human responses and AI-agent responses, each relative to the human control group.

Notes: The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control. Points are coefficients from separate topic-adjusted OLS models with article-topic fixed effects; bars show 95% HC1 confidence intervals. Outcomes are standardized within each comparison sample, so coefficients are in standard-deviation units. Positive values indicate higher levels than the control group. Outcome categories match Figure 3. The additional human AI-treatment arms,AI assistance—long-termand AI assistance—low-quality, are excluded here and reported separately in Figure A.21. See Table A.9 for full estimates.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| ITT: AI assistance (N=) | 436 |
| 2SLS CACE: actual AI use (IV N=) | 864 |
| AI agent (N=) | 406 |

Numbers found on the page: 4/4.

### Figure A.18 (p. 25) — Figure A.18: Empirical AI-assistance decision threshold and outcome sensitivity.

Notes: The positive class contains 436 respondents assigned to theAI_only condition, and the negative class contains 428 Baseline Control respondents. The horizontal axis reports five-fold OOF classifier scores. The top-left panel displays observed counts in 20 equal-width bins; the top-right panel displays the AI-assistance share in each bin. The red dashed line marks the lower boundary of the first bin in which at least two-thirds of responses belong to the AI-assistance class. The bottom-left panel reports mean absolute Control-exclusion and AI-assistance contamination bias across 13 standardized outcomes. The bottom-right panel reports the same quantities by indicator family. Solid lines denote Control-exclusion bias; dotted lines denote AI-assistance contamination bias.

| label | value |
|---|---|
| Observed composition (bins) | 20 |

Numbers found on the page: 1/1.

### Figure A.19 (p. 26) — Figure A.19: Robustness of the empirical threshold to defining the positive class using observed AI use.

Notes: The sample contains 294 respondents with observed use of the provided AI and 428 Baseline Control respondents. Scores are five-fold OOF predictions from the best model in the corresponding classifier comparison. The threshold is the lower boundary of the first of 20 equal-width bins whose observed-AI-use share is at least two-thirds. Outcome sensitivity follows Equations (8)–(14). Solid lines denote human-exclusion bias, while dotted lines denote observed-AI-use contamination bias.

| label | value |
|---|---|
| Observed composition (bins) | 20 |

Numbers found on the page: 1/1.

### Figure A.20 (p. 27) — Figure A.20: Robustness of the empirical threshold to a combined AI-assistance and AI-agent positive class.

Notes: The positive class combines 436 humanAI_only responses and 406 valid AI-agent summaries; the negative class contains 428 Baseline Control responses. Scores are five-fold OOF predictions from the best model in the corresponding classifier comparison. The threshold is the lower boundary of the first of 20 equal-width bins whose positive-class share is at least two-thirds. Contamination in this figure refers to retained members of the combined positive class. Solid lines denote Control-exclusion bias, while dotted lines denote combined-positive-class contamination bias.

| label | value |
|---|---|
| Observed composition (bins) | 20 |

Numbers found on the page: 1/1.

### Figure A.21 (p. 31) — Figure A.21: Extended benchmark coefficients for human AI-treatment arms relative to baseline control.

Notes: The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group used as the reference category in each comparison. The three series correspond to AI_only (n = 436), AI_low (n = 438), and AI_long_term (n = 416), each compared against baseline control (n = 428 ). Outcomes are grouped into the same extended categories as in the main coefficient plot: Behavior, Text alignment, AI signature, Evaluation, andCreativity and originality. The extended specification includesSeconds per word in Behavior,Similarity to articlein Text alignment, andClarity / coherenceand Accuracyin Evaluation. Whiskers denote 95% confidence intervals. Positive values indicate higher levels of the measure relative to baseline control.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| AI only (N=) | 436 |
| AI low quality (N=) | 438 |
| AI assistance + employer intent (N=) | 416 |

Numbers found on the page: 4/4.

### Figure A.22 (p. 32) — Figure A.22: Extended standardized differences in summary-task outcomes between the human AI-only treatment and the human control group.

Notes: This figure uses the same sample and specification as Figure 3: each coefficient comes from a separate topic-adjusted OLS regression with article-topic fixed effects, estimated on humanAI assisted observations and control observations. Dependent variables are standardized, so coefficients are directly comparable across rows. Positive coefficients indicate that the AI-only group scores higher than the control group on the relevant outcome; negative coefficients indicate lower values. Relative to Figure 3, this extended specification adds aText alignment category, where Similarity to article measures how closely the submitted summary tracks the source article, and expands theEvaluation category to includeClarity / coherenceand Accuracy, where higher values indicate better evaluator assessments. As in Figure 3, theBehavior outcomes capture effort, speed, and copy/paste activity; theAI signature outcome captures similarity to an AI baseline;Typos flag is a binary indicator for whether typos were flagged; and theCreativity and originalityoutcomes capture originality, creativity, lexical diversity, and novelty.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| AI assistance (N=) | 436 |

Numbers found on the page: 2/2.

### Figure A.23 (p. 32) — Figure A.23: Comprehension accuracy across AI conditions relative to human control.

Notes: Each point compares one AI condition with the shared human control baseline in a separate linear probability model with article-topic fixed effects. Horizontal bars show 95% HC1 confidence intervals. Coefficients are reported in percentage points, so positive values indicate higher probability of answering the comprehension question correctly than in the human control group and negative values indicate lower probability. The four contrasts areAI_only, AI_low, AI_long_term, and the AI-agent benchmark. The human control baseline containsN = 428 observations and an 87.6% correct-comprehension rate.

| label | value |
|---|---|
| AI only (N=) | 436 |
| AI low quality (N=) | 438 |
| AI assistance + employer intent (N=) | 416 |
| AI agent (N=) | 406 |
| Human control baseline: N= | 428 |
| correct= | 87.6% |

Numbers found on the page: 6/6.

### Figure A.30 (p. 42) — Figure A.30: Robustness of annotation-dependent estimates across GPT-4o mini and three open-weight language models

Notes: The panels use annotations and seven topic-specific AI benchmark summaries generated with gpt-4o-mini (upper left), mlx-community/Qwen3-4B-Instruct-2507-4bit (upper right), mlx-community/Llama-3.1-8B-Instruct-4bit (lower left), and mlx-community/Mistral-7B-Instruct-v0.3-4bit (lower right). Each panel reports similarity to the model-specific AI benchmark, a typo flag, clarity/coherence, and accuracy. Benchmark similarity is computed in every panel using the same pinnedsentence-transformers/all-MiniLM-L6-v2 encoder and cosine-similarity procedure. Orange circles report ITT effects of randomized AI assistance, red squares report 2SLS CACE estimates of actual AI use instrumented by randomized assignment, and blue triangles compare valid AI-agent summaries with human Control summaries. Points report standardized coefficients; thick inner and thin outer horizontal lines report 90% and 95% confidence intervals, respectively, based on HC1 robust standard errors. All models include article-topic fixed effects and share a common horizontal scale. Outcomes are standardized within the relevant estimation sample. The ITT and CACE estimates use 428 Control and 436 AI-assistance respondents (N = 864 ), of whom 294 used the provided AI. The AI-agent estimates compare the same 428 Control respondents with 406 valid AI-agent summaries (N = 834). A CACE interpretation requires the standard instrumental-variable assumptions.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| ITT: AI assistance (N=) | 436 |
| 2SLS CACE: actual AI use (IV N=) | 864 |
| AI agent (N=) | 406 |

Numbers found on the page: 4/4.

### Figure A.31 (p. 43) — Figure A.31: Four-model composite estimates for annotation-dependent outcomes

Notes: Orange circles report assignment effects comparing respondents offered AI assistance with the Baseline Control group. Red squares report 2SLS CACE estimates, instrumenting actual use of the provided AI assistant with randomized assignment. Blue triangles compare valid AI-agent responses with the Baseline Control group. The human ITT and CACE models use N = 864 respondents (436 assigned AI assistance, including 294 users, and 428 controls); the AI-agent comparison uses N = 834 observations (406 valid AI agents and 428 controls). The typo measure is the mean of the GPT-4o mini, Qwen3, Llama 3.1, and Mistral indicators; clarity/coherence and accuracy are averages of the four models’ raw ratings. AI-benchmark similarity is the cosine similarity between each response embedding and the normalized, topic-specific centroid of the four model-generated benchmark embeddings. Outcomes are standardized within the relevant comparison sample. All models include article-topic fixed effects and use HC1 robust standard errors. Thick inner bars show 90% confidence intervals; thin outer bars show 95% confidence intervals. A CACE interpretation requires the standard instrumental-variable assumptions.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| ITT: AI assistance (N=) | 436 |
| 2SLS CACE: actual AI use (IV N=) | 864 |
| AI agent (N=) | 406 |

Numbers found on the page: 4/4.

### Figure A.34 (p. 46) — Figure A.34: CACE and AI-agent benchmark estimates: GPT versus Qwen

Notes: The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group. All models include article-topic fixed effects and HC1 standard errors. Thick intervals denote 90% confidence intervals and thin extensions denote 95% confidence intervals. The Qwen sample excludes 57 records containing only the model identifier.

| label | value |
|---|---|
| Baseline Control (N=) | 428 |
| ITT: AI assistance (N=) | 436 |
| 2SLS CACE: actual AI use (IV N=) | 864 |
| GPT AI agent (N=) | 406 |
| Qwen AI agent (N=) | 553 |

Numbers found on the page: 5/5.

### Figure A.35 (p. 47) — Figure A.35: Effects of AI assistance by prior AI familiarity

Notes: High prior familiarity includes respondents who reported using AI tools often or a lot; low prior familiarity includes respondents who had tried them only once or twice or had never used them. Full-opacity estimates correspond to high familiarity, while transparent estimates correspond to low familiarity. Orange circles report intent-to-treat effects of assignment to AI assistance, and red squares report 2SLS complier-average causal effects of actual logged AI use. Thick inner intervals are 90% confidence intervals, and thin outer intervals are 95% confidence intervals. Outcomes are standardized using the pooled AI-assistance-versus-Control sample. All models include familiarity-specific article-topic fixed effects and use HC1 robust standard errors.

| label | value |
|---|---|
| High familiarity (N=) | 588 |
| Low familiarity (N=) | 276 |

Numbers found on the page: 2/2.

### Numbers stated in the text

- p. 2 ✓ “Roughly one-third of crowdworkers report using LLMs to answer open-endedsurveyitems(Zhang, Xu, andAlvero2025);” — crowdworkers using LLMs
- p. 2 ✓ “estimatesfromfieldedsurveysplacethe prevalence of likely AI assistance between 4.4% and 45% (Westwood and Frederick 2026;” — prevalence of likely AI assistance
- p. 11 ✓ “we focus here on the cleanest comparison within the final analysis sample: respondents assigned to the blocked-AI control condition (n=428) and respondents assigned to the standard AI-access condition (n=436).” — sample size of control and AI-access groups
- p. 11 ✓ “Appendix A.6 reports results for the full sample (n=1,718), controlling for the additional treatment arms, and shows that the main patterns are unchanged in both direction and magnitude.” — full sample size
- p. 11 ✓ “We also randomized the topic of the article to be summarized, assigning each respondent to one of seven short texts.” — number of article topics
- p. 13 ✓ “the 436 respondents assigned to standard AI access, 294, or 67.4%, submitted at least one nonempty message to the assistant” — AI assistant usage rate
- p. 12 ✓ “For exam- ple, AI assistance reduces the keystrokes-per-character ratio by 1.040, a drop more than twice the control-group level.” — reduction in keystrokes-per-character ratio
- p. 12 ✓ “Take-up was higher among respondents with high prior AI familiarity than among those with low familiarity (73.9% versus 52.6%).” — take-up rates by AI familiarity
- p. 14 ✓ “In the primary comparison between respondents assigned standard AI access and respondents assigned to the Baseline Control condition, the best-performing classifier achieved an out-of-fold ROC-AUC of 0.822 (Appendix A.26).” — classifier performance ROC-AUC
- p. 14 ✓ “Performance was higher when the positive class was restricted to respondents with logged AI use (ROC-AUC = 0.918);” — classifier performance with logged AI use
- p. 14 ✗ “We divide the out-of-fold predicted probabilities into 20 equal-width bins and select the lower boundary of the first nonempty bin in which at least two-thirds of respondents were assigned to AI access.” — bins for classifier predicted probabilities
- p. 15 ✓ “Applying this rule to the primary comparison between AI Access and Baseline Control yields a threshold of 0.55.” — threshold for primary comparison
- p. 15 ✓ “The corresponding threshold is 0.45 when observed AI use defines the positive class and 0.60 when AI-access and agent responses are combined.” — thresholds for observed AI use and combined responses
- p. 25 ✓ “We recruited 2,099 respondents. Of these, 99 respondents did not proceed to random assignment: 42 failed the initial attention screener and 57 exited before completing it.” — initial recruited sample and pre-randomization attrition
- p. 25 ✓ “The remaining 2,000 participants were randomly assigned to experimental conditions.” — randomized participants
- p. 25 ✓ “Among assigned respondents, 233 exited without submitting a written response.” — attrition during task
- p. 25 ✓ “An addi- tional 49 submitted a written response but exited before final survey completion.” — attrition after task
- p. 25 ✓ “The resulting analysis sample therefore contains respondents who completed the writing task and submitted the survey (N = 1,718).” — final analysis sample
- p. 25 ✓ “The main analysis focuses on the comparison between the control group (n = 428) and the standard AI-access condition (n = 436), yielding an analysis sample ofN = 864.” — sample size of primary comparison groups
- p. 25 ✓ “Two addi- tional treatment arms were included for a separate preregistered study: a long-term automation framing condition (n = 416) and a low-quality AI condition (n = 438).” — sample size of additional treatment arms
- p. 29 ✓ “Your task is to write a clear and concise summary of approximately 150 words.” — target length for article summary
- p. 29 ✓ “Participants were instructed to write a headline that accurately reflected the main idea, was easy to understand, caught the reader’s attention, and contained no more than 15 words.” — target length for headline
- p. 19 ✓ “In total, the agent export contains 543 records: 406 have valid generated summaries and enter the agent analyses, while 137 identifier-only records are retained for provenance but excluded from estimation.” — AI agent dataset composition
- p. 21 ✓ “In the configuration used for the audit, the answer model was gpt-4o-mini, temperature was set to 0.5, the browser ran headless by default, the timeout was 15,000 milliseconds, and the agent retained up to four prior pages of textual context when answering later items.” — temperature and timeout settings for the agent
- p. 22 ✓ “Our decision criterion is that a score interval becomes exclusion-worthy once at least two- thirds of the responses in that interval belong to the AI-assistance class.” — criterion for selecting decision threshold
- p. 23 ✓ “The comparison contains 436 AI-assistance responses and 428 Baseline Control responses (N = 864).” — sample size for baseline vs AI assistance comparison
- p. 23 ✓ “The winning specification is a random forest combining behavior, AI-signature, and creativity/originality features, with an OOF ROC–AUC of 0.822.” — best model ROC-AUC for primary comparison
- p. 23 ✓ “The empirical cutoff is the lower boundary of that bin: bτ = k∗ − 1 K . (5) The operational rule excludes a response whenbpi ≥ bτ. The empirical cutoff of is thenbτ = 0.55.” — selected empirical cutoff
- p. 48 ✓ “Applying this cutoff excludes 273 of the 436 AI-assistance responses and incorrectly excludes 21 of the 428 Baseline Control respondents. It retains 407 Controls 23” — classification results at cutoff 0.55
- p. 25 ✓ “At the selected cutoff of 0.55, the mean absolute Control-exclusion bias is 0.016 standard deviations and the mean absolute AI-assistance contamination bias is also 0.016 standard deviations.” — mean absolute bias at cutoff 0.55
- p. 25 ✓ “At t = 0.55, theControl-exclusionMABsare0.030forbehavior, 0.002forAIsignature, 0.012 for evaluation, and 0.003 for creativity/originality.” — category specific control-exclusion bias
- p. 26 ✓ “The comparison contains 294 observed AI users and 428 Baseline Control respondents (N = 722).” — sample size for observed AI users vs baseline control
- p. 26 ✓ “The winning specification is a random forest combin- ing behavior, AI-signature, evaluation, creativity/originality, and summary-embedding features, with an OOF ROC–AUC of 0.918.” — best model ROC-AUC for observed AI users
- p. 26 ✓ “The bin (0.45, 0.50] contains the first interval with our threshold. Cutoff ofbτ = 0.45.” — empirical cutoff for observed AI users
- p. 26 ✓ “At this cutoff, the mean absolute human-exclusion bias is 0.019 standard deviations and the mean absolute observed-AI-use contamination bias is 0.016 standard deviations.” — bias metrics at cutoff 0.45
- p. 27 ✓ “The positive class combines 436 respondents assigned to the humanAI_only condition and 406 valid AI- agent summaries; the negative class contains the same 428 Baseline Control respondents (N = 1,270).” — sample size for AI assistance/agent vs control comparison
- p. 27 ✓ “The winning specifi- cation is a random forest using behavior, evaluation, and creativity/originality features, with an OOF ROC–AUC of 0.912.” — best model ROC-AUC for combined AI class
- p. 27 ✓ “The interval (0.60, 0.65] defines our threshold as the first qualifying bin, implying a robustness cutoff of bτ = 0 .60.” — empirical cutoff for combined AI class
- p. 40 ✓ “Across the four models, the estimated CACE ranges from 0.230 to 0.568 standard deviations for similarity to the AI benchmark, from0.588 to 1.018 for clarity/coherence, and from 0.592 to 0.972 for accuracy.” — CACE estimate ranges across four open-weight models
- p. 40 ✓ “The typo CACE is negative under every evaluator, ranging from−0.765 to −0.172.” — range of CACE for typo flags
- p. 43 ✓ “Behavior combined with creativity and originality produces an ROC-AUC of 0.806 and average precision of 0.853 in every branch.” — ROC-AUC and precision for behavior + creativity vs adding AI-signature
- p. 43 ✓ “Adding the model-specific AI-signature measure changes ROC-AUC only modestly, from 0.803 to 0.809.” — ROC-AUC change upon adding AI signature
- p. 45 ✓ “This leaves 553 substantive Qwen-agent responses, compared with 406 valid GPT-agent responses.” — valid Qwen vs GPT agent responses
- p. 46 ✓ “We classify respondents who reported using these tools “often” or “a lot” as having high prior AI familiarity (N = 588).” — sample sizes by prior AI familiarity
- p. 46 ✓ “Respondents who had used them only once or twice, or never, are classified as having low prior familiarity (N = 276).” — sample sizes for low prior AI familiarity
- p. 46 ✓ “Among respondents assigned to AI assistance, 224 of 303 high-familiarity re- spondents used the chat at least once (73.9%), compared with 70 of 133 low-familiarity respondents (52.6%).” — AI usage rates by prior familiarity
- p. 46 ✓ “The topic-adjusted first stage was 0.747 among high-familiarity respondents (HC1 SE= 0.025, F = 894.6) and 0.532 among low-familiarity respondents (HC1 SE = 0.044, F = 146.7).” — first stage estimates by prior familiarity
- p. 47 ✓ “The difference between these first stages was 0.214 (HC1 SE = 0.050, p < . 001).” — difference in first stages by familiarity
- p. 47 ✓ “In the high-familiarity sample (N = 588), assignment to AI assistance increased similarity to the AI benchmark by 0.492 standard deviations, while the corresponding CACE estimate was 0.659 standard deviations.” — ITT and CACE estimates for similarity to AI benchmark by familiarity
- p. 47 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125 and 0.236 standard deviations.” — ITT and CACE estimates for similarity to AI benchmark by familiarity

## c. The estimates mapped to the estimands

### E1 — In Summary task, AI assistance versus Baseline Control on Submitted written response, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table A.2, col Difference, row Submitted written response | Difference in proportions | 499 | 87.2 |  | 500 | 90.4 |  | 999 | +3.2 pp | 3.2 | mean_difference | percentage points |  | [-0.7, 7.1] | 0.11 | .110 | 6.45 |  | p. 27 ✓ “Submitted written response \| 87.2% \| 90.4% \| +3.2 pp \| [-0.7, 7.1] \| χ2(3) = 6.45 \| .092 \| .110” |  |

*Why E1_main is the main estimate:* Main table for retention results

### E2 — In Summary task, AI assistance versus Baseline Control on Final survey completion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table A.2, col Difference, row Final survey completion | Difference in proportions | 499 | 85.8 |  | 500 | 87.2 |  | 999 | +1.4 pp | 1.4 | mean_difference | percentage points |  | [-2.8, 5.7] | 0.519 | .519 | 4.68 |  | p. 27 ✓ “Final survey completion \| 85.8% \| 87.2% \| +1.4 pp \| [-2.8, 5.7] \| χ2(3) = 4.68 \| .197 \| .519” |  |

*Why E2_main is the main estimate:* Main table for retention results

### E3 — In Summary task, AI assistance versus Baseline Control on Final completion among text submitters, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table A.2, col Difference, row Final completion among text submitters | Difference in proportions |  | 98.4 |  |  | 96.5 |  |  | -1.9 pp | -1.9 | mean_difference | percentage points |  | [-4.0, 0.1] | 0.09 | .090 | 3.56 |  | p. 27 ✓ “Final completion among text submitters \| 98.4% \| 96.5% \| -1.9 pp \| [-4.0, 0.1] \| χ2(3) = 3.56 \| .313 \| .090” |  |

*Why E3_main is the main estimate:* Main table for retention results

### E4 — In Summary task, AI assistance versus Baseline Control on Submitted written response, for Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table A.4, col AI - Control, row Female | Difference in proportions for subgroup |  | 88.4 |  |  | 88.6 |  |  | +0.2 pp | 0.2 | mean_difference | percentage points |  | [-5.1, 5.5] |  |  |  |  | p. 28 ✓ “Submitted written response \| Female \| 88.4% \| 88.6% \| +0.2 pp \| [-5.1, 5.5] \| .088 \| .530” |  |

*Why E4_main is the main estimate:* Only table for subgroup retention

### E5 — In Summary task, AI assistance versus Baseline Control on Submitted written response, for Age 46 or older

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table A.4, col AI - Control, row Age 46 or older | Difference in proportions for subgroup |  | 85.4 |  |  | 91.2 |  |  | +5.8 pp | 5.8 | mean_difference | percentage points |  | [-0.3, 11.9] |  |  |  |  | p. 28 ✓ “Submitted written response \| Age 46 or older \| 85.4% \| 91.2% \| +5.8 pp \| [-0.3, 11.9] \| .267 \| 1.000” |  |

*Why E5_main is the main estimate:* Only table for subgroup retention

### E6 — In Summary task, AI assistance versus Baseline Control on Submitted written response, for No bachelor's degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table A.4, col AI - Control, row No bachelor's degree | Difference in proportions for subgroup |  | 85.5 |  |  | 88.2 |  |  | +2.7 pp | 2.7 | mean_difference | percentage points |  | [-3.7, 9.1] |  |  |  |  | p. 28 ✓ “Submitted written response \| No bachelor’s degree \| 85.5% \| 88.2% \| +2.7 pp \| [-3.7, 9.1] \| .771 \| 1.000” |  |

*Why E6_main is the main estimate:* Only table for subgroup retention

### E7 — In Summary task, AI assistance versus Baseline Control on Submitted written response, for Non-White

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table A.4, col AI - Control, row Non-White | Difference in proportions for subgroup |  | 88.1 |  |  | 90.6 |  |  | +2.6 pp | 2.6 | mean_difference | percentage points |  | [-4.0, 9.2] |  |  |  |  | p. 28 ✓ “Submitted written response \| Non-White \| 88.1% \| 90.6% \| +2.6 pp \| [-4.0, 9.2] \| .802 \| 1.000” |  |

*Why E7_main is the main estimate:* Only table for subgroup retention

### E8 — In Summary task, AI assistance versus Baseline Control on Submitted written response, for Hispanic/Latino

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table A.4, col AI - Control, row Hispanic/Latino | Difference in proportions for subgroup |  | 93.5 |  |  | 97.3 |  |  | +3.8 pp | 3.8 | mean_difference | percentage points |  | [-5.0, 12.7] |  |  |  |  | p. 28 ✓ “Submitted written response \| Hispanic/Latino \| 93.5% \| 97.3% \| +3.8 pp \| [-5.0, 12.7] \| .920 \| 1.000” |  |

*Why E8_main is the main estimate:* Only table for subgroup retention

### E9 — In Summary task, AI assistance versus Baseline Control on Submitted written response, for Not currently working

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table A.4, col AI - Control, row Not currently working | Difference in proportions for subgroup |  | 87.8 |  |  | 88.3 |  |  | +0.5 pp | 0.5 | mean_difference | percentage points |  | [-7.3, 8.3] |  |  |  |  | p. 28 ✓ “Submitted written response \| Not currently working \| 87.8% \| 88.3% \| +0.5 pp \| [-7.3, 8.3] \| .427 \| 1.000” |  |

*Why E9_main is the main estimate:* Only table for subgroup retention

### E10 — In Summary task, AI assistance versus Baseline Control on Final survey completion, for Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table A.4, col AI - Control, row Female | Difference in proportions for subgroup |  | 86.5 |  |  | 85.4 |  |  | -1.2 pp | -1.2 | mean_difference | percentage points |  | [-7.0, 4.6] |  |  |  |  | p. 28 ✓ “Final survey completion \| Female \| 86.5% \| 85.4% \| -1.2 pp \| [-7.0, 4.6] \| .172 \| 1.000” |  |

*Why E10_main is the main estimate:* Only table for subgroup retention

### E11 — In Summary task, AI assistance versus Baseline Control on Final survey completion, for Age 46 or older

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table A.4, col AI - Control, row Age 46 or older | Difference in proportions for subgroup |  | 83.4 |  |  | 86.3 |  |  | +2.9 pp | 2.9 | mean_difference | percentage points |  | [-3.9, 9.7] |  |  |  |  | p. 28 ✓ “Final survey completion \| Age 46 or older \| 83.4% \| 86.3% \| +2.9 pp \| [-3.9, 9.7] \| .583 \| 1.000” |  |

*Why E11_main is the main estimate:* Only table for subgroup retention

### E12 — In Summary task, AI assistance versus Baseline Control on Final survey completion, for No bachelor's degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table A.4, col AI - Control, row No bachelor's degree | Difference in proportions for subgroup |  | 83.6 |  |  | 85.2 |  |  | +1.6 pp | 1.6 | mean_difference | percentage points |  | [-5.3, 8.4] |  |  |  |  | p. 28 ✓ “Final survey completion \| No bachelor’s degree \| 83.6% \| 85.2% \| +1.6 pp \| [-5.3, 8.4] \| .996 \| 1.000” |  |

*Why E12_main is the main estimate:* Only table for subgroup retention

### E13 — In Summary task, AI assistance versus Baseline Control on Final survey completion, for Non-White

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table A.4, col AI - Control, row Non-White | Difference in proportions for subgroup |  | 86.9 |  |  | 87.5 |  |  | +0.6 pp | 0.6 | mean_difference | percentage points |  | [-6.6, 7.7] |  |  |  |  | p. 28 ✓ “Final survey completion \| Non-White \| 86.9% \| 87.5% \| +0.6 pp \| [-6.6, 7.7] \| .766 \| 1.000” |  |

*Why E13_main is the main estimate:* Only table for subgroup retention

### E14 — In Summary task, AI assistance versus Baseline Control on Final survey completion, for Hispanic/Latino

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table A.4, col AI - Control, row Hispanic/Latino | Difference in proportions for subgroup |  | 91.3 |  |  | 94.6 |  |  | +3.3 pp | 3.3 | mean_difference | percentage points |  | [-7.7, 14.2] |  |  |  |  | p. 28 ✓ “Final survey completion \| Hispanic/Latino \| 91.3% \| 94.6% \| +3.3 pp \| [-7.7, 14.2] \| .754 \| 1.000” |  |

*Why E14_main is the main estimate:* Only table for subgroup retention

### E15 — In Summary task, AI assistance versus Baseline Control on Final survey completion, for Not currently working

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table A.4, col AI - Control, row Not currently working | Difference in proportions for subgroup |  | 86.5 |  |  | 85.8 |  |  | -0.7 pp | -0.7 | mean_difference | percentage points |  | [-9.0, 7.7] |  |  |  |  | p. 28 ✓ “Final survey completion \| Not currently working \| 86.5% \| 85.8% \| -0.7 pp \| [-9.0, 7.7] \| .570 \| 1.000” |  |

*Why E15_main is the main estimate:* Only table for subgroup retention

### E16 — In Summary task, AI assistance versus Baseline Control on Submitted written response, for Female vs complement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table A.4, col Heterogeneity p, row Female | Interaction between AI assignment and subgroup in linear probability model |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.088 | .088 |  |  | p. 28 ✓ “Submitted written response \| Female \| 88.4% \| 88.6% \| +0.2 pp \| [-5.1, 5.5] \| .088 \| .530” |  |

*Why E16_main is the main estimate:* Interaction p-value

### E17 — In Summary task, AI assistance versus Baseline Control on Submitted written response, for Age 46 or older vs complement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table A.4, col Heterogeneity p, row Age 46 or older | Interaction between AI assignment and subgroup in linear probability model |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.267 | .267 |  |  | p. 28 ✓ “Submitted written response \| Age 46 or older \| 85.4% \| 91.2% \| +5.8 pp \| [-0.3, 11.9] \| .267 \| 1.000” |  |

*Why E17_main is the main estimate:* Interaction p-value

### E18 — In Summary task, AI assistance versus Baseline Control on Submitted written response, for No bachelor's degree vs complement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table A.4, col Heterogeneity p, row No bachelor's degree | Interaction between AI assignment and subgroup in linear probability model |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.771 | .771 |  |  | p. 28 ✓ “Submitted written response \| No bachelor’s degree \| 85.5% \| 88.2% \| +2.7 pp \| [-3.7, 9.1] \| .771 \| 1.000” |  |

*Why E18_main is the main estimate:* Interaction p-value

### E19 — In Summary task, AI assistance versus Baseline Control on Submitted written response, for Non-White vs complement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table A.4, col Heterogeneity p, row Non-White | Interaction between AI assignment and subgroup in linear probability model |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.802 | .802 |  |  | p. 28 ✓ “Submitted written response \| Non-White \| 88.1% \| 90.6% \| +2.6 pp \| [-4.0, 9.2] \| .802 \| 1.000” |  |

*Why E19_main is the main estimate:* Interaction p-value

### E20 — In Summary task, AI assistance versus Baseline Control on Submitted written response, for Hispanic/Latino vs complement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table A.4, col Heterogeneity p, row Hispanic/Latino | Interaction between AI assignment and subgroup in linear probability model |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.92 | .920 |  |  | p. 28 ✓ “Submitted written response \| Hispanic/Latino \| 93.5% \| 97.3% \| +3.8 pp \| [-5.0, 12.7] \| .920 \| 1.000” |  |

*Why E20_main is the main estimate:* Interaction p-value

### E21 — In Summary task, AI assistance versus Baseline Control on Submitted written response, for Not currently working vs complement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table A.4, col Heterogeneity p, row Not currently working | Interaction between AI assignment and subgroup in linear probability model |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.427 | .427 |  |  | p. 28 ✓ “Submitted written response \| Not currently working \| 87.8% \| 88.3% \| +0.5 pp \| [-7.3, 8.3] \| .427 \| 1.000” |  |

*Why E21_main is the main estimate:* Interaction p-value

### E22 — In Summary task, AI assistance versus Baseline Control on Final survey completion, for Female vs complement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table A.4, col Heterogeneity p, row Female | Interaction between AI assignment and subgroup in linear probability model |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.172 | .172 |  |  | p. 28 ✓ “Final survey completion \| Female \| 86.5% \| 85.4% \| -1.2 pp \| [-7.0, 4.6] \| .172 \| 1.000” |  |

*Why E22_main is the main estimate:* Interaction p-value

### E23 — In Summary task, AI assistance versus Baseline Control on Final survey completion, for Age 46 or older vs complement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table A.4, col Heterogeneity p, row Age 46 or older | Interaction between AI assignment and subgroup in linear probability model |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.583 | .583 |  |  | p. 28 ✓ “Final survey completion \| Age 46 or older \| 83.4% \| 86.3% \| +2.9 pp \| [-3.9, 9.7] \| .583 \| 1.000” |  |

*Why E23_main is the main estimate:* Interaction p-value

### E24 — In Summary task, AI assistance versus Baseline Control on Final survey completion, for No bachelor's degree vs complement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table A.4, col Heterogeneity p, row No bachelor's degree | Interaction between AI assignment and subgroup in linear probability model |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.996 | .996 |  |  | p. 28 ✓ “Final survey completion \| No bachelor’s degree \| 83.6% \| 85.2% \| +1.6 pp \| [-5.3, 8.4] \| .996 \| 1.000” |  |

*Why E24_main is the main estimate:* Interaction p-value

### E25 — In Summary task, AI assistance versus Baseline Control on Final survey completion, for Non-White vs complement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table A.4, col Heterogeneity p, row Non-White | Interaction between AI assignment and subgroup in linear probability model |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.766 | .766 |  |  | p. 28 ✓ “Final survey completion \| Non-White \| 86.9% \| 87.5% \| +0.6 pp \| [-6.6, 7.7] \| .766 \| 1.000” |  |

*Why E25_main is the main estimate:* Interaction p-value

### E26 — In Summary task, AI assistance versus Baseline Control on Final survey completion, for Hispanic/Latino vs complement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table A.4, col Heterogeneity p, row Hispanic/Latino | Interaction between AI assignment and subgroup in linear probability model |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.754 | .754 |  |  | p. 28 ✓ “Final survey completion \| Hispanic/Latino \| 91.3% \| 94.6% \| +3.3 pp \| [-7.7, 14.2] \| .754 \| 1.000” |  |

*Why E26_main is the main estimate:* Interaction p-value

### E27 — In Summary task, AI assistance versus Baseline Control on Final survey completion, for Not currently working vs complement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table A.4, col Heterogeneity p, row Not currently working | Interaction between AI assignment and subgroup in linear probability model |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.57 | .570 |  |  | p. 28 ✓ “Final survey completion \| Not currently working \| 86.5% \| 85.8% \| -0.7 pp \| [-9.0, 7.7] \| .570 \| 1.000” |  |

*Why E27_main is the main estimate:* Interaction p-value

### E28 — In Summary task, AI assistance versus Baseline Control on Keystroke / char ratio, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table A.7, col Key/char, row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -1.037*** | -1.037 | regression_coefficient | standard deviations | 0.058 |  |  | *** |  |  | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |
| E28_text | supporting | text | Difference in keystrokes-per-character ratio |  |  |  |  |  |  |  | 1.040 | -1.04 | mean_difference | ratio |  |  |  |  |  |  | p. 12 ✓ “AI assistance reduces the keystrokes-per-character ratio by 1.040” |  |

*Why E28_main is the main estimate:* Main table for OLS coefficients

### E29 — In Summary task, AI assistance versus Baseline Control on Deletion rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Table A.7, col Delete rate, row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.788*** | -0.788 | regression_coefficient | standard deviations | 0.063 |  |  | *** |  |  | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why E29_main is the main estimate:* Main table for OLS coefficients

### E30 — In Summary task, AI assistance versus Baseline Control on Paste detected, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table A.7, col Paste, row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.805*** | 0.805 | regression_coefficient | standard deviations | 0.062 |  |  | *** |  |  | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why E30_main is the main estimate:* Main table for OLS coefficients

### E31 — In Summary task, AI assistance versus Baseline Control on Words, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | Table A.7, col Words, row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.403*** | 0.403 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  |  | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why E31_main is the main estimate:* Main table for OLS coefficients

### E32 — In Summary task, AI assistance versus Baseline Control on Seconds per word, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | Table A.7, col Sec./word, row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.200*** | -0.2 | regression_coefficient | standard deviations | 0.07 |  |  | *** |  |  | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why E32_main is the main estimate:* Main table for OLS coefficients

### E33 — In Summary task, AI assistance versus Baseline Control on Cut detected, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | Table A.7, col Cut, row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.056 | -0.056 | regression_coefficient | standard deviations | 0.069 |  |  |  |  |  | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why E33_main is the main estimate:* Main table for OLS coefficients

### E34 — In Summary task, AI assistance versus Baseline Control on Similarity to AI baseline, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | Table A.7, col AI sim., row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.383*** | 0.383 | regression_coefficient | standard deviations | 0.065 |  |  | *** |  |  | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why E34_main is the main estimate:* Main table for OLS coefficients

### E35 — In Summary task, AI assistance versus Baseline Control on Typos flag, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | Table A.7, col Typos, row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.515*** | -0.515 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  |  | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why E35_main is the main estimate:* Main table for OLS coefficients

### E36 — In Summary task, AI assistance versus Baseline Control on Peer originality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | Table A.7, col Peer orig., row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.161** | -0.161 | regression_coefficient | standard deviations | 0.068 |  |  | ** |  |  | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |
| E36_supporting | supporting | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Peer orig., row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.213*** | -0.213 | regression_coefficient | standard deviations | 0.068 |  |  | *** |  |  | p. 30 ✓ “AI assistance \| -0.200*** \| 0.403*** \| -0.788*** \| -1.037*** \| 0.805*** \| -0.056 \| 0.383*** \| -0.515*** \| 0.137** \| -0.278*** \| -0.329*** \| -0.213*** \| -0.381***” |  |

*Why E36_main is the main estimate:* Main table for OLS coefficients

### E37 — In Summary task, AI assistance versus Baseline Control on Creativity index, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_main | main | Table A.7, col Creativ. index, row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.357*** | -0.357 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  |  | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |
| E37_supporting | supporting | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Creativ. index, row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.381*** | -0.381 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  |  | p. 30 ✓ “AI assistance \| -0.200*** \| 0.403*** \| -0.788*** \| -1.037*** \| 0.805*** \| -0.056 \| 0.383*** \| -0.515*** \| 0.137** \| -0.278*** \| -0.329*** \| -0.213*** \| -0.381***” |  |

*Why E37_main is the main estimate:* Main table for OLS coefficients

### E38 — In Summary task, AI assistance versus Baseline Control on Lexical Yule's K, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_main | main | Table A.7, col Yule’s K, row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.278*** | -0.278 | regression_coefficient | standard deviations | 0.065 |  |  | *** |  |  | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why E38_main is the main estimate:* Main table for OLS coefficients

### E39 — In Summary task, AI assistance versus Baseline Control on Lexical TTR, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_main | main | Table A.7, col TTR, row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.137** | 0.137 | regression_coefficient | standard deviations | 0.066 |  |  | ** |  |  | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why E39_main is the main estimate:* Main table for OLS coefficients

### E40 — In Summary task, AI assistance versus Baseline Control on N-gram novelty share, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_main | main | Table A.7, col N-gram nov., row AI assistance | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.329*** | -0.329 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  |  | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why E40_main is the main estimate:* Main table for OLS coefficients

### E41 — In Summary task, AI assistance versus Baseline Control on Similarity to article, for full sample

*No estimate mapped.*

### E42 — In Summary task, AI assistance versus Baseline Control on Clarity / coherence, for full sample

*No estimate mapped.*

### E43 — In Summary task, AI assistance versus Baseline Control on Accuracy, for full sample

*No estimate mapped.*

### E44 — In Summary task, AI assistance versus Baseline Control on Comprehension accuracy, for full sample

*No estimate mapped.*

### E45 — In Summary task, AI assistance versus Baseline Control on Keystroke / char ratio, for High prior AI familiarity

*No estimate mapped.*

### E46 — In Summary task, AI assistance versus Baseline Control on Deletion rate, for High prior AI familiarity

*No estimate mapped.*

### E47 — In Summary task, AI assistance versus Baseline Control on Paste detected, for High prior AI familiarity

*No estimate mapped.*

### E48 — In Summary task, AI assistance versus Baseline Control on Words, for High prior AI familiarity

*No estimate mapped.*

### E49 — In Summary task, AI assistance versus Baseline Control on Seconds per word, for High prior AI familiarity

*No estimate mapped.*

### E50 — In Summary task, AI assistance versus Baseline Control on Cut detected, for High prior AI familiarity

*No estimate mapped.*

### E51 — In Summary task, AI assistance versus Baseline Control on Similarity to AI baseline, for High prior AI familiarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_main | main | text | OLS regression with familiarity-specific article-topic fixed effects |  |  |  |  |  |  | 588 | 0.492 | 0.492 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 47 ✓ “In the high-familiarity sample (N = 588), assignment to AI assistance increased similarity to the AI benchmark by 0.492 standard deviations” |  |

*Why E51_main is the main estimate:* Stated in the text.

### E52 — In Summary task, AI assistance versus Baseline Control on Typos flag, for High prior AI familiarity

*No estimate mapped.*

### E53 — In Summary task, AI assistance versus Baseline Control on Peer originality, for High prior AI familiarity

*No estimate mapped.*

### E54 — In Summary task, AI assistance versus Baseline Control on Creativity index, for High prior AI familiarity

*No estimate mapped.*

### E55 — In Summary task, AI assistance versus Baseline Control on Lexical Yule's K, for High prior AI familiarity

*No estimate mapped.*

### E56 — In Summary task, AI assistance versus Baseline Control on Lexical TTR, for High prior AI familiarity

*No estimate mapped.*

### E57 — In Summary task, AI assistance versus Baseline Control on N-gram novelty share, for High prior AI familiarity

*No estimate mapped.*

### E58 — In Summary task, AI assistance versus Baseline Control on Keystroke / char ratio, for Low prior AI familiarity

*No estimate mapped.*

### E59 — In Summary task, AI assistance versus Baseline Control on Deletion rate, for Low prior AI familiarity

*No estimate mapped.*

### E60 — In Summary task, AI assistance versus Baseline Control on Paste detected, for Low prior AI familiarity

*No estimate mapped.*

### E61 — In Summary task, AI assistance versus Baseline Control on Words, for Low prior AI familiarity

*No estimate mapped.*

### E62 — In Summary task, AI assistance versus Baseline Control on Seconds per word, for Low prior AI familiarity

*No estimate mapped.*

### E63 — In Summary task, AI assistance versus Baseline Control on Cut detected, for Low prior AI familiarity

*No estimate mapped.*

### E64 — In Summary task, AI assistance versus Baseline Control on Similarity to AI baseline, for Low prior AI familiarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_main | main | text | OLS regression with familiarity-specific article-topic fixed effects |  |  |  |  |  |  | 276 | 0.125 | 0.125 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 47 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125” |  |

*Why E64_main is the main estimate:* Stated in the text.

### E65 — In Summary task, AI assistance versus Baseline Control on Typos flag, for Low prior AI familiarity

*No estimate mapped.*

### E66 — In Summary task, AI assistance versus Baseline Control on Peer originality, for Low prior AI familiarity

*No estimate mapped.*

### E67 — In Summary task, AI assistance versus Baseline Control on Creativity index, for Low prior AI familiarity

*No estimate mapped.*

### E68 — In Summary task, AI assistance versus Baseline Control on Lexical Yule's K, for Low prior AI familiarity

*No estimate mapped.*

### E69 — In Summary task, AI assistance versus Baseline Control on Lexical TTR, for Low prior AI familiarity

*No estimate mapped.*

### E70 — In Summary task, AI assistance versus Baseline Control on N-gram novelty share, for Low prior AI familiarity

*No estimate mapped.*

### E71 — In Summary task, AI assistance versus Baseline Control on Keystroke / char ratio, for High vs Low prior AI familiarity

*No estimate mapped.*

### E72 — In Summary task, AI assistance versus Baseline Control on Typos flag, for High vs Low prior AI familiarity

*No estimate mapped.*

### E73 — In Summary task, AI assistance + employer intent versus Baseline Control on Submitted written response, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E73_main | main | Table A.3, col Retention difference, row AI assistance + employer intent - Control (Submitted written response) | Difference in proportions |  |  |  |  |  |  |  | -1.2 pp | -1.2 | mean_difference | percentage points |  | [-5.4, 3.1] | 0.643 | .643 |  |  | p. 27 ✓ “Submitted written response \| AI assistance + employer intent - Control \| -1.2 pp \| [-5.4, 3.1] \| .643 \| .643” |  |

*Why E73_main is the main estimate:* Main table for pairwise retention comparisons

### E74 — In Summary task, AI assistance + employer intent versus Baseline Control on Final survey completion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E74_main | main | Table A.3, col Retention difference, row AI assistance + employer intent - Control (Final survey completion) | Difference in proportions |  |  |  |  |  |  |  | -2.6 pp | -2.6 | mean_difference | percentage points |  | [-7.1, 1.9] | 0.294 | .294 |  |  | p. 27 ✓ “Final survey completion \| AI assistance + employer intent - Control \| -2.6 pp \| [-7.1, 1.9] \| .294 \| .883” |  |

*Why E74_main is the main estimate:* Main table for pairwise retention comparisons

### E75 — In Summary task, AI assistance + employer intent versus Baseline Control on Final completion among text submitters, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E75_main | main | Table A.3, col Retention difference, row AI assistance + employer intent - Control (Final completion among text submitters) | Difference in proportions |  |  |  |  |  |  |  | -1.6 pp | -1.6 | mean_difference | percentage points |  | [-3.7, 0.4] | 0.127 | .127 |  |  | p. 27 ✓ “Final completion among text submitters \| AI assistance + employer intent - Control \| -1.6 pp \| [-3.7, 0.4] \| .127 \| .271” |  |

*Why E75_main is the main estimate:* Main table for pairwise retention comparisons

### E76 — In Summary task, AI assistance + employer intent versus Baseline Control on Keystroke / char ratio, for full sample

*No estimate mapped.*

### E77 — In Summary task, AI assistance + employer intent versus Baseline Control on Similarity to article, for full sample

*No estimate mapped.*

### E78 — In Summary task, AI assistance + employer intent versus Baseline Control on Comprehension accuracy, for full sample

*No estimate mapped.*

### E79 — In Summary task, AI assistance (low quality) versus Baseline Control on Submitted written response, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E79_main | main | Table A.3, col Retention difference, row AI assistance (low quality) - Control (Submitted written response) | Difference in proportions |  |  |  |  |  |  |  | +2.6 pp | 2.6 | mean_difference | percentage points |  | [-1.3, 6.6] | 0.199 | .199 |  |  | p. 27 ✓ “Submitted written response \| AI assistance (low quality) - Control \| +2.6 pp \| [-1.3, 6.6] \| .199 \| .397” |  |

*Why E79_main is the main estimate:* Main table for pairwise retention comparisons

### E80 — In Summary task, AI assistance (low quality) versus Baseline Control on Final survey completion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E80_main | main | Table A.3, col Retention difference, row AI assistance (low quality) - Control (Final survey completion) | Difference in proportions |  |  |  |  |  |  |  | +1.7 pp | 1.7 | mean_difference | percentage points |  | [-2.6, 5.9] | 0.459 | .459 |  |  | p. 27 ✓ “Final survey completion \| AI assistance (low quality) - Control \| +1.7 pp \| [-2.6, 5.9] \| .459 \| .918” |  |

*Why E80_main is the main estimate:* Main table for pairwise retention comparisons

### E81 — In Summary task, AI assistance (low quality) versus Baseline Control on Final completion among text submitters, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E81_main | main | Table A.3, col Retention difference, row AI assistance (low quality) - Control (Final completion among text submitters) | Difference in proportions |  |  |  |  |  |  |  | -1.1 pp | -1.1 | mean_difference | percentage points |  | [-3.0, 0.8] | 0.355 | .355 |  |  | p. 27 ✓ “Final completion among text submitters \| AI assistance (low quality) - Control \| -1.1 pp \| [-3.0, 0.8] \| .355 \| .355” |  |

*Why E81_main is the main estimate:* Main table for pairwise retention comparisons

### E82 — In Summary task, AI assistance (low quality) versus Baseline Control on Seconds per word, for full sample

*No estimate mapped.*

### E83 — In Summary task, AI assistance (low quality) versus Baseline Control on Similarity to article, for full sample

*No estimate mapped.*

### E84 — In Summary task, AI assistance (low quality) versus Baseline Control on Comprehension accuracy, for full sample

*No estimate mapped.*

### E85 — In Summary task, Actual AI users versus Baseline Control on Keystroke / char ratio, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E85_main | main | Table A.8, col Key/char, row Actual AI use (2SLS CACE) | 2SLS CACE instrumenting actual use with randomized assignment, topic fixed effects, standardized outcomes | 428 |  |  | 294 |  |  | 864 | -1.539*** | -1.539 | regression_coefficient | standard deviations | 0.083 |  |  | *** |  |  | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why E85_main is the main estimate:* Main table for 2SLS CACE estimates

### E86 — In Summary task, Actual AI users versus Baseline Control on Deletion rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E86_main | main | Table A.8, col Delete rate, row Actual AI use (2SLS CACE) | 2SLS CACE instrumenting actual use with randomized assignment, topic fixed effects, standardized outcomes | 428 |  |  | 294 |  |  | 864 | -1.169*** | -1.169 | regression_coefficient | standard deviations | 0.093 |  |  | *** |  |  | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why E86_main is the main estimate:* Main table for 2SLS CACE estimates

### E87 — In Summary task, Actual AI users versus Baseline Control on Similarity to AI baseline, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E87_main | main | Table A.8, col AI sim., row Actual AI use (2SLS CACE) | 2SLS CACE instrumenting actual use with randomized assignment, topic fixed effects, standardized outcomes | 428 |  |  | 294 |  |  | 864 | 0.568*** | 0.568 | regression_coefficient | standard deviations | 0.096 |  |  | *** |  |  | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why E87_main is the main estimate:* Main table for 2SLS CACE estimates

### E88 — In Summary task, Actual AI users versus Baseline Control on Clarity / coherence, for full sample

*No estimate mapped.*

### E89 — In Summary task, Actual AI users versus Baseline Control on Accuracy, for full sample

*No estimate mapped.*

### E90 — In Summary task, Actual AI users versus Baseline Control on Keystroke / char ratio, for High prior AI familiarity

*No estimate mapped.*

### E91 — In Summary task, AI agent (GPT) versus Baseline Control on Keystroke / char ratio, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E91_main | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Key/char, row AI agent | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.849*** | -1.849 | regression_coefficient | standard deviations | 0.026 |  |  | *** |  |  | p. 30 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why E91_main is the main estimate:* Main table for AI agent estimates

### E92 — In Summary task, AI agent (GPT) versus Baseline Control on Similarity to AI baseline, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E92_main | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col AI sim., row AI agent | OLS regression with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | 1.552*** | 1.552 | regression_coefficient | standard deviations | 0.04 |  |  | *** |  |  | p. 30 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153*** \| 0.456*** \| -0.835*** \| -1.075*** \| -1.464*** \| -1.508***” |  |

*Why E92_main is the main estimate:* Main table for AI agent estimates

### E93 — In Summary task, AI agent (GPT) versus Baseline Control on Clarity / coherence, for full sample

*No estimate mapped.*

### E94 — In Summary task, AI agent (GPT) versus Baseline Control on Comprehension accuracy, for full sample

*No estimate mapped.*

### E95 — In Summary task, AI agent (Qwen) versus Baseline Control on Keystroke / char ratio, for full sample

*No estimate mapped.*

### E96 — In Summary task, AI agent (Qwen) versus Baseline Control on Similarity to AI baseline, for full sample

*No estimate mapped.*

### Estimands without a number

- E41: Displayed in Figure A.21 and A.22 but no exact point estimate is printed.
- E42: Displayed in Figure A.21, A.22, A.30, and A.31 but no exact point estimate is printed.
- E43: Displayed in Figure A.21, A.22, A.30, and A.31 but no exact point estimate is printed.
- E44: Displayed in Figure A.23 but no exact point estimate is printed.
- E45: Displayed in Figure A.35 but no exact point estimate is printed.
- E46: Displayed in Figure A.35 but no exact point estimate is printed.
- E47: Displayed in Figure A.35 but no exact point estimate is printed.
- E48: Displayed in Figure A.35 but no exact point estimate is printed.
- E49: Displayed in Figure A.35 but no exact point estimate is printed.
- E50: Displayed in Figure A.35 but no exact point estimate is printed.
- E52: Displayed in Figure A.35 but no exact point estimate is printed.
- E53: Displayed in Figure A.35 but no exact point estimate is printed.
- E54: Displayed in Figure A.35 but no exact point estimate is printed.
- E55: Displayed in Figure A.35 but no exact point estimate is printed.
- E56: Displayed in Figure A.35 but no exact point estimate is printed.
- E57: Displayed in Figure A.35 but no exact point estimate is printed.
- E58: Displayed in Figure A.35 but no exact point estimate is printed.
- E59: Displayed in Figure A.35 but no exact point estimate is printed.
- E60: Displayed in Figure A.35 but no exact point estimate is printed.
- E61: Displayed in Figure A.35 but no exact point estimate is printed.
- E62: Displayed in Figure A.35 but no exact point estimate is printed.
- E63: Displayed in Figure A.35 but no exact point estimate is printed.
- E65: Displayed in Figure A.35 but no exact point estimate is printed.
- E66: Displayed in Figure A.35 but no exact point estimate is printed.
- E67: Displayed in Figure A.35 but no exact point estimate is printed.
- E68: Displayed in Figure A.35 but no exact point estimate is printed.
- E69: Displayed in Figure A.35 but no exact point estimate is printed.
- E70: Displayed in Figure A.35 but no exact point estimate is printed.
- E71: Displayed in Figure A.35 but no exact point estimate is printed.
- E72: Displayed in Figure A.35 but no exact point estimate is printed.
- E76: Displayed in Figure A.21 but no exact point estimate is printed.
- E77: Displayed in Figure A.21 but no exact point estimate is printed.
- E78: Displayed in Figure A.23 but no exact point estimate is printed.
- E82: Displayed in Figure A.21 but no exact point estimate is printed.
- E83: Displayed in Figure A.21 but no exact point estimate is printed.
- E84: Displayed in Figure A.23 but no exact point estimate is printed.
- E88: Displayed in Figure A.30 and A.31 but no exact point estimate is printed.
- E89: Displayed in Figure A.30 and A.31 but no exact point estimate is printed.
- E90: Displayed in Figure A.35 but no exact point estimate is printed.
- E93: Displayed in Figure A.30 and A.31 but no exact point estimate is printed.
- E94: Displayed in Figure A.23 but no exact point estimate is printed.
- E95: Displayed in Figure A.34 but no exact point estimate is printed.
- E96: Displayed in Figure A.34 but no exact point estimate is printed.

### Effect estimates in the exhibits that belong to no estimand

- Table A.8, Columns Paste, Words, Sec./word, Cut, Typos, Peer orig., Creativ. index, Yule's K, TTR, N-gram nov.: task T1, T4_Actual_users vs C, on corresponding outcomes
- Table A.9, Panel B, columns Sec./word, Words, Delete rate, Paste, Cut, Typos, TTR, Yule's K, N-gram nov., Peer orig., Creativ. index: task T1, T5_Agent_GPT vs C, on corresponding outcomes
- text, p. 47: task T1, T4_Actual_users vs C, outcome O10, subgroup: High prior AI familiarity and Low prior AI familiarity

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 9 ✓) |
| identification_strategy | "random_assignment" (p. 10 ✓) |
| experimental_design | "across_person" (p. 10 ✓) |
| unit_of_analysis | "individual" (p. 11 ✓) |
| data_source | ["experimental_data"] (p. 9 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 1718 (p. 26 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| incentivized | "yes" (p. 26 ✓) |
| focus_topic | "other" [proposed: response authorship] (p. 4 ✗) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 10 ✓) |
| study_notes | "The paper focuses on survey methodology and validating whether a response is human or AI-generated in online surveys." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "they read a brief article and then wrote a short summary in their own words." |
| task_label | "summarizing_synthesis" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 9 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "The exact same writing task was completed across all assigned arms, including by synthetic browser-based AI agents." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Baseline Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "respondents assigned to the blocked-AI control condition" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 428 (p. 11 ✓) |
| arm_description | "Instructed not to use external AI tools" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 10 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI assistance" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "respondents assigned to the standard AI-access condition" (p. 11 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 436 (p. 11 ✓) |
| arm_description | "Provided with an optional embedded AI writing assistant" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini" (p. 41 ✓) |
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
| sample_population | "a long-term automation framing condition" (p. 26 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 416 (p. 11 ✓) |
| arm_description | "Provided with an optional embedded AI writing assistant with a long-term automation framing" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini" (p. 41 ✓) |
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
| sample_population | "a low-quality AI condition" (p. 26 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 438 (p. 11 ✓) |
| arm_description | "Provided with an optional embedded AI writing assistant presented as low quality" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini" (p. 41 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Actual AI users" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "respondents in the standard AI-assistance condition" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 294 (p. 29 ✓) |
| arm_description | "Submitted at least one nonempty message to the provided chatbot" (p. 13 ✓) |
| arm_notes | "This arm is a subset of respondents in the AI condition representing compliers (actual usage)." |
| ai_model | "gpt-4o-mini" (p. 41 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "observed_usage" (p. 28 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "AI agent (GPT)" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "scripted browser-based agent" (p. 13 ✓) |
| sample_population_type | "ai_alone" (p. 13 ✓) |
| sample_expertise | "not_applicable" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["online, unspecified"] (p. 13 ✓) |
| n_arm | 406 (p. 43 ✓) |
| arm_description | "Survey completed autonomously by a browser-based agent using gpt-4o-mini" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini" (p. 13 ✓) |
| ai_role | "ai_only" (p. 13 ✓) |
| is_agentic | true (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "AI agent (Qwen)" |
| is_baseline | false |
| control_type | null (p. 45 ✓) |
| sample_population | "open-weight Qwen3-4B-Instruct-2507-4bit model, run locally with MLX" (p. 45 ✓) |
| sample_population_type | "ai_alone" (p. 45 ✓) |
| sample_expertise | "not_applicable" (p. 45 ✓) |
| sample_representativeness | "non_representative_sample" (p. 45 ✓) |
| countries | ["online, unspecified"] (p. 45 ✓) |
| n_arm | 553 (p. 45 ✓) |
| arm_description | "Survey completed autonomously by a browser-based agent using the Qwen3-4B model" (p. 45 ✓) |
| arm_notes | null |
| ai_model | "Qwen3-4B-Instruct-2507-4bit" (p. 45 ✓) |
| ai_role | "ai_only" (p. 45 ✓) |
| is_agentic | true (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 45 ✓) |

## The assembled record and its checks

1 task(s), 7 arm(s), 98 result row(s) (42 reference-arm rows, 95 marked main). Quotes found: 253/254.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Submitted written response | full sample |  | reference | ✓ | 499 | 87.2 |  |  |  |  | Table A.2, col Difference, row Submitted written response |
| T1 | T1 | C | Submitted written response | full sample |  | main | ✓ | 500 | 90.4 |  | +3.2 pp |  | 0.11 | Table A.2, col Difference, row Submitted written response |
| T1 | C |  | Final survey completion | full sample |  | reference | ✓ | 499 | 85.8 |  |  |  |  | Table A.2, col Difference, row Final survey completion |
| T1 | T1 | C | Final survey completion | full sample |  | main | ✓ | 500 | 87.2 |  | +1.4 pp |  | 0.519 | Table A.2, col Difference, row Final survey completion |
| T1 | C |  | Final completion among text submitters | full sample |  | reference | ✓ |  | 98.4 |  |  |  |  | Table A.2, col Difference, row Final completion among text submitters |
| T1 | T1 | C | Final completion among text submitters | full sample |  | main | ✓ |  | 96.5 |  | -1.9 pp |  | 0.09 | Table A.2, col Difference, row Final completion among text submitters |
| T1 | C |  | Submitted written response | Female |  | reference | ✓ |  | 88.4 |  |  |  |  | Table A.4, col AI - Control, row Female |
| T1 | T1 | C | Submitted written response | Female |  | main | ✓ |  | 88.6 |  | +0.2 pp |  |  | Table A.4, col AI - Control, row Female |
| T1 | C |  | Submitted written response | Age 46 or older |  | reference | ✓ |  | 85.4 |  |  |  |  | Table A.4, col AI - Control, row Age 46 or older |
| T1 | T1 | C | Submitted written response | Age 46 or older |  | main | ✓ |  | 91.2 |  | +5.8 pp |  |  | Table A.4, col AI - Control, row Age 46 or older |
| T1 | C |  | Submitted written response | No bachelor's degree |  | reference | ✓ |  | 85.5 |  |  |  |  | Table A.4, col AI - Control, row No bachelor's degree |
| T1 | T1 | C | Submitted written response | No bachelor's degree |  | main | ✓ |  | 88.2 |  | +2.7 pp |  |  | Table A.4, col AI - Control, row No bachelor's degree |
| T1 | C |  | Submitted written response | Non-White |  | reference | ✓ |  | 88.1 |  |  |  |  | Table A.4, col AI - Control, row Non-White |
| T1 | T1 | C | Submitted written response | Non-White |  | main | ✓ |  | 90.6 |  | +2.6 pp |  |  | Table A.4, col AI - Control, row Non-White |
| T1 | C |  | Submitted written response | Hispanic/Latino |  | reference | ✓ |  | 93.5 |  |  |  |  | Table A.4, col AI - Control, row Hispanic/Latino |
| T1 | T1 | C | Submitted written response | Hispanic/Latino |  | main | ✓ |  | 97.3 |  | +3.8 pp |  |  | Table A.4, col AI - Control, row Hispanic/Latino |
| T1 | C |  | Submitted written response | Not currently working |  | reference | ✓ |  | 87.8 |  |  |  |  | Table A.4, col AI - Control, row Not currently working |
| T1 | T1 | C | Submitted written response | Not currently working |  | main | ✓ |  | 88.3 |  | +0.5 pp |  |  | Table A.4, col AI - Control, row Not currently working |
| T1 | C |  | Final survey completion | Female |  | reference | ✓ |  | 86.5 |  |  |  |  | Table A.4, col AI - Control, row Female |
| T1 | T1 | C | Final survey completion | Female |  | main | ✓ |  | 85.4 |  | -1.2 pp |  |  | Table A.4, col AI - Control, row Female |
| T1 | C |  | Final survey completion | Age 46 or older |  | reference | ✓ |  | 83.4 |  |  |  |  | Table A.4, col AI - Control, row Age 46 or older |
| T1 | T1 | C | Final survey completion | Age 46 or older |  | main | ✓ |  | 86.3 |  | +2.9 pp |  |  | Table A.4, col AI - Control, row Age 46 or older |
| T1 | C |  | Final survey completion | No bachelor's degree |  | reference | ✓ |  | 83.6 |  |  |  |  | Table A.4, col AI - Control, row No bachelor's degree |
| T1 | T1 | C | Final survey completion | No bachelor's degree |  | main | ✓ |  | 85.2 |  | +1.6 pp |  |  | Table A.4, col AI - Control, row No bachelor's degree |
| T1 | C |  | Final survey completion | Non-White |  | reference | ✓ |  | 86.9 |  |  |  |  | Table A.4, col AI - Control, row Non-White |
| T1 | T1 | C | Final survey completion | Non-White |  | main | ✓ |  | 87.5 |  | +0.6 pp |  |  | Table A.4, col AI - Control, row Non-White |
| T1 | C |  | Final survey completion | Hispanic/Latino |  | reference | ✓ |  | 91.3 |  |  |  |  | Table A.4, col AI - Control, row Hispanic/Latino |
| T1 | T1 | C | Final survey completion | Hispanic/Latino |  | main | ✓ |  | 94.6 |  | +3.3 pp |  |  | Table A.4, col AI - Control, row Hispanic/Latino |
| T1 | C |  | Final survey completion | Not currently working |  | reference | ✓ |  | 86.5 |  |  |  |  | Table A.4, col AI - Control, row Not currently working |
| T1 | T1 | C | Final survey completion | Not currently working |  | main | ✓ |  | 85.8 |  | -0.7 pp |  |  | Table A.4, col AI - Control, row Not currently working |
| T1 | C |  | Submitted written response | Female vs complement |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Female |
| T1 | T1 | C | Submitted written response | Female vs complement |  | main | ✓ |  |  |  |  |  | 0.088 | Table A.4, col Heterogeneity p, row Female |
| T1 | C |  | Submitted written response | Age 46 or older vs complement |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Age 46 or older |
| T1 | T1 | C | Submitted written response | Age 46 or older vs complement |  | main | ✓ |  |  |  |  |  | 0.267 | Table A.4, col Heterogeneity p, row Age 46 or older |
| T1 | C |  | Submitted written response | No bachelor's degree vs complement |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row No bachelor's degree |
| T1 | T1 | C | Submitted written response | No bachelor's degree vs complement |  | main | ✓ |  |  |  |  |  | 0.771 | Table A.4, col Heterogeneity p, row No bachelor's degree |
| T1 | C |  | Submitted written response | Non-White vs complement |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Non-White |
| T1 | T1 | C | Submitted written response | Non-White vs complement |  | main | ✓ |  |  |  |  |  | 0.802 | Table A.4, col Heterogeneity p, row Non-White |
| T1 | C |  | Submitted written response | Hispanic/Latino vs complement |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Hispanic/Latino |
| T1 | T1 | C | Submitted written response | Hispanic/Latino vs complement |  | main | ✓ |  |  |  |  |  | 0.92 | Table A.4, col Heterogeneity p, row Hispanic/Latino |
| T1 | C |  | Submitted written response | Not currently working vs complement |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Not currently working |
| T1 | T1 | C | Submitted written response | Not currently working vs complement |  | main | ✓ |  |  |  |  |  | 0.427 | Table A.4, col Heterogeneity p, row Not currently working |
| T1 | C |  | Final survey completion | Female vs complement |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Female |
| T1 | T1 | C | Final survey completion | Female vs complement |  | main | ✓ |  |  |  |  |  | 0.172 | Table A.4, col Heterogeneity p, row Female |
| T1 | C |  | Final survey completion | Age 46 or older vs complement |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Age 46 or older |
| T1 | T1 | C | Final survey completion | Age 46 or older vs complement |  | main | ✓ |  |  |  |  |  | 0.583 | Table A.4, col Heterogeneity p, row Age 46 or older |
| T1 | C |  | Final survey completion | No bachelor's degree vs complement |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row No bachelor's degree |
| T1 | T1 | C | Final survey completion | No bachelor's degree vs complement |  | main | ✓ |  |  |  |  |  | 0.996 | Table A.4, col Heterogeneity p, row No bachelor's degree |
| T1 | C |  | Final survey completion | Non-White vs complement |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Non-White |
| T1 | T1 | C | Final survey completion | Non-White vs complement |  | main | ✓ |  |  |  |  |  | 0.766 | Table A.4, col Heterogeneity p, row Non-White |
| T1 | C |  | Final survey completion | Hispanic/Latino vs complement |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Hispanic/Latino |
| T1 | T1 | C | Final survey completion | Hispanic/Latino vs complement |  | main | ✓ |  |  |  |  |  | 0.754 | Table A.4, col Heterogeneity p, row Hispanic/Latino |
| T1 | C |  | Final survey completion | Not currently working vs complement |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Not currently working |
| T1 | T1 | C | Final survey completion | Not currently working vs complement |  | main | ✓ |  |  |  |  |  | 0.57 | Table A.4, col Heterogeneity p, row Not currently working |
| T1 | C |  | Keystroke / char ratio | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Key/char, row AI assistance |
| T1 | T1 | C | Keystroke / char ratio | full sample |  | main | ✓ | 436 |  |  | -1.037*** | 0.058 | *** | Table A.7, col Key/char, row AI assistance |
| T1 | T1 | C | Keystroke / char ratio | full sample |  | supporting |  |  |  |  | 1.040 |  |  | text |
| T1 | C |  | Deletion rate | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Delete rate, row AI assistance |
| T1 | T1 | C | Deletion rate | full sample |  | main | ✓ | 436 |  |  | -0.788*** | 0.063 | *** | Table A.7, col Delete rate, row AI assistance |
| T1 | C |  | Paste detected | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Paste, row AI assistance |
| T1 | T1 | C | Paste detected | full sample |  | main | ✓ | 436 |  |  | 0.805*** | 0.062 | *** | Table A.7, col Paste, row AI assistance |
| T1 | C |  | Words | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Words, row AI assistance |
| T1 | T1 | C | Words | full sample |  | main | ✓ | 436 |  |  | 0.403*** | 0.066 | *** | Table A.7, col Words, row AI assistance |
| T1 | C |  | Seconds per word | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Sec./word, row AI assistance |
| T1 | T1 | C | Seconds per word | full sample |  | main | ✓ | 436 |  |  | -0.200*** | 0.07 | *** | Table A.7, col Sec./word, row AI assistance |
| T1 | C |  | Cut detected | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Cut, row AI assistance |
| T1 | T1 | C | Cut detected | full sample |  | main | ✓ | 436 |  |  | -0.056 | 0.069 |  | Table A.7, col Cut, row AI assistance |
| T1 | C |  | Similarity to AI baseline | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col AI sim., row AI assistance |
| T1 | T1 | C | Similarity to AI baseline | full sample |  | main | ✓ | 436 |  |  | 0.383*** | 0.065 | *** | Table A.7, col AI sim., row AI assistance |
| T1 | C |  | Typos flag | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Typos, row AI assistance |
| T1 | T1 | C | Typos flag | full sample |  | main | ✓ | 436 |  |  | -0.515*** | 0.066 | *** | Table A.7, col Typos, row AI assistance |
| T1 | C |  | Peer originality | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Peer orig., row AI assistance |
| T1 | T1 | C | Peer originality | full sample |  | main | ✓ | 436 |  |  | -0.161** | 0.068 | ** | Table A.7, col Peer orig., row AI assistance |
| T1 | T1 | C | Peer originality | full sample |  | supporting |  | 436 |  |  | -0.213*** | 0.068 | *** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Peer orig., row AI assistance |
| T1 | C |  | Creativity index | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Creativ. index, row AI assistance |
| T1 | T1 | C | Creativity index | full sample |  | main | ✓ | 436 |  |  | -0.357*** | 0.066 | *** | Table A.7, col Creativ. index, row AI assistance |
| T1 | T1 | C | Creativity index | full sample |  | supporting |  | 436 |  |  | -0.381*** | 0.066 | *** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Creativ. index, row AI assistance |
| T1 | C |  | Lexical Yule's K | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Yule’s K, row AI assistance |
| T1 | T1 | C | Lexical Yule's K | full sample |  | main | ✓ | 436 |  |  | -0.278*** | 0.065 | *** | Table A.7, col Yule’s K, row AI assistance |
| T1 | C |  | Lexical TTR | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col TTR, row AI assistance |
| T1 | T1 | C | Lexical TTR | full sample |  | main | ✓ | 436 |  |  | 0.137** | 0.066 | ** | Table A.7, col TTR, row AI assistance |
| T1 | C |  | N-gram novelty share | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col N-gram nov., row AI assistance |
| T1 | T1 | C | N-gram novelty share | full sample |  | main | ✓ | 436 |  |  | -0.329*** | 0.066 | *** | Table A.7, col N-gram nov., row AI assistance |
| T1 | C |  | Similarity to AI baseline | High prior AI familiarity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | High prior AI familiarity |  | main | ✓ |  |  |  | 0.492 |  |  | text |
| T1 | C |  | Similarity to AI baseline | Low prior AI familiarity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | Low prior AI familiarity |  | main | ✓ |  |  |  | 0.125 |  |  | text |
| T1 | T2 | C | Submitted written response | full sample |  | main | ✓ |  |  |  | -1.2 pp |  | 0.643 | Table A.3, col Retention difference, row AI assistance + employer intent - Control (Submitted written response) |
| T1 | T2 | C | Final survey completion | full sample |  | main | ✓ |  |  |  | -2.6 pp |  | 0.294 | Table A.3, col Retention difference, row AI assistance + employer intent - Control (Final survey completion) |
| T1 | T2 | C | Final completion among text submitters | full sample |  | main | ✓ |  |  |  | -1.6 pp |  | 0.127 | Table A.3, col Retention difference, row AI assistance + employer intent - Control (Final completion among text submitters) |
| T1 | T3 | C | Submitted written response | full sample |  | main | ✓ |  |  |  | +2.6 pp |  | 0.199 | Table A.3, col Retention difference, row AI assistance (low quality) - Control (Submitted written response) |
| T1 | T3 | C | Final survey completion | full sample |  | main | ✓ |  |  |  | +1.7 pp |  | 0.459 | Table A.3, col Retention difference, row AI assistance (low quality) - Control (Final survey completion) |
| T1 | T3 | C | Final completion among text submitters | full sample |  | main | ✓ |  |  |  | -1.1 pp |  | 0.355 | Table A.3, col Retention difference, row AI assistance (low quality) - Control (Final completion among text submitters) |
| T1 | T4 | C | Keystroke / char ratio | full sample |  | main | ✓ | 294 |  |  | -1.539*** | 0.083 | *** | Table A.8, col Key/char, row Actual AI use (2SLS CACE) |
| T1 | T4 | C | Deletion rate | full sample |  | main | ✓ | 294 |  |  | -1.169*** | 0.093 | *** | Table A.8, col Delete rate, row Actual AI use (2SLS CACE) |
| T1 | T4 | C | Similarity to AI baseline | full sample |  | main | ✓ | 294 |  |  | 0.568*** | 0.096 | *** | Table A.8, col AI sim., row Actual AI use (2SLS CACE) |
| T1 | T5 | C | Keystroke / char ratio | full sample |  | main | ✓ | 406 |  |  | -1.849*** | 0.026 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Key/char, row AI agent |
| T1 | T5 | C | Similarity to AI baseline | full sample |  | main | ✓ | 406 |  |  | 1.552*** | 0.04 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col AI sim., row AI agent |

### Checks: 13 failing, 271 warnings

- **fail** `study.focus_topic` quote_not_found: quote not found in the PDF text (p. 4): "it establishes response authorship as an ongoing measurement problem for survey research in the age of generative AI."
- **fail** `tasks[0].results[73].effect:se` number_not_in_quote: se = 0.068 does not appear in its quote
- **fail** `tasks[0].results[76].effect:se` number_not_in_quote: se = 0.066 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 2971 exceeds sample_size 1718
- **fail** `estimates[E73_main]` source_cell_mismatch: effect -1.2 is not printed in the cited cell “+3.2 pp” (Table A.3, row “Submitted written response”, column “Retention difference”)
- **fail** `estimates[E74_main]` source_cell_mismatch: effect -2.6 is not printed in the cited cell “+1.4 pp” (Table A.3, row “Final survey completion”, column “Retention difference”)
- **fail** `estimates[E75_main]` source_cell_mismatch: effect -1.6 is not printed in the cited cell “-1.9 pp” (Table A.3, row “Final completion among text submitters”, column “Retention difference”)
- **fail** `estimates[E79_main]` source_cell_mismatch: effect 2.6 is not printed in the cited cell “+3.2 pp” (Table A.3, row “Submitted written response”, column “Retention difference”)
- **fail** `estimates[E80_main]` source_cell_mismatch: effect 1.7 is not printed in the cited cell “+1.4 pp” (Table A.3, row “Final survey completion”, column “Retention difference”)
- **fail** `estimates[E81_main]` source_cell_mismatch: effect -1.1 is not printed in the cited cell “-1.9 pp” (Table A.3, row “Final completion among text submitters”, column “Retention difference”)
- **fail** `estimates[E73_main]` duplicate_source_cell: 2 estimates cite the same cell (Table A.3, row 0, column 2): E73_main, E79_main
- **fail** `estimates[E74_main]` duplicate_source_cell: 2 estimates cite the same cell (Table A.3, row 3, column 2): E74_main, E80_main
- **fail** `estimates[E75_main]` duplicate_source_cell: 2 estimates cite the same cell (Table A.3, row 6, column 2): E75_main, E81_main
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 499 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 500 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 999 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 499 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 999 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[58].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[60].effect:se` number_on_page_not_in_quote: se = 0.062 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[62].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[64].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[66].effect:se` number_on_page_not_in_quote: se = 0.069 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[68].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[70].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[72].effect:se` number_on_page_not_in_quote: se = 0.068 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].stats:n` n_not_in_quote: n = 436 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[73].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[74].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[75].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[76].stats:n` n_not_in_quote: n = 436 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[76].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[77].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[78].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[78].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[78].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[79].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[80].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[81].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 7 of 7; outcomes 20 of 20
- estimands: 166 in both runs, 0 only here, 0 only in r2
- estimates: 56 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 52/56
- design cells over 0 runs and the primary: 68 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'yes' by 2 of 3 readings; also not_stated (1)
