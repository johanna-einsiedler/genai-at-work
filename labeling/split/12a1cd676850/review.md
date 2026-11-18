# Split extraction, a trial — Tracing AI Assistance and AI Agents in Survey Research (12a1cd676850)

Four passes run 2026-11-18 00:41 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 402,494 input and 168,119 output tokens, about $2.82. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Summary and comprehension task | Respondents read one of seven short articles, wrote a brief summary and headline, and answered a comprehension question. Task completion involved measuring paradata, quality, and retention. | Online respondents recruited through CloudResearch Connect | p. 10 ✓ “In the survey, respondents completed a short survey that included an open-ended task: they read a brief article and then wrote a short summary in their own words.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Baseline Control | Instructed not to use external AI tools | Online respondents | 428 | p. 56 ✓ “the same baseline control group used as the reference category in each comparison. The three series correspond” | p. 10 ✓ “In the control condition, respondents were instructed not to use external AI tools.” |
| T1 | T1 |  |  | AI assistance | Provided with an optional embedded AI writing assistant | Online respondents | 436 | p. 56 ✓ “The three series correspond to AI_only (n = 436), AI_low (n = 438), and AI_long_term (n = 416)” | p. 10 ✓ “In the treatment condition, respondents were informed that an AI writing assistant was available and that its use was entirely optional.” |
| T2 | T1 |  |  | AI assistance (low quality) | Provided with a low-quality AI writing assistant | Online respondents | 438 | p. 56 ✓ “The three series correspond to AI_only (n = 436), AI_low (n = 438), and AI_long_term (n = 416)” | p. 56 ✓ “The three series correspond to AI_only (n = 436), AI_low (n = 438), and AI_long_term (n = 416)” |
| T3 | T1 |  |  | AI assistance + employer intent | Provided with an AI assistant with a long-term automation framing | Online respondents | 416 | p. 56 ✓ “The three series correspond to AI_only (n = 436), AI_low (n = 438), and AI_long_term (n = 416)” | p. 56 ✓ “The three series correspond to AI_only (n = 436), AI_low (n = 438), and AI_long_term (n = 416)” |
| T4 | T1 |  |  | AI agent (GPT) | Scripted browser-based agent using gpt-4o-mini conditioned on pre-specified personas | Synthetic AI agents | 406 | p. 67 ✓ “valid AI-agent summaries (N = 834).” | p. 14 ✓ “we administered the same instrument to a scripted browserbased agent usinggpt-4o-mini” |
| T5 | T1 |  |  | Qwen AI agent | Scripted browser-based agent using the open-weight Qwen3 4B model | Synthetic AI agents | 553 | p. 71 ✓ “The Qwen sample excludes 57 records containing only the model identifier.” | p. 20 ✓ “We also repeat the automated-agent benchmark using Qwen3 4B in place of gpt-4o-mini” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Submitted written response | Rate | up | behaviour |  | other | worker | Survey log indicating submission | p. 26 ✓ “Task submission was 87.2% in the control group and 90.4% in the standard AI-assistance group.” |
| O2 | Final survey completion | Rate | up | behaviour |  | other | worker | Survey log indicating completion | p. 26 ✓ “Final completion rates were 85.8% and 87.2%, respectively.” |
| O3 | Final completion among text submitters | Rate | up | behaviour |  | other | worker | Survey log indicating completion conditional on submitting text | p. 27 ✓ “Among respondents who submitted text, the AI-assistance group was 1.9 percentage points less likely to complete the remaining survey” |
| O6 | Keystroke / char ratio | Ratio | down | behaviour |  | other | worker | Ratio of total key presses to final characters | p. 12 ✓ “AI assistance reduces the keystrokes-per-character ratio by 1.040, a drop more than twice the control-group level.” |
| O7 | Deletion rate | Rate | down | behaviour |  | other | worker | Share of keystrokes that are deletions | p. 4 ✓ “paste activity increases, keystroke-to-character ratios and deletion rates decline” |
| O8 | Paste detected | Binary indicator | up | behaviour |  | other | worker | Binary indicator for paste action | p. 12 ✓ “AI access is associated with longer submitted text, substantially more paste activity” |
| O9 | Words | Count | up | performance | output_count | productivity_time | worker | Word count of the submitted summary | p. 12 ✓ “AI access is associated with longer submitted text” |
| O10 | Seconds per word | Seconds | down | performance | duration | productivity_time | worker | Total task time divided by word count | p. 12 ✓ “shorter completion times.” |
| O11 | Cut detected | Binary indicator | up | behaviour |  | other | worker | Binary indicator for cut action | p. 14 ✓ “Behavior includes summary length, production speed, revision intensity, and cut/paste activity.” |
| O12 | Similarity to AI baseline | Cosine similarity score | up | performance | other | other | output | Cosine similarity to a topic-specific benchmark summary | p. 12 ✓ “AI-assisted responses move closer to the study-specific AI benchmark” |
| O13 | Typos flag | Binary indicator | down | performance | error_count | productivity_quality | output | LLM evaluator assessment of typos | p. 12 ✓ “the evaluator identifies fewer typos in AI-assisted answers relative to the control.” |
| O14 | Peer originality | Cosine distance | up | performance | other | output_diversity | output | Distance to the centroid of all summaries for the same article | p. 12 ✓ “peer distinctiveness also decline.” |
| O15 | Creativity index | Index score | up | performance | rating | productivity_quality | output | Composite index combining novelty, faithfulness, alignment, and diversity | p. 14 ✓ “Creativity index (higher = more creative)” |
| O16 | Lexical Yule's K | Statistic | down | performance | other | output_diversity | output | Vocabulary richness via Yule's K | p. 14 ✓ “Lexical Yule's K (lower = more diverse)” |
| O17 | Lexical TTR | Ratio | up | performance | other | output_diversity | output | Vocabulary richness via type-token ratio | p. 14 ✓ “Lexical TTR (higher = more diverse)” |
| O18 | N-gram novelty share | Proportion | up | performance | other | output_diversity | output | Proportion of bigrams and trigrams not present in the article | p. 14 ✓ “N-gram novelty share (higher = more novel)” |
| O19 | Similarity to article | Cosine similarity score | up | performance | rating | productivity_quality | output | Cosine similarity between the response and the original article text | p. 57 ✓ “Similarity to article measures how closely the submitted summary tracks the source article” |
| O20 | Clarity / coherence | Score (1-5) | up | performance | rating | productivity_quality | output | LLM rating on clarity and coherence | p. 57 ✓ “expands the Evaluation category to include Clarity / coherence and Accuracy, where higher values indicate better evaluator assessments.” |
| O21 | Accuracy | Score (1-5) | up | performance | rating | productivity_quality | output | LLM rating on factual accuracy | p. 57 ✓ “expands the Evaluation category to include Clarity / coherence and Accuracy” |
| O22 | Comprehension accuracy | Rate | up | performance | pass_rate | productivity_quality | worker | Correct answer to a comprehension question | p. 57 ✓ “positive values indicate higher probability of answering the comprehension question correctly than in the human control group” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table A.2, Table A.3 | In T1, T1 versus C1 on O1, for full sample | p. 27 ✓ “Retention differences compare standard AI assistance with Control” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table A.2, Table A.3 | In T1, T1 versus C1 on O2, for full sample | p. 27 ✓ “Retention differences compare standard AI assistance with Control” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table A.2, Table A.3 | In T1, T1 versus C1 on O3, for full sample | p. 27 ✓ “Retention differences compare standard AI assistance with Control” |
| E4 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table A.3 | In T1, T2 versus C1 on O1, for full sample | p. 2 ✓ “Table A.3 compares every treatment arm with Control.” |
| E5 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table A.3 | In T1, T2 versus C1 on O2, for full sample | p. 2 ✓ “Table A.3 compares every treatment arm with Control.” |
| E6 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table A.3 | In T1, T2 versus C1 on O3, for full sample | p. 2 ✓ “Table A.3 compares every treatment arm with Control.” |
| E7 | T1 | T3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table A.3 | In T1, T3 versus C1 on O1, for full sample | p. 2 ✓ “Table A.3 compares every treatment arm with Control.” |
| E8 | T1 | T3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table A.3 | In T1, T3 versus C1 on O2, for full sample | p. 2 ✓ “Table A.3 compares every treatment arm with Control.” |
| E9 | T1 | T3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table A.3 | In T1, T3 versus C1 on O3, for full sample | p. 2 ✓ “Table A.3 compares every treatment arm with Control.” |
| E10 | T1 | T1 vs C | O1 | Female vs Non-Female |  | interaction |  | Table A.4 | In T1, T1 versus C1 on O1, for Female vs Non-Female | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| E11 | T1 | T1 vs C | O1 | Age 46 or older vs Under 46 |  | interaction |  | Table A.4 | In T1, T1 versus C1 on O1, for Age 46 or older vs Under 46 | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| E12 | T1 | T1 vs C | O1 | No bachelor's degree vs Bachelor's degree |  | interaction |  | Table A.4 | In T1, T1 versus C1 on O1, for No bachelor's degree vs Bachelor's degree | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| E13 | T1 | T1 vs C | O1 | Non-White vs White |  | interaction |  | Table A.4 | In T1, T1 versus C1 on O1, for Non-White vs White | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| E14 | T1 | T1 vs C | O1 | Hispanic/Latino vs Non-Hispanic/Latino |  | interaction |  | Table A.4 | In T1, T1 versus C1 on O1, for Hispanic/Latino vs Non-Hispanic/Latino | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| E15 | T1 | T1 vs C | O1 | Not currently working vs Currently working |  | interaction |  | Table A.4 | In T1, T1 versus C1 on O1, for Not currently working vs Currently working | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| E16 | T1 | T1 vs C | O2 | Female vs Non-Female |  | interaction |  | Table A.4 | In T1, T1 versus C1 on O2, for Female vs Non-Female | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| E17 | T1 | T1 vs C | O2 | Age 46 or older vs Under 46 |  | interaction |  | Table A.4 | In T1, T1 versus C1 on O2, for Age 46 or older vs Under 46 | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| E18 | T1 | T1 vs C | O2 | No bachelor's degree vs Bachelor's degree |  | interaction |  | Table A.4 | In T1, T1 versus C1 on O2, for No bachelor's degree vs Bachelor's degree | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| E19 | T1 | T1 vs C | O2 | Non-White vs White |  | interaction |  | Table A.4 | In T1, T1 versus C1 on O2, for Non-White vs White | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| E20 | T1 | T1 vs C | O2 | Hispanic/Latino vs Non-Hispanic/Latino |  | interaction |  | Table A.4 | In T1, T1 versus C1 on O2, for Hispanic/Latino vs Non-Hispanic/Latino | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| E21 | T1 | T1 vs C | O2 | Not currently working vs Currently working |  | interaction |  | Table A.4 | In T1, T1 versus C1 on O2, for Not currently working vs Currently working | p. 28 ✓ “Heterogeneity p-values test the interaction between AI assignment and subgroup membership” |
| E22 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22 | In T1, T1 versus C1 on O6, for full sample | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E23 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22 | In T1, T1 versus C1 on O7, for full sample | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E24 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22 | In T1, T1 versus C1 on O8, for full sample | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E25 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22 | In T1, T1 versus C1 on O9, for full sample | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E26 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22 | In T1, T1 versus C1 on O10, for full sample | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E27 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22 | In T1, T1 versus C1 on O11, for full sample | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E28 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.30, Figure A.31, Figure A.34 | In T1, T1 versus C1 on O12, for full sample | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E29 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22, Figure A.30, Figure A.31, Figure A.34 | In T1, T1 versus C1 on O13, for full sample | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E30 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22 | In T1, T1 versus C1 on O14, for full sample | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E31 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22 | In T1, T1 versus C1 on O15, for full sample | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E32 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22 | In T1, T1 versus C1 on O16, for full sample | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E33 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22 | In T1, T1 versus C1 on O17, for full sample | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E34 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure 3, Table A.7, Figure A.16, Table A.9, Figure A.21, Figure A.22 | In T1, T1 versus C1 on O18, for full sample | p. 11 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E35 | T1 | T1 vs C | O6 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure 3, Table A.8 | In T1, T1 versus C1 on O6, for compliers (actual AI users) | p. 14 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E36 | T1 | T1 vs C | O7 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure 3, Table A.8 | In T1, T1 versus C1 on O7, for compliers (actual AI users) | p. 14 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E37 | T1 | T1 vs C | O8 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure 3, Table A.8 | In T1, T1 versus C1 on O8, for compliers (actual AI users) | p. 14 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E38 | T1 | T1 vs C | O9 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure 3, Table A.8 | In T1, T1 versus C1 on O9, for compliers (actual AI users) | p. 14 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E39 | T1 | T1 vs C | O10 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure 3, Table A.8 | In T1, T1 versus C1 on O10, for compliers (actual AI users) | p. 14 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E40 | T1 | T1 vs C | O11 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure 3, Table A.8 | In T1, T1 versus C1 on O11, for compliers (actual AI users) | p. 14 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E41 | T1 | T1 vs C | O12 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.30, Figure A.31, Figure A.34 | In T1, T1 versus C1 on O12, for compliers (actual AI users) | p. 14 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E42 | T1 | T1 vs C | O13 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure 3, Table A.8, Figure A.30, Figure A.31, Figure A.34 | In T1, T1 versus C1 on O13, for compliers (actual AI users) | p. 14 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E43 | T1 | T1 vs C | O14 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure 3, Table A.8 | In T1, T1 versus C1 on O14, for compliers (actual AI users) | p. 14 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E44 | T1 | T1 vs C | O15 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure 3, Table A.8 | In T1, T1 versus C1 on O15, for compliers (actual AI users) | p. 14 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E45 | T1 | T1 vs C | O16 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure 3, Table A.8 | In T1, T1 versus C1 on O16, for compliers (actual AI users) | p. 14 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E46 | T1 | T1 vs C | O17 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure 3, Table A.8 | In T1, T1 versus C1 on O17, for compliers (actual AI users) | p. 14 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E47 | T1 | T1 vs C | O18 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure 3, Table A.8 | In T1, T1 versus C1 on O18, for compliers (actual AI users) | p. 14 ✓ “Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment.” |
| E48 | T1 | T4 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.30, Figure A.31, Figure A.34 | In T1, T4 versus C1 on O6, for full sample | p. 39 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E49 | T1 | T4 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9 | In T1, T4 versus C1 on O7, for full sample | p. 39 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E50 | T1 | T4 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9 | In T1, T4 versus C1 on O8, for full sample | p. 39 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E51 | T1 | T4 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9 | In T1, T4 versus C1 on O9, for full sample | p. 39 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E52 | T1 | T4 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9 | In T1, T4 versus C1 on O10, for full sample | p. 39 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E53 | T1 | T4 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9 | In T1, T4 versus C1 on O11, for full sample | p. 39 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E54 | T1 | T4 vs C | O12 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.30, Figure A.31, Figure A.34 | In T1, T4 versus C1 on O12, for full sample | p. 39 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E55 | T1 | T4 vs C | O13 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9, Figure A.30, Figure A.31, Figure A.34 | In T1, T4 versus C1 on O13, for full sample | p. 39 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E56 | T1 | T4 vs C | O14 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9 | In T1, T4 versus C1 on O14, for full sample | p. 39 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E57 | T1 | T4 vs C | O15 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9 | In T1, T4 versus C1 on O15, for full sample | p. 39 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E58 | T1 | T4 vs C | O16 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9 | In T1, T4 versus C1 on O16, for full sample | p. 39 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E59 | T1 | T4 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9 | In T1, T4 versus C1 on O17, for full sample | p. 39 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E60 | T1 | T4 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure A.16, Table A.9 | In T1, T4 versus C1 on O18, for full sample | p. 39 ✓ “The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control.” |
| E61 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O6, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E62 | T1 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O7, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E63 | T1 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O8, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E64 | T1 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O9, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E65 | T1 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O10, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E66 | T1 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O11, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E67 | T1 | T2 vs C | O12 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O12, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E68 | T1 | T2 vs C | O13 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O13, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E69 | T1 | T2 vs C | O14 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O14, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E70 | T1 | T2 vs C | O15 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O15, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E71 | T1 | T2 vs C | O16 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O16, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E72 | T1 | T2 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O17, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E73 | T1 | T2 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O18, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E74 | T1 | T3 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O6, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E75 | T1 | T3 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O7, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E76 | T1 | T3 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O8, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E77 | T1 | T3 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O9, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E78 | T1 | T3 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O10, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E79 | T1 | T3 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O11, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E80 | T1 | T3 vs C | O12 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O12, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E81 | T1 | T3 vs C | O13 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O13, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E82 | T1 | T3 vs C | O14 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O14, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E83 | T1 | T3 vs C | O15 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O15, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E84 | T1 | T3 vs C | O16 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O16, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E85 | T1 | T3 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O17, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E86 | T1 | T3 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O18, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group” |
| E87 | T1 | T5 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In T1, T5 versus C1 on O6, for full sample | p. 71 ✓ “The figure reports standardized coefficients for... descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E88 | T1 | T5 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In T1, T5 versus C1 on O7, for full sample | p. 71 ✓ “The figure reports standardized coefficients for... descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E89 | T1 | T5 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In T1, T5 versus C1 on O8, for full sample | p. 71 ✓ “The figure reports standardized coefficients for... descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E90 | T1 | T5 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In T1, T5 versus C1 on O9, for full sample | p. 71 ✓ “The figure reports standardized coefficients for... descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E91 | T1 | T5 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In T1, T5 versus C1 on O10, for full sample | p. 71 ✓ “The figure reports standardized coefficients for... descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E92 | T1 | T5 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In T1, T5 versus C1 on O11, for full sample | p. 71 ✓ “The figure reports standardized coefficients for... descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E93 | T1 | T5 vs C | O12 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In T1, T5 versus C1 on O12, for full sample | p. 71 ✓ “The figure reports standardized coefficients for... descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E94 | T1 | T5 vs C | O13 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In T1, T5 versus C1 on O13, for full sample | p. 71 ✓ “The figure reports standardized coefficients for... descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E95 | T1 | T5 vs C | O14 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In T1, T5 versus C1 on O14, for full sample | p. 71 ✓ “The figure reports standardized coefficients for... descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E96 | T1 | T5 vs C | O15 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In T1, T5 versus C1 on O15, for full sample | p. 71 ✓ “The figure reports standardized coefficients for... descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E97 | T1 | T5 vs C | O16 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In T1, T5 versus C1 on O16, for full sample | p. 71 ✓ “The figure reports standardized coefficients for... descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E98 | T1 | T5 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In T1, T5 versus C1 on O17, for full sample | p. 71 ✓ “The figure reports standardized coefficients for... descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E99 | T1 | T5 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure A.34 | In T1, T5 versus C1 on O18, for full sample | p. 71 ✓ “The figure reports standardized coefficients for... descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group.” |
| E100 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai |  | Figure A.21, Figure A.22 | In T1, T1 versus C1 on O19, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| E101 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai |  | Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In T1, T1 versus C1 on O20, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| E102 | T1 | T1 vs C | O21 | full sample |  | ai_vs_no_ai |  | Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In T1, T1 versus C1 on O21, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| E103 | T1 | T1 vs C | O20 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure A.30, Figure A.31 | In T1, T1 versus C1 on O20, for compliers (actual AI users) | p. 67 ✓ “Red squares report 2SLS CACE estimates of actual AI use instrumented by randomized assignment” |
| E104 | T1 | T1 vs C | O21 | compliers (actual AI users) |  | ai_vs_no_ai |  | Figure A.30, Figure A.31 | In T1, T1 versus C1 on O21, for compliers (actual AI users) | p. 67 ✓ “Red squares report 2SLS CACE estimates of actual AI use instrumented by randomized assignment” |
| E106 | T1 | T4 vs C | O20 | full sample |  | ai_vs_no_ai |  | Figure A.30, Figure A.31 | In T1, T4 versus C1 on O20, for full sample | p. 67 ✓ “blue triangles compare valid AI-agent summaries with human Control summaries.” |
| E107 | T1 | T4 vs C | O21 | full sample |  | ai_vs_no_ai |  | Figure A.30, Figure A.31 | In T1, T4 versus C1 on O21, for full sample | p. 67 ✓ “blue triangles compare valid AI-agent summaries with human Control summaries.” |
| E108 | T1 | T2 vs C | O19 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O19, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| E109 | T1 | T2 vs C | O20 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O20, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| E110 | T1 | T2 vs C | O21 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T2 versus C1 on O21, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| E111 | T1 | T3 vs C | O19 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O19, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| E112 | T1 | T3 vs C | O20 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O20, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| E113 | T1 | T3 vs C | O21 | full sample |  | ai_vs_no_ai |  | Figure A.21 | In T1, T3 versus C1 on O21, for full sample | p. 56 ✓ “The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset” |
| E114 | T1 | T1 vs C | O22 | full sample |  | ai_vs_no_ai |  | Figure A.23 | In T1, T1 versus C1 on O22, for full sample | p. 57 ✓ “Each point compares one AI condition with the shared human control baseline in a separate linear probability model” |
| E115 | T1 | T2 vs C | O22 | full sample |  | ai_vs_no_ai |  | Figure A.23 | In T1, T2 versus C1 on O22, for full sample | p. 57 ✓ “Each point compares one AI condition with the shared human control baseline in a separate linear probability model” |
| E116 | T1 | T3 vs C | O22 | full sample |  | ai_vs_no_ai |  | Figure A.23 | In T1, T3 versus C1 on O22, for full sample | p. 57 ✓ “Each point compares one AI condition with the shared human control baseline in a separate linear probability model” |
| E117 | T1 | T4 vs C | O22 | full sample |  | ai_vs_no_ai |  | Figure A.23 | In T1, T4 versus C1 on O22, for full sample | p. 57 ✓ “Each point compares one AI condition with the shared human control baseline in a separate linear probability model” |
| E118 | T1 | T1 vs C | O6 | High prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O6, for High prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E119 | T1 | T1 vs C | O7 | High prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O7, for High prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E120 | T1 | T1 vs C | O8 | High prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O8, for High prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E121 | T1 | T1 vs C | O9 | High prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O9, for High prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E122 | T1 | T1 vs C | O10 | High prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O10, for High prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E123 | T1 | T1 vs C | O11 | High prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O11, for High prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E124 | T1 | T1 vs C | O12 | High prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O12, for High prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E125 | T1 | T1 vs C | O13 | High prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O13, for High prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E126 | T1 | T1 vs C | O14 | High prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O14, for High prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E127 | T1 | T1 vs C | O15 | High prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O15, for High prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E128 | T1 | T1 vs C | O16 | High prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O16, for High prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E129 | T1 | T1 vs C | O17 | High prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O17, for High prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E130 | T1 | T1 vs C | O18 | High prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O18, for High prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E131 | T1 | T1 vs C | O6 | Low prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O6, for Low prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E132 | T1 | T1 vs C | O7 | Low prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O7, for Low prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E133 | T1 | T1 vs C | O8 | Low prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O8, for Low prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E134 | T1 | T1 vs C | O9 | Low prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O9, for Low prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E135 | T1 | T1 vs C | O10 | Low prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O10, for Low prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E136 | T1 | T1 vs C | O11 | Low prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O11, for Low prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E137 | T1 | T1 vs C | O12 | Low prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O12, for Low prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E138 | T1 | T1 vs C | O13 | Low prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O13, for Low prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E139 | T1 | T1 vs C | O14 | Low prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O14, for Low prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E140 | T1 | T1 vs C | O15 | Low prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O15, for Low prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E141 | T1 | T1 vs C | O16 | Low prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O16, for Low prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E142 | T1 | T1 vs C | O17 | Low prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O17, for Low prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E143 | T1 | T1 vs C | O18 | Low prior familiarity |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O18, for Low prior familiarity | p. 72 ✓ “Orange circles report intent-to-treat effects of assignment to AI assistance” |
| E144 | T1 | T1 vs C | O6 | High prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O6, for High prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E145 | T1 | T1 vs C | O7 | High prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O7, for High prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E146 | T1 | T1 vs C | O8 | High prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O8, for High prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E147 | T1 | T1 vs C | O9 | High prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O9, for High prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E148 | T1 | T1 vs C | O10 | High prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O10, for High prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E149 | T1 | T1 vs C | O11 | High prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O11, for High prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E150 | T1 | T1 vs C | O12 | High prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O12, for High prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E151 | T1 | T1 vs C | O13 | High prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O13, for High prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E152 | T1 | T1 vs C | O14 | High prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O14, for High prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E153 | T1 | T1 vs C | O15 | High prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O15, for High prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E154 | T1 | T1 vs C | O16 | High prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O16, for High prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E155 | T1 | T1 vs C | O17 | High prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O17, for High prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E156 | T1 | T1 vs C | O18 | High prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O18, for High prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E157 | T1 | T1 vs C | O6 | Low prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O6, for Low prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E158 | T1 | T1 vs C | O7 | Low prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O7, for Low prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E159 | T1 | T1 vs C | O8 | Low prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O8, for Low prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E160 | T1 | T1 vs C | O9 | Low prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O9, for Low prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E161 | T1 | T1 vs C | O10 | Low prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O10, for Low prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E162 | T1 | T1 vs C | O11 | Low prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O11, for Low prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E163 | T1 | T1 vs C | O12 | Low prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O12, for Low prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E164 | T1 | T1 vs C | O13 | Low prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O13, for Low prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E165 | T1 | T1 vs C | O14 | Low prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O14, for Low prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E166 | T1 | T1 vs C | O15 | Low prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O15, for Low prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E167 | T1 | T1 vs C | O16 | Low prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O16, for Low prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E168 | T1 | T1 vs C | O17 | Low prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O17, for Low prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E169 | T1 | T1 vs C | O18 | Low prior familiarity (compliers) |  | ai_vs_no_ai |  | Figure A.35 | In T1, T1 versus C1 on O18, for Low prior familiarity (compliers) | p. 72 ✓ “red squares report 2SLS complier-average causal effects of actual logged AI use.” |
| E170 | T1 | T1 vs C | O6 | High vs Low prior familiarity |  | interaction |  |  | In T1, T1 versus C1 on O6, for High vs Low prior familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models: only the ITT interaction for the typo indicator remains statistically significant” |
| E171 | T1 | T1 vs C | O7 | High vs Low prior familiarity |  | interaction |  |  | In T1, T1 versus C1 on O7, for High vs Low prior familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models: only the ITT interaction for the typo indicator remains statistically significant” |
| E172 | T1 | T1 vs C | O8 | High vs Low prior familiarity |  | interaction |  |  | In T1, T1 versus C1 on O8, for High vs Low prior familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models: only the ITT interaction for the typo indicator remains statistically significant” |
| E173 | T1 | T1 vs C | O9 | High vs Low prior familiarity |  | interaction |  |  | In T1, T1 versus C1 on O9, for High vs Low prior familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models: only the ITT interaction for the typo indicator remains statistically significant” |
| E174 | T1 | T1 vs C | O10 | High vs Low prior familiarity |  | interaction |  |  | In T1, T1 versus C1 on O10, for High vs Low prior familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models: only the ITT interaction for the typo indicator remains statistically significant” |
| E175 | T1 | T1 vs C | O11 | High vs Low prior familiarity |  | interaction |  |  | In T1, T1 versus C1 on O11, for High vs Low prior familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models: only the ITT interaction for the typo indicator remains statistically significant” |
| E176 | T1 | T1 vs C | O12 | High vs Low prior familiarity |  | interaction |  |  | In T1, T1 versus C1 on O12, for High vs Low prior familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models: only the ITT interaction for the typo indicator remains statistically significant” |
| E177 | T1 | T1 vs C | O13 | High vs Low prior familiarity |  | interaction |  |  | In T1, T1 versus C1 on O13, for High vs Low prior familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models: only the ITT interaction for the typo indicator remains statistically significant” |
| E178 | T1 | T1 vs C | O14 | High vs Low prior familiarity |  | interaction |  |  | In T1, T1 versus C1 on O14, for High vs Low prior familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models: only the ITT interaction for the typo indicator remains statistically significant” |
| E179 | T1 | T1 vs C | O15 | High vs Low prior familiarity |  | interaction |  |  | In T1, T1 versus C1 on O15, for High vs Low prior familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models: only the ITT interaction for the typo indicator remains statistically significant” |
| E180 | T1 | T1 vs C | O16 | High vs Low prior familiarity |  | interaction |  |  | In T1, T1 versus C1 on O16, for High vs Low prior familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models: only the ITT interaction for the typo indicator remains statistically significant” |
| E181 | T1 | T1 vs C | O17 | High vs Low prior familiarity |  | interaction |  |  | In T1, T1 versus C1 on O17, for High vs Low prior familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models: only the ITT interaction for the typo indicator remains statistically significant” |
| E182 | T1 | T1 vs C | O18 | High vs Low prior familiarity |  | interaction |  |  | In T1, T1 versus C1 on O18, for High vs Low prior familiarity | p. 47 ✓ “Formal tests of differences across groups rely on the pooled common-scale interaction models: only the ITT interaction for the typo indicator remains statistically significant” |
| E183 | T1 | T1 vs C | O6 | High vs Low prior familiarity (compliers) |  | interaction |  |  | In T1, T1 versus C1 on O6, for High vs Low prior familiarity (compliers) | p. 73 ✓ “CACE interaction remains significant after adjustment” |
| E184 | T1 | T1 vs C | O7 | High vs Low prior familiarity (compliers) |  | interaction |  |  | In T1, T1 versus C1 on O7, for High vs Low prior familiarity (compliers) | p. 73 ✓ “CACE interaction remains significant after adjustment” |
| E185 | T1 | T1 vs C | O8 | High vs Low prior familiarity (compliers) |  | interaction |  |  | In T1, T1 versus C1 on O8, for High vs Low prior familiarity (compliers) | p. 73 ✓ “CACE interaction remains significant after adjustment” |
| E186 | T1 | T1 vs C | O9 | High vs Low prior familiarity (compliers) |  | interaction |  |  | In T1, T1 versus C1 on O9, for High vs Low prior familiarity (compliers) | p. 73 ✓ “CACE interaction remains significant after adjustment” |
| E187 | T1 | T1 vs C | O10 | High vs Low prior familiarity (compliers) |  | interaction |  |  | In T1, T1 versus C1 on O10, for High vs Low prior familiarity (compliers) | p. 73 ✓ “CACE interaction remains significant after adjustment” |
| E188 | T1 | T1 vs C | O11 | High vs Low prior familiarity (compliers) |  | interaction |  |  | In T1, T1 versus C1 on O11, for High vs Low prior familiarity (compliers) | p. 73 ✓ “CACE interaction remains significant after adjustment” |
| E189 | T1 | T1 vs C | O12 | High vs Low prior familiarity (compliers) |  | interaction |  |  | In T1, T1 versus C1 on O12, for High vs Low prior familiarity (compliers) | p. 73 ✓ “CACE interaction remains significant after adjustment” |
| E190 | T1 | T1 vs C | O13 | High vs Low prior familiarity (compliers) |  | interaction |  |  | In T1, T1 versus C1 on O13, for High vs Low prior familiarity (compliers) | p. 73 ✓ “CACE interaction remains significant after adjustment” |
| E191 | T1 | T1 vs C | O14 | High vs Low prior familiarity (compliers) |  | interaction |  |  | In T1, T1 versus C1 on O14, for High vs Low prior familiarity (compliers) | p. 73 ✓ “CACE interaction remains significant after adjustment” |
| E192 | T1 | T1 vs C | O15 | High vs Low prior familiarity (compliers) |  | interaction |  |  | In T1, T1 versus C1 on O15, for High vs Low prior familiarity (compliers) | p. 73 ✓ “CACE interaction remains significant after adjustment” |
| E193 | T1 | T1 vs C | O16 | High vs Low prior familiarity (compliers) |  | interaction |  |  | In T1, T1 versus C1 on O16, for High vs Low prior familiarity (compliers) | p. 73 ✓ “CACE interaction remains significant after adjustment” |
| E194 | T1 | T1 vs C | O17 | High vs Low prior familiarity (compliers) |  | interaction |  |  | In T1, T1 versus C1 on O17, for High vs Low prior familiarity (compliers) | p. 73 ✓ “CACE interaction remains significant after adjustment” |
| E195 | T1 | T1 vs C | O18 | High vs Low prior familiarity (compliers) |  | interaction |  |  | In T1, T1 versus C1 on O18, for High vs Low prior familiarity (compliers) | p. 73 ✓ “CACE interaction remains significant after adjustment” |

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

*Notes:* Percentages use the number assigned to each experimental arm as the denominator. Task attrition indicates that the respondent was assigned to a condition but did not submit a written response. “Text submitted; final incomplete” identifies respondents who submitted text but did not complete the remainder of the survey. The final-analysis column contains respondents who both submitted text and completed the survey.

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

*Notes:* The analysis is limited to the preregistered comparison between Control and standard AI assistance. The displayed retention rates apply to respondents belonging to the indicated subgroup. The AI-minus-Control column reports the subgroup-specific retention difference. Heterogeneity p-values test the interaction between AI assignment and subgroup membership in a linear-probability model with HC1 robust standard errors; they therefore test whether the treatment effect differs between the indicated subgroup and its complement. Holm adjustments are applied separately to the task-submission and final-completion families.

### Table A.5 (p. 28) — Use of the study-provided AI assistant by randomized assignment arm

Cells found on the page: 15/15 (table_cells).

| Assignment arm | N | Chat users | Use rate | Mean messages (users) |
|---|---|---|---|---|
| Control | 428 | 0 | 0.0% | NA |
| AI assistance | 436 | 294 | 67.4% | 2.60 |
| AI assistance (low quality) | 438 | 284 | 64.8% | 2.76 |
| AI assistance + employer intent | 416 | 269 | 64.7% | 2.45 |

*Notes:* “Chat users” are respondents who submitted at least one nonempty message to the study-provided chatbot. The use rate is the proportion of respondents in each assignment arm who did so. Mean messages are calculated among chatbot users only. Control respondents did not have access to the study-provided chatbot; the table does not capture possible use of external AI tools.

### Table A.6 (p. 28) — False-positive and false-negative rates across classifier thresholds

Cells found on the page: 24/24 (table_cells).

| Comparison | FPR | FNR | FPR | FNR | FPR | FNR | FPR | FNR |
|---|---|---|---|---|---|---|---|---|
| AI Usage vs Control | 0.047 | 0.190 | 0.035 | 0.231 | 0.026 | 0.259 | 0.000 | 0.595 |
| AI Assistance vs Control | 0.126 | 0.335 | 0.049 | 0.374 | 0.042 | 0.388 | 0.005 | 0.562 |
| AI Agent or AI Assistance vs Control | 0.058 | 0.192 | 0.037 | 0.201 | 0.033 | 0.204 | 0.005 | 0.305 |

*Notes:* Each comparison uses OOF scores from its own best-performing classifier. A response is classified as positive when its score is greater than or equal to the stated threshold. FPR is the number of Baseline Control responses classified as positive divided by the total number of Baseline Control responses. FNR is the number of positive-class responses classified as Control divided by the total number of positive-class responses. The positive class is defined separately for each row as indicated by the comparison label.

### Table A.7 (p. 28) — Summary-only coefficient regressions: AI assistance (AI_only) vs Control (refers to Figure 3)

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

### Table A.8 (p. 29) — Effects of actual AI use on summary-task outcomes: 2SLS CACE estimates (refers to Figure 3)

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
| Excluded-instrument F(HC1) | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 |
| First-stage partial R2 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 |
| Topic FE | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

*Notes:* Each column reports a separate, exactly identified 2SLS regression. Actual AI use equals one when a respondent submitted at least one nonempty message to the provided chatbot. Random assignment to the AI-only treatment is used as an instrument for actual use. Outcomes are standardized within the pooled AI-only and control sample. All specifications include article-topic fixed effects and omit the Coloring topic. HC1 robust standard errors are reported in parentheses. Among the 436 final-analysis respondents assigned AI access, 294 (67.4%) used the chatbot; no control respondent had recorded use. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A.9 (p. 30) — Summary-only coefficient regressions: AI assistance and AI agent vs Baseline Control (refers to Figure A.16)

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

### Table A.10 (p. 38) — Standalone predictive power of indicators across AI-use classifiers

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

*Notes:* Each cell reports performance from a standalone cross-validated logistic-regression classifier estimated with a single indicator at a time. Columns report ROC-AUC, average precision, recall, and F1. AI only compares human AI_only responses to Baseline Control;Any AI compares all human AI-assistance arms (AI_only, AI_low, and AI_long_term) to Baseline Control;AI assistance or Agentcombines humanAI_only responses and all AI agent responses (N = 406) against Baseline Control. Indicators are grouped intoBehavior, AI signature, Evaluation, andCreativity and originality, matching the summary-only benchmark coefficient plot. Baseline Control hasN = 428; positive-class sample sizes areN = 436 for AI only,N = 1290 for Any AI, andN = 842 for AI assistance or Agent.

### Table A.11 (p. 41) — Models used in the experiment, annotation pipeline, and robustness analyses

Cells found on the page: 21/21 (table_cells).

| Model and project role | Exact project identifier | Access and license | Execution | Reported knowledge cutoff | Publisher | Language coverage |
|---|---|---|---|---|---|---|
| Generative models |  |  |  |  |  |  |
| GPT-4o mini
Study assistant, synthetic agent, primary evaluator, and benchmark generator | gpt-4o-mini
Provider API alias | Closed weights; proprietary | Cloud; OpenAI API | October 1, 2023 | OpenAI | Multilingual. OpenAI does not provide an exhaustive language list. |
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

*Notes:* GPT-4o mini was used for the respondent-facing assistant, the synthetic survey agent, the primary LLM-based evaluation measures, and the topic-specific AI benchmark summaries. Qwen, Llama, and Mistral were used only for robustness reannotation and model-specific benchmark generation. The MiniLM encoder It produced 384-dimensional, L2-normalized embeddings and was held fixed across the GPT-4o mini, Qwen, Llama, and Mistral comparisons. Official model documentation:GPT-4o mini; Qwen3 4B Instruct 2507; Llama 3.1 8B Instruct; Mistral 7B Instruct v0.3; and all-MiniLM-L6-v2.

### Figure 1 (p. 7) — Survey-embedded pipeline for measuring AI involvement in open-ended responses.



### Figure 2 (p. 9) — Embedding-based measures of AI proximity and response distinctiveness.

The left panel compares a response to benchmark AI output for the same prompt, yielding AI signature. The right panel compares the same response to the leave-one-out centroid of peer responses, yielding peer originality, defined as one minus cosine similarity. Both measures are computed in a shared semantic space and distinguish AI similarity from peer distinctiveness.

### Figure 3 (p. 14) — Standardized differences in summary-task outcomes between the human AI-only treatment and the human control group.

Points report standardized coefficients from separate models with article-topic fixed effects. Circles show intent-to-treat estimates comparing respondents assigned AI access with the control group. Squares show 2SLS estimates of actual chatbot use, instrumented by randomized assignment. Actual use is defined as submitting at least one nonempty message to the study-provided chatbot. Bars show 95% confidence intervals based on HC1 robust standard errors. Positive coefficients indicate higher values relative to the control group.Behavior includes summary length, production speed, revisionintensity, andcut/pasteactivity. AI signaturecapturessimilaritytoabenchmarkAIsummary. Typos flagindicates whether evaluators identified typos. Creativity and originalityincludes peer originality, creativity, lexical diversity, and n-gram novelty. Full estimates appear in Tables Table A.7 and Table A.8. Additional measures appear in Figure A.22; results for the other AI arms, including low-quality AI, appear in Figure A.21.

| label | value |
|---|---|
| Baseline Control | N=428 |
| ITT: AI assistance | N=436 |
| 2SLS CACE: actual AI use | IV N=864 |

Numbers found on the page: 3/3.

### Figure 4 (p. 16) — Empirical AI-assistance decision threshold and outcome sensitivity.

The positive class contains 436 respondents assigned to theAI_only condition, and the negative class contains 428 Baseline Control respondents. The horizontal axis reports five-fold OOF classifier scores. The left panel displays observed counts in 20 equal-width bins, and the bottom-right panel reports the mean absolute Control-exclusion and AI-assistance contamination by indicator family. Solid lines denote Control-exclusion bias; dotted lines denote AI-assistance contamination bias.

### Figure A.16 (p. 39) — Standardized differences in summary-task outcomes for AI-assisted human responses and AI-agent responses, each relative to the human control group.

The figure reports two benchmark contrasts against the same human control group: the standard AI-assistance treatment versus control, and the AI agent versus control. Points are coefficients from separate topic-adjusted OLS models with article-topic fixed effects; bars show 95% HC1 confidence intervals. Outcomes are standardized within each comparison sample, so coefficients are in standard-deviation units. Positive values indicate higher levels than the control group. Outcome categories match Figure 3. The additional human AI-treatment arms,AI assistance—long-termand AI assistance—low-quality, are excluded here and reported separately in Figure A.21. See Table A.9 for full estimates.

| label | value |
|---|---|
| Baseline Control | N=428 |
| ITT: AI assistance | N=436 |
| 2SLS CACE: actual AI use | IV N=864 |
| AI agent | N=406 |

Numbers found on the page: 4/4.

### Figure A.18 (p. 50) — Empirical AI-assistance decision threshold and outcome sensitivity.

The positive class contains 436 respondents assigned to theAI_only condition, and the negative class contains 428 Baseline Control respondents. The horizontal axis reports five-fold OOF classifier scores. The top-left panel displays observed counts in 20 equal-width bins; the top-right panel displays the AI-assistance share in each bin. The red dashed line marks the lower boundary of the first bin in which at least two-thirds of responses belong to the AI-assistance class. The bottom-left panel reports mean absolute Control-exclusion and AI-assistance contamination bias across 13 standardized outcomes. The bottom-right panel reports the same quantities by indicator family. Solid lines denote Control-exclusion bias; dotted lines denote AI-assistance contamination bias.

### Figure A.19 (p. 51) — Robustness of the empirical threshold to defining the positive class using observed AI use.

The sample contains 294 respondents with observed use of the provided AI and 428 Baseline Control respondents. Scores are five-fold OOF predictions from the best model in the corresponding classifier comparison. The threshold is the lower boundary of the first of 20 equal-width bins whose observed-AI-use share is at least two-thirds. Outcome sensitivity follows Equations (8)–(14). Solid lines denote human-exclusion bias, while dotted lines denote observed-AI-use contamination bias.

### Figure A.20 (p. 52) — Robustness of the empirical threshold to a combined AI-assistance and AI-agent positive class.

The positive class combines 436 humanAI_only responses and 406 valid AI-agent summaries; the negative class contains 428 Baseline Control responses. Scores are five-fold OOF predictions from the best model in the corresponding classifier comparison. The threshold is the lower boundary of the first of 20 equal-width bins whose positive-class share is at least two-thirds. Contamination in this figure refers to retained members of the combined positive class. Solid lines denote Control-exclusion bias, while dotted lines denote combined-positive-class contamination bias.

### Figure A.21 (p. 56) — Extended benchmark coefficients for human AI-treatment arms relative to baseline control.

The figure reports standardized coefficients from separate topic-adjusted OLS regressions estimated on the original human dataset, with the same baseline control group used as the reference category in each comparison. The three series correspond to AI_only (n = 436), AI_low (n = 438), and AI_long_term (n = 416), each compared against baseline control (n = 428 ). Outcomes are grouped into the same extended categories as in the main coefficient plot: Behavior, Text alignment, AI signature, Evaluation, andCreativity and originality. The extended specification includesSeconds per word in Behavior,Similarity to articlein Text alignment, andClarity / coherenceand Accuracyin Evaluation. Whiskers denote 95% confidence intervals. Positive values indicate higher levels of the measure relative to baseline control.

| label | value |
|---|---|
| Baseline Control | N=428 |
| AI only | N=436 |
| AI low quality | N=438 |
| AI assistance + employer intent | N=416 |

Numbers found on the page: 4/4.

### Figure A.22 (p. 57) — Extended standardized differences in summary-task outcomes between the human AI-only treatment and the human control group.

This figure uses the same sample and specification as Figure 3: each coefficient comes from a separate topic-adjusted OLS regression with article-topic fixed effects, estimated on humanAI assisted observations and control observations. Dependent variables are standardized, so coefficients are directly comparable across rows. Positive coefficients indicate that the AI-only group scores higher than the control group on the relevant outcome; negative coefficients indicate lower values. Relative to Figure 3, this extended specification adds aText alignment category, where Similarity to article measures how closely the submitted summary tracks the source article, and expands theEvaluation category to includeClarity / coherenceand Accuracy, where higher values indicate better evaluator assessments. As in Figure 3, theBehavior outcomes capture effort, speed, and copy/paste activity; theAI signature outcome captures similarity to an AI baseline;Typos flag is a binary indicator for whether typos were flagged; and theCreativity and originalityoutcomes capture originality, creativity, lexical diversity, and novelty.

| label | value |
|---|---|
| Baseline Control | N=428 |
| AI assistance | N=436 |

Numbers found on the page: 2/2.

### Figure A.23 (p. 57) — Comprehension accuracy across AI conditions relative to human control.

Each point compares one AI condition with the shared human control baseline in a separate linear probability model with article-topic fixed effects. Horizontal bars show 95% HC1 confidence intervals. Coefficients are reported in percentage points, so positive values indicate higher probability of answering the comprehension question correctly than in the human control group and negative values indicate lower probability. The four contrasts areAI_only, AI_low, AI_long_term, and the AI-agent benchmark. The human control baseline containsN = 428 observations and an 87.6% correct-comprehension rate.

| label | value |
|---|---|
| AI only | N=436 |
| AI low quality | N=438 |
| AI assistance + employer intent | N=416 |
| AI agent | N=406 |
| Human control baseline | N=428, correct=87.6% |

Numbers found on the page: 5/5.

### Figure A.24 (p. 58) — Top classifier combinations: AI assistance or AI agent vs. Baseline Control

The figure reports out-of-sample classifier performance for distinguishing the combined AI group from the human baseline control group. The positive class includes the standard human AI-assistance condition and all AI-agent responses; the comparison group is the human control condition. Columns show model classes, and rows show feature-family combinations. The four panels report ROC-AUC, average precision, recall, and F1. Feature families includeBehavior, AI signature, Evaluation, Creativity and originality, andSummary embedding. Rows are ordered by the highest ROC-AUC achieved by any model. The two additional human AI-treatment arms,AI assistance—long-termand AI assistance—low-quality, are excluded from this benchmark comparison and are analyzed separately in the appendix. Figure A.22 presents additional measures, and Figure A.21 reports results for other AI arms, including the low-quality AI condition. The full regression table appears in Table A.7.

### Figure A.25 (p. 59) — Classifier performance for actual AI usage versus Control

This figure classifies actual AI users versus respondents in the Control group; it does not classify randomized assignment to AI assistance. Actual AI usage equals one when anAI_only respondent submitted at least one nonempty user message to the provided chatbot, using the same usage measure as the primary 2SLS analysis. The classifier-ready sample contains 294 actual AI users and 428 Control respondents. Respondents assigned toAI_only who did not submit a message and respondents in other treatment arms are excluded. Rows represent all 63 nonempty combinations of the six feature families. Columns compare logistic regression, random forest, and a PyTorch multilayer perceptron. Cells report out-of-fold ROC-AUC, average precision, recall, and F1 scores from stratified cross-validation.

### Figure A.26 (p. 60) — AI-only assistance versus baseline control: classifier performance across feature-family combinations.

Thefigurereportsout-of-sampleclassifierperformancefordistinguishinghumanresponseswrittenwithAIassistance (AI_only) from baseline human control responses. The analysis sample containsN = 864 observations (n = 436 AI-only, n = 428 control). Columns correspond to logistic regression, random forest, and PyTorch MLP models. Rows correspond to all possible combinations of the feature familiesBehavior, Text alignment, AI signature, Evaluation, Creativity and originality, and Summary embedding. The four panels report ROC-AUC, average precision, recall, and F1. Rows are ordered by the highest ROC-AUC achieved by any model for that feature-family combination. TheSummary embedding family is based on a 384-dimensional sentence-transformer representation of the written summary (all-MiniLM-L6-v2). In this comparison, the strongest-performing bundle combinesBehavior and Summary embedding.

### Figure A.27 (p. 61) — Any AI assistance versus baseline control: classifier performance across feature-family combinations.

The figure reports out-of-sample classifier performance for distinguishing any AI-assisted human response (including those receiving low quality AI) from baseline human control responses. The analysis sample containsN = 1 , 718 observations (n = 1290 Any-AI, n = 428 control). Columns correspond to logistic regression, random forest, and PyTorch MLP models. Rows correspond to all possible combinations of the feature familiesBehavior, Text alignment, AI signature, Evaluation, Creativity and originality, and Summary embedding. The four panels report ROC-AUC, average precision, recall, and F1. Rows are ordered by the highest ROC-AUC achieved by any model for that feature-family combination. The Summary embedding family is based on a 384-dimensional sentence-transformer representation of the written summary (all-MiniLM-L6-v2). In this broader comparison, the best-performing bundle combinesBehavior, Text alignment, and Evaluation, while addingSummary embeddingdoes not improve the top-performing specification.

### Figure A.28 (p. 62) — Classifier performance across feature-family combinations: AI assistance or AI agent vs. Baseline Control

The positive class combines human AI assistance responses and the 406 with valid summary AI agent responses; the comparison group is Baseline Control. The four panels report cross-validated ROC-AUC, average precision, recall, and F1. Rows show feature-family combinations, and columns show the classifier used (logistic regression, random forest, and PyTorch MLP). Feature families areBehavior, AI signature, Evaluation, Creativity and originality, and Summary embedding. The summary embedding family is based on 384-dimensional summary-text embeddings from sentence-transformers/all-MiniLM-L6-v2. Larger values indicate better classifier performance. Sample sizes areN = 428 for Baseline Control andN = 842 for the combined AI group.

### Figure A.29 (p. 64) — AI agent versus human collected survey responses (sensitivity analysis excluding behavior features): classifier performance across feature-family combinations.

The figure reports out-of-sample classifier performance for distinguishing AI agent responses from the pooled human-collected survey sample after removing the fullBehavior family. The human comparison group combines baseline control and all human AI-assistance arms. The analysis sample contains N = 2124 observations (n = 406 AI agent, n = 1, 718 human-collected survey). Columns correspond to logistic regression, random forest, and PyTorch MLP models. Rows correspond to all possible combinations of the remaining feature families:AI signature, Evaluation, Creativity and originality, and Summary embedding. The Behavior family is excluded entirely, so the models do not use timing, click, keystroke, or edit-telemetry variables. The four panels report ROC-AUC, average precision, recall, and F1. Rows are ordered by the highest ROC-AUC achieved by any model for that feature-family combination. TheSummary embedding family is based on a 384-dimensional sentence-transformer representation of the written summary (all-MiniLM-L6-v2). In this sensitivity analysis, the first-ranked top-performing specification combinesEvaluation, Creativity and originality, and Summary embedding with logistic regression, and multiple non-behavior feature bundles achieve near-perfect or perfect separation.

### Figure A.30 (p. 67) — Robustness of annotation-dependent estimates across GPT-4o mini and three open-weight language models

The panels use annotations and seven topic-specific AI benchmark summaries generated with gpt-4o-mini (upper left), mlx-community/Qwen3-4B-Instruct-2507-4bit (upper right), mlx-community/Llama-3.1-8B-Instruct-4bit (lower left), and mlx-community/Mistral-7B-Instruct-v0.3-4bit (lower right). Each panel reports similarity to the model-specific AI benchmark, a typo flag, clarity/coherence, and accuracy. Benchmark similarity is computed in every panel using the same pinnedsentence-transformers/all-MiniLM-L6-v2 encoder and cosine-similarity procedure. Orange circles report ITT effects of randomized AI assistance, red squares report 2SLS CACE estimates of actual AI use instrumented by randomized assignment, and blue triangles compare valid AI-agent summaries with human Control summaries. Points report standardized coefficients; thick inner and thin outer horizontal lines report 90% and 95% confidence intervals, respectively, based on HC1 robust standard errors. All models include article-topic fixed effects and share a common horizontal scale. Outcomes are standardized within the relevant estimation sample. The ITT and CACE estimates use 428 Control and 436 AI-assistance respondents (N = 864 ), of whom 294 used the provided AI. The AI-agent estimates compare the same 428 Control respondents with 406 valid AI-agent summaries (N = 834). A CACE interpretation requires the standard instrumental-variable assumptions.

| label | value |
|---|---|
| Baseline Control | N=428 |
| ITT: AI assistance | N=436 |
| 2SLS CACE: actual AI use | IV N=864 |
| AI agent | N=406 |

Numbers found on the page: 4/4.

### Figure A.31 (p. 69) — Four-model composite estimates for annotation-dependent outcomes

Orange circles report assignment effects comparing respondents offered AI assistance with the Baseline Control group. Red squares report 2SLS CACE estimates, instrumenting actual use of the provided AI assistant with randomized assignment. Blue triangles compare valid AI-agent responses with the Baseline Control group. The human ITT and CACE models use N = 864 respondents (436 assigned AI assistance, including 294 users, and 428 controls); the AI-agent comparison uses N = 834 observations (406 valid AI agents and 428 controls). The typo measure is the mean of the GPT-4o mini, Qwen3, Llama 3.1, and Mistral indicators; clarity/coherence and accuracy are averages of the four models’ raw ratings. AI-benchmark similarity is the cosine similarity between each response embedding and the normalized, topic-specific centroid of the four model-generated benchmark embeddings. Outcomes are standardized within the relevant comparison sample. All models include article-topic fixed effects and use HC1 robust standard errors. Thick inner bars show 90% confidence intervals; thin outer bars show 95% confidence intervals. A CACE interpretation requires the standard instrumental-variable assumptions.

| label | value |
|---|---|
| Baseline Control | N=428 |
| ITT: AI assistance | N=436 |
| 2SLS CACE: actual AI use | IV N=864 |
| AI agent | N=406 |

Numbers found on the page: 4/4.

### Figure A.32 (p. 69) — Classification performance across LLM measurement branches

The classification outcome is assignment to standard AI assistance rather than the control condition. The sample contains 436 AI-assistance and 428 control respondents (N = 864 ). Rows represent the 31 nonempty combinations of five feature families, while columns represent the GPT-4o mini, Qwen3-4B, Llama 3.1-8B, Mistral 7B, and four-model composite measurement branches (affecting the LLM-dependent measures). Every cell reports out-of-fold performance from the same five-fold cross-validation assignments using class-balanced L2 logistic regression, fold-specific median imputation, and standardization. Recall and F1 use a classification threshold of 0.5. Each panel’s color scale ranges from 0.5 to 1.

### Figure A.33 (p. 70) — Five-branch classifier performance for actual AI usage versus Control

This figure classifies actual AI users versus respondents in the Control group; it does not classify assignment to AI assistance. Actual AI usage equals one when anAI_only respondent submitted at least one nonempty user message to the provided chatbot, using the same usage measure as the primary 2SLS analysis. The sample contains 294 actual AI users (at least one message) and 428 Control respondents. Respondents assigned toAI_only who did not submit a message, respondents in other treatment arms, and synthetic-agent observations are excluded. Columns report results for the GPT-4o mini, Qwen3-4B, Llama 3.1-8B, Mistral 7B, and four-model-composite measurement branches. Every cell uses the same class-balanced, L2-penalized logistic classifier and five-fold cross-validation.

### Figure A.34 (p. 71) — CACE and AI-agent benchmark estimates: GPT versus Qwen

The figure reports standardized coefficients for the intention-to-treat effect of AI assistance, the 2SLS complier average causal effect of actual AI use, and descriptive comparisons of valid GPT- and Qwen-agent responses with the human Control group. All models include article-topic fixed effects and HC1 standard errors. Thick intervals denote 90% confidence intervals and thin extensions denote 95% confidence intervals. The Qwen sample excludes 57 records containing only the model identifier.

| label | value |
|---|---|
| Baseline Control | N=428 |
| ITT: AI assistance | N=436 |
| 2SLS CACE: actual AI use | IV N=864 |
| GPT AI agent | N=406 |
| Qwen AI agent | N=553 |

Numbers found on the page: 5/5.

### Figure A.35 (p. 72) — Effects of AI assistance by prior AI familiarity

High prior familiarity includes respondents who reported using AI tools often or a lot; low prior familiarity includes respondents who had tried them only once or twice or had never used them. Full-opacity estimates correspond to high familiarity, while transparent estimates correspond to low familiarity. Orange circles report intent-to-treat effects of assignment to AI assistance, and red squares report 2SLS complier-average causal effects of actual logged AI use. Thick inner intervals are 90% confidence intervals, and thin outer intervals are 95% confidence intervals. Outcomes are standardized using the pooled AI-assistance-versus-Control sample. All models include familiarity-specific article-topic fixed effects and use HC1 robust standard errors.

| label | value |
|---|---|
| High familiarity | N=588 |
| Low familiarity | N=276 |

Numbers found on the page: 2/2.

### Numbers stated in the text

- p. 2 ✓ “Roughly one-third of crowdworkers report using LLMs to answer open-endedsurveyitems(Zhang, Xu, andAlvero2025); estimatesfromfieldedsurveysplacethe prevalence of likely AI assistance between 4.4% and 45% (Westwood and Frederick 2026; Panizza, Kyrychenko, and Roozenbeek 2026), while autonomous AI agents increasingly pass standard survey-quality checks (Westwood 2025).” — Prevalence of AI assistance in surveys.
- p. 8 ✓ “We reconstruct the annotation-dependent measures using three locally run open-weight models—Qwen3 4B Instruct, Llama 3.1 8B Instruct, and Mistral 7B Instruct v0.3—as well as a composite combining all four models.” — Models used for robustness checks
- p. 8 ✓ “We encode each respondent’s text using the sentence-transformer model sentence-transformers/all-MiniLM-L6-v2, which produces a 384-dimensional embedding.” — Embedding dimension
- p. 12 ✓ “We also randomized the topic of the article to be summarized, assigning each respondent to one of seven short texts.” — Number of assigned topics.
- p. 12 ✓ “Because those conditions served different substantive purposes, we focus here on the cleanest comparison within the final analysis sample: respondents assigned to the blocked-AI control condition (n=428) and respondents assigned to the standard AI-access condition (n=436).” — Sample size of control and standard AI-access conditions.
- p. 12 ✓ “Appendix A.6 reports results for the full sample (n=1,718), controlling for the additional treatment arms, and shows that the main patterns are unchanged in both direction and magnitude.” — Full sample size.
- p. 13 ✓ “the 436 respondents assigned to standard AI access, 294, or 67.4%, submitted at least one nonempty message to the assistant” — AI access usage compliance rate.
- p. 12 ✓ “Take-up was higher among respondents with high prior AI familiarity than among those with low familiarity (73.9% versus 52.6%).” — Chatbot take-up rates by prior AI familiarity.
- p. 12 ✓ “For example, AI assistance reduces the keystrokes-per-character ratio by 1.040, a drop more than twice the control-group level.” — Effect of AI assistance on keystrokes-per-character ratio.
- p. 14 ✓ “In the primary comparison between respondents assigned standard AI access and respondents assigned to the Baseline Control condition, the best-performing classifier achieved an out-of-fold ROC-AUC of 0.822 (Appendix A.26).” — Classifier ROC-AUC for standard AI access vs Control.
- p. 14 ✓ “Performance was higher when the positive class was restricted to respondents with logged AI use (ROC-AUC = 0.918); that comparison conditions on post-assignment take-up and excludes assigned nonusers.” — Classifier ROC-AUC for logged AI users.
- p. 14 ✗ “We divide the out-of-fold predicted probabilities into 20 equal-width bins and select the lower boundary of the first nonempty bin in which at least two-thirds of respondents were assigned to AI access.” — Number of probability bins.
- p. 15 ✓ “Applying this rule to the primary comparison between AI Access and Baseline Control yields a threshold of 0.55.” — Probability threshold for primary comparison.
- p. 15 ✓ “The corresponding threshold is 0.45 when observed AI use defines the positive class and 0.60 when AI-access and agent responses are combined.” — Probability threshold for alternative positive classes.
- p. 26 ✓ “We recruited 2,099 respondents. Of these, 99 respondents did not proceed to random assignment: 42 failed the initial attention screener and 57 exited before completing it.” — Participant recruitment and initial attrition.
- p. 26 ✓ “The remaining 2,000 participants were randomly assigned to experimental conditions.” — Number of participants randomized.
- p. 26 ✓ “Among assigned respondents, 233 exited without submitting a written response. An additional 49 submitted a written response but exited before final survey completion.” — Participant attrition after randomization.
- p. 26 ✓ “The resulting analysis sample therefore contains respondents who completed the writing task and submitted the survey (N = 1,718).” — Final analysis sample size.
- p. 26 ✓ “The main analysis focuses on the comparison between the control group (n = 428) and the standard AI-access condition (n = 436), yielding an analysis sample ofN = 864.” — Analysis sample size for main comparison.
- p. 26 ✓ “Two additional treatment arms were included for a separate preregistered study: a long-term automation framing condition (n = 416) and a low-quality AI condition (n = 438).” — Sample sizes for additional treatment arms.
- p. 26 ✓ “Task submission was 87.2% in the control group and 90.4% in the standard AI-assistance group. Final completion rates were 85.8% and 87.2%, respectively.” — Task submission and completion rates by group.
- p. 26 ✓ “The complete three-stage distribution—no written response, text submitted but final survey incomplete, and final survey completed—does not differ significantly across the four experimental arms (χ2(6) = 9.99, p = .125).” — Chi-squared test for differential attrition across arms.
- p. 27 ✓ “The four-arm test for submission of a written response is marginal at the 10% level but does not reach the conventional 5% threshold (χ2(3) = 6 .45, p = .092).” — Chi-squared test for submission of written response.
- p. 27 ✓ “The corresponding test for final survey completion is also not statistically significant (χ2(3) = 4 .68, p = .197).” — Chi-squared test for final survey completion.
- p. 27 ✓ “As shown in Table A.2, standard AI assistance increased the estimated probability of submitting text by 3.2 percentage points relative to Control.” — Effect of AI assistance on probability of submitting text.
- p. 27 ✓ “However, the 95% confidence interval includes zero ([−0.7, 7.1] percentage points), and the pairwise Fisher exact test is not statistically significant (p = .110).” — Confidence interval and p-value for text submission probability difference.
- p. 27 ✓ “The estimated difference in final completion is 1.4 percentage points (95% CI = [ −2.8, 5.7]; p = .519).” — Difference in final completion probability.
- p. 27 ✓ “Among respondents who submitted text, the AI-assistance group was 1.9 percentage points less likely to complete the remaining survey, but this conditional difference also does not reach the 5% threshold (p = .090).” — Difference in survey completion conditional on submitting text.
- p. 28 ✓ “The smallest unadjusted interaction p-value concerns gender and task submission (p = .088), but it becomesp = .530 after Holm adjustment.” — Interaction p-value for gender and task submission.
- p. 28 ✓ “As shown in Table A.5, 294 of the 436 final-analysis respondents in the standard AI-assistance condition used the chatbot, corresponding to a compliance rate of 67.4%.” — Chatbot usage rate in standard AI-assistance condition.
- p. 28 ✓ “Take-up was similar in the low-quality and employer-intent conditions, at 64.8% and 64.7%, respectively.” — Chatbot usage rates in additional conditions.
- p. 28 ✓ “Among users, respondents submitted approximately 2.4–2.8 messages on average. No use of the study-provided chatbot was recorded in the control group.” — Average messages submitted by chatbot users.
- p. 29 ✓ “Your task is to write a clear and concise summary of approximately 150 words.” — Target length for the summary task.
- p. 29 ✓ “Participants were instructed to write a headline that accurately reflected the main idea, was easy to understand, caught the reader’s attention, and contained no more than 15 words.” — Maximum word count for the headline.
- p. 29 ✓ “They could then request up to three rounds of revisions by typing additional instructions, with the model returning an updated version after each round.” — Maximum number of revision rounds allowed.
- p. 30 ✓ “With recent advances in scent technology, over 350 scents are now available. Businesses can scent their stores for” — Scent availability and cost.
- p. 38 ✓ “In total, the agent export contains 543 records: 406 have valid generated summaries and enter the agent analyses, while 137 identifier-only records are retained for provenance but excluded from estimation.” — AI agent export record counts.
- p. 38 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline and to the human AI-assistance group.” — Comparison size for AI-agent responses.
- p. 40 ✓ “In the configuration used for the audit, the answer model was gpt-4o-mini, temperature was set to 0.5, the browser ran headless by default, the timeout was 15,000 milliseconds, and the agent retained up to four prior pages of textual context when answering later items.” — Configuration parameters for the AI agent.
- p. 48 ✓ “The comparison contains 436 AI-assistance responses and 428 Baseline Control responses (N = 864).” — Sample sizes for the primary classifier comparison.
- p. 48 ✓ “The winning specification is a random forest combining behavior, AI-signature, and creativity/originality features, with an OOF ROC–AUC of 0.822.” — Performance of the best classifier specification.
- p. 48 ✓ “We divide the unit interval intoK = 20 equal-width bins.” — Number of bins for probability scores.
- p. 48 ✓ “Applying this cutoff excludes 273 of the 436 AI-assistance responses and incorrectly excludes 21 of the 428 Baseline Control respondents.” — Number of responses excluded by the 0.55 cutoff.
- p. 49 ✓ “and163AI-assistanceresponses. Thecorrespondingfalse-positiveandfalse-negativerates are FPR = 21 428 = 0.049, (6) FNR = 163 436 = 0.374” — Retained responses and error rates at 0.55 cutoff.
- p. 50 ✓ “At the selected cutoff of 0.55, the mean absolute Control-exclusion bias is 0.016 standard deviations and the mean absolute AI-assistance contamination bias is also 0.016 standard deviations.” — Mean absolute bias at the 0.55 cutoff.
- p. 50 ✓ “At t = 0.55, theControl-exclusionMABsare0.030forbehavior, 0.002forAIsignature, 0.012 for evaluation, and 0.003 for creativity/originality.” — Control-exclusion MABs by category at cutoff 0.55.
- p. 50 ✓ “The corresponding AI-assistance contamination MABs are 0.004, 0.032, 0.021, and 0.026 standard deviations, respectively.” — AI-assistance contamination MABs by category at cutoff 0.55.
- p. 51 ✓ “The comparison contains 294 observed AI users and 428 Baseline Control respondents (N = 722).” — Sample size for observed AI users vs Control.
- p. 51 ✓ “The winning specification is a random forest combining behavior, AI-signature, evaluation, creativity/originality, and summary-embedding features, with an OOF ROC–AUC of 0.918.” — Best classifier performance for observed AI users.
- p. 51 ✓ “At this cutoff, the mean absolute human-exclusion bias is 0.019 standard deviations and the mean absolute observed-AI-use contamination bias is 0.016 standard deviations.” — Bias estimates at the 0.45 threshold for observed AI use.
- p. 51 ✓ “The positive class combines 436 respondents assigned to the humanAI_only condition and 406 valid AI-agent summaries; the negative class contains the same 428 Baseline Control respondents (N = 1,270).” — Sample sizes for combined AI assistance and agent comparison.
- p. 51 ✓ “The winning specification is a random forest using behavior, evaluation, and creativity/originality features, with an OOF ROC–AUC of 0.912.” — Best classifier performance for combined AI classes.
- p. 52 ✓ “At this cutoff, the overall mean absolute Control-exclusion bias is 0.015 standard deviations, and the mean absolute combined-positive-class contamination bias is 0.021 standard deviations.” — Bias estimates at the 0.60 threshold for combined AI classes.
- p. 52 ✓ “For the primary AI Assistance versus Baseline Control classifier, increasing the threshold from 0.45 to 0.55 substantially reduces the FPR from 12.6% to 4.9%, while increasing the FNR more modestly from 33.5% to 37.4%.” — Trade-off in error rates across classifier thresholds.
- p. 52 ✓ “Raising the threshold further to0.60 produces only a small additional reduction in the FPR, to 4.2%, while increasing the FNR to38.8%.” — Error rates at a 0.60 classifier threshold.
- p. 52 ✓ “At the conservative threshold of0.90, the FPR falls to0.5%, but the classifier fails to identify56.2% of AI-assisted responses.” — Error rates at a 0.90 classifier threshold.
- p. 65 ✓ “The analysis-ready data include 1,718 completed human responses and 406 AI-agent records containing valid generated summaries.” — Valid data records for analysis.
- p. 65 ✓ “The remaining 137 agent records contain only a model identifier and are excluded from every summary-dependent measure and regression.” — Excluded AI-agent records.
- p. 68 ✓ “Across the four models, the estimated CACE ranges from 0.230 to 0.568 standard deviations for similarity to the AI benchmark, from 0.588 to 1.018 for clarity/coherence, and from 0.592 to 0.972 for accuracy.” — Range of CACE estimates across four models.
- p. 68 ✓ “The typo CACE is negative under every evaluator, ranging from −0.765 to −0.172.” — Range of typo CACE estimates.
- p. 68 ✓ “The outcome distinguishes respondents assigned to standard AI assistance from those assigned to the control condition (N = 864; 436 AI-assistance and 428 control respondents); synthetic AI-agent observations are excluded.” — Sample sizes for standard AI assistance vs control classifier.
- p. 68 ✓ “Behavior combined with creativity and originality produces an ROC-AUC of 0.806 and average precision of 0.853 in every branch.” — Performance of behavior combined with creativity and originality.
- p. 68 ✓ “Adding the model-specific AI-signature measure changes ROC-AUC only modestly, from 0.803 to 0.809.” — Effect of adding AI-signature on ROC-AUC.
- p. 71 ✓ “During data collection, 57 Qwen records contained only the model identifier— Qwen3-4B-Instruct-2507-4bit (local MLX)—rather than an article summary.” — Number of Qwen records excluded for missing summaries.
- p. 71 ✓ “This leaves 553 substantive Qwen-agent responses, compared with 406 valid GPT-agent responses.” — Valid Qwen vs GPT agent responses.
- p. 72 ✓ “We classify respondents who reported using these tools “often” or “a lot” as having high prior AI familiarity (N = 588).” — Number of respondents with high prior AI familiarity.
- p. 72 ✓ “Respondents who had used them only once or twice, or never, are classified as having low prior familiarity (N = 276).” — Number of respondents with low prior AI familiarity.
- p. 72 ✓ “Among respondents assigned to AI assistance, 224 of 303 high-familiarity respondents used the chat at least once (73.9%), compared with 70 of 133 low-familiarity respondents (52.6%).” — Chatbot usage rate by prior AI familiarity.
- p. 72 ✓ “The topic-adjusted first stage was 0.747 among high-familiarity respondents (HC1 SE= 0.025, F = 894.6) and 0.532 among low-familiarity respondents (HC1 SE = 0.044, F = 146.7).” — First-stage regression results by prior AI familiarity.
- p. 72 ✓ “The difference between these first stages was 0.214 (HC1 SE = 0.050, p < . 001).” — Difference in first stages by prior AI familiarity.
- p. 73 ✓ “In the high-familiarity sample (N = 588), assignment to AI assistance increased similarity to the AI benchmark by 0.492 standard deviations, while the corresponding CACE estimate was 0.659 standard deviations.” — Effects on AI benchmark similarity for high-familiarity respondents.
- p. 73 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125 and 0.236 standard deviations.” — Effects on AI benchmark similarity for low-familiarity respondents.

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C1 on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_A2 | main | Table A.2, col Difference, row Submitted written response | Difference in proportions | 499 | 87.2 |  | 500 | 90.4 |  |  | +3.2 pp | 3.2 | mean_difference | percentage points |  | [-0.7, 7.1] | 0.11 | .110 |  |  | p. 27 ✓ “Submitted written response \| 87.2% \| 90.4% \| +3.2 pp \| [-0.7, 7.1] \| χ2(3) = 6.45 \| .092 \| .110” | p. 27 ✓ “As shown in Table A.2, standard AI assistance increased the estimated probability of submitting text by 3.2 percentage points relative to Control.” |

*Why est_E1_A2 is the main estimate:* Primary estimate of the effect of standard AI assistance on task submission, as reported in the main attrition check.

### E2 — In T1, T1 versus C1 on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_A2 | main | Table A.2, col Difference, row Final survey completion | Difference in proportions | 499 | 85.8 |  | 500 | 87.2 |  |  | +1.4 pp | 1.4 | mean_difference | percentage points |  | [-2.8, 5.7] | 0.519 | .519 |  |  | p. 27 ✓ “Final survey completion \| 85.8% \| 87.2% \| +1.4 pp \| [-2.8, 5.7] \| χ2(3) = 4.68 \| .197 \| .519” | p. 27 ✓ “The estimated difference in final completion is 1.4 percentage points (95% CI = [ −2.8, 5.7]; p = .519).” |

*Why est_E2_A2 is the main estimate:* Primary estimate for final survey completion attrition check.

### E3 — In T1, T1 versus C1 on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_A2 | main | Table A.2, col Difference, row Final completion among text submitters | Difference in proportions conditional on submission | 435 | 98.4 |  | 452 | 96.5 |  |  | -1.9 pp | -1.9 | mean_difference | percentage points |  | [-4.0, 0.1] | 0.09 | .090 |  |  | p. 27 ✓ “Final completion among text submitters \| 98.4% \| 96.5% \| -1.9 pp \| [-4.0, 0.1] \| χ2(3) = 3.56 \| .313 \| .090” | p. 27 ✓ “Among respondents who submitted text, the AI-assistance group was 1.9 percentage points less likely to complete the remaining survey, but this conditional difference also does not reach the 5% threshold (p = .090).” |

*Why est_E3_A2 is the main estimate:* Primary estimate for conditional survey completion attrition check.

### E4 — In T1, T2 versus C1 on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_A3 | main | Table A.3, col Retention difference, row AI assistance (low quality) - Control | Difference in proportions |  |  |  |  |  |  |  | +2.6 pp | 2.6 | mean_difference | percentage points |  | [-1.3, 6.6] | 0.199 | .199 |  |  | p. 27 ✓ “Submitted written response \| AI assistance (low quality) - Control \| +2.6 pp \| [-1.3, 6.6] \| .199 \| .397” |  |

*Why est_E4_A3 is the main estimate:* Main estimate of retention difference for the low-quality AI arm.

### E5 — In T1, T2 versus C1 on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_A3 | main | Table A.3, col Retention difference, row AI assistance (low quality) - Control | Difference in proportions |  |  |  |  |  |  |  | +1.7 pp | 1.7 | mean_difference | percentage points |  | [-2.6, 5.9] | 0.459 | .459 |  |  | p. 27 ✓ “Final survey completion \| AI assistance (low quality) - Control \| +1.7 pp \| [-2.6, 5.9] \| .459 \| .918” |  |

*Why est_E5_A3 is the main estimate:* Main estimate of final completion difference for the low-quality AI arm.

### E6 — In T1, T2 versus C1 on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_A3 | main | Table A.3, col Retention difference, row AI assistance (low quality) - Control | Difference in proportions conditional on submission |  |  |  |  |  |  |  | -1.1 pp | -1.1 | mean_difference | percentage points |  | [-3.0, 0.8] | 0.355 | .355 |  |  | p. 27 ✓ “Final completion among text submitters \| AI assistance (low quality) - Control \| -1.1 pp \| [-3.0, 0.8] \| .355 \| .355” |  |

*Why est_E6_A3 is the main estimate:* Main estimate of conditional final completion difference for the low-quality AI arm.

### E7 — In T1, T3 versus C1 on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_A3 | main | Table A.3, col Retention difference, row AI assistance + employer intent - Control | Difference in proportions |  |  |  |  |  |  |  | -1.2 pp | -1.2 | mean_difference | percentage points |  | [-5.4, 3.1] | 0.643 | .643 |  |  | p. 27 ✓ “Submitted written response \| AI assistance + employer intent - Control \| -1.2 pp \| [-5.4, 3.1] \| .643 \| .643” |  |

*Why est_E7_A3 is the main estimate:* Main estimate of retention difference for the employer intent arm.

### E8 — In T1, T3 versus C1 on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_A3 | main | Table A.3, col Retention difference, row AI assistance + employer intent - Control | Difference in proportions |  |  |  |  |  |  |  | -2.6 pp | -2.6 | mean_difference | percentage points |  | [-7.1, 1.9] | 0.294 | .294 |  |  | p. 27 ✓ “Final survey completion \| AI assistance + employer intent - Control \| -2.6 pp \| [-7.1, 1.9] \| .294 \| .883” |  |

*Why est_E8_A3 is the main estimate:* Main estimate of final completion difference for the employer intent arm.

### E9 — In T1, T3 versus C1 on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_A3 | main | Table A.3, col Retention difference, row AI assistance + employer intent - Control | Difference in proportions conditional on submission |  |  |  |  |  |  |  | -1.6 pp | -1.6 | mean_difference | percentage points |  | [-3.7, 0.4] | 0.127 | .127 |  |  | p. 27 ✓ “Final completion among text submitters \| AI assistance + employer intent - Control \| -1.6 pp \| [-3.7, 0.4] \| .127 \| .271” |  |

*Why est_E9_A3 is the main estimate:* Main estimate of conditional final completion difference for the employer intent arm.

### E10 — In T1, T1 versus C1 on O1, for Female vs Non-Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_A4 | main | Table A.4, col Heterogeneity p, row Female | Linear probability model interaction |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.088 | .088 |  |  | p. 28 ✓ “Submitted written response \| Female \| 88.4% \| 88.6% \| +0.2 pp \| [-5.1, 5.5] \| .088 \| .530” | p. 28 ✓ “The smallest unadjusted interaction p-value concerns gender and task submission (p = .088)” |

*Why est_E10_A4 is the main estimate:* Main estimate of heterogeneity across gender.

### E11 — In T1, T1 versus C1 on O1, for Age 46 or older vs Under 46

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_A4 | main | Table A.4, col Heterogeneity p, row Age 46 or older | Linear probability model interaction |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.267 | .267 |  |  | p. 28 ✓ “Submitted written response \| Age 46 or older \| 85.4% \| 91.2% \| +5.8 pp \| [-0.3, 11.9] \| .267 \| 1.000” |  |

*Why est_E11_A4 is the main estimate:* Main estimate of heterogeneity across age.

### E12 — In T1, T1 versus C1 on O1, for No bachelor's degree vs Bachelor's degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_A4 | main | Table A.4, col Heterogeneity p, row No bachelor’s degree | Linear probability model interaction |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.771 | .771 |  |  | p. 28 ✓ “Submitted written response \| No bachelor’s degree \| 85.5% \| 88.2% \| +2.7 pp \| [-3.7, 9.1] \| .771 \| 1.000” |  |

*Why est_E12_A4 is the main estimate:* Main estimate of heterogeneity across education.

### E13 — In T1, T1 versus C1 on O1, for Non-White vs White

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_A4 | main | Table A.4, col Heterogeneity p, row Non-White | Linear probability model interaction |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.802 | .802 |  |  | p. 28 ✓ “Submitted written response \| Non-White \| 88.1% \| 90.6% \| +2.6 pp \| [-4.0, 9.2] \| .802 \| 1.000” |  |

*Why est_E13_A4 is the main estimate:* Main estimate of heterogeneity across race.

### E14 — In T1, T1 versus C1 on O1, for Hispanic/Latino vs Non-Hispanic/Latino

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_A4 | main | Table A.4, col Heterogeneity p, row Hispanic/Latino | Linear probability model interaction |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.92 | .920 |  |  | p. 28 ✓ “Submitted written response \| Hispanic/Latino \| 93.5% \| 97.3% \| +3.8 pp \| [-5.0, 12.7] \| .920 \| 1.000” |  |

*Why est_E14_A4 is the main estimate:* Main estimate of heterogeneity across ethnicity.

### E15 — In T1, T1 versus C1 on O1, for Not currently working vs Currently working

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_A4 | main | Table A.4, col Heterogeneity p, row Not currently working | Linear probability model interaction |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.427 | .427 |  |  | p. 28 ✓ “Submitted written response \| Not currently working \| 87.8% \| 88.3% \| +0.5 pp \| [-7.3, 8.3] \| .427 \| 1.000” |  |

*Why est_E15_A4 is the main estimate:* Main estimate of heterogeneity across employment.

### E16 — In T1, T1 versus C1 on O2, for Female vs Non-Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_A4 | main | Table A.4, col Heterogeneity p, row Female | Linear probability model interaction |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.172 | .172 |  |  | p. 28 ✓ “Final survey completion \| Female \| 86.5% \| 85.4% \| -1.2 pp \| [-7.0, 4.6] \| .172 \| 1.000” |  |

*Why est_E16_A4 is the main estimate:* Main estimate of heterogeneity across gender on completion.

### E17 — In T1, T1 versus C1 on O2, for Age 46 or older vs Under 46

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_A4 | main | Table A.4, col Heterogeneity p, row Age 46 or older | Linear probability model interaction |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.583 | .583 |  |  | p. 28 ✓ “Final survey completion \| Age 46 or older \| 83.4% \| 86.3% \| +2.9 pp \| [-3.9, 9.7] \| .583 \| 1.000” |  |

*Why est_E17_A4 is the main estimate:* Main estimate of heterogeneity across age on completion.

### E18 — In T1, T1 versus C1 on O2, for No bachelor's degree vs Bachelor's degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_A4 | main | Table A.4, col Heterogeneity p, row No bachelor’s degree | Linear probability model interaction |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.996 | .996 |  |  | p. 28 ✓ “Final survey completion \| No bachelor’s degree \| 83.6% \| 85.2% \| +1.6 pp \| [-5.3, 8.4] \| .996 \| 1.000” |  |

*Why est_E18_A4 is the main estimate:* Main estimate of heterogeneity across education on completion.

### E19 — In T1, T1 versus C1 on O2, for Non-White vs White

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_A4 | main | Table A.4, col Heterogeneity p, row Non-White | Linear probability model interaction |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.766 | .766 |  |  | p. 28 ✓ “Final survey completion \| Non-White \| 86.9% \| 87.5% \| +0.6 pp \| [-6.6, 7.7] \| .766 \| 1.000” |  |

*Why est_E19_A4 is the main estimate:* Main estimate of heterogeneity across race on completion.

### E20 — In T1, T1 versus C1 on O2, for Hispanic/Latino vs Non-Hispanic/Latino

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_A4 | main | Table A.4, col Heterogeneity p, row Hispanic/Latino | Linear probability model interaction |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.754 | .754 |  |  | p. 28 ✓ “Final survey completion \| Hispanic/Latino \| 91.3% \| 94.6% \| +3.3 pp \| [-7.7, 14.2] \| .754 \| 1.000” |  |

*Why est_E20_A4 is the main estimate:* Main estimate of heterogeneity across ethnicity on completion.

### E21 — In T1, T1 versus C1 on O2, for Not currently working vs Currently working

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_A4 | main | Table A.4, col Heterogeneity p, row Not currently working | Linear probability model interaction |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.57 | .570 |  |  | p. 28 ✓ “Final survey completion \| Not currently working \| 86.5% \| 85.8% \| -0.7 pp \| [-9.0, 7.7] \| .570 \| 1.000” |  |

*Why est_E21_A4 is the main estimate:* Main estimate of heterogeneity across employment on completion.

### E22 — In T1, T1 versus C1 on O6, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_A7 | main | Table A.7, col Key/char, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -1.037*** | -1.037 | regression_coefficient | standard deviations | 0.058 |  |  | *** |  | HC1 robust SEs | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788***” |  |

*Why est_E22_A7 is the main estimate:* Primary full-sample ITT estimate from the main regression table.

### E23 — In T1, T1 versus C1 on O7, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_A7 | main | Table A.7, col Delete rate, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.788*** | -0.788 | regression_coefficient | standard deviations | 0.063 |  |  | *** |  | HC1 robust SEs | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788***” |  |

*Why est_E23_A7 is the main estimate:* Primary full-sample ITT estimate from the main regression table.

### E24 — In T1, T1 versus C1 on O8, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_A7 | main | Table A.7, col Paste, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.805*** | 0.805 | regression_coefficient | standard deviations | 0.062 |  |  | *** |  | HC1 robust SEs | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805***” |  |

*Why est_E24_A7 is the main estimate:* Primary full-sample ITT estimate from the main regression table.

### E25 — In T1, T1 versus C1 on O9, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_A7 | main | Table A.7, col Words, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.403*** | 0.403 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  | HC1 robust SEs | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403***” |  |

*Why est_E25_A7 is the main estimate:* Primary full-sample ITT estimate from the main regression table.

### E26 — In T1, T1 versus C1 on O10, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26_A7 | main | Table A.7, col Sec./word, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.200*** | -0.2 | regression_coefficient | standard deviations | 0.07 |  |  | *** |  | HC1 robust SEs | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200***” |  |

*Why est_E26_A7 is the main estimate:* Primary full-sample ITT estimate from the main regression table.

### E27 — In T1, T1 versus C1 on O11, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27_A7 | main | Table A.7, col Cut, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.056 | -0.056 | regression_coefficient | standard deviations | 0.069 |  |  |  |  | HC1 robust SEs | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056” |  |

*Why est_E27_A7 is the main estimate:* Primary full-sample ITT estimate from the main regression table.

### E28 — In T1, T1 versus C1 on O12, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_A7 | main | Table A.7, col AI sim., row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.383*** | 0.383 | regression_coefficient | standard deviations | 0.065 |  |  | *** |  | HC1 robust SEs | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383***” |  |

*Why est_E28_A7 is the main estimate:* Primary full-sample ITT estimate from the main regression table.

### E29 — In T1, T1 versus C1 on O13, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_A7 | main | Table A.7, col Typos, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.515*** | -0.515 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  | HC1 robust SEs | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515***” |  |

*Why est_E29_A7 is the main estimate:* Primary full-sample ITT estimate from the main regression table.

### E30 — In T1, T1 versus C1 on O14, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30_A7 | main | Table A.7, col Peer orig., row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.161** | -0.161 | regression_coefficient | standard deviations | 0.068 |  |  | ** |  | HC1 robust SEs | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161**” |  |

*Why est_E30_A7 is the main estimate:* Primary full-sample ITT estimate from the main regression table.

### E31 — In T1, T1 versus C1 on O15, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31_A7 | main | Table A.7, col Creativ. index, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.357*** | -0.357 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  | HC1 robust SEs | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357***” |  |

*Why est_E31_A7 is the main estimate:* Primary full-sample ITT estimate from the main regression table.

### E32 — In T1, T1 versus C1 on O16, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32_A7 | main | Table A.7, col Yule's K, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.278*** | -0.278 | regression_coefficient | standard deviations | 0.065 |  |  | *** |  | HC1 robust SEs | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278***” |  |

*Why est_E32_A7 is the main estimate:* Primary full-sample ITT estimate from the main regression table.

### E33 — In T1, T1 versus C1 on O17, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33_A7 | main | Table A.7, col TTR, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.137** | 0.137 | regression_coefficient | standard deviations | 0.066 |  |  | ** |  | HC1 robust SEs | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137**” |  |

*Why est_E33_A7 is the main estimate:* Primary full-sample ITT estimate from the main regression table.

### E34 — In T1, T1 versus C1 on O18, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_A7 | main | Table A.7, col N-gram nov., row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.329*** | -0.329 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  | HC1 robust SEs | p. 28 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| 0.383*** \| -0.515*** \| -0.161** \| -0.357*** \| -0.278*** \| 0.137** \| -0.329***” |  |

*Why est_E34_A7 is the main estimate:* Primary full-sample ITT estimate from the main regression table.

### E35 — In T1, T1 versus C1 on O6, for compliers (actual AI users)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_A8 | main | Table A.8, col Key/char, row Actual AI use (2SLS CACE) | 2SLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -1.539*** | -1.539 | regression_coefficient | standard deviations | 0.083 |  |  | *** |  | HC1 robust SEs | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169***” |  |

*Why est_E35_A8 is the main estimate:* Main complier-average causal effect estimate.

### E36 — In T1, T1 versus C1 on O7, for compliers (actual AI users)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36_A8 | main | Table A.8, col Delete rate, row Actual AI use (2SLS CACE) | 2SLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -1.169*** | -1.169 | regression_coefficient | standard deviations | 0.093 |  |  | *** |  | HC1 robust SEs | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169***” |  |

*Why est_E36_A8 is the main estimate:* Main complier-average causal effect estimate.

### E37 — In T1, T1 versus C1 on O8, for compliers (actual AI users)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_A8 | main | Table A.8, col Paste, row Actual AI use (2SLS CACE) | 2SLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 1.194*** | 1.194 | regression_coefficient | standard deviations | 0.093 |  |  | *** |  | HC1 robust SEs | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194***” |  |

*Why est_E37_A8 is the main estimate:* Main complier-average causal effect estimate.

### E38 — In T1, T1 versus C1 on O9, for compliers (actual AI users)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_A8 | main | Table A.8, col Words, row Actual AI use (2SLS CACE) | 2SLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.598*** | 0.598 | regression_coefficient | standard deviations | 0.098 |  |  | *** |  | HC1 robust SEs | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598***” |  |

*Why est_E38_A8 is the main estimate:* Main complier-average causal effect estimate.

### E39 — In T1, T1 versus C1 on O10, for compliers (actual AI users)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_A8 | main | Table A.8, col Sec./word, row Actual AI use (2SLS CACE) | 2SLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.297*** | -0.297 | regression_coefficient | standard deviations | 0.104 |  |  | *** |  | HC1 robust SEs | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297***” |  |

*Why est_E39_A8 is the main estimate:* Main complier-average causal effect estimate.

### E40 — In T1, T1 versus C1 on O11, for compliers (actual AI users)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40_A8 | main | Table A.8, col Cut, row Actual AI use (2SLS CACE) | 2SLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.083 | -0.083 | regression_coefficient | standard deviations | 0.103 |  |  |  |  | HC1 robust SEs | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083” |  |

*Why est_E40_A8 is the main estimate:* Main complier-average causal effect estimate.

### E41 — In T1, T1 versus C1 on O12, for compliers (actual AI users)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_A8 | main | Table A.8, col AI sim., row Actual AI use (2SLS CACE) | 2SLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.568*** | 0.568 | regression_coefficient | standard deviations | 0.096 |  |  | *** |  | HC1 robust SEs | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568***” | p. 68 ✓ “Across the four models, the estimated CACE ranges from 0.230 to 0.568 standard deviations for similarity to the AI benchmark” |

*Why est_E41_A8 is the main estimate:* Main complier-average causal effect estimate.

### E42 — In T1, T1 versus C1 on O13, for compliers (actual AI users)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42_A8 | main | Table A.8, col Typos, row Actual AI use (2SLS CACE) | 2SLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.765*** | -0.765 | regression_coefficient | standard deviations | 0.097 |  |  | *** |  | HC1 robust SEs | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765***” | p. 68 ✓ “The typo CACE is negative under every evaluator, ranging from −0.765 to −0.172.” |

*Why est_E42_A8 is the main estimate:* Main complier-average causal effect estimate.

### E43 — In T1, T1 versus C1 on O14, for compliers (actual AI users)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43_A8 | main | Table A.8, col Peer orig., row Actual AI use (2SLS CACE) | 2SLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.240** | -0.24 | regression_coefficient | standard deviations | 0.101 |  |  | ** |  | HC1 robust SEs | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240**” |  |

*Why est_E43_A8 is the main estimate:* Main complier-average causal effect estimate.

### E44 — In T1, T1 versus C1 on O15, for compliers (actual AI users)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44_A8 | main | Table A.8, col Creativ. index, row Actual AI use (2SLS CACE) | 2SLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.530*** | -0.53 | regression_coefficient | standard deviations | 0.097 |  |  | *** |  | HC1 robust SEs | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530***” |  |

*Why est_E44_A8 is the main estimate:* Main complier-average causal effect estimate.

### E45 — In T1, T1 versus C1 on O16, for compliers (actual AI users)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_A8 | main | Table A.8, col Yule's K, row Actual AI use (2SLS CACE) | 2SLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.413*** | -0.413 | regression_coefficient | standard deviations | 0.096 |  |  | *** |  | HC1 robust SEs | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413***” |  |

*Why est_E45_A8 is the main estimate:* Main complier-average causal effect estimate.

### E46 — In T1, T1 versus C1 on O17, for compliers (actual AI users)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_A8 | main | Table A.8, col TTR, row Actual AI use (2SLS CACE) | 2SLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.204** | 0.204 | regression_coefficient | standard deviations | 0.097 |  |  | ** |  | HC1 robust SEs | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204**” |  |

*Why est_E46_A8 is the main estimate:* Main complier-average causal effect estimate.

### E47 — In T1, T1 versus C1 on O18, for compliers (actual AI users)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47_A8 | main | Table A.8, col N-gram nov., row Actual AI use (2SLS CACE) | 2SLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.488*** | -0.488 | regression_coefficient | standard deviations | 0.096 |  |  | *** |  | HC1 robust SEs | p. 29 ✓ “Actual AI use (2SLS CACE) \| -1.539*** \| -1.169*** \| 1.194*** \| 0.598*** \| -0.297*** \| -0.083 \| 0.568*** \| -0.765*** \| -0.240** \| -0.530*** \| -0.413*** \| 0.204** \| -0.488***” |  |

*Why est_E47_A8 is the main estimate:* Main complier-average causal effect estimate.

### E48 — In T1, T4 versus C1 on O6, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E48_A9B | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Key/char, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.849*** | -1.849 | regression_coefficient | standard deviations | 0.026 |  |  | *** |  | HC1 robust SEs | p. 30 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849***” |  |

*Why est_E48_A9B is the main estimate:* Primary estimate comparing AI agent to baseline control.

### E49 — In T1, T4 versus C1 on O7, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E49_A9B | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Delete rate, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.481*** | -1.481 | regression_coefficient | standard deviations | 0.045 |  |  | *** |  | HC1 robust SEs | p. 30 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481***” |  |

*Why est_E49_A9B is the main estimate:* Primary estimate comparing AI agent to baseline control.

### E50 — In T1, T4 versus C1 on O8, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50_A9B | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Paste, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -0.321*** | -0.321 | regression_coefficient | standard deviations | 0.067 |  |  | *** |  | HC1 robust SEs | p. 30 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321***” |  |

*Why est_E50_A9B is the main estimate:* Primary estimate comparing AI agent to baseline control.

### E51 — In T1, T4 versus C1 on O9, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E51_A9B | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Words, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | 0.792*** | 0.792 | regression_coefficient | standard deviations | 0.062 |  |  | *** |  | HC1 robust SEs | p. 30 ✓ “AI agent \| -1.357*** \| 0.792***” |  |

*Why est_E51_A9B is the main estimate:* Primary estimate comparing AI agent to baseline control.

### E52 — In T1, T4 versus C1 on O10, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E52_A9B | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Sec./word, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.357*** | -1.357 | regression_coefficient | standard deviations | 0.05 |  |  | *** |  | HC1 robust SEs | p. 30 ✓ “AI agent \| -1.357***” |  |

*Why est_E52_A9B is the main estimate:* Primary estimate comparing AI agent to baseline control.

### E53 — In T1, T4 versus C1 on O11, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53_A9B | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Cut, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -0.137** | -0.137 | regression_coefficient | standard deviations | 0.069 |  |  | ** |  | HC1 robust SEs | p. 30 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137**” |  |

*Why est_E53_A9B is the main estimate:* Primary estimate comparing AI agent to baseline control.

### E54 — In T1, T4 versus C1 on O12, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E54_A9B | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col AI sim., row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | 1.552*** | 1.552 | regression_coefficient | standard deviations | 0.04 |  |  | *** |  | HC1 robust SEs | p. 30 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552***” |  |

*Why est_E54_A9B is the main estimate:* Primary estimate comparing AI agent to baseline control.

### E55 — In T1, T4 versus C1 on O13, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55_A9B | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Typos, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.153*** | -1.153 | regression_coefficient | standard deviations | 0.055 |  |  | *** |  | HC1 robust SEs | p. 30 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| -0.321*** \| -0.137** \| 1.552*** \| -1.153***” |  |

*Why est_E55_A9B is the main estimate:* Primary estimate comparing AI agent to baseline control.

### E56 — In T1, T4 versus C1 on O14, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E56_A9B | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Peer orig., row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.464*** | -1.464 | regression_coefficient | standard deviations | 0.046 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| -1.464*** \| -1.508***” |  |

*Why est_E56_A9B is the main estimate:* Primary estimate comparing AI agent to baseline control.

### E57 — In T1, T4 versus C1 on O15, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E57_A9B | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Creativ. index, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.508*** | -1.508 | regression_coefficient | standard deviations | 0.041 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| -1.508***” |  |

*Why est_E57_A9B is the main estimate:* Primary estimate comparing AI agent to baseline control.

### E58 — In T1, T4 versus C1 on O16, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E58_A9B | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Yule's K, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -0.835*** | -0.835 | regression_coefficient | standard deviations | 0.058 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| -0.835***” |  |

*Why est_E58_A9B is the main estimate:* Primary estimate comparing AI agent to baseline control.

### E59 — In T1, T4 versus C1 on O17, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59_A9B | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col TTR, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | 0.456*** | 0.456 | regression_coefficient | standard deviations | 0.063 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| 0.456***” |  |

*Why est_E59_A9B is the main estimate:* Primary estimate comparing AI agent to baseline control.

### E60 — In T1, T4 versus C1 on O18, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E60_A9B | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col N-gram nov., row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.075*** | -1.075 | regression_coefficient | standard deviations | 0.053 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| -1.075***” |  |

*Why est_E60_A9B is the main estimate:* Primary estimate comparing AI agent to baseline control.

### E61 — In T1, T2 versus C1 on O6, for full sample

*No estimate mapped.*

### E62 — In T1, T2 versus C1 on O7, for full sample

*No estimate mapped.*

### E63 — In T1, T2 versus C1 on O8, for full sample

*No estimate mapped.*

### E64 — In T1, T2 versus C1 on O9, for full sample

*No estimate mapped.*

### E65 — In T1, T2 versus C1 on O10, for full sample

*No estimate mapped.*

### E66 — In T1, T2 versus C1 on O11, for full sample

*No estimate mapped.*

### E67 — In T1, T2 versus C1 on O12, for full sample

*No estimate mapped.*

### E68 — In T1, T2 versus C1 on O13, for full sample

*No estimate mapped.*

### E69 — In T1, T2 versus C1 on O14, for full sample

*No estimate mapped.*

### E70 — In T1, T2 versus C1 on O15, for full sample

*No estimate mapped.*

### E71 — In T1, T2 versus C1 on O16, for full sample

*No estimate mapped.*

### E72 — In T1, T2 versus C1 on O17, for full sample

*No estimate mapped.*

### E73 — In T1, T2 versus C1 on O18, for full sample

*No estimate mapped.*

### E74 — In T1, T3 versus C1 on O6, for full sample

*No estimate mapped.*

### E75 — In T1, T3 versus C1 on O7, for full sample

*No estimate mapped.*

### E76 — In T1, T3 versus C1 on O8, for full sample

*No estimate mapped.*

### E77 — In T1, T3 versus C1 on O9, for full sample

*No estimate mapped.*

### E78 — In T1, T3 versus C1 on O10, for full sample

*No estimate mapped.*

### E79 — In T1, T3 versus C1 on O11, for full sample

*No estimate mapped.*

### E80 — In T1, T3 versus C1 on O12, for full sample

*No estimate mapped.*

### E81 — In T1, T3 versus C1 on O13, for full sample

*No estimate mapped.*

### E82 — In T1, T3 versus C1 on O14, for full sample

*No estimate mapped.*

### E83 — In T1, T3 versus C1 on O15, for full sample

*No estimate mapped.*

### E84 — In T1, T3 versus C1 on O16, for full sample

*No estimate mapped.*

### E85 — In T1, T3 versus C1 on O17, for full sample

*No estimate mapped.*

### E86 — In T1, T3 versus C1 on O18, for full sample

*No estimate mapped.*

### E87 — In T1, T5 versus C1 on O6, for full sample

*No estimate mapped.*

### E88 — In T1, T5 versus C1 on O7, for full sample

*No estimate mapped.*

### E89 — In T1, T5 versus C1 on O8, for full sample

*No estimate mapped.*

### E90 — In T1, T5 versus C1 on O9, for full sample

*No estimate mapped.*

### E91 — In T1, T5 versus C1 on O10, for full sample

*No estimate mapped.*

### E92 — In T1, T5 versus C1 on O11, for full sample

*No estimate mapped.*

### E93 — In T1, T5 versus C1 on O12, for full sample

*No estimate mapped.*

### E94 — In T1, T5 versus C1 on O13, for full sample

*No estimate mapped.*

### E95 — In T1, T5 versus C1 on O14, for full sample

*No estimate mapped.*

### E96 — In T1, T5 versus C1 on O15, for full sample

*No estimate mapped.*

### E97 — In T1, T5 versus C1 on O16, for full sample

*No estimate mapped.*

### E98 — In T1, T5 versus C1 on O17, for full sample

*No estimate mapped.*

### E99 — In T1, T5 versus C1 on O18, for full sample

*No estimate mapped.*

### E100 — In T1, T1 versus C1 on O19, for full sample

*No estimate mapped.*

### E101 — In T1, T1 versus C1 on O20, for full sample

*No estimate mapped.*

### E102 — In T1, T1 versus C1 on O21, for full sample

*No estimate mapped.*

### E103 — In T1, T1 versus C1 on O20, for compliers (actual AI users)

*No estimate mapped.*

### E104 — In T1, T1 versus C1 on O21, for compliers (actual AI users)

*No estimate mapped.*

### E106 — In T1, T4 versus C1 on O20, for full sample

*No estimate mapped.*

### E107 — In T1, T4 versus C1 on O21, for full sample

*No estimate mapped.*

### E108 — In T1, T2 versus C1 on O19, for full sample

*No estimate mapped.*

### E109 — In T1, T2 versus C1 on O20, for full sample

*No estimate mapped.*

### E110 — In T1, T2 versus C1 on O21, for full sample

*No estimate mapped.*

### E111 — In T1, T3 versus C1 on O19, for full sample

*No estimate mapped.*

### E112 — In T1, T3 versus C1 on O20, for full sample

*No estimate mapped.*

### E113 — In T1, T3 versus C1 on O21, for full sample

*No estimate mapped.*

### E114 — In T1, T1 versus C1 on O22, for full sample

*No estimate mapped.*

### E115 — In T1, T2 versus C1 on O22, for full sample

*No estimate mapped.*

### E116 — In T1, T3 versus C1 on O22, for full sample

*No estimate mapped.*

### E117 — In T1, T4 versus C1 on O22, for full sample

*No estimate mapped.*

### E118 — In T1, T1 versus C1 on O6, for High prior familiarity

*No estimate mapped.*

### E119 — In T1, T1 versus C1 on O7, for High prior familiarity

*No estimate mapped.*

### E120 — In T1, T1 versus C1 on O8, for High prior familiarity

*No estimate mapped.*

### E121 — In T1, T1 versus C1 on O9, for High prior familiarity

*No estimate mapped.*

### E122 — In T1, T1 versus C1 on O10, for High prior familiarity

*No estimate mapped.*

### E123 — In T1, T1 versus C1 on O11, for High prior familiarity

*No estimate mapped.*

### E124 — In T1, T1 versus C1 on O12, for High prior familiarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E124_text | main | text | OLS with familiarity-specific article-topic fixed effects, standardized outcomes |  |  |  |  |  |  | 588 | 0.492 | 0.492 | regression_coefficient | standard deviations |  |  |  |  |  | HC1 robust SEs | p. 73 ✓ “In the high-familiarity sample (N = 588), assignment to AI assistance increased similarity to the AI benchmark by 0.492 standard deviations” |  |

*Why est_E124_text is the main estimate:* Only estimate of ITT AI effect on benchmark similarity for high familiarity subgroup.

### E125 — In T1, T1 versus C1 on O13, for High prior familiarity

*No estimate mapped.*

### E126 — In T1, T1 versus C1 on O14, for High prior familiarity

*No estimate mapped.*

### E127 — In T1, T1 versus C1 on O15, for High prior familiarity

*No estimate mapped.*

### E128 — In T1, T1 versus C1 on O16, for High prior familiarity

*No estimate mapped.*

### E129 — In T1, T1 versus C1 on O17, for High prior familiarity

*No estimate mapped.*

### E130 — In T1, T1 versus C1 on O18, for High prior familiarity

*No estimate mapped.*

### E131 — In T1, T1 versus C1 on O6, for Low prior familiarity

*No estimate mapped.*

### E132 — In T1, T1 versus C1 on O7, for Low prior familiarity

*No estimate mapped.*

### E133 — In T1, T1 versus C1 on O8, for Low prior familiarity

*No estimate mapped.*

### E134 — In T1, T1 versus C1 on O9, for Low prior familiarity

*No estimate mapped.*

### E135 — In T1, T1 versus C1 on O10, for Low prior familiarity

*No estimate mapped.*

### E136 — In T1, T1 versus C1 on O11, for Low prior familiarity

*No estimate mapped.*

### E137 — In T1, T1 versus C1 on O12, for Low prior familiarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E137_text | main | text | OLS with familiarity-specific article-topic fixed effects, standardized outcomes |  |  |  |  |  |  | 276 | 0.125 | 0.125 | regression_coefficient | standard deviations |  |  |  |  |  | HC1 robust SEs | p. 73 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125 and 0.236 standard deviations.” |  |

*Why est_E137_text is the main estimate:* Only estimate of ITT AI effect on benchmark similarity for low familiarity subgroup.

### E138 — In T1, T1 versus C1 on O13, for Low prior familiarity

*No estimate mapped.*

### E139 — In T1, T1 versus C1 on O14, for Low prior familiarity

*No estimate mapped.*

### E140 — In T1, T1 versus C1 on O15, for Low prior familiarity

*No estimate mapped.*

### E141 — In T1, T1 versus C1 on O16, for Low prior familiarity

*No estimate mapped.*

### E142 — In T1, T1 versus C1 on O17, for Low prior familiarity

*No estimate mapped.*

### E143 — In T1, T1 versus C1 on O18, for Low prior familiarity

*No estimate mapped.*

### E144 — In T1, T1 versus C1 on O6, for High prior familiarity (compliers)

*No estimate mapped.*

### E145 — In T1, T1 versus C1 on O7, for High prior familiarity (compliers)

*No estimate mapped.*

### E146 — In T1, T1 versus C1 on O8, for High prior familiarity (compliers)

*No estimate mapped.*

### E147 — In T1, T1 versus C1 on O9, for High prior familiarity (compliers)

*No estimate mapped.*

### E148 — In T1, T1 versus C1 on O10, for High prior familiarity (compliers)

*No estimate mapped.*

### E149 — In T1, T1 versus C1 on O11, for High prior familiarity (compliers)

*No estimate mapped.*

### E150 — In T1, T1 versus C1 on O12, for High prior familiarity (compliers)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E150_text | main | text | 2SLS with familiarity-specific article-topic fixed effects, standardized outcomes |  |  |  |  |  |  | 588 | 0.659 | 0.659 | regression_coefficient | standard deviations |  |  |  |  |  | HC1 robust SEs | p. 73 ✓ “while the corresponding CACE estimate was 0.659 standard deviations.” |  |

*Why est_E150_text is the main estimate:* Only estimate of CACE for AI effect on benchmark similarity in high familiarity subgroup.

### E151 — In T1, T1 versus C1 on O13, for High prior familiarity (compliers)

*No estimate mapped.*

### E152 — In T1, T1 versus C1 on O14, for High prior familiarity (compliers)

*No estimate mapped.*

### E153 — In T1, T1 versus C1 on O15, for High prior familiarity (compliers)

*No estimate mapped.*

### E154 — In T1, T1 versus C1 on O16, for High prior familiarity (compliers)

*No estimate mapped.*

### E155 — In T1, T1 versus C1 on O17, for High prior familiarity (compliers)

*No estimate mapped.*

### E156 — In T1, T1 versus C1 on O18, for High prior familiarity (compliers)

*No estimate mapped.*

### E157 — In T1, T1 versus C1 on O6, for Low prior familiarity (compliers)

*No estimate mapped.*

### E158 — In T1, T1 versus C1 on O7, for Low prior familiarity (compliers)

*No estimate mapped.*

### E159 — In T1, T1 versus C1 on O8, for Low prior familiarity (compliers)

*No estimate mapped.*

### E160 — In T1, T1 versus C1 on O9, for Low prior familiarity (compliers)

*No estimate mapped.*

### E161 — In T1, T1 versus C1 on O10, for Low prior familiarity (compliers)

*No estimate mapped.*

### E162 — In T1, T1 versus C1 on O11, for Low prior familiarity (compliers)

*No estimate mapped.*

### E163 — In T1, T1 versus C1 on O12, for Low prior familiarity (compliers)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E163_text | main | text | 2SLS with familiarity-specific article-topic fixed effects, standardized outcomes |  |  |  |  |  |  | 276 | 0.236 | 0.236 | regression_coefficient | standard deviations |  |  |  |  |  | HC1 robust SEs | p. 73 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125 and 0.236 standard deviations.” |  |

*Why est_E163_text is the main estimate:* Only estimate of CACE for AI effect on benchmark similarity in low familiarity subgroup.

### E164 — In T1, T1 versus C1 on O13, for Low prior familiarity (compliers)

*No estimate mapped.*

### E165 — In T1, T1 versus C1 on O14, for Low prior familiarity (compliers)

*No estimate mapped.*

### E166 — In T1, T1 versus C1 on O15, for Low prior familiarity (compliers)

*No estimate mapped.*

### E167 — In T1, T1 versus C1 on O16, for Low prior familiarity (compliers)

*No estimate mapped.*

### E168 — In T1, T1 versus C1 on O17, for Low prior familiarity (compliers)

*No estimate mapped.*

### E169 — In T1, T1 versus C1 on O18, for Low prior familiarity (compliers)

*No estimate mapped.*

### E170 — In T1, T1 versus C1 on O6, for High vs Low prior familiarity

*No estimate mapped.*

### E171 — In T1, T1 versus C1 on O7, for High vs Low prior familiarity

*No estimate mapped.*

### E172 — In T1, T1 versus C1 on O8, for High vs Low prior familiarity

*No estimate mapped.*

### E173 — In T1, T1 versus C1 on O9, for High vs Low prior familiarity

*No estimate mapped.*

### E174 — In T1, T1 versus C1 on O10, for High vs Low prior familiarity

*No estimate mapped.*

### E175 — In T1, T1 versus C1 on O11, for High vs Low prior familiarity

*No estimate mapped.*

### E176 — In T1, T1 versus C1 on O12, for High vs Low prior familiarity

*No estimate mapped.*

### E177 — In T1, T1 versus C1 on O13, for High vs Low prior familiarity

*No estimate mapped.*

### E178 — In T1, T1 versus C1 on O14, for High vs Low prior familiarity

*No estimate mapped.*

### E179 — In T1, T1 versus C1 on O15, for High vs Low prior familiarity

*No estimate mapped.*

### E180 — In T1, T1 versus C1 on O16, for High vs Low prior familiarity

*No estimate mapped.*

### E181 — In T1, T1 versus C1 on O17, for High vs Low prior familiarity

*No estimate mapped.*

### E182 — In T1, T1 versus C1 on O18, for High vs Low prior familiarity

*No estimate mapped.*

### E183 — In T1, T1 versus C1 on O6, for High vs Low prior familiarity (compliers)

*No estimate mapped.*

### E184 — In T1, T1 versus C1 on O7, for High vs Low prior familiarity (compliers)

*No estimate mapped.*

### E185 — In T1, T1 versus C1 on O8, for High vs Low prior familiarity (compliers)

*No estimate mapped.*

### E186 — In T1, T1 versus C1 on O9, for High vs Low prior familiarity (compliers)

*No estimate mapped.*

### E187 — In T1, T1 versus C1 on O10, for High vs Low prior familiarity (compliers)

*No estimate mapped.*

### E188 — In T1, T1 versus C1 on O11, for High vs Low prior familiarity (compliers)

*No estimate mapped.*

### E189 — In T1, T1 versus C1 on O12, for High vs Low prior familiarity (compliers)

*No estimate mapped.*

### E190 — In T1, T1 versus C1 on O13, for High vs Low prior familiarity (compliers)

*No estimate mapped.*

### E191 — In T1, T1 versus C1 on O14, for High vs Low prior familiarity (compliers)

*No estimate mapped.*

### E192 — In T1, T1 versus C1 on O15, for High vs Low prior familiarity (compliers)

*No estimate mapped.*

### E193 — In T1, T1 versus C1 on O16, for High vs Low prior familiarity (compliers)

*No estimate mapped.*

### E194 — In T1, T1 versus C1 on O17, for High vs Low prior familiarity (compliers)

*No estimate mapped.*

### E195 — In T1, T1 versus C1 on O18, for High vs Low prior familiarity (compliers)

*No estimate mapped.*

### Estimands without a number

- E61: Figure A.21 displays this comparison but does not print the numerical estimates.
- E62: Figure A.21 displays this comparison but does not print the numerical estimates.
- E63: Figure A.21 displays this comparison but does not print the numerical estimates.
- E64: Figure A.21 displays this comparison but does not print the numerical estimates.
- E65: Figure A.21 displays this comparison but does not print the numerical estimates.
- E66: Figure A.21 displays this comparison but does not print the numerical estimates.
- E67: Figure A.21 displays this comparison but does not print the numerical estimates.
- E68: Figure A.21 displays this comparison but does not print the numerical estimates.
- E69: Figure A.21 displays this comparison but does not print the numerical estimates.
- E70: Figure A.21 displays this comparison but does not print the numerical estimates.
- E71: Figure A.21 displays this comparison but does not print the numerical estimates.
- E72: Figure A.21 displays this comparison but does not print the numerical estimates.
- E73: Figure A.21 displays this comparison but does not print the numerical estimates.
- E74: Figure A.21 displays this comparison but does not print the numerical estimates.
- E75: Figure A.21 displays this comparison but does not print the numerical estimates.
- E76: Figure A.21 displays this comparison but does not print the numerical estimates.
- E77: Figure A.21 displays this comparison but does not print the numerical estimates.
- E78: Figure A.21 displays this comparison but does not print the numerical estimates.
- E79: Figure A.21 displays this comparison but does not print the numerical estimates.
- E80: Figure A.21 displays this comparison but does not print the numerical estimates.
- E81: Figure A.21 displays this comparison but does not print the numerical estimates.
- E82: Figure A.21 displays this comparison but does not print the numerical estimates.
- E83: Figure A.21 displays this comparison but does not print the numerical estimates.
- E84: Figure A.21 displays this comparison but does not print the numerical estimates.
- E85: Figure A.21 displays this comparison but does not print the numerical estimates.
- E86: Figure A.21 displays this comparison but does not print the numerical estimates.
- E87: Figure A.34 displays this comparison but does not print the numerical estimates.
- E88: Figure A.34 displays this comparison but does not print the numerical estimates.
- E89: Figure A.34 displays this comparison but does not print the numerical estimates.
- E90: Figure A.34 displays this comparison but does not print the numerical estimates.
- E91: Figure A.34 displays this comparison but does not print the numerical estimates.
- E92: Figure A.34 displays this comparison but does not print the numerical estimates.
- E93: Figure A.34 displays this comparison but does not print the numerical estimates.
- E94: Figure A.34 displays this comparison but does not print the numerical estimates.
- E95: Figure A.34 displays this comparison but does not print the numerical estimates.
- E96: Figure A.34 displays this comparison but does not print the numerical estimates.
- E97: Figure A.34 displays this comparison but does not print the numerical estimates.
- E98: Figure A.34 displays this comparison but does not print the numerical estimates.
- E99: Figure A.34 displays this comparison but does not print the numerical estimates.
- E100: Figure A.21 and A.22 display this comparison but do not print the numerical estimates.
- E101: Figure A.21, A.22, A.30, and A.31 display this comparison but do not print the numerical estimates.
- E102: Figure A.21, A.22, A.30, and A.31 display this comparison but do not print the numerical estimates.
- E103: Figure A.30 and A.31 display this comparison but do not print the numerical estimates.
- E104: Figure A.30 and A.31 display this comparison but do not print the numerical estimates.
- E106: Figure A.30 and A.31 display this comparison but do not print the numerical estimates.
- E107: Figure A.30 and A.31 display this comparison but do not print the numerical estimates.
- E108: Figure A.21 displays this comparison but does not print the numerical estimates.
- E109: Figure A.21 displays this comparison but does not print the numerical estimates.
- E110: Figure A.21 displays this comparison but does not print the numerical estimates.
- E111: Figure A.21 displays this comparison but does not print the numerical estimates.
- E112: Figure A.21 displays this comparison but does not print the numerical estimates.
- E113: Figure A.21 displays this comparison but does not print the numerical estimates.
- E114: Figure A.23 displays this comparison but does not print the numerical estimates.
- E115: Figure A.23 displays this comparison but does not print the numerical estimates.
- E116: Figure A.23 displays this comparison but does not print the numerical estimates.
- E117: Figure A.23 displays this comparison but does not print the numerical estimates.
- E118: Figure A.35 displays this comparison but does not print the numerical estimates.
- E119: Figure A.35 displays this comparison but does not print the numerical estimates.
- E120: Figure A.35 displays this comparison but does not print the numerical estimates.
- E121: Figure A.35 displays this comparison but does not print the numerical estimates.
- E122: Figure A.35 displays this comparison but does not print the numerical estimates.
- E123: Figure A.35 displays this comparison but does not print the numerical estimates.
- E125: Figure A.35 displays this comparison but does not print the numerical estimates.
- E126: Figure A.35 displays this comparison but does not print the numerical estimates.
- E127: Figure A.35 displays this comparison but does not print the numerical estimates.
- E128: Figure A.35 displays this comparison but does not print the numerical estimates.
- E129: Figure A.35 displays this comparison but does not print the numerical estimates.
- E130: Figure A.35 displays this comparison but does not print the numerical estimates.
- E131: Figure A.35 displays this comparison but does not print the numerical estimates.
- E132: Figure A.35 displays this comparison but does not print the numerical estimates.
- E133: Figure A.35 displays this comparison but does not print the numerical estimates.
- E134: Figure A.35 displays this comparison but does not print the numerical estimates.
- E135: Figure A.35 displays this comparison but does not print the numerical estimates.
- E136: Figure A.35 displays this comparison but does not print the numerical estimates.
- E138: Figure A.35 displays this comparison but does not print the numerical estimates.
- E139: Figure A.35 displays this comparison but does not print the numerical estimates.
- E140: Figure A.35 displays this comparison but does not print the numerical estimates.
- E141: Figure A.35 displays this comparison but does not print the numerical estimates.
- E142: Figure A.35 displays this comparison but does not print the numerical estimates.
- E143: Figure A.35 displays this comparison but does not print the numerical estimates.
- E144: Figure A.35 displays this comparison but does not print the numerical estimates.
- E145: Figure A.35 displays this comparison but does not print the numerical estimates.
- E146: Figure A.35 displays this comparison but does not print the numerical estimates.
- E147: Figure A.35 displays this comparison but does not print the numerical estimates.
- E148: Figure A.35 displays this comparison but does not print the numerical estimates.
- E149: Figure A.35 displays this comparison but does not print the numerical estimates.
- E151: Figure A.35 displays this comparison but does not print the numerical estimates.
- E152: Figure A.35 displays this comparison but does not print the numerical estimates.
- E153: Figure A.35 displays this comparison but does not print the numerical estimates.
- E154: Figure A.35 displays this comparison but does not print the numerical estimates.
- E155: Figure A.35 displays this comparison but does not print the numerical estimates.
- E156: Figure A.35 displays this comparison but does not print the numerical estimates.
- E157: Figure A.35 displays this comparison but does not print the numerical estimates.
- E158: Figure A.35 displays this comparison but does not print the numerical estimates.
- E159: Figure A.35 displays this comparison but does not print the numerical estimates.
- E160: Figure A.35 displays this comparison but does not print the numerical estimates.
- E161: Figure A.35 displays this comparison but does not print the numerical estimates.
- E162: Figure A.35 displays this comparison but does not print the numerical estimates.
- E164: Figure A.35 displays this comparison but does not print the numerical estimates.
- E165: Figure A.35 displays this comparison but does not print the numerical estimates.
- E166: Figure A.35 displays this comparison but does not print the numerical estimates.
- E167: Figure A.35 displays this comparison but does not print the numerical estimates.
- E168: Figure A.35 displays this comparison but does not print the numerical estimates.
- E169: Figure A.35 displays this comparison but does not print the numerical estimates.
- E170: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E171: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E172: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E173: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E174: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E175: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E176: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E177: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E178: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E179: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E180: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E181: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E182: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E183: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E184: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E185: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E186: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E187: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E188: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E189: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E190: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E191: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E192: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E193: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E194: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.
- E195: Text reports that only the typo indicator was significant after adjustment, but gives no point estimates.

### Effect estimates in the exhibits that belong to no estimand

- Table A.4, Row 'Female', column 'AI - Control', 'Submitted written response': T1 vs C1 on O1 for Female subgroup
- Table A.4, Row 'Age 46 or older', column 'AI - Control', 'Submitted written response': T1 vs C1 on O1 for Age 46 or older subgroup
- Table A.4, Row 'No bachelor’s degree', column 'AI - Control', 'Submitted written response': T1 vs C1 on O1 for No bachelor's degree subgroup
- Table A.4, Row 'Non-White', column 'AI - Control', 'Submitted written response': T1 vs C1 on O1 for Non-White subgroup
- Table A.4, Row 'Hispanic/Latino', column 'AI - Control', 'Submitted written response': T1 vs C1 on O1 for Hispanic/Latino subgroup
- Table A.4, Row 'Not currently working', column 'AI - Control', 'Submitted written response': T1 vs C1 on O1 for Not currently working subgroup
- Table A.4, Row 'Female', column 'AI - Control', 'Final survey completion': T1 vs C1 on O2 for Female subgroup
- Table A.4, Row 'Age 46 or older', column 'AI - Control', 'Final survey completion': T1 vs C1 on O2 for Age 46 or older subgroup
- Table A.4, Row 'No bachelor’s degree', column 'AI - Control', 'Final survey completion': T1 vs C1 on O2 for No bachelor's degree subgroup
- Table A.4, Row 'Non-White', column 'AI - Control', 'Final survey completion': T1 vs C1 on O2 for Non-White subgroup
- Table A.4, Row 'Hispanic/Latino', column 'AI - Control', 'Final survey completion': T1 vs C1 on O2 for Hispanic/Latino subgroup
- Table A.4, Row 'Not currently working', column 'AI - Control', 'Final survey completion': T1 vs C1 on O2 for Not currently working subgroup

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 10 ✓) |
| research_design | "online_rct" (p. 9 ✓) |
| identification_strategy | "random_assignment" (p. 9 ✓) |
| experimental_design | "across_person" (p. 10 ✓) |
| unit_of_analysis | "individual" (p. 26 ✓) |
| data_source | ["experimental_data", "worker_household_survey"] (p. 9 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 1718 (p. 26 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| incentivized | "not_stated" (p. 26 ✓) |
| focus_topic | "other" [proposed: survey methodology] (p. 16 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Summary and comprehension task" |
| task_label | "summarizing_synthesis" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Baseline Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "participants recruited through CloudResearch Connect" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 428 (p. 56 ✓) |
| arm_description | "Instructed not to use external AI tools" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 29 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI assistance" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "participants recruited through CloudResearch Connect" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 436 (p. 56 ✓) |
| arm_description | "Provided with an optional embedded AI writing assistant" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini" (p. 41 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI assistance (low quality)" |
| is_baseline | false |
| control_type | null (p. 56 ✓) |
| sample_population | "participants recruited through CloudResearch Connect" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 438 (p. 56 ✓) |
| arm_description | "Provided with a low-quality AI writing assistant" (p. 56 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini" (p. 41 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI assistance + employer intent" |
| is_baseline | false |
| control_type | null (p. 56 ✓) |
| sample_population | "participants recruited through CloudResearch Connect" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 416 (p. 56 ✓) |
| arm_description | "Provided with an AI assistant with a long-term automation framing" (p. 56 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini" (p. 41 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "AI agent (GPT)" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "scripted browser-based agent" (p. 13 ✓) |
| sample_population_type | "other" [proposed: Synthetic AI agents] (p. 13 ✓) |
| sample_expertise | "not_applicable" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["online, unspecified"] (p. 13 ✓) |
| n_arm | 406 (p. 67 ✓) |
| arm_description | "Scripted browser-based agent using gpt-4o-mini conditioned on pre-specified personas" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini" (p. 13 ✓) |
| ai_role | "ai_only" (p. 13 ✓) |
| is_agentic | true (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Qwen AI agent" |
| is_baseline | false |
| control_type | null (p. 20 ✓) |
| sample_population | "scripted browser-based agent" (p. 45 ✓) |
| sample_population_type | "other" [proposed: Synthetic AI agents] (p. 45 ✓) |
| sample_expertise | "not_applicable" (p. 45 ✓) |
| sample_representativeness | "non_representative_sample" (p. 45 ✓) |
| countries | ["online, unspecified"] (p. 45 ✓) |
| n_arm | 553 (p. 71 ✓) |
| arm_description | "Scripted browser-based agent using the open-weight Qwen3 4B model" (p. 20 ✓) |
| arm_notes | null |
| ai_model | "Qwen3-4B-Instruct-2507-4bit" (p. 45 ✓) |
| ai_role | "ai_only" (p. 13 ✓) |
| is_agentic | true (p. 45 ✓) |
| ai_measure | "experimental_access" (p. 45 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 109 result row(s) (45 reference-arm rows, 109 marked main). Quotes found: 261/261.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Submitted written response | full sample |  | reference | ✓ | 499 | 87.2 |  |  |  |  | Table A.2, col Difference, row Submitted written response |
| T1 | T1 | C | Submitted written response | full sample |  | main | ✓ | 500 | 90.4 |  | +3.2 pp |  | 0.11 | Table A.2, col Difference, row Submitted written response |
| T1 | C |  | Final survey completion | full sample |  | reference | ✓ | 499 | 85.8 |  |  |  |  | Table A.2, col Difference, row Final survey completion |
| T1 | T1 | C | Final survey completion | full sample |  | main | ✓ | 500 | 87.2 |  | +1.4 pp |  | 0.519 | Table A.2, col Difference, row Final survey completion |
| T1 | C |  | Final completion among text submitters | full sample |  | reference | ✓ | 435 | 98.4 |  |  |  |  | Table A.2, col Difference, row Final completion among text submitters |
| T1 | T1 | C | Final completion among text submitters | full sample |  | main | ✓ | 452 | 96.5 |  | -1.9 pp |  | 0.09 | Table A.2, col Difference, row Final completion among text submitters |
| T1 | T2 | C | Submitted written response | full sample |  | main | ✓ |  |  |  | +2.6 pp |  | 0.199 | Table A.3, col Retention difference, row AI assistance (low quality) - Control |
| T1 | T2 | C | Final survey completion | full sample |  | main | ✓ |  |  |  | +1.7 pp |  | 0.459 | Table A.3, col Retention difference, row AI assistance (low quality) - Control |
| T1 | T2 | C | Final completion among text submitters | full sample |  | main | ✓ |  |  |  | -1.1 pp |  | 0.355 | Table A.3, col Retention difference, row AI assistance (low quality) - Control |
| T1 | T3 | C | Submitted written response | full sample |  | main | ✓ |  |  |  | -1.2 pp |  | 0.643 | Table A.3, col Retention difference, row AI assistance + employer intent - Control |
| T1 | T3 | C | Final survey completion | full sample |  | main | ✓ |  |  |  | -2.6 pp |  | 0.294 | Table A.3, col Retention difference, row AI assistance + employer intent - Control |
| T1 | T3 | C | Final completion among text submitters | full sample |  | main | ✓ |  |  |  | -1.6 pp |  | 0.127 | Table A.3, col Retention difference, row AI assistance + employer intent - Control |
| T1 | C |  | Submitted written response | Female vs Non-Female |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Female |
| T1 | T1 | C | Submitted written response | Female vs Non-Female |  | main | ✓ |  |  |  |  |  | 0.088 | Table A.4, col Heterogeneity p, row Female |
| T1 | C |  | Submitted written response | Age 46 or older vs Under 46 |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Age 46 or older |
| T1 | T1 | C | Submitted written response | Age 46 or older vs Under 46 |  | main | ✓ |  |  |  |  |  | 0.267 | Table A.4, col Heterogeneity p, row Age 46 or older |
| T1 | C |  | Submitted written response | No bachelor's degree vs Bachelor's degree |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row No bachelor’s degree |
| T1 | T1 | C | Submitted written response | No bachelor's degree vs Bachelor's degree |  | main | ✓ |  |  |  |  |  | 0.771 | Table A.4, col Heterogeneity p, row No bachelor’s degree |
| T1 | C |  | Submitted written response | Non-White vs White |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Non-White |
| T1 | T1 | C | Submitted written response | Non-White vs White |  | main | ✓ |  |  |  |  |  | 0.802 | Table A.4, col Heterogeneity p, row Non-White |
| T1 | C |  | Submitted written response | Hispanic/Latino vs Non-Hispanic/Latino |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Hispanic/Latino |
| T1 | T1 | C | Submitted written response | Hispanic/Latino vs Non-Hispanic/Latino |  | main | ✓ |  |  |  |  |  | 0.92 | Table A.4, col Heterogeneity p, row Hispanic/Latino |
| T1 | C |  | Submitted written response | Not currently working vs Currently working |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Not currently working |
| T1 | T1 | C | Submitted written response | Not currently working vs Currently working |  | main | ✓ |  |  |  |  |  | 0.427 | Table A.4, col Heterogeneity p, row Not currently working |
| T1 | C |  | Final survey completion | Female vs Non-Female |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Female |
| T1 | T1 | C | Final survey completion | Female vs Non-Female |  | main | ✓ |  |  |  |  |  | 0.172 | Table A.4, col Heterogeneity p, row Female |
| T1 | C |  | Final survey completion | Age 46 or older vs Under 46 |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Age 46 or older |
| T1 | T1 | C | Final survey completion | Age 46 or older vs Under 46 |  | main | ✓ |  |  |  |  |  | 0.583 | Table A.4, col Heterogeneity p, row Age 46 or older |
| T1 | C |  | Final survey completion | No bachelor's degree vs Bachelor's degree |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row No bachelor’s degree |
| T1 | T1 | C | Final survey completion | No bachelor's degree vs Bachelor's degree |  | main | ✓ |  |  |  |  |  | 0.996 | Table A.4, col Heterogeneity p, row No bachelor’s degree |
| T1 | C |  | Final survey completion | Non-White vs White |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Non-White |
| T1 | T1 | C | Final survey completion | Non-White vs White |  | main | ✓ |  |  |  |  |  | 0.766 | Table A.4, col Heterogeneity p, row Non-White |
| T1 | C |  | Final survey completion | Hispanic/Latino vs Non-Hispanic/Latino |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Hispanic/Latino |
| T1 | T1 | C | Final survey completion | Hispanic/Latino vs Non-Hispanic/Latino |  | main | ✓ |  |  |  |  |  | 0.754 | Table A.4, col Heterogeneity p, row Hispanic/Latino |
| T1 | C |  | Final survey completion | Not currently working vs Currently working |  | reference | ✓ |  |  |  |  |  |  | Table A.4, col Heterogeneity p, row Not currently working |
| T1 | T1 | C | Final survey completion | Not currently working vs Currently working |  | main | ✓ |  |  |  |  |  | 0.57 | Table A.4, col Heterogeneity p, row Not currently working |
| T1 | C |  | Keystroke / char ratio | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Key/char, row AI assistance |
| T1 | T1 | C | Keystroke / char ratio | full sample |  | main | ✓ | 436 |  |  | -1.037*** | 0.058 | *** | Table A.7, col Key/char, row AI assistance |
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
| T1 | C |  | Creativity index | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Creativ. index, row AI assistance |
| T1 | T1 | C | Creativity index | full sample |  | main | ✓ | 436 |  |  | -0.357*** | 0.066 | *** | Table A.7, col Creativ. index, row AI assistance |
| T1 | C |  | Lexical Yule's K | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Yule's K, row AI assistance |
| T1 | T1 | C | Lexical Yule's K | full sample |  | main | ✓ | 436 |  |  | -0.278*** | 0.065 | *** | Table A.7, col Yule's K, row AI assistance |
| T1 | C |  | Lexical TTR | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col TTR, row AI assistance |
| T1 | T1 | C | Lexical TTR | full sample |  | main | ✓ | 436 |  |  | 0.137** | 0.066 | ** | Table A.7, col TTR, row AI assistance |
| T1 | C |  | N-gram novelty share | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col N-gram nov., row AI assistance |
| T1 | T1 | C | N-gram novelty share | full sample |  | main | ✓ | 436 |  |  | -0.329*** | 0.066 | *** | Table A.7, col N-gram nov., row AI assistance |
| T1 | C |  | Keystroke / char ratio | compliers (actual AI users) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Key/char, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Keystroke / char ratio | compliers (actual AI users) |  | main | ✓ | 436 |  |  | -1.539*** | 0.083 | *** | Table A.8, col Key/char, row Actual AI use (2SLS CACE) |
| T1 | C |  | Deletion rate | compliers (actual AI users) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Delete rate, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Deletion rate | compliers (actual AI users) |  | main | ✓ | 436 |  |  | -1.169*** | 0.093 | *** | Table A.8, col Delete rate, row Actual AI use (2SLS CACE) |
| T1 | C |  | Paste detected | compliers (actual AI users) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Paste, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Paste detected | compliers (actual AI users) |  | main | ✓ | 436 |  |  | 1.194*** | 0.093 | *** | Table A.8, col Paste, row Actual AI use (2SLS CACE) |
| T1 | C |  | Words | compliers (actual AI users) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Words, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Words | compliers (actual AI users) |  | main | ✓ | 436 |  |  | 0.598*** | 0.098 | *** | Table A.8, col Words, row Actual AI use (2SLS CACE) |
| T1 | C |  | Seconds per word | compliers (actual AI users) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Sec./word, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Seconds per word | compliers (actual AI users) |  | main | ✓ | 436 |  |  | -0.297*** | 0.104 | *** | Table A.8, col Sec./word, row Actual AI use (2SLS CACE) |
| T1 | C |  | Cut detected | compliers (actual AI users) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Cut, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Cut detected | compliers (actual AI users) |  | main | ✓ | 436 |  |  | -0.083 | 0.103 |  | Table A.8, col Cut, row Actual AI use (2SLS CACE) |
| T1 | C |  | Similarity to AI baseline | compliers (actual AI users) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col AI sim., row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Similarity to AI baseline | compliers (actual AI users) |  | main | ✓ | 436 |  |  | 0.568*** | 0.096 | *** | Table A.8, col AI sim., row Actual AI use (2SLS CACE) |
| T1 | C |  | Typos flag | compliers (actual AI users) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Typos, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Typos flag | compliers (actual AI users) |  | main | ✓ | 436 |  |  | -0.765*** | 0.097 | *** | Table A.8, col Typos, row Actual AI use (2SLS CACE) |
| T1 | C |  | Peer originality | compliers (actual AI users) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Peer orig., row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Peer originality | compliers (actual AI users) |  | main | ✓ | 436 |  |  | -0.240** | 0.101 | ** | Table A.8, col Peer orig., row Actual AI use (2SLS CACE) |
| T1 | C |  | Creativity index | compliers (actual AI users) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Creativ. index, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Creativity index | compliers (actual AI users) |  | main | ✓ | 436 |  |  | -0.530*** | 0.097 | *** | Table A.8, col Creativ. index, row Actual AI use (2SLS CACE) |
| T1 | C |  | Lexical Yule's K | compliers (actual AI users) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col Yule's K, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Lexical Yule's K | compliers (actual AI users) |  | main | ✓ | 436 |  |  | -0.413*** | 0.096 | *** | Table A.8, col Yule's K, row Actual AI use (2SLS CACE) |
| T1 | C |  | Lexical TTR | compliers (actual AI users) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col TTR, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Lexical TTR | compliers (actual AI users) |  | main | ✓ | 436 |  |  | 0.204** | 0.097 | ** | Table A.8, col TTR, row Actual AI use (2SLS CACE) |
| T1 | C |  | N-gram novelty share | compliers (actual AI users) |  | reference | ✓ | 428 |  |  |  |  |  | Table A.8, col N-gram nov., row Actual AI use (2SLS CACE) |
| T1 | T1 | C | N-gram novelty share | compliers (actual AI users) |  | main | ✓ | 436 |  |  | -0.488*** | 0.096 | *** | Table A.8, col N-gram nov., row Actual AI use (2SLS CACE) |
| T1 | T4 | C | Keystroke / char ratio | full sample |  | main | ✓ | 406 |  |  | -1.849*** | 0.026 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Key/char, row AI agent |
| T1 | T4 | C | Deletion rate | full sample |  | main | ✓ | 406 |  |  | -1.481*** | 0.045 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Delete rate, row AI agent |
| T1 | T4 | C | Paste detected | full sample |  | main | ✓ | 406 |  |  | -0.321*** | 0.067 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Paste, row AI agent |
| T1 | T4 | C | Words | full sample |  | main | ✓ | 406 |  |  | 0.792*** | 0.062 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Words, row AI agent |
| T1 | T4 | C | Seconds per word | full sample |  | main | ✓ | 406 |  |  | -1.357*** | 0.05 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Sec./word, row AI agent |
| T1 | T4 | C | Cut detected | full sample |  | main | ✓ | 406 |  |  | -0.137** | 0.069 | ** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Cut, row AI agent |
| T1 | T4 | C | Similarity to AI baseline | full sample |  | main | ✓ | 406 |  |  | 1.552*** | 0.04 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col AI sim., row AI agent |
| T1 | T4 | C | Typos flag | full sample |  | main | ✓ | 406 |  |  | -1.153*** | 0.055 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Typos, row AI agent |
| T1 | T4 | C | Peer originality | full sample |  | main | ✓ | 406 |  |  | -1.464*** | 0.046 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Peer orig., row AI agent |
| T1 | T4 | C | Creativity index | full sample |  | main | ✓ | 406 |  |  | -1.508*** | 0.041 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Creativ. index, row AI agent |
| T1 | T4 | C | Lexical Yule's K | full sample |  | main | ✓ | 406 |  |  | -0.835*** | 0.058 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Yule's K, row AI agent |
| T1 | T4 | C | Lexical TTR | full sample |  | main | ✓ | 406 |  |  | 0.456*** | 0.063 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col TTR, row AI agent |
| T1 | T4 | C | N-gram novelty share | full sample |  | main | ✓ | 406 |  |  | -1.075*** | 0.053 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col N-gram nov., row AI agent |
| T1 | C |  | Similarity to AI baseline | High prior familiarity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | High prior familiarity |  | main | ✓ |  |  |  | 0.492 |  |  | text |
| T1 | C |  | Similarity to AI baseline | High prior familiarity (compliers) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | High prior familiarity (compliers) |  | main | ✓ |  |  |  | 0.659 |  |  | text |
| T1 | C |  | Similarity to AI baseline | Low prior familiarity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | Low prior familiarity |  | main | ✓ |  |  |  | 0.125 |  |  | text |
| T1 | C |  | Similarity to AI baseline | Low prior familiarity (compliers) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | Low prior familiarity (compliers) |  | main | ✓ |  |  |  | 0.236 |  |  | text |

### Checks: 8 failing, 205 warnings

- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 428 does not appear in its quote
- **fail** `tasks[0].arms[4].n_arm` number_not_in_quote: n_arm = 406 does not appear in its quote
- **fail** `tasks[0].arms[5].n_arm` number_not_in_quote: n_arm = 553 does not appear in its quote
- **fail** `tasks[0].results[90].effect:se` number_not_in_quote: se = 0.067 does not appear in its quote
- **fail** `tasks[0].results[91].effect:se` number_not_in_quote: se = 0.062 does not appear in its quote
- **fail** `tasks[0].results[93].effect:se` number_not_in_quote: se = 0.069 does not appear in its quote
- **fail** `tasks[0].results[95].effect:se` number_not_in_quote: se = 0.055 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 2677 exceeds sample_size 1718
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 499 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 500 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 499 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 435 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 452 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.062 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.069 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.068 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` n_not_in_quote: n_obs = 864 is not in the quote (counts are often stated elsewhere)
- …

## Stability across runs (primary vs r2)

- tasks: 0 of 1 aligned (2 in r2); arms 6 of 6; outcomes 20 of 20
- estimands: 166 in both runs, 28 only here, 6 only in r2
- estimates: 26 stable, 38 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 0/0, arms 0/0
- design cells over 0 runs and the primary: 59 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_E1_A2: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[3]`: estimate est_E2_A2: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[5]`: estimate est_E3_A2: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[6]`: estimate est_E4_A3: run r2 gives role=robustness
- `tasks[0].results[7]`: estimate est_E5_A3: run r2 gives role=robustness
- `tasks[0].results[8]`: estimate est_E6_A3: run r2 gives role=robustness
- `tasks[0].results[9]`: estimate est_E7_A3: run r2 gives role=robustness
- `tasks[0].results[10]`: estimate est_E8_A3: run r2 gives role=robustness
- `tasks[0].results[11]`: estimate est_E9_A3: run r2 gives role=robustness
- `tasks[0].results[13]`: estimate est_E10_A4: run r2 gives mean_ref=88.4, mean_treat=88.6, effect_value=0.2, ci_low=-5.1, ci_high=5.5, role=robustness
- `tasks[0].results[15]`: estimate est_E11_A4: run r2 gives mean_ref=85.4, mean_treat=91.2, effect_value=5.8, ci_low=-0.3, ci_high=11.9, role=robustness
- `tasks[0].results[17]`: estimate est_E12_A4: run r2 gives mean_ref=85.5, mean_treat=88.2, effect_value=2.7, ci_low=-3.7, ci_high=9.1, role=robustness
- `tasks[0].results[19]`: estimate est_E13_A4: run r2 gives mean_ref=88.1, mean_treat=90.6, effect_value=2.6, ci_low=-4.0, ci_high=9.2, role=robustness
- `tasks[0].results[21]`: estimate est_E14_A4: run r2 gives mean_ref=93.5, mean_treat=97.3, effect_value=3.8, ci_low=-5.0, ci_high=12.7, role=robustness
- `tasks[0].results[23]`: estimate est_E15_A4: run r2 gives mean_ref=87.8, mean_treat=88.3, effect_value=0.5, ci_low=-7.3, ci_high=8.3, role=robustness
- `tasks[0].results[25]`: estimate est_E16_A4: run r2 gives mean_ref=86.5, mean_treat=85.4, effect_value=-1.2, ci_low=-7.0, ci_high=4.6, role=robustness
- `tasks[0].results[27]`: estimate est_E17_A4: run r2 gives mean_ref=83.4, mean_treat=86.3, effect_value=2.9, ci_low=-3.9, ci_high=9.7, role=robustness
- `tasks[0].results[29]`: estimate est_E18_A4: run r2 gives mean_ref=83.6, mean_treat=85.2, effect_value=1.6, ci_low=-5.3, ci_high=8.4, role=robustness
- `tasks[0].results[31]`: estimate est_E19_A4: run r2 gives mean_ref=86.9, mean_treat=87.5, effect_value=0.6, ci_low=-6.6, ci_high=7.7, role=robustness
- `tasks[0].results[33]`: estimate est_E20_A4: run r2 gives mean_ref=91.3, mean_treat=94.6, effect_value=3.3, ci_low=-7.7, ci_high=14.2, role=robustness
- `tasks[0].results[35]`: estimate est_E21_A4: run r2 gives mean_ref=86.5, mean_treat=85.8, effect_value=-0.7, ci_low=-9.0, ci_high=7.7, role=robustness
- `tasks[0].results[63]`: estimate est_E35_A8: run r2 gives n_treat=294
- `tasks[0].results[65]`: estimate est_E36_A8: run r2 gives n_treat=294
- `tasks[0].results[67]`: estimate est_E37_A8: run r2 gives n_treat=294
- `tasks[0].results[69]`: estimate est_E38_A8: run r2 gives n_treat=294
- `tasks[0].results[71]`: estimate est_E39_A8: run r2 gives n_treat=294
- `tasks[0].results[73]`: estimate est_E40_A8: run r2 gives n_treat=294
- `tasks[0].results[75]`: estimate est_E41_A8: run r2 gives n_treat=294
- `tasks[0].results[77]`: estimate est_E42_A8: run r2 gives n_treat=294
- `tasks[0].results[79]`: estimate est_E43_A8: run r2 gives n_treat=294
- `tasks[0].results[81]`: estimate est_E44_A8: run r2 gives n_treat=294
- `tasks[0].results[83]`: estimate est_E45_A8: run r2 gives n_treat=294
- `tasks[0].results[85]`: estimate est_E46_A8: run r2 gives n_treat=294
- `tasks[0].results[87]`: estimate est_E47_A8: run r2 gives n_treat=294
- `tasks[0].results[102]`: estimate est_E124_text: run r2 gives role=supporting
- `tasks[0].results[104]`: estimate est_E150_text: run r2 gives role=supporting
- `tasks[0].results[106]`: estimate est_E137_text: run r2 gives role=supporting
- `tasks[0].results[108]`: estimate est_E163_text: run r2 gives role=supporting
- `tasks`: 1 tasks in the primary run, 2 in run r2
- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'worker_household_survey') (1)
- `study.sample_size`: 1718 by 2 of 3 readings; also 864 (1)
- `study.incentivized`: 'not_stated' by 2 of 3 readings; also yes (1)
