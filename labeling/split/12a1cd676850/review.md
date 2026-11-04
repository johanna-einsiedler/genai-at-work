# Split extraction, a trial — Tracing AI Assistance and AI Agents in Survey Research (12a1cd676850)

Four passes run 2026-11-04 05:27 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 397,423 input and 160,128 output tokens, about $2.72. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Open-ended summary task | Respondents read a short article, wrote a summary and headline, and answered a comprehension question. | Human respondents from CloudResearch Connect and browser-based synthetic AI agents. | p. 11 ✓ “In the survey, respondents completed a short survey that included an open-ended task: they read a brief article and then wrote a short summary in their own words.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Baseline Control | Instructed not to use external AI tools | Human respondents | 428 | p. 12 ✓ “respondents assigned to the blocked-AI control condition (n=428)” | p. 11 ✓ “In the control condition, respondents were instructed not to use external AI tools.” |
| T1 | T1 |  |  | AI assistance (AI only) | Optional embedded AI writing assistant | Human respondents | 436 | p. 12 ✓ “respondents assigned to the standard AI-access condition (n=436)” | p. 11 ✓ “In the treatment condition, respondents were informed that an AI writing assistant was available and that its use was entirely optional.” |
| T2 | T1 |  |  | AI assistance + employer intent | Embedded AI writing assistant with long-term automation framing (employer intent) | Human respondents | 416 | p. 12 ✓ “a long-term automation framing condition (n = 416)” | p. 12 ✓ “The broader experiment also included two additional treatment arms that varied the framing and perceived quality of the AI tool. Because those conditions served different substantive purposes... a long-term automation framing condition” |
| T3 | T1 |  |  | AI assistance (low quality) | Low-quality embedded AI writing assistant | Human respondents | 438 | p. 12 ✓ “and a low-quality AI condition (n = 438)” | p. 12 ✓ “and a low-quality AI condition” |
| T4 | T1 |  |  | GPT AI agent | Scripted browser-based agent using gpt-4o-mini | Synthetic agents | 406 | p. 20 ✓ “The agent export contains 543 records: 406 have valid generated summaries and enter the agent analyses” | p. 14 ✓ “we administered the same instrument to a scripted browserbased agent usinggpt-4o-mini” |
| T5 | T1 |  |  | Qwen AI agent | Scripted browser-based agent using Qwen3 4B | Synthetic agents | 553 | p. 46 ✓ “This leaves 553 substantive Qwen-agent responses” | p. 20 ✓ “We also repeat the automated-agent benchmark using Qwen3 4B in place of gpt-4o-mini” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Keystroke / char ratio | ratio | neutral | behaviour |  | other | worker | JavaScript instrumentation of survey text box | p. 4 ✓ “keystroke-to-character ratios and deletion rates decline” |
| O2 | Deletion rate | rate | neutral | behaviour |  | other | worker | JavaScript instrumentation of survey text box | p. 4 ✓ “keystroke-to-character ratios and deletion rates decline” |
| O3 | Paste detected | binary indicator | neutral | behaviour |  | other | worker | JavaScript instrumentation of survey text box | p. 4 ✓ “paste activity increases” |
| O4 | Words | count | neutral | performance | output_count | productivity_time | output | Word count of submitted summary | p. 4 ✓ “respondents offered AI assistance submit longer and cleaner answers” |
| O5 | Seconds per word | seconds | down | performance | duration | productivity_time | worker | Task time divided by word count | p. 7 ✓ “task time, seconds per word, keystrokes” |
| O6 | Cut detected | binary indicator | neutral | behaviour |  | other | worker | JavaScript instrumentation of survey text box | p. 14 ✓ “cut/paste activity.” |
| O7 | Similarity to AI baseline | cosine similarity | neutral | performance | other | other | output | Embeddings of submitted text compared to prompt-specific AI benchmark | p. 4 ✓ “similarity to prompt-specific AI benchmarks” |
| O8 | Similarity to article | cosine similarity | neutral | performance | other | other | output | Embeddings of submitted text compared to original article | p. 18 ✓ “Similarity between the participant’s response and the original article text, reflecting topical faithfulness.” |
| O9 | Typos flag | binary indicator | down | performance | error_count | productivity_quality | output | LLM judge assessment of typos | p. 14 ✓ “whether evaluators identified typos.” |
| O10 | Clarity / coherence | 1-5 rating | up | performance | rating | productivity_quality | output | LLM judge assessment | p. 15 ✓ “Each participant summary is scored against the reference article on clarity and coherence” |
| O11 | Accuracy | 1-5 rating | up | performance | rating | productivity_quality | output | LLM judge assessment | p. 15 ✓ “factual accuracy, use of own words, and typographical quality.” |
| O12 | Peer originality | standardized distance | up | performance | dispersion | performance_dispersion | output | Cosine distance to centroid of peer response embeddings | p. 9 ✓ “peer originality, defined as the cosine distance—one minus cosine similarity—between each response’s embedding and the centroid of the embeddings for eligible responses.” |
| O13 | Creativity index | index | up | performance | rating | productivity_quality | output | Composite of distinctiveness indicators | p. 15 ✓ “These originality components are aggregated into a composite Creativity Index” |
| O14 | Lexical Yule's K | statistic | down | performance | other | other | output | Vocabulary richness algorithm | p. 9 ✓ “Measures such as the type-token ratio, Yule’s K, and n-gram novelty capture how varied or formulaic the writing is.” |
| O15 | Lexical TTR | ratio | up | performance | other | other | output | Type-token ratio | p. 9 ✓ “Measures such as the type-token ratio, Yule’s K, and n-gram novelty capture how varied or formulaic the writing is.” |
| O16 | N-gram novelty share | share | up | performance | other | other | output | Share of bigrams and trigrams not in article text | p. 9 ✓ “Measures such as the type-token ratio, Yule’s K, and n-gram novelty capture how varied or formulaic the writing is.” |
| O17 | Comprehension accuracy | binary indicator | up | learning |  | productivity_quality | worker | Response to comprehension question | p. 11 ✓ “After completing the writing task, participants answered a comprehension question about the article.” |
| O18 | Submitted written response | rate | up | behaviour |  | other | worker | Survey log | p. 12 ✓ “Text-submission and final-completion rates did not differ significantly” |
| O19 | Final survey completion | rate | up | behaviour |  | other | worker | Survey log | p. 12 ✓ “Text-submission and final-completion rates did not differ significantly” |
| O20 | Final completion among text submitters | rate | up | behaviour |  | other | worker | Survey log | p. 27 ✓ “Among respondents who submitted text, the AI-assistance group was 1.9 percentage points less likely to complete the remaining survey” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai | itt | Table A.2, Table A.3 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for full sample | p. 27 ✓ “To assess whether attrition differed across experimental conditions, Table A.1 reports retention at each stage by randomized assignment.” |
| E2 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai | itt | Table A.2, Table A.3 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for full sample | p. 27 ✓ “To assess whether attrition differed across experimental conditions, Table A.1 reports retention at each stage by randomized assignment.” |
| E3 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai | itt | Table A.2, Table A.3 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final completion among text submitters, for full sample | p. 27 ✓ “To assess whether attrition differed across experimental conditions, Table A.1 reports retention at each stage by randomized assignment.” |
| E4 | T1 | T2 vs C | O18 | full sample |  | ai_vs_no_ai | itt | Table A.3 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Submitted written response, for full sample | p. 27 ✓ “For completeness, Table A.3 compares every treatment arm with Control.” |
| E5 | T1 | T2 vs C | O19 | full sample |  | ai_vs_no_ai | itt | Table A.3 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Final survey completion, for full sample | p. 27 ✓ “For completeness, Table A.3 compares every treatment arm with Control.” |
| E6 | T1 | T2 vs C | O20 | full sample |  | ai_vs_no_ai | itt | Table A.3 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Final completion among text submitters, for full sample | p. 27 ✓ “For completeness, Table A.3 compares every treatment arm with Control.” |
| E7 | T1 | T3 vs C | O18 | full sample |  | ai_vs_no_ai | itt | Table A.3 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Submitted written response, for full sample | p. 27 ✓ “For completeness, Table A.3 compares every treatment arm with Control.” |
| E8 | T1 | T3 vs C | O19 | full sample |  | ai_vs_no_ai | itt | Table A.3 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Final survey completion, for full sample | p. 27 ✓ “For completeness, Table A.3 compares every treatment arm with Control.” |
| E9 | T1 | T3 vs C | O20 | full sample |  | ai_vs_no_ai | itt | Table A.3 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Final completion among text submitters, for full sample | p. 27 ✓ “For completeness, Table A.3 compares every treatment arm with Control.” |
| E10 | T1 | T1 vs C | O18 | Female |  | ai_vs_no_ai | itt | Table A.4 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for Female | p. 27 ✓ “We also examined whether standard AI assistance differentially affected retention among groups that may face greater barriers to completing the task.” |
| E11 | T1 | T1 vs C | O18 | Age 46 or older |  | ai_vs_no_ai | itt | Table A.4 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for Age 46 or older | p. 27 ✓ “We also examined whether standard AI assistance differentially affected retention among groups that may face greater barriers to completing the task.” |
| E12 | T1 | T1 vs C | O18 | No bachelor’s degree |  | ai_vs_no_ai | itt | Table A.4 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for No bachelor’s degree | p. 27 ✓ “We also examined whether standard AI assistance differentially affected retention among groups that may face greater barriers to completing the task.” |
| E13 | T1 | T1 vs C | O18 | Non-White |  | ai_vs_no_ai | itt | Table A.4 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for Non-White | p. 27 ✓ “We also examined whether standard AI assistance differentially affected retention among groups that may face greater barriers to completing the task.” |
| E14 | T1 | T1 vs C | O18 | Hispanic/Latino |  | ai_vs_no_ai | itt | Table A.4 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for Hispanic/Latino | p. 27 ✓ “We also examined whether standard AI assistance differentially affected retention among groups that may face greater barriers to completing the task.” |
| E15 | T1 | T1 vs C | O18 | Not currently working |  | ai_vs_no_ai | itt | Table A.4 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for Not currently working | p. 27 ✓ “We also examined whether standard AI assistance differentially affected retention among groups that may face greater barriers to completing the task.” |
| E16 | T1 | T1 vs C | O19 | Female |  | ai_vs_no_ai | itt | Table A.4 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for Female | p. 27 ✓ “We also examined whether standard AI assistance differentially affected retention among groups that may face greater barriers to completing the task.” |
| E17 | T1 | T1 vs C | O19 | Age 46 or older |  | ai_vs_no_ai | itt | Table A.4 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for Age 46 or older | p. 27 ✓ “We also examined whether standard AI assistance differentially affected retention among groups that may face greater barriers to completing the task.” |
| E18 | T1 | T1 vs C | O19 | No bachelor’s degree |  | ai_vs_no_ai | itt | Table A.4 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for No bachelor’s degree | p. 27 ✓ “We also examined whether standard AI assistance differentially affected retention among groups that may face greater barriers to completing the task.” |
| E19 | T1 | T1 vs C | O19 | Non-White |  | ai_vs_no_ai | itt | Table A.4 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for Non-White | p. 27 ✓ “We also examined whether standard AI assistance differentially affected retention among groups that may face greater barriers to completing the task.” |
| E20 | T1 | T1 vs C | O19 | Hispanic/Latino |  | ai_vs_no_ai | itt | Table A.4 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for Hispanic/Latino | p. 27 ✓ “We also examined whether standard AI assistance differentially affected retention among groups that may face greater barriers to completing the task.” |
| E21 | T1 | T1 vs C | O19 | Not currently working |  | ai_vs_no_ai | itt | Table A.4 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for Not currently working | p. 27 ✓ “We also examined whether standard AI assistance differentially affected retention among groups that may face greater barriers to completing the task.” |
| E22 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Keystroke / char ratio, for full sample | p. 12 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E23 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Deletion rate, for full sample | p. 12 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E24 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Paste detected, for full sample | p. 12 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E25 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Words, for full sample | p. 12 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E26 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Seconds per word, for full sample | p. 12 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E27 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Cut detected, for full sample | p. 12 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E28 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to AI baseline, for full sample | p. 12 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E29 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Typos flag, for full sample | p. 12 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E30 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Peer originality, for full sample | p. 12 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E31 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Creativity index, for full sample | p. 12 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E32 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical Yule's K, for full sample | p. 12 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E33 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical TTR, for full sample | p. 12 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E34 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai | itt | Figure 3, Table A.7, Figure A.21, Figure A.22 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on N-gram novelty share, for full sample | p. 12 ✓ “Figure 3 reports two estimates for each standardized outcome, adjusting for article topic. The intent-to-treat estimate captures the causal effect of offering access to the AI assistant.” |
| E35 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Keystroke / char ratio, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E36 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Deletion rate, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E37 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Paste detected, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E38 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Words, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E39 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Seconds per word, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E40 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Cut detected, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E41 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8, Figure A.30, Figure A.31 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to AI baseline, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E42 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8, Figure A.30, Figure A.31 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Typos flag, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E43 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Peer originality, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E44 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Creativity index, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E45 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical Yule's K, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E46 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical TTR, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E47 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table A.8 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on N-gram novelty share, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E48 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Figure A.21, Figure A.22 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to article, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E49 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai | itt | Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Clarity / coherence, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E50 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai | itt | Figure A.21, Figure A.22, Figure A.30, Figure A.31 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Accuracy, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E51 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai | tot | Figure A.30, Figure A.31 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Clarity / coherence, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E52 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai | tot | Figure A.30, Figure A.31 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Accuracy, for full sample | p. 12 ✓ “we also estimate the effect of actual chatbot use through two-stage least squares, using randomized assignment as an instrument.” |
| E53 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Keystroke / char ratio, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E54 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Deletion rate, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E55 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Paste detected, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E56 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Words, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E57 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Seconds per word, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E58 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Cut detected, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E59 | T1 | T2 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Similarity to AI baseline, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E60 | T1 | T2 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Similarity to article, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E61 | T1 | T2 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Typos flag, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E62 | T1 | T2 vs C | O10 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Clarity / coherence, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E63 | T1 | T2 vs C | O11 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Accuracy, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E64 | T1 | T2 vs C | O12 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Peer originality, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E65 | T1 | T2 vs C | O13 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Creativity index, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E66 | T1 | T2 vs C | O14 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Lexical Yule's K, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E67 | T1 | T2 vs C | O15 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Lexical TTR, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E68 | T1 | T2 vs C | O16 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on N-gram novelty share, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E69 | T1 | T3 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Keystroke / char ratio, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E70 | T1 | T3 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Deletion rate, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E71 | T1 | T3 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Paste detected, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E72 | T1 | T3 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Words, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E73 | T1 | T3 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Seconds per word, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E74 | T1 | T3 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Cut detected, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E75 | T1 | T3 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Similarity to AI baseline, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E76 | T1 | T3 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Similarity to article, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E77 | T1 | T3 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Typos flag, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E78 | T1 | T3 vs C | O10 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Clarity / coherence, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E79 | T1 | T3 vs C | O11 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Accuracy, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E80 | T1 | T3 vs C | O12 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Peer originality, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E81 | T1 | T3 vs C | O13 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Creativity index, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E82 | T1 | T3 vs C | O14 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Lexical Yule's K, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E83 | T1 | T3 vs C | O15 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Lexical TTR, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E84 | T1 | T3 vs C | O16 | full sample |  | ai_vs_no_ai | itt | Figure A.21 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on N-gram novelty share, for full sample | p. 32 ✓ “Figure A.21 reports the extended benchmark coefficient plot for the original human sample, comparing each AI treatment arm separately to the same baseline control group.” |
| E85 | T1 | T4 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Figure A.16, Table A.9, Figure A.34 | In Open-ended summary task, GPT AI agent versus Baseline Control on Keystroke / char ratio, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E86 | T1 | T4 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Figure A.16, Table A.9, Figure A.34 | In Open-ended summary task, GPT AI agent versus Baseline Control on Deletion rate, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E87 | T1 | T4 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Figure A.16, Table A.9, Figure A.34 | In Open-ended summary task, GPT AI agent versus Baseline Control on Paste detected, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E88 | T1 | T4 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Figure A.16, Table A.9, Figure A.34 | In Open-ended summary task, GPT AI agent versus Baseline Control on Words, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E89 | T1 | T4 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Figure A.16, Table A.9, Figure A.34 | In Open-ended summary task, GPT AI agent versus Baseline Control on Seconds per word, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E90 | T1 | T4 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Figure A.16, Table A.9, Figure A.34 | In Open-ended summary task, GPT AI agent versus Baseline Control on Cut detected, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E91 | T1 | T4 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Figure A.16, Table A.9, Figure A.30, Figure A.31, Figure A.34 | In Open-ended summary task, GPT AI agent versus Baseline Control on Similarity to AI baseline, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E92 | T1 | T4 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure A.16, Table A.9, Figure A.30, Figure A.31, Figure A.34 | In Open-ended summary task, GPT AI agent versus Baseline Control on Typos flag, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E93 | T1 | T4 vs C | O10 | full sample |  | ai_vs_no_ai | itt | Figure A.30, Figure A.31 | In Open-ended summary task, GPT AI agent versus Baseline Control on Clarity / coherence, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E94 | T1 | T4 vs C | O11 | full sample |  | ai_vs_no_ai | itt | Figure A.30, Figure A.31 | In Open-ended summary task, GPT AI agent versus Baseline Control on Accuracy, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E95 | T1 | T4 vs C | O12 | full sample |  | ai_vs_no_ai | itt | Figure A.16, Table A.9, Figure A.34 | In Open-ended summary task, GPT AI agent versus Baseline Control on Peer originality, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E96 | T1 | T4 vs C | O13 | full sample |  | ai_vs_no_ai | itt | Figure A.16, Table A.9, Figure A.34 | In Open-ended summary task, GPT AI agent versus Baseline Control on Creativity index, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E97 | T1 | T4 vs C | O14 | full sample |  | ai_vs_no_ai | itt | Figure A.16, Table A.9, Figure A.34 | In Open-ended summary task, GPT AI agent versus Baseline Control on Lexical Yule's K, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E98 | T1 | T4 vs C | O15 | full sample |  | ai_vs_no_ai | itt | Figure A.16, Table A.9, Figure A.34 | In Open-ended summary task, GPT AI agent versus Baseline Control on Lexical TTR, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E99 | T1 | T4 vs C | O16 | full sample |  | ai_vs_no_ai | itt | Figure A.16, Table A.9, Figure A.34 | In Open-ended summary task, GPT AI agent versus Baseline Control on N-gram novelty share, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E100 | T1 | T5 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Figure A.34 | In Open-ended summary task, Qwen AI agent versus Baseline Control on Keystroke / char ratio, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E101 | T1 | T5 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Figure A.34 | In Open-ended summary task, Qwen AI agent versus Baseline Control on Deletion rate, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E102 | T1 | T5 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Figure A.34 | In Open-ended summary task, Qwen AI agent versus Baseline Control on Paste detected, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E103 | T1 | T5 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Figure A.34 | In Open-ended summary task, Qwen AI agent versus Baseline Control on Words, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E104 | T1 | T5 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Figure A.34 | In Open-ended summary task, Qwen AI agent versus Baseline Control on Seconds per word, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E105 | T1 | T5 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Figure A.34 | In Open-ended summary task, Qwen AI agent versus Baseline Control on Cut detected, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E106 | T1 | T5 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Figure A.34 | In Open-ended summary task, Qwen AI agent versus Baseline Control on Similarity to AI baseline, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E107 | T1 | T5 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure A.34 | In Open-ended summary task, Qwen AI agent versus Baseline Control on Typos flag, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E108 | T1 | T5 vs C | O12 | full sample |  | ai_vs_no_ai | itt | Figure A.34 | In Open-ended summary task, Qwen AI agent versus Baseline Control on Peer originality, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E109 | T1 | T5 vs C | O13 | full sample |  | ai_vs_no_ai | itt | Figure A.34 | In Open-ended summary task, Qwen AI agent versus Baseline Control on Creativity index, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E110 | T1 | T5 vs C | O14 | full sample |  | ai_vs_no_ai | itt | Figure A.34 | In Open-ended summary task, Qwen AI agent versus Baseline Control on Lexical Yule's K, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E111 | T1 | T5 vs C | O15 | full sample |  | ai_vs_no_ai | itt | Figure A.34 | In Open-ended summary task, Qwen AI agent versus Baseline Control on Lexical TTR, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E112 | T1 | T5 vs C | O16 | full sample |  | ai_vs_no_ai | itt | Figure A.34 | In Open-ended summary task, Qwen AI agent versus Baseline Control on N-gram novelty share, for full sample | p. 14 ✓ “Relative to unaided human responses, the agent completions extended the patterns observed among AI-assisted respondents” |
| E113 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai | itt | Figure A.23 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Comprehension accuracy, for full sample | p. 33 ✓ “Figure A.23: Comprehension accuracy across AI conditions relative to human control.” |
| E114 | T1 | T2 vs C | O17 | full sample |  | ai_vs_no_ai | itt | Figure A.23 | In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Comprehension accuracy, for full sample | p. 33 ✓ “Figure A.23: Comprehension accuracy across AI conditions relative to human control.” |
| E115 | T1 | T3 vs C | O17 | full sample |  | ai_vs_no_ai | itt | Figure A.23 | In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Comprehension accuracy, for full sample | p. 33 ✓ “Figure A.23: Comprehension accuracy across AI conditions relative to human control.” |
| E116 | T1 | T4 vs C | O17 | full sample |  | ai_vs_no_ai | itt | Figure A.23 | In Open-ended summary task, GPT AI agent versus Baseline Control on Comprehension accuracy, for full sample | p. 33 ✓ “Figure A.23: Comprehension accuracy across AI conditions relative to human control.” |
| E117 | T1 | T1 vs C | O1 | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Keystroke / char ratio, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E118 | T1 | T1 vs C | O2 | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Deletion rate, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E119 | T1 | T1 vs C | O3 | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Paste detected, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E120 | T1 | T1 vs C | O4 | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Words, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E121 | T1 | T1 vs C | O5 | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Seconds per word, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E122 | T1 | T1 vs C | O6 | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Cut detected, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E123 | T1 | T1 vs C | O7 | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to AI baseline, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E124 | T1 | T1 vs C | O9 | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Typos flag, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E125 | T1 | T1 vs C | O12 | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Peer originality, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E126 | T1 | T1 vs C | O13 | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Creativity index, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E127 | T1 | T1 vs C | O14 | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical Yule's K, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E128 | T1 | T1 vs C | O15 | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical TTR, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E129 | T1 | T1 vs C | O16 | High prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on N-gram novelty share, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E130 | T1 | T1 vs C | O1 | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Keystroke / char ratio, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E131 | T1 | T1 vs C | O2 | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Deletion rate, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E132 | T1 | T1 vs C | O3 | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Paste detected, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E133 | T1 | T1 vs C | O4 | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Words, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E134 | T1 | T1 vs C | O5 | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Seconds per word, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E135 | T1 | T1 vs C | O6 | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Cut detected, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E136 | T1 | T1 vs C | O7 | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to AI baseline, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E137 | T1 | T1 vs C | O9 | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Typos flag, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E138 | T1 | T1 vs C | O12 | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Peer originality, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E139 | T1 | T1 vs C | O13 | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Creativity index, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E140 | T1 | T1 vs C | O14 | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical Yule's K, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E141 | T1 | T1 vs C | O15 | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical TTR, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E142 | T1 | T1 vs C | O16 | Low prior AI familiarity |  | ai_vs_no_ai | itt | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on N-gram novelty share, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E143 | T1 | T1 vs C | O1 | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Keystroke / char ratio, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E144 | T1 | T1 vs C | O2 | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Deletion rate, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E145 | T1 | T1 vs C | O3 | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Paste detected, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E146 | T1 | T1 vs C | O4 | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Words, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E147 | T1 | T1 vs C | O5 | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Seconds per word, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E148 | T1 | T1 vs C | O6 | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Cut detected, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E149 | T1 | T1 vs C | O7 | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to AI baseline, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E150 | T1 | T1 vs C | O9 | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Typos flag, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E151 | T1 | T1 vs C | O12 | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Peer originality, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E152 | T1 | T1 vs C | O13 | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Creativity index, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E153 | T1 | T1 vs C | O14 | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical Yule's K, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E154 | T1 | T1 vs C | O15 | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical TTR, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E155 | T1 | T1 vs C | O16 | High prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on N-gram novelty share, for High prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E156 | T1 | T1 vs C | O1 | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Keystroke / char ratio, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E157 | T1 | T1 vs C | O2 | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Deletion rate, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E158 | T1 | T1 vs C | O3 | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Paste detected, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E159 | T1 | T1 vs C | O4 | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Words, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E160 | T1 | T1 vs C | O5 | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Seconds per word, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E161 | T1 | T1 vs C | O6 | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Cut detected, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E162 | T1 | T1 vs C | O7 | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to AI baseline, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E163 | T1 | T1 vs C | O9 | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Typos flag, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E164 | T1 | T1 vs C | O12 | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Peer originality, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E165 | T1 | T1 vs C | O13 | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Creativity index, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E166 | T1 | T1 vs C | O14 | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical Yule's K, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E167 | T1 | T1 vs C | O15 | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical TTR, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |
| E168 | T1 | T1 vs C | O16 | Low prior AI familiarity |  | ai_vs_no_ai | tot | Figure A.35 | In Open-ended summary task, AI assistance (AI only) versus Baseline Control on N-gram novelty share, for Low prior AI familiarity | p. 48 ✓ “models estimated independently within each familiarity subgroup show that the principal behavioral and textual signals are not attenuated” |

## b. The exhibits as printed

### Table 1 (p. 7) — Table 1: Measure families in the framework

Cells found on the page: 0/0 (empty).

| Measure family | Illustrative measures | Authentication role |
|---|---|---|
| Behavior | Paste events, task time, seconds per word, keystrokes, extra keystrokes, deletions, keystroke-to-character ratio | Captures how the response was produced and whether it appears to have been drafted in the survey box. |
| Evaluation | Quality index, clarity/coherence, accuracy, typo indicators | Captures apparent response quality as supplementary evidence. |
| AI signature | Similarity to benchmark AI answer, title similarity to benchmark AI answer, novelty relative to AI benchmark | Measures proximity to prompt-specific AI output. |
| Creativity and originality | Peer originality, peer distance, creativity index, lexical diversity, n-gram novelty | Captures how distinctive the response remains relative to peers. |

### Table A.1 (p. 27) — Table A.1: Attrition and sample construction by randomized assignment arm

Cells found on the page: 25/25 (table_cells).

| Assignment arm | Assigned | Submitted text | Task attrition: no text | Text submitted; final incomplete | Final analysis |
|---|---|---|---|---|---|
| Control | 499 | 435 (87.2%) | 64 (12.8%) | 7 (1.4%) | 428 (85.8%) |
| AI assistance | 500 | 452 (90.4%) | 48 (9.6%) | 16 (3.2%) | 436 (87.2%) |
| AI assistance + employer intent | 500 | 430 (86.0%) | 70 (14.0%) | 14 (2.8%) | 416 (83.2%) |
| AI assistance (low quality) | 501 | 450 (89.8%) | 51 (10.2%) | 12 (2.4%) | 438 (87.4%) |
| Total | 2,000 | 1,767 (88.3%) | 233 (11.7%) | 49 (2.5%) | 1,718 (85.9%) |

*Notes:* Notes: Percentages use the number assigned to each experimental arm as the denominator. Task attrition indicates that the respondent was assigned to a condition but did not submit a written response. “Text submitted; final incomplete” identifies respondents who submitted text but did not complete the remainder of the survey. The final-analysis column contains respondents who both submitted text and completed the survey.

### Table A.2 (p. 28) — Table A.2: Tests of differential attrition

Cells found on the page: 21/21 (table_cells).

| Stage | Control retention | AI-assistance retention | Difference | 95% CI | Four-arm test | Omnibus p | Fisher p |
|---|---|---|---|---|---|---|---|
| Submitted written response | 87.2% | 90.4% | +3.2 pp | [-0.7, 7.1] | χ2(3) = 6.45 | .092 | .110 |
| Final survey completion | 85.8% | 87.2% | +1.4 pp | [-2.8, 5.7] | χ2(3) = 4.68 | .197 | .519 |
| Final completion among text submitters | 98.4% | 96.5% | -1.9 pp | [-4.0, 0.1] | χ2(3) = 3.56 | .313 | .090 |

*Notes:* Notes: Retention differences compare standard AI assistance with Control and are expressed in percentage points; positive estimates indicate higher retention under AI assistance. The four-arm columns report Pearson chi-squared tests comparing all randomized conditions. Fisherp-values test the standard AI-assistance-versus-Control comparison. The first two outcomes use all assigned respondents as the denominator. The third is conditional on having submitted a written response.

### Table A.3 (p. 28) — Table A.3: Pairwise retention comparisons with the control group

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

### Table A.4 (p. 29) — Table A.4: Subgroup heterogeneity in retention under AI assistance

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

### Table A.5 (p. 29) — Table A.5: Use of the study-provided AI assistant by randomized assignment arm

Cells found on the page: 15/15 (table_cells).

| Assignment arm | N | Chat users | Use rate | Mean messages (users) |
|---|---|---|---|---|
| Control | 428 | 0 | 0.0% | NA |
| AI assistance | 436 | 294 | 67.4% | 2.60 |
| AI assistance (low quality) | 438 | 284 | 64.8% | 2.76 |
| AI assistance + employer intent | 416 | 269 | 64.7% | 2.45 |

*Notes:* Notes: “Chat users” are respondents who submitted at least one nonempty message to the study-provided chatbot. The use rate is the proportion of respondents in each assignment arm who did so. Mean messages are calculated among chatbot users only. Control respondents did not have access to the study-provided chatbot; the table does not capture possible use of external AI tools.

### Table A.6 (p. 53) — Table A.6: False-positive and false-negative rates across classifier thresholds

Cells found on the page: 24/24 (table_cells).

| Comparison | Threshold 0.45 FPR | Threshold 0.45 FNR | Threshold 0.55 FPR | Threshold 0.55 FNR | Threshold 0.60 FPR | Threshold 0.60 FNR | Threshold 0.90 FPR | Threshold 0.90 FNR |
|---|---|---|---|---|---|---|---|---|
| AI Usage vs Control | 0.047 | 0.190 | 0.035 | 0.231 | 0.026 | 0.259 | 0.000 | 0.595 |
| AI Assistance vs Control | 0.126 | 0.335 | 0.049 | 0.374 | 0.042 | 0.388 | 0.005 | 0.562 |
| AI Agent or AI Assistance vs Control | 0.058 | 0.192 | 0.037 | 0.201 | 0.033 | 0.204 | 0.005 | 0.305 |

*Notes:* Notes: Each comparison uses OOF scores from its own best-performing classifier. A response is classified as positive when its score is greater than or equal to the stated threshold. FPR is the number of Baseline Control responses classified as positive divided by the total number of Baseline Control responses. FNR is the number of positive-class responses classified as Control divided by the total number of positive-class responses. The positive class is defined separately for each row as indicated by the comparison label.

### Table A.7 (p. 53) — Table A.7: Summary-only coefficient regressions: AI assistance (AI_only) vs Control (refers to Figure 3)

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

### Table A.8 (p. 54) — Table A.8: Effects of actual AI use on summary-task outcomes: 2SLS CACE estimates (refers to Figure 3)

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
| Excluded-instrument F (HC1) | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 | 893.1 |
| First-stage partial R2 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 | 0.507 |
| Topic FE | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

*Notes:* Notes: Each column reports a separate, exactly identified 2SLS regression. Actual AI use equals one when a respondent submitted at least one nonempty message to the provided chatbot. Random assignment to the AI-only treatment is used as an instrument for actual use. Outcomes are standardized within the pooled AI-only and control sample. All specifications include article-topic fixed effects and omit the Coloring topic. HC1 robust standard errors are reported in parentheses. Among the 436 final-analysis respondents assigned AI access, 294 (67.4%) used the chatbot; no control respondent had recorded use. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A.9 (p. 55) — Table A.9: Summary-only coefficient regressions: AI assistance and AI agent vs Baseline Control (refers to Figure A.16)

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

### Table A.10 (p. 64) — Table A.10: Standalone predictive power of indicators across AI-use classifiers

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
| Lexical Yule’s K (lower = more diverse) | 0.636 | 0.629 | 0.672 | 0.634 | 0.606 | 0.818 | 0.632 | 0.708 | 0.695 | 0.786 | 0.730 | 0.756 |
| N-gram novelty share (higher = more novel) | 0.603 | 0.609 | 0.495 | 0.547 | 0.555 | 0.795 | 0.450 | 0.576 | 0.723 | 0.813 | 0.638 | 0.717 |
| Peer originality (higher = more original) | 0.661 | 0.697 | 0.706 | 0.644 | 0.612 | 0.840 | 0.661 | 0.717 | 0.826 | 0.917 | 0.795 | 0.811 |
| Creativity index (higher = more creative) | 0.675 | 0.727 | 0.658 | 0.634 | 0.614 | 0.846 | 0.616 | 0.693 | 0.817 | 0.912 | 0.761 | 0.806 |

*Notes:* Notes: Each cell reports performance from a standalone cross-validated logistic-regression classifier estimated with a single indicator at a time. Columns report ROC-AUC, average precision, recall, and F1. AI only compares human AI_only responses to Baseline Control;Any AI compares all human AI-assistance arms (AI_only, AI_low, and AI_long_term) to Baseline Control;AI assistance or Agentcombines humanAI_only responses and all AI agent responses (N = 406) against Baseline Control. Indicators are grouped intoBehavior, AI signature, Evaluation, andCreativity and originality, matching the summary-only benchmark coefficient plot. Baseline Control hasN = 428; positive-class sample sizes areN = 436 for AI only,N = 1290 for Any AI, andN = 842 for AI assistance or Agent.

### Table A.11 (p. 67) — Table A.11: Models used in the experiment, annotation pipeline, and robustness analyses

Cells found on the page: 21/21 (table_cells).

| Model and project role | Exact project identifier | Access and license | Execution | Reported knowledge cutoff | Publisher | Language coverage |
|---|---|---|---|---|---|---|
| Generative models |  |  |  |  |  |  |
| GPT-4o mini | gpt-4o-mini | Closed weights; proprietary | Cloud; OpenAI API | October 1, 2023 | OpenAI | Multilingual. OpenAI does not provide an exhaustive language list. |
| Qwen3 4B Instruct | mlx-community/Qwen3-4B-Instruct-2507-4bit | Open weights; Apache License 2.0 | Local, Apple arm64; MLX-LM; 4-bit | Not disclosed for this checkpoint | Qwen Team / Alibaba Cloud | The Qwen3 family reports support for 119 languages and dialects; the exact 2507 model card does not separately enumerate them. |
| Llama 3.1 8B Instruct | mlx-community/Llama-3.1-8B-Instruct-4bit | Open weights; Meta Llama 3.1 Community License | Local, Apple arm64; MLX-LM; 4-bit | December 2023 | Meta | English, German, French, Italian, Portuguese, Hindi, Spanish, and Thai. |
| Mistral 7B Instruct v0.3 | mlx-community/Mistral-7B-Instruct-v0.3-4bit | Open weights; Apache License 2.0 | Local, Apple arm64; MLX-LM; 4-bit | Not disclosed | Mistral AI | The official v0.3 model card does not enumerate a supported-language set. |
| Shared embedding encoder (not an LLM) |  |  |  |  |  |  |
| all-MiniLM-L6-v2 | sentence-transformers/all-MiniLM-L6-v2 | Open weights; Apache License 2.0 | Local; Transformers / PyTorch | Not reported | Sentence Transformers | English |

*Notes:* Notes: GPT-4o mini was used for the respondent-facing assistant, the synthetic survey agent, the primary LLM-based evaluation measures, and the topic-specific AI benchmark summaries. Qwen, Llama, and Mistral were used only for robustness reannotation and model-specific benchmark generation. The MiniLM encoder It produced 384-dimensional, L2-normalized embeddings and was held fixed across the GPT-4o mini, Qwen, Llama, and Mistral comparisons. Official model documentation:GPT-4o mini; Qwen3 4B Instruct 2507; Llama 3.1 8B Instruct; Mistral 7B Instruct v0.3; and all-MiniLM-L6-v2.

### Figure 1 (p. 6) — Figure 1: Survey-embedded pipeline for measuring AI involvement in open-ended responses.

Diagram with no numerical data.

### Figure 2 (p. 9) — Figure 2: Embedding-based measures of AI proximity and response distinctiveness.

Diagram with no numerical data.

### Figure 3 (p. 13) — Figure 3: Standardized differences in summary-task outcomes between the human AI-only treatment and the human control group.

Shows coefficients of standardized differences across tasks.

| label | value |
|---|---|
| Baseline Control | N=428 |
| ITT: AI assistance | N=436 |
| 2SLS CACE: actual AI use (IV N=864) | N=864 |

Numbers found on the page: 3/3.

### Figure 4 (p. 16) — Figure 4: Empirical AI-assistance decision threshold and outcome sensitivity.

Bins and histograms shown, but no explicit text labels for effect/arm sizes inside the figure bounds.

### Figure A.1 (p. 31) — Figure A.1: Examples of interaction with the Embedded AI App

Screenshots.

### Figure A.2 (p. 32) — Figure A.2: Measurement pipeline for the open-ended authentication framework.

Diagram with no numerical data.

### Figure A.16 (p. 45) — Figure A.16: Standardized differences in summary-task outcomes for AI-assisted human responses and AI-agent responses, each relative to the human control group.

Shows standardized coefficients of differences across tasks relative to control group.

| label | value |
|---|---|
| Baseline Control | N=428 |
| ITT: AI assistance | N=436 |
| 2SLS CACE: actual AI use | IV N=864 |
| AI agent | N=406 |

Numbers found on the page: 4/4.

### Figure A.17 (p. 46) — Figure A.17: Synthetic-agent audit pipeline.

Diagram with no numerical data.

### Figure A.18 (p. 50) — Figure A.18: Empirical AI-assistance decision threshold and outcome sensitivity.

Bins and histograms shown, but no explicit text labels for effect/arm sizes inside the figure bounds.

### Figure A.19 (p. 51) — Figure A.19: Robustness of the empirical threshold to defining the positive class using observed AI use.

Bins and histograms shown, but no explicit text labels for effect/arm sizes inside the figure bounds.

### Figure A.20 (p. 52) — Figure A.20: Robustness of the empirical threshold to a combined AI-assistance and AI-agent positive class.

Bins and histograms shown, but no explicit text labels for effect/arm sizes inside the figure bounds.

### Figure A.21 (p. 56) — Figure A.21: Extended benchmark coefficients for human AI-treatment arms relative to baseline control.

Shows extended benchmark coefficients.

| label | value |
|---|---|
| Baseline Control | N=428 |
| AI only | N=436 |
| AI low quality | N=438 |
| AI assistance + employer intent | N=416 |

Numbers found on the page: 4/4.

### Figure A.22 (p. 57) — Figure A.22: Extended standardized differences in summary-task outcomes between the human AI-only treatment and the human control group.

Shows extended standardized differences.

| label | value |
|---|---|
| Baseline Control | N=428 |
| AI assistance | N=436 |

Numbers found on the page: 2/2.

### Figure A.23 (p. 57) — Figure A.23: Comprehension accuracy across AI conditions relative to human control.

Compares comprehension accuracy across conditions.

| label | value |
|---|---|
| AI only | N=436 |
| AI low quality | N=438 |
| AI assistance + employer intent | N=416 |
| AI agent | N=406 |
| Human control baseline | N=428, correct=87.6% |

Numbers found on the page: 5/5.

### Figure A.24 (p. 58) — Figure A.24: Top classifier combinations: AI assistance or AI agent vs. Baseline Control

Figure formatted as a table showing classifier metrics without sample sizes.

### Figure A.25 (p. 59) — Figure A.25: Classifier performance for actual AI usage versus Control

Figure formatted as a table showing classifier metrics without sample sizes.

### Figure A.26 (p. 60) — Figure A.26: AI-only assistance versus baseline control: classifier performance across feature-family combinations.

Figure formatted as a table showing classifier metrics without sample sizes.

### Figure A.27 (p. 61) — Figure A.27: Any AI assistance versus baseline control: classifier performance across feature-family combinations.

Figure formatted as a table showing classifier metrics without sample sizes.

### Figure A.28 (p. 62) — Figure A.28: Classifier performance across feature-family combinations: AI assistance or AI agent vs. Baseline Control

Figure formatted as a table showing classifier metrics without sample sizes.

### Figure A.29 (p. 64) — Figure A.29: AI agent versus human collected survey responses (sensitivity analysis excluding behavior features): classifier performance across feature-family combinations.

Figure formatted as a table showing classifier metrics without sample sizes.

### Figure A.30 (p. 68) — Figure A.30: Robustness of annotation-dependent estimates across GPT-4o mini and three open-weight language models

Compares evaluation outcomes across models.

| label | value |
|---|---|
| Baseline Control | N=428 |
| ITT: AI assistance | N=436 |
| 2SLS CACE: actual AI use | IV N=864 |
| AI agent | N=406 |

Numbers found on the page: 4/4.

### Figure A.31 (p. 69) — Figure A.31: Four-model composite estimates for annotation-dependent outcomes

Shows four-model composite estimates.

| label | value |
|---|---|
| Baseline Control | N=428 |
| ITT: AI assistance | N=436 |
| 2SLS CACE: actual AI use | IV N=864 |
| AI agent | N=406 |

Numbers found on the page: 4/4.

### Figure A.32 (p. 69) — Figure A.32: Classification performance across LLM measurement branches

Figure formatted as a table showing classifier metrics without sample sizes.

### Figure A.33 (p. 70) — Figure A.33: Five-branch classifier performance for actual AI usage versus Control

Figure formatted as a table showing classifier metrics without sample sizes.

### Figure A.34 (p. 72) — Figure A.34: CACE and AI-agent benchmark estimates: GPT versus Qwen

Compares CACE and AI-agent benchmark estimates across GPT and Qwen.

| label | value |
|---|---|
| Baseline Control | N=428 |
| ITT: AI assistance | N=436 |
| 2SLS CACE: actual AI use | IV N=864 |
| GPT AI agent | N=406 |
| Qwen AI agent | N=553 |

Numbers found on the page: 5/5.

### Figure A.35 (p. 73) — Figure A.35: Effects of AI assistance by prior AI familiarity

Reports ITT and CACE coefficients separated by AI familiarity.

| label | value |
|---|---|
| High familiarity | N=588 |
| Low familiarity | N=276 |

Numbers found on the page: 2/2.

### Numbers stated in the text

- p. 2 ✓ “Roughly one-third of crowdworkers report using LLMs to answer open-endedsurveyitems(Zhang, Xu, andAlvero2025); estimatesfromfieldedsurveysplacethe prevalence of likely AI assistance between 4.4% and 45% (Westwood and Frederick 2026; Panizza, Kyrychenko, and Roozenbeek 2026), while autonomous AI agents increasingly pass standard survey-quality checks (Westwood 2025).” — prevalence of AI assistance in surveys
- p. 13 ✓ “the 436 respondents assigned to standard AI access, 294, or 67.4%, submitted at least one nonempty message to the assistant.14” — chatbot usage rate
- p. 12 ✓ “For exam-ple, AI assistance reduces the keystrokes-per-character ratio by 1.040, a drop more than twice the control-group level.” — reduction in keystrokes-per-character ratio
- p. 14 ✓ “In the primary comparison between respondents assigned standard AI access and respondents assigned to the Baseline Control condition, the best-performing classifier achieved an out-of-fold ROC-AUC of 0.822 (Appendix A.26).” — classifier performance for standard AI access
- p. 14 ✓ “Performance was higher when the positive class was restricted to respondents with logged AI use (ROC-AUC = 0.918); that comparison conditions on post-assignment take-up and excludes assigned nonusers.” — classifier performance for logged AI use
- p. 15 ✓ “Applying this rule to the primary comparison between AI Access and Baseline Con-trol yields a threshold of 0.55.” — empirical threshold for AI use classification
- p. 15 ✓ “The corresponding threshold is 0.45 when observed AI use defines the positive class and 0.60 when AI-access and agent responses are combined.” — alternative thresholds for classification
- p. 27 ✓ “We recruited 2,099 respondents. Of these, 99 respondents did not proceed to random assignment: 42 failed the initial attention screener and 57 exited before completing it. The remaining 2,000 participants were randomly assigned to experimental conditions.” — sample exclusions before randomization
- p. 27 ✓ “Among assigned respondents, 233 exited without submitting a written response. An addi-tional 49 submitted a written response but exited before final survey completion. The resulting analysis sample therefore contains respondents who completed the writing task and submitted the survey (N = 1,718).” — final analysis sample size
- p. 27 ✓ “The main analysis focuses on the comparison between the control group (n = 428) and the standard AI-access condition (n = 436), yielding an analysis sample ofN = 864.” — sample sizes for main analysis arms
- p. 27 ✓ “Two addi-tional treatment arms were included for a separate preregistered study: a long-term automation framing condition (n = 416) and a low-quality AI condition (n = 438).” — sample sizes for additional arms
- p. 27 ✓ “Task submission was 87.2% in the control group and 90.4% in the standard AI-assistance group. Final completion rates were 85.8% and 87.2%, respectively.” — task submission rates
- p. 27 ✓ “The complete three-stage distribution—no written response, text submitted but final survey incomplete, and final survey completed—does not differ significantly across the four experimental arms (χ2(6) = 9.99, p = .125).” — test for differential attrition across stages
- p. 27 ✓ “The four-arm test for submission of a written response is marginal at the 10% level but does not reach the conventional 5% threshold (χ2(3) = 6 .45, p = .092).” — test for differential task submission
- p. 28 ✓ “The corresponding test for final survey completion is also not statistically significant (χ2(3) = 4 .68, p = .197).” — test for differential final completion
- p. 28 ✓ “As shown in Table A.2, standard AI assistance increased the estimated probability of submitting text by 3.2 percentage points relative to Control.” — effect of AI assistance on task submission
- p. 28 ✓ “However, the 95% confidence interval includes zero ([−0.7, 7.1] percentage points), and the pairwise Fisher exact test is not statistically significant (p = .110).” — statistical significance of task submission difference
- p. 28 ✓ “The estimated difference in final completion is 1.4 percentage points (95% CI = [ −2.8, 5.7]; p = .519).” — effect of AI assistance on final completion
- p. 28 ✓ “Among respondents who submitted text, the AI-assistance group was 1.9 percentage points less likely to complete the remaining survey, but this conditional difference also does not reach the 5% threshold (p = .090).” — conditional completion difference
- p. 28 ✓ “The smallest unadjusted interaction p-value concerns gender and task submission (p = .088), but it becomesp = .530 after Holm adjustment.” — interaction test for gender and task submission
- p. 29 ✓ “AsshowninTableA.5, 294ofthe436final-analysisrespondentsinthestandardAI-assistance condition used the chatbot, corresponding to a compliance rate of 67.4%.” — chatbot compliance rate
- p. 29 ✓ “Take-up was similar in the low-quality and employer-intent conditions, at 64.8% and 64.7%, respectively. Among users, respondents submitted approximately 2.4–2.8 messages on average.” — average number of messages submitted by users
- p. 44 ✓ “In total, the agent export contains 543 records: 406 have valid generated summaries and enter the agent analyses, while 137 identifier-only records are retained for provenance but excluded from estimation.” — valid and excluded AI agent records
- p. 44 ✓ “We compare the 406 valid agent responses to the same human control group used as the non-AI baseline and to the human AI-assistance group.” — sample size for valid agent responses
- p. 48 ✓ “The comparison contains 436 AI-assistance responses and 428 Baseline Control responses (N = 864).” — sample size for primary comparison
- p. 48 ✓ “The winning specification is a random forest combining behavior, AI-signature, and creativity/originality features, with an OOF ROC–AUC of 0.822.” — performance of best primary classifier
- p. 48 ✓ “The empirical cutoff of is thenbτ = 0.55. Applying this cutoff excludes 273 of the 436 AI-assistance responses and incorrectly excludes 21 of the 428 Baseline Control respondents.” — exclusion rates at chosen threshold
- p. 48 ✗ “It retains 407 Controls and163AI-assistanceresponses.” — retained responses at chosen threshold
- p. 49 ✓ “At the selected cutoff of 0.55, the mean absolute Control-exclusion bias is 0.016 stan-dard deviations and the mean absolute AI-assistance contamination bias is also 0.016 standard deviations.” — mean absolute bias at 0.55 threshold
- p. 49 ✓ “At t = 0.55, theControl-exclusionMABsare0.030forbehavior, 0.002forAIsignature, 0.012 for evaluation, and 0.003 for creativity/originality.” — control-exclusion bias by indicator family
- p. 49 ✓ “The corresponding AI-assistance contamination MABs are 0.004, 0.032, 0.021, and 0.026 standard deviations, respectively.” — AI-assistance contamination bias by indicator family
- p. 51 ✓ “The comparison contains 294 observed AI users and 428 Baseline Control respondents (N = 722).” — sample size for observed users comparison
- p. 51 ✓ “The winning specification is a random forest combin-ing behavior, AI-signature, evaluation, creativity/originality, and summary-embedding features, with an OOF ROC–AUC of 0.918.” — performance of best observed-users classifier
- p. 51 ✓ “At this cutoff, the mean absolute human-exclusion bias is 0.019 standard deviations and the mean absolute observed-AI-use contamination bias is 0.016 standard deviations.” — bias values at 0.45 threshold
- p. 51 ✓ “The positive class combines 436 respondents assigned to the humanAI_only condition and 406 valid AI-agent summaries; the negative class contains the same 428 Baseline Control respondents (N = 1,270).” — sample sizes for combined AI class comparison
- p. 52 ✓ “The winning specifi-cation is a random forest using behavior, evaluation, and creativity/originality features, with an OOF ROC–AUC of 0.912.” — performance of best combined AI class classifier
- p. 52 ✓ “At this cutoff, the overall mean absolute Control-exclusion bias is 0.015 standard deviations, and the mean absolute combined-positive-class contamination bias is 0.021 standard deviations.” — bias values at 0.60 threshold
- p. 52 ✓ “For the primary AI Assistance versus Baseline Controlclassifier, increasingthethresholdfrom 0.45to 0.55substantiallyreducestheFPR from 12.6% to 4.9%, while increasing the FNR more modestly from33.5% to 37.4%.” — tradeoff in FPR and FNR across thresholds
- p. 52 ✓ “Raising the threshold further to0.60 produces only a small additional reduction in the FPR, to 4.2%, while increasing the FNR to38.8%.” — effect of raising threshold to 0.60
- p. 52 ✓ “At the conservative threshold of0.90, the FPR falls to0.5%, but the classifier fails to identify56.2% of AI-assisted responses.” — effect of raising threshold to 0.90
- p. 68 ✓ “Across the four models, the estimated CACE ranges from 0.230 to 0.568 standard deviations for similarity to the AI benchmark, from0.588 to 1.018 for clarity/coherence, and from 0.592 to 0.972 for accuracy.” — range of CACE estimates across models
- p. 68 ✓ “The typo CACE is negative under every evaluator, ranging from−0.765 to −0.172.” — range of typo CACE estimates across models
- p. 69 ✓ “Behavior combined with creativity and originality produces an ROC-AUC of 0.806 and average precision of 0.853 in every branch.” — performance of behavior and creativity features
- p. 69 ✓ “Adding the model-specific AI-signature measure changes ROC-AUC only modestly, from 0.803 to 0.809.” — effect of adding AI-signature to classifier
- p. 70 ✓ “During data collection, 57 Qwen records contained only the model identifier— Qwen3-4B-Instruct-2507-4bit (local MLX)—rather than an article summary. This leaves 553 substantive Qwen-agent responses, compared with 406 valid GPT-agent responses.” — number of valid Qwen-agent responses
- p. 71 ✓ “We classify respondents who reported using these tools “often” or “a lot” as having high prior AI familiarity (N = 588). Respondents who had used them only once or twice, or never, are classified as having low prior familiarity (N = 276).” — number of low AI familiarity respondents
- p. 71 ✓ “Among respondents assigned to AI assistance, 224 of 303 high-familiarity re-spondents used the chat at least once (73.9%), compared with 70 of 133 low-familiarity respondents (52.6%).” — chat use rate by AI familiarity
- p. 71 ✓ “The topic-adjusted first stage was 0.747 among high-familiarity respondents (HC1 SE= 0.025, F = 894.6) and 0.532 among low-familiarity respondents (HC1 SE = 0.044, F = 146.7).” — first stage estimates by AI familiarity
- p. 72 ✓ “The difference between these first stages was 0.214 (HC1 SE = 0.050, p < . 001).” — difference in first stage estimates
- p. 72 ✓ “In the high-familiarity sample (N = 588), assignment to AI assistance increased similarity to the AI benchmark by 0.492 standard deviations, while the corresponding CACE estimate was 0.659 standard deviations.” — effects in high-familiarity sample
- p. 72 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125 and 0.236 standard deviations.” — effects in low-familiarity sample

## c. The estimates mapped to the estimands

### E1 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | Table A.2, col Difference, row Submitted written response | Difference in means for task submission, standard AI assistance vs Control |  | 87.2 |  |  | 90.4 |  |  | +3.2 pp | 3.2 | difference | percentage points |  | [-0.7, 7.1] | 0.11 | .110 |  |  | p. 28 ✓ “Submitted written response \| 87.2% \| 90.4% \| +3.2 pp \| [-0.7, 7.1] \| χ2(3) = 6.45 \| .092 \| .110” | p. 28 ✓ “As shown in Table A.2, standard AI assistance increased the estimated probability of submitting text by 3.2 percentage points relative to Control. However, the 95% confidence interval includes zero ([−0.7, 7.1] percentage points), and the pairwise Fisher exact test is not statistically significant (p = .110).” |
| est_E1_2 | robustness | Table A.3, col Retention difference, row Submitted written response | Pairwise retention comparison, AI assistance vs Control |  |  |  |  |  |  |  | +3.2 pp | 3.2 | difference | percentage points |  | [-0.7, 7.1] | 0.11 | .110 |  |  | p. 28 ✓ “Submitted written response \| AI assistance - Control \| +3.2 pp \| [-0.7, 7.1] \| .110 \| .329” |  |

*Why est_E1_1 is the main estimate:* Primary text reports these main attrition results.

### E2 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | Table A.2, col Difference, row Final survey completion | Difference in means for final survey completion, standard AI assistance vs Control |  | 85.8 |  |  | 87.2 |  |  | +1.4 pp | 1.4 | difference | percentage points |  | [-2.8, 5.7] | 0.519 | .519 |  |  | p. 28 ✓ “Final survey completion \| 85.8% \| 87.2% \| +1.4 pp \| [-2.8, 5.7] \| χ2(3) = 4.68 \| .197 \| .519” | p. 28 ✓ “The estimated difference in final completion is 1.4 percentage points (95% CI = [ −2.8, 5.7]; p = .519).” |
| est_E2_2 | robustness | Table A.3, col Retention difference, row Final survey completion | Pairwise retention comparison, AI assistance vs Control |  |  |  |  |  |  |  | +1.4 pp | 1.4 | difference | percentage points |  | [-2.8, 5.7] | 0.519 | .519 |  |  | p. 28 ✓ “Final survey completion \| AI assistance - Control \| +1.4 pp \| [-2.8, 5.7] \| .519 \| .918” |  |

*Why est_E2_1 is the main estimate:* Primary text reports these main attrition results.

### E3 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final completion among text submitters, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | Table A.2, col Difference, row Final completion among text submitters | Difference in means for conditional survey completion, standard AI assistance vs Control |  | 98.4 |  |  | 96.5 |  |  | -1.9 pp | -1.9 | difference | percentage points |  | [-4.0, 0.1] | 0.09 | .090 |  |  | p. 28 ✓ “Final completion among text submitters \| 98.4% \| 96.5% \| -1.9 pp \| [-4.0, 0.1] \| χ2(3) = 3.56 \| .313 \| .090” | p. 28 ✓ “Among respondents who submitted text, the AI-assistance group was 1.9 percentage points less likely to complete the remaining survey, but this conditional difference also does not reach the 5% threshold (p = .090).” |
| est_E3_2 | robustness | Table A.3, col Retention difference, row Final completion among text submitters | Pairwise conditional retention comparison, AI assistance vs Control |  |  |  |  |  |  |  | -1.9 pp | -1.9 | difference | percentage points |  | [-4.0, 0.1] | 0.09 | .090 |  |  | p. 28 ✓ “Final completion among text submitters \| AI assistance - Control \| -1.9 pp \| [-4.0, 0.1] \| .090 \| .271” |  |

*Why est_E3_1 is the main estimate:* Primary text reports these main conditional attrition results.

### E4 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Submitted written response, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | Table A.3, col Retention difference, row Submitted written response | Pairwise retention comparison, Employer intent vs Control |  |  |  |  |  |  |  | -1.2 pp | -1.2 | difference | percentage points |  | [-5.4, 3.1] | 0.643 | .643 |  |  | p. 28 ✓ “Submitted written response \| AI assistance + employer intent - Control \| -1.2 pp \| [-5.4, 3.1] \| .643 \| .643” |  |

*Why est_E4_1 is the main estimate:* Only explicit estimate in a table for this estimand.

### E5 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Final survey completion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table A.3, col Retention difference, row Final survey completion | Pairwise retention comparison, Employer intent vs Control |  |  |  |  |  |  |  | -2.6 pp | -2.6 | difference | percentage points |  | [-7.1, 1.9] | 0.294 | .294 |  |  | p. 28 ✓ “Final survey completion \| AI assistance + employer intent - Control \| -2.6 pp \| [-7.1, 1.9] \| .294 \| .883” |  |

*Why est_E5_1 is the main estimate:* Only explicit estimate in a table for this estimand.

### E6 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Final completion among text submitters, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | Table A.3, col Retention difference, row Final completion among text submitters | Pairwise conditional retention comparison, Employer intent vs Control |  |  |  |  |  |  |  | -1.6 pp | -1.6 | difference | percentage points |  | [-3.7, 0.4] | 0.127 | .127 |  |  | p. 28 ✓ “Final completion among text submitters \| AI assistance + employer intent - Control \| -1.6 pp \| [-3.7, 0.4] \| .127 \| .271” |  |

*Why est_E6_1 is the main estimate:* Only explicit estimate in a table for this estimand.

### E7 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Submitted written response, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | Table A.3, col Retention difference, row Submitted written response | Pairwise retention comparison, Low quality AI vs Control |  |  |  |  |  |  |  | +2.6 pp | 2.6 | difference | percentage points |  | [-1.3, 6.6] | 0.199 | .199 |  |  | p. 28 ✓ “Submitted written response \| AI assistance (low quality) - Control \| +2.6 pp \| [-1.3, 6.6] \| .199 \| .397” |  |

*Why est_E7_1 is the main estimate:* Only explicit estimate in a table for this estimand.

### E8 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Final survey completion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | Table A.3, col Retention difference, row Final survey completion | Pairwise retention comparison, Low quality AI vs Control |  |  |  |  |  |  |  | +1.7 pp | 1.7 | difference | percentage points |  | [-2.6, 5.9] | 0.459 | .459 |  |  | p. 28 ✓ “Final survey completion \| AI assistance (low quality) - Control \| +1.7 pp \| [-2.6, 5.9] \| .459 \| .918” |  |

*Why est_E8_1 is the main estimate:* Only explicit estimate in a table for this estimand.

### E9 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Final completion among text submitters, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_1 | main | Table A.3, col Retention difference, row Final completion among text submitters | Pairwise conditional retention comparison, Low quality AI vs Control |  |  |  |  |  |  |  | -1.1 pp | -1.1 | difference | percentage points |  | [-3.0, 0.8] | 0.355 | .355 |  |  | p. 28 ✓ “Final completion among text submitters \| AI assistance (low quality) - Control \| -1.1 pp \| [-3.0, 0.8] \| .355 \| .355” |  |

*Why est_E9_1 is the main estimate:* Only explicit estimate in a table for this estimand.

### E10 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | Table A.4, col AI - Control, row Female | Subgroup retention difference, standard AI assistance vs Control |  | 88.4 |  |  | 88.6 |  |  | +0.2 pp | 0.2 | difference | percentage points |  | [-5.1, 5.5] | 0.088 | .088 |  |  | p. 29 ✓ “Submitted written response \| Female \| 88.4% \| 88.6% \| +0.2 pp \| [-5.1, 5.5] \| .088 \| .530” |  |

*Why est_E10_1 is the main estimate:* Only printed numeric estimate for this subgroup.

### E11 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for Age 46 or older

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | Table A.4, col AI - Control, row Age 46 or older | Subgroup retention difference, standard AI assistance vs Control |  | 85.4 |  |  | 91.2 |  |  | +5.8 pp | 5.8 | difference | percentage points |  | [-0.3, 11.9] | 0.267 | .267 |  |  | p. 29 ✓ “Submitted written response \| Age 46 or older \| 85.4% \| 91.2% \| +5.8 pp \| [-0.3, 11.9] \| .267 \| 1.000” |  |

*Why est_E11_1 is the main estimate:* Only printed numeric estimate for this subgroup.

### E12 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for No bachelor’s degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | Table A.4, col AI - Control, row No bachelor’s degree | Subgroup retention difference, standard AI assistance vs Control |  | 85.5 |  |  | 88.2 |  |  | +2.7 pp | 2.7 | difference | percentage points |  | [-3.7, 9.1] | 0.771 | .771 |  |  | p. 29 ✓ “Submitted written response \| No bachelor’s degree \| 85.5% \| 88.2% \| +2.7 pp \| [-3.7, 9.1] \| .771 \| 1.000” |  |

*Why est_E12_1 is the main estimate:* Only printed numeric estimate for this subgroup.

### E13 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for Non-White

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_1 | main | Table A.4, col AI - Control, row Non-White | Subgroup retention difference, standard AI assistance vs Control |  | 88.1 |  |  | 90.6 |  |  | +2.6 pp | 2.6 | difference | percentage points |  | [-4.0, 9.2] | 0.802 | .802 |  |  | p. 29 ✓ “Submitted written response \| Non-White \| 88.1% \| 90.6% \| +2.6 pp \| [-4.0, 9.2] \| .802 \| 1.000” |  |

*Why est_E13_1 is the main estimate:* Only printed numeric estimate for this subgroup.

### E14 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for Hispanic/Latino

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_1 | main | Table A.4, col AI - Control, row Hispanic/Latino | Subgroup retention difference, standard AI assistance vs Control |  | 93.5 |  |  | 97.3 |  |  | +3.8 pp | 3.8 | difference | percentage points |  | [-5.0, 12.7] | 0.92 | .920 |  |  | p. 29 ✓ “Submitted written response \| Hispanic/Latino \| 93.5% \| 97.3% \| +3.8 pp \| [-5.0, 12.7] \| .920 \| 1.000” |  |

*Why est_E14_1 is the main estimate:* Only printed numeric estimate for this subgroup.

### E15 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Submitted written response, for Not currently working

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_1 | main | Table A.4, col AI - Control, row Not currently working | Subgroup retention difference, standard AI assistance vs Control |  | 87.8 |  |  | 88.3 |  |  | +0.5 pp | 0.5 | difference | percentage points |  | [-7.3, 8.3] | 0.427 | .427 |  |  | p. 29 ✓ “Submitted written response \| Not currently working \| 87.8% \| 88.3% \| +0.5 pp \| [-7.3, 8.3] \| .427 \| 1.000” |  |

*Why est_E15_1 is the main estimate:* Only printed numeric estimate for this subgroup.

### E16 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_1 | main | Table A.4, col AI - Control, row Female | Subgroup retention difference, standard AI assistance vs Control |  | 86.5 |  |  | 85.4 |  |  | -1.2 pp | -1.2 | difference | percentage points |  | [-7.0, 4.6] | 0.172 | .172 |  |  | p. 29 ✓ “Final survey completion \| Female \| 86.5% \| 85.4% \| -1.2 pp \| [-7.0, 4.6] \| .172 \| 1.000” |  |

*Why est_E16_1 is the main estimate:* Only printed numeric estimate for this subgroup.

### E17 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for Age 46 or older

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_1 | main | Table A.4, col AI - Control, row Age 46 or older | Subgroup retention difference, standard AI assistance vs Control |  | 83.4 |  |  | 86.3 |  |  | +2.9 pp | 2.9 | difference | percentage points |  | [-3.9, 9.7] | 0.583 | .583 |  |  | p. 29 ✓ “Final survey completion \| Age 46 or older \| 83.4% \| 86.3% \| +2.9 pp \| [-3.9, 9.7] \| .583 \| 1.000” |  |

*Why est_E17_1 is the main estimate:* Only printed numeric estimate for this subgroup.

### E18 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for No bachelor’s degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | Table A.4, col AI - Control, row No bachelor’s degree | Subgroup retention difference, standard AI assistance vs Control |  | 83.6 |  |  | 85.2 |  |  | +1.6 pp | 1.6 | difference | percentage points |  | [-5.3, 8.4] | 0.996 | .996 |  |  | p. 29 ✓ “Final survey completion \| No bachelor’s degree \| 83.6% \| 85.2% \| +1.6 pp \| [-5.3, 8.4] \| .996 \| 1.000” |  |

*Why est_E18_1 is the main estimate:* Only printed numeric estimate for this subgroup.

### E19 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for Non-White

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_1 | main | Table A.4, col AI - Control, row Non-White | Subgroup retention difference, standard AI assistance vs Control |  | 86.9 |  |  | 87.5 |  |  | +0.6 pp | 0.6 | difference | percentage points |  | [-6.6, 7.7] | 0.766 | .766 |  |  | p. 29 ✓ “Final survey completion \| Non-White \| 86.9% \| 87.5% \| +0.6 pp \| [-6.6, 7.7] \| .766 \| 1.000” |  |

*Why est_E19_1 is the main estimate:* Only printed numeric estimate for this subgroup.

### E20 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for Hispanic/Latino

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_1 | main | Table A.4, col AI - Control, row Hispanic/Latino | Subgroup retention difference, standard AI assistance vs Control |  | 91.3 |  |  | 94.6 |  |  | +3.3 pp | 3.3 | difference | percentage points |  | [-7.7, 14.2] | 0.754 | .754 |  |  | p. 29 ✓ “Final survey completion \| Hispanic/Latino \| 91.3% \| 94.6% \| +3.3 pp \| [-7.7, 14.2] \| .754 \| 1.000” |  |

*Why est_E20_1 is the main estimate:* Only printed numeric estimate for this subgroup.

### E21 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Final survey completion, for Not currently working

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_1 | main | Table A.4, col AI - Control, row Not currently working | Subgroup retention difference, standard AI assistance vs Control |  | 86.5 |  |  | 85.8 |  |  | -0.7 pp | -0.7 | difference | percentage points |  | [-9.0, 7.7] | 0.57 | .570 |  |  | p. 29 ✓ “Final survey completion \| Not currently working \| 86.5% \| 85.8% \| -0.7 pp \| [-9.0, 7.7] \| .570 \| 1.000” |  |

*Why est_E21_1 is the main estimate:* Only printed numeric estimate for this subgroup.

### E22 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Keystroke / char ratio, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_1 | main | Table A.7, col Key/char, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -1.037*** | -1.037 | regression_coefficient | standard deviations | 0.058 |  |  | *** |  | HC1 robust SEs | p. 53 ✓ “AI assistance -1.037*** -0.788*** 0.805*** 0.403*** -0.200*** -0.056 0.383*** -0.515*** -0.161** -0.357*** -0.278*** 0.137** -0.329***(0.058” |  |
| est_E22_2 | supporting | text | OLS with topic fixed effects, standardized outcomes |  |  |  |  |  |  |  | 1.040 | -1.04 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 12 ✓ “For exam-ple, AI assistance reduces the keystrokes-per-character ratio by 1.040, a drop more than twice the control-group level.” |  |
| est_E22_3 | robustness | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Key/char, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -1.037*** | -1.037 | regression_coefficient | standard deviations | 0.058 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI assistance \| -0.200*** \| 0.403*** \| -0.788*** \| -1.037*** \| ... AI assistance (SE) \| (0.070) \| (0.066) \| (0.063) \| (0.058)” |  |

*Why est_E22_1 is the main estimate:* Main regression table for standardized outcomes.

### E23 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Deletion rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_1 | main | Table A.7, col Delete rate, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.788*** | -0.788 | regression_coefficient | standard deviations | 0.063 |  |  | *** |  | HC1 robust SEs | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| ... AI assistance (SE) \| (0.058) \| (0.063)” |  |
| est_E23_2 | robustness | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Delete rate, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.788*** | -0.788 | regression_coefficient | standard deviations | 0.063 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI assistance \| -0.200*** \| 0.403*** \| -0.788*** \| -1.037*** \| ... AI assistance (SE) \| (0.070) \| (0.066) \| (0.063)” |  |

*Why est_E23_1 is the main estimate:* Main regression table for standardized outcomes.

### E24 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Paste detected, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_1 | main | Table A.7, col Paste, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.805*** | 0.805 | regression_coefficient | standard deviations | 0.062 |  |  | *** |  | HC1 robust SEs | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| ... AI assistance (SE) \| (0.058) \| (0.063) \| (0.062)” |  |
| est_E24_2 | robustness | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Paste, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.805*** | 0.805 | regression_coefficient | standard deviations | 0.062 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI assistance \| -0.200*** \| 0.403*** \| -0.788*** \| -1.037*** \| 0.805*** \| ... AI assistance (SE) \| (0.070) \| (0.066) \| (0.063) \| (0.058) \| (0.062)” |  |

*Why est_E24_1 is the main estimate:* Main regression table for standardized outcomes.

### E25 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Words, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_1 | main | Table A.7, col Words, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.403*** | 0.403 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  | HC1 robust SEs | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| ... AI assistance (SE) \| (0.058) \| (0.063) \| (0.062) \| (0.066)” |  |
| est_E25_2 | robustness | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Words, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.403*** | 0.403 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI assistance \| -0.200*** \| 0.403*** \| ... AI assistance (SE) \| (0.070) \| (0.066)” |  |

*Why est_E25_1 is the main estimate:* Main regression table for standardized outcomes.

### E26 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Seconds per word, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26_1 | main | Table A.7, col Sec./word, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.200*** | -0.2 | regression_coefficient | standard deviations | 0.07 |  |  | *** |  | HC1 robust SEs | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| ... AI assistance (SE) \| (0.058) \| (0.063) \| (0.062) \| (0.066) \| (0.070)” |  |
| est_E26_2 | robustness | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Sec./word, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.200*** | -0.2 | regression_coefficient | standard deviations | 0.07 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI assistance \| -0.200*** \| ... AI assistance (SE) \| (0.070)” |  |

*Why est_E26_1 is the main estimate:* Main regression table for standardized outcomes.

### E27 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Cut detected, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27_1 | main | Table A.7, col Cut, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.056 | -0.056 | regression_coefficient | standard deviations | 0.069 |  |  |  |  | HC1 robust SEs | p. 53 ✓ “AI assistance \| -1.037*** \| -0.788*** \| 0.805*** \| 0.403*** \| -0.200*** \| -0.056 \| ... AI assistance (SE) \| (0.058) \| (0.063) \| (0.062) \| (0.066) \| (0.070) \| (0.069)” |  |
| est_E27_2 | robustness | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Cut, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.056 | -0.056 | regression_coefficient | standard deviations | 0.069 |  |  |  |  | HC1 robust SEs | p. 55 ✓ “AI assistance \| -0.200*** \| 0.403*** \| -0.788*** \| -1.037*** \| 0.805*** \| -0.056 \| ... AI assistance (SE) \| (0.070) \| (0.066) \| (0.063) \| (0.058) \| (0.062) \| (0.069)” |  |

*Why est_E27_1 is the main estimate:* Main regression table for standardized outcomes.

### E28 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to AI baseline, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_1 | main | Table A.7, col AI sim., row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.383*** | 0.383 | regression_coefficient | standard deviations | 0.065 |  |  | *** |  | HC1 robust SEs | p. 53 ✓ “AI assistance \| ... \| 0.383*** \| -0.515*** \| ... AI assistance (SE) \| ... \| (0.065)” |  |
| est_E28_2 | robustness | Table A.9, panel Panel A. AI assistance vs Baseline Control, col AI sim., row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.383*** | 0.383 | regression_coefficient | standard deviations | 0.065 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI assistance \| ... \| 0.383*** \| ... AI assistance (SE) \| ... \| (0.065)” |  |

*Why est_E28_1 is the main estimate:* Main regression table for standardized outcomes.

### E29 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Typos flag, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_1 | main | Table A.7, col Typos, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.515*** | -0.515 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  | HC1 robust SEs | p. 53 ✓ “AI assistance \| ... \| -0.515*** \| ... AI assistance (SE) \| ... \| (0.066)” |  |
| est_E29_2 | robustness | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Typos, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.515*** | -0.515 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI assistance \| ... \| -0.515*** \| ... AI assistance (SE) \| ... \| (0.066)” |  |

*Why est_E29_1 is the main estimate:* Main regression table for standardized outcomes.

### E30 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Peer originality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30_1 | main | Table A.7, col Peer orig., row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.161** | -0.161 | regression_coefficient | standard deviations | 0.068 |  |  | ** |  | HC1 robust SEs | p. 53 ✓ “AI assistance \| ... \| -0.161** \| ... AI assistance (SE) \| ... \| (0.068)” |  |
| est_E30_2 | robustness | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Peer orig., row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.213*** | -0.213 | regression_coefficient | standard deviations | 0.068 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI assistance \| ... \| -0.213*** \| ... AI assistance (SE) \| ... \| (0.068)” |  |

*Why est_E30_1 is the main estimate:* Main regression table for standardized outcomes.

### E31 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Creativity index, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31_1 | main | Table A.7, col Creativ. index, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.357*** | -0.357 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  | HC1 robust SEs | p. 53 ✓ “AI assistance \| ... \| -0.357*** \| ... AI assistance (SE) \| ... \| (0.066)” |  |
| est_E31_2 | robustness | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Creativ. index, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.381*** | -0.381 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI assistance \| ... \| -0.381*** AI assistance (SE) \| ... \| (0.066)” |  |

*Why est_E31_1 is the main estimate:* Main regression table for standardized outcomes.

### E32 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical Yule's K, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32_1 | main | Table A.7, col Yule’s K, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.278*** | -0.278 | regression_coefficient | standard deviations | 0.065 |  |  | *** |  | HC1 robust SEs | p. 53 ✓ “AI assistance \| ... \| -0.278*** \| ... AI assistance (SE) \| ... \| (0.065)” |  |
| est_E32_2 | robustness | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Yule’s K, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.278*** | -0.278 | regression_coefficient | standard deviations | 0.065 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI assistance \| ... \| -0.278*** \| ... AI assistance (SE) \| ... \| (0.065)” |  |

*Why est_E32_1 is the main estimate:* Main regression table for standardized outcomes.

### E33 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical TTR, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33_1 | main | Table A.7, col TTR, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.137** | 0.137 | regression_coefficient | standard deviations | 0.066 |  |  | ** |  | HC1 robust SEs | p. 53 ✓ “AI assistance \| ... \| 0.137** \| ... AI assistance (SE) \| ... \| (0.066)” |  |
| est_E33_2 | robustness | Table A.9, panel Panel A. AI assistance vs Baseline Control, col TTR, row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.137** | 0.137 | regression_coefficient | standard deviations | 0.066 |  |  | ** |  | HC1 robust SEs | p. 55 ✓ “AI assistance \| ... \| 0.137** \| ... AI assistance (SE) \| ... \| (0.066)” |  |

*Why est_E33_1 is the main estimate:* Main regression table for standardized outcomes.

### E34 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on N-gram novelty share, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_1 | main | Table A.7, col N-gram nov., row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.329*** | -0.329 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  | HC1 robust SEs | p. 53 ✓ “AI assistance \| ... \| -0.329*** AI assistance (SE) \| ... \| (0.066)” |  |
| est_E34_2 | robustness | Table A.9, panel Panel A. AI assistance vs Baseline Control, col N-gram nov., row AI assistance | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.329*** | -0.329 | regression_coefficient | standard deviations | 0.066 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI assistance \| ... \| -0.329*** \| ... AI assistance (SE) \| ... \| (0.066)” |  |

*Why est_E34_1 is the main estimate:* Main regression table for standardized outcomes.

### E35 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Keystroke / char ratio, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_1 | main | Table A.8, col Key/char, row Actual AI use (2SLS CACE) | 2SLS regression instrumented by assignment, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -1.539*** | -1.539 | regression_coefficient | standard deviations | 0.083 |  |  | *** |  | HC1 robust SEs | p. 54 ✓ “Actual AI use(2SLS CACE)-1.539*** -1.169*** 1.194*** 0.598*** -0.297*** -0.083 0.568*** -0.765*** -0.240** -0.530*** -0.413*** 0.204** -0.488*** (0.083” |  |

*Why est_E35_1 is the main estimate:* Main 2SLS CACE estimates table.

### E36 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Deletion rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36_1 | main | Table A.8, col Delete rate, row Actual AI use (2SLS CACE) | 2SLS regression instrumented by assignment, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -1.169*** | -1.169 | regression_coefficient | standard deviations | 0.093 |  |  | *** |  | HC1 robust SEs | p. 54 ✓ “Actual AI use (2SLS CACE) \| ... \| -1.169*** \| ... Actual AI use (2SLS CACE) (SE) \| ... \| (0.093)” |  |

*Why est_E36_1 is the main estimate:* Main 2SLS CACE estimates table.

### E37 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Paste detected, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_1 | main | Table A.8, col Paste, row Actual AI use (2SLS CACE) | 2SLS regression instrumented by assignment, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 1.194*** | 1.194 | regression_coefficient | standard deviations | 0.093 |  |  | *** |  | HC1 robust SEs | p. 54 ✓ “Actual AI use (2SLS CACE) \| ... \| 1.194*** \| ... Actual AI use (2SLS CACE) (SE) \| ... \| (0.093)” |  |

*Why est_E37_1 is the main estimate:* Main 2SLS CACE estimates table.

### E38 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Words, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_1 | main | Table A.8, col Words, row Actual AI use (2SLS CACE) | 2SLS regression instrumented by assignment, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.598*** | 0.598 | regression_coefficient | standard deviations | 0.098 |  |  | *** |  | HC1 robust SEs | p. 54 ✓ “Actual AI use (2SLS CACE) \| ... \| 0.598*** \| ... Actual AI use (2SLS CACE) (SE) \| ... \| (0.098)” |  |

*Why est_E38_1 is the main estimate:* Main 2SLS CACE estimates table.

### E39 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Seconds per word, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_1 | main | Table A.8, col Sec./word, row Actual AI use (2SLS CACE) | 2SLS regression instrumented by assignment, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.297*** | -0.297 | regression_coefficient | standard deviations | 0.104 |  |  | *** |  | HC1 robust SEs | p. 54 ✓ “Actual AI use (2SLS CACE) \| ... \| -0.297*** \| ... Actual AI use (2SLS CACE) (SE) \| ... \| (0.104)” |  |

*Why est_E39_1 is the main estimate:* Main 2SLS CACE estimates table.

### E40 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Cut detected, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40_1 | main | Table A.8, col Cut, row Actual AI use (2SLS CACE) | 2SLS regression instrumented by assignment, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.083 | -0.083 | regression_coefficient | standard deviations | 0.103 |  |  |  |  | HC1 robust SEs | p. 54 ✓ “Actual AI use (2SLS CACE) \| ... \| -0.083 \| ... Actual AI use (2SLS CACE) (SE) \| ... \| (0.103)” |  |

*Why est_E40_1 is the main estimate:* Main 2SLS CACE estimates table.

### E41 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to AI baseline, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_1 | main | Table A.8, col AI sim., row Actual AI use (2SLS CACE) | 2SLS regression instrumented by assignment, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.568*** | 0.568 | regression_coefficient | standard deviations | 0.096 |  |  | *** |  | HC1 robust SEs | p. 54 ✓ “Actual AI use (2SLS CACE) \| ... \| 0.568*** \| ... Actual AI use (2SLS CACE) (SE) \| ... \| (0.096)” |  |

*Why est_E41_1 is the main estimate:* Main 2SLS CACE estimates table.

### E42 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Typos flag, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42_1 | main | Table A.8, col Typos, row Actual AI use (2SLS CACE) | 2SLS regression instrumented by assignment, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.765*** | -0.765 | regression_coefficient | standard deviations | 0.097 |  |  | *** |  | HC1 robust SEs | p. 54 ✓ “Actual AI use (2SLS CACE) \| ... \| -0.765*** \| ... Actual AI use (2SLS CACE) (SE) \| ... \| (0.097)” |  |

*Why est_E42_1 is the main estimate:* Main 2SLS CACE estimates table.

### E43 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Peer originality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43_1 | main | Table A.8, col Peer orig., row Actual AI use (2SLS CACE) | 2SLS regression instrumented by assignment, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.240** | -0.24 | regression_coefficient | standard deviations | 0.101 |  |  | ** |  | HC1 robust SEs | p. 54 ✓ “Actual AI use (2SLS CACE) \| ... \| -0.240** \| ... Actual AI use (2SLS CACE) (SE) \| ... \| (0.101)” |  |

*Why est_E43_1 is the main estimate:* Main 2SLS CACE estimates table.

### E44 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Creativity index, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44_1 | main | Table A.8, col Creativ. index, row Actual AI use (2SLS CACE) | 2SLS regression instrumented by assignment, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.530*** | -0.53 | regression_coefficient | standard deviations | 0.097 |  |  | *** |  | HC1 robust SEs | p. 54 ✓ “Actual AI use (2SLS CACE) \| ... \| -0.530*** \| ... Actual AI use (2SLS CACE) (SE) \| ... \| (0.097)” |  |

*Why est_E44_1 is the main estimate:* Main 2SLS CACE estimates table.

### E45 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical Yule's K, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_1 | main | Table A.8, col Yule’s K, row Actual AI use (2SLS CACE) | 2SLS regression instrumented by assignment, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.413*** | -0.413 | regression_coefficient | standard deviations | 0.096 |  |  | *** |  | HC1 robust SEs | p. 54 ✓ “Actual AI use (2SLS CACE) \| ... \| -0.413*** \| ... Actual AI use (2SLS CACE) (SE) \| ... \| (0.096)” |  |

*Why est_E45_1 is the main estimate:* Main 2SLS CACE estimates table.

### E46 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical TTR, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_1 | main | Table A.8, col TTR, row Actual AI use (2SLS CACE) | 2SLS regression instrumented by assignment, standardized outcomes | 428 |  |  | 436 |  |  | 864 | 0.204** | 0.204 | regression_coefficient | standard deviations | 0.097 |  |  | ** |  | HC1 robust SEs | p. 54 ✓ “Actual AI use (2SLS CACE) \| ... \| 0.204** \| ... Actual AI use (2SLS CACE) (SE) \| ... \| (0.097)” |  |

*Why est_E46_1 is the main estimate:* Main 2SLS CACE estimates table.

### E47 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on N-gram novelty share, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47_1 | main | Table A.8, col N-gram nov., row Actual AI use (2SLS CACE) | 2SLS regression instrumented by assignment, standardized outcomes | 428 |  |  | 436 |  |  | 864 | -0.488*** | -0.488 | regression_coefficient | standard deviations | 0.096 |  |  | *** |  | HC1 robust SEs | p. 54 ✓ “Actual AI use (2SLS CACE) \| ... \| -0.488*** Actual AI use (2SLS CACE) (SE) \| ... \| (0.096)” |  |

*Why est_E47_1 is the main estimate:* Main 2SLS CACE estimates table.

### E48 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to article, for full sample

*No estimate mapped.*

### E49 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Clarity / coherence, for full sample

*No estimate mapped.*

### E50 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Accuracy, for full sample

*No estimate mapped.*

### E51 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Clarity / coherence, for full sample

*No estimate mapped.*

### E52 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Accuracy, for full sample

*No estimate mapped.*

### E53 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Keystroke / char ratio, for full sample

*No estimate mapped.*

### E54 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Deletion rate, for full sample

*No estimate mapped.*

### E55 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Paste detected, for full sample

*No estimate mapped.*

### E56 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Words, for full sample

*No estimate mapped.*

### E57 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Seconds per word, for full sample

*No estimate mapped.*

### E58 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Cut detected, for full sample

*No estimate mapped.*

### E59 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Similarity to AI baseline, for full sample

*No estimate mapped.*

### E60 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Similarity to article, for full sample

*No estimate mapped.*

### E61 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Typos flag, for full sample

*No estimate mapped.*

### E62 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Clarity / coherence, for full sample

*No estimate mapped.*

### E63 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Accuracy, for full sample

*No estimate mapped.*

### E64 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Peer originality, for full sample

*No estimate mapped.*

### E65 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Creativity index, for full sample

*No estimate mapped.*

### E66 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Lexical Yule's K, for full sample

*No estimate mapped.*

### E67 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Lexical TTR, for full sample

*No estimate mapped.*

### E68 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on N-gram novelty share, for full sample

*No estimate mapped.*

### E69 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Keystroke / char ratio, for full sample

*No estimate mapped.*

### E70 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Deletion rate, for full sample

*No estimate mapped.*

### E71 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Paste detected, for full sample

*No estimate mapped.*

### E72 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Words, for full sample

*No estimate mapped.*

### E73 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Seconds per word, for full sample

*No estimate mapped.*

### E74 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Cut detected, for full sample

*No estimate mapped.*

### E75 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Similarity to AI baseline, for full sample

*No estimate mapped.*

### E76 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Similarity to article, for full sample

*No estimate mapped.*

### E77 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Typos flag, for full sample

*No estimate mapped.*

### E78 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Clarity / coherence, for full sample

*No estimate mapped.*

### E79 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Accuracy, for full sample

*No estimate mapped.*

### E80 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Peer originality, for full sample

*No estimate mapped.*

### E81 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Creativity index, for full sample

*No estimate mapped.*

### E82 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Lexical Yule's K, for full sample

*No estimate mapped.*

### E83 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Lexical TTR, for full sample

*No estimate mapped.*

### E84 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on N-gram novelty share, for full sample

*No estimate mapped.*

### E85 — In Open-ended summary task, GPT AI agent versus Baseline Control on Keystroke / char ratio, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E85_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Key/char, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.849*** | -1.849 | regression_coefficient | standard deviations | 0.026 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| -1.357*** \| 0.792*** \| -1.481*** \| -1.849*** \| ... AI agent (SE) \| (0.050) \| (0.062) \| (0.045) \| (0.026)” |  |

*Why est_E85_1 is the main estimate:* Main explicit coefficient table for AI agent benchmark.

### E86 — In Open-ended summary task, GPT AI agent versus Baseline Control on Deletion rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E86_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Delete rate, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.481*** | -1.481 | regression_coefficient | standard deviations | 0.045 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| -1.481*** \| ... AI agent (SE) \| ... \| (0.045)” |  |

*Why est_E86_1 is the main estimate:* Main explicit coefficient table for AI agent benchmark.

### E87 — In Open-ended summary task, GPT AI agent versus Baseline Control on Paste detected, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E87_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Paste, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -0.321*** | -0.321 | regression_coefficient | standard deviations | 0.067 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| -0.321*** \| ... AI agent (SE) \| ... \| (0.067)” |  |

*Why est_E87_1 is the main estimate:* Main explicit coefficient table for AI agent benchmark.

### E88 — In Open-ended summary task, GPT AI agent versus Baseline Control on Words, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E88_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Words, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | 0.792*** | 0.792 | regression_coefficient | standard deviations | 0.062 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| 0.792*** \| ... AI agent (SE) \| ... \| (0.062)” |  |

*Why est_E88_1 is the main estimate:* Main explicit coefficient table for AI agent benchmark.

### E89 — In Open-ended summary task, GPT AI agent versus Baseline Control on Seconds per word, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E89_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Sec./word, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.357*** | -1.357 | regression_coefficient | standard deviations | 0.05 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| -1.357*** \| ... AI agent (SE) \| (0.050)” |  |

*Why est_E89_1 is the main estimate:* Main explicit coefficient table for AI agent benchmark.

### E90 — In Open-ended summary task, GPT AI agent versus Baseline Control on Cut detected, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E90_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Cut, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -0.137** | -0.137 | regression_coefficient | standard deviations | 0.069 |  |  | ** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| -0.137** \| ... AI agent (SE) \| ... \| (0.069)” |  |

*Why est_E90_1 is the main estimate:* Main explicit coefficient table for AI agent benchmark.

### E91 — In Open-ended summary task, GPT AI agent versus Baseline Control on Similarity to AI baseline, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E91_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col AI sim., row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | 1.552*** | 1.552 | regression_coefficient | standard deviations | 0.04 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| 1.552*** \| ... AI agent (SE) \| ... \| (0.040)” |  |

*Why est_E91_1 is the main estimate:* Main explicit coefficient table for AI agent benchmark.

### E92 — In Open-ended summary task, GPT AI agent versus Baseline Control on Typos flag, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E92_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Typos, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.153*** | -1.153 | regression_coefficient | standard deviations | 0.055 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| -1.153*** \| ... AI agent (SE) \| ... \| (0.055)” |  |

*Why est_E92_1 is the main estimate:* Main explicit coefficient table for AI agent benchmark.

### E93 — In Open-ended summary task, GPT AI agent versus Baseline Control on Clarity / coherence, for full sample

*No estimate mapped.*

### E94 — In Open-ended summary task, GPT AI agent versus Baseline Control on Accuracy, for full sample

*No estimate mapped.*

### E95 — In Open-ended summary task, GPT AI agent versus Baseline Control on Peer originality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E95_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Peer orig., row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.464*** | -1.464 | regression_coefficient | standard deviations | 0.046 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| -1.464*** \| ... AI agent (SE) \| ... \| (0.046)” |  |

*Why est_E95_1 is the main estimate:* Main explicit coefficient table for AI agent benchmark.

### E96 — In Open-ended summary task, GPT AI agent versus Baseline Control on Creativity index, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E96_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Creativ. index, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.508*** | -1.508 | regression_coefficient | standard deviations | 0.041 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| -1.508*** AI agent (SE) \| ... \| (0.041)” |  |

*Why est_E96_1 is the main estimate:* Main explicit coefficient table for AI agent benchmark.

### E97 — In Open-ended summary task, GPT AI agent versus Baseline Control on Lexical Yule's K, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E97_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col Yule’s K, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -0.835*** | -0.835 | regression_coefficient | standard deviations | 0.058 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| -0.835*** \| ... AI agent (SE) \| ... \| (0.058)” |  |

*Why est_E97_1 is the main estimate:* Main explicit coefficient table for AI agent benchmark.

### E98 — In Open-ended summary task, GPT AI agent versus Baseline Control on Lexical TTR, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E98_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col TTR, row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | 0.456*** | 0.456 | regression_coefficient | standard deviations | 0.063 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| 0.456*** \| ... AI agent (SE) \| ... \| (0.063)” |  |

*Why est_E98_1 is the main estimate:* Main explicit coefficient table for AI agent benchmark.

### E99 — In Open-ended summary task, GPT AI agent versus Baseline Control on N-gram novelty share, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E99_1 | main | Table A.9, panel Panel B. AI agent vs Baseline Control, col N-gram nov., row AI agent | OLS with topic fixed effects, standardized outcomes | 428 |  |  | 406 |  |  | 834 | -1.075*** | -1.075 | regression_coefficient | standard deviations | 0.053 |  |  | *** |  | HC1 robust SEs | p. 55 ✓ “AI agent \| ... \| -1.075*** \| ... AI agent (SE) \| ... \| (0.053)” |  |

*Why est_E99_1 is the main estimate:* Main explicit coefficient table for AI agent benchmark.

### E100 — In Open-ended summary task, Qwen AI agent versus Baseline Control on Keystroke / char ratio, for full sample

*No estimate mapped.*

### E101 — In Open-ended summary task, Qwen AI agent versus Baseline Control on Deletion rate, for full sample

*No estimate mapped.*

### E102 — In Open-ended summary task, Qwen AI agent versus Baseline Control on Paste detected, for full sample

*No estimate mapped.*

### E103 — In Open-ended summary task, Qwen AI agent versus Baseline Control on Words, for full sample

*No estimate mapped.*

### E104 — In Open-ended summary task, Qwen AI agent versus Baseline Control on Seconds per word, for full sample

*No estimate mapped.*

### E105 — In Open-ended summary task, Qwen AI agent versus Baseline Control on Cut detected, for full sample

*No estimate mapped.*

### E106 — In Open-ended summary task, Qwen AI agent versus Baseline Control on Similarity to AI baseline, for full sample

*No estimate mapped.*

### E107 — In Open-ended summary task, Qwen AI agent versus Baseline Control on Typos flag, for full sample

*No estimate mapped.*

### E108 — In Open-ended summary task, Qwen AI agent versus Baseline Control on Peer originality, for full sample

*No estimate mapped.*

### E109 — In Open-ended summary task, Qwen AI agent versus Baseline Control on Creativity index, for full sample

*No estimate mapped.*

### E110 — In Open-ended summary task, Qwen AI agent versus Baseline Control on Lexical Yule's K, for full sample

*No estimate mapped.*

### E111 — In Open-ended summary task, Qwen AI agent versus Baseline Control on Lexical TTR, for full sample

*No estimate mapped.*

### E112 — In Open-ended summary task, Qwen AI agent versus Baseline Control on N-gram novelty share, for full sample

*No estimate mapped.*

### E113 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Comprehension accuracy, for full sample

*No estimate mapped.*

### E114 — In Open-ended summary task, AI assistance + employer intent versus Baseline Control on Comprehension accuracy, for full sample

*No estimate mapped.*

### E115 — In Open-ended summary task, AI assistance (low quality) versus Baseline Control on Comprehension accuracy, for full sample

*No estimate mapped.*

### E116 — In Open-ended summary task, GPT AI agent versus Baseline Control on Comprehension accuracy, for full sample

*No estimate mapped.*

### E117 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Keystroke / char ratio, for High prior AI familiarity

*No estimate mapped.*

### E118 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Deletion rate, for High prior AI familiarity

*No estimate mapped.*

### E119 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Paste detected, for High prior AI familiarity

*No estimate mapped.*

### E120 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Words, for High prior AI familiarity

*No estimate mapped.*

### E121 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Seconds per word, for High prior AI familiarity

*No estimate mapped.*

### E122 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Cut detected, for High prior AI familiarity

*No estimate mapped.*

### E123 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to AI baseline, for High prior AI familiarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E123_1 | main | text | OLS with topic fixed effects, standardized outcomes for high prior AI familiarity |  |  |  |  |  |  | 588 | 0.492 | 0.492 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 72 ✓ “In the high-familiarity sample (N = 588), assignment to AI assistance increased similarity to the AI benchmark by 0.492 standard deviations, while the corresponding CACE estimate was 0.659 standard deviations.” |  |

*Why est_E123_1 is the main estimate:* Only printed numeric estimate for this subset ITT.

### E124 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Typos flag, for High prior AI familiarity

*No estimate mapped.*

### E125 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Peer originality, for High prior AI familiarity

*No estimate mapped.*

### E126 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Creativity index, for High prior AI familiarity

*No estimate mapped.*

### E127 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical Yule's K, for High prior AI familiarity

*No estimate mapped.*

### E128 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical TTR, for High prior AI familiarity

*No estimate mapped.*

### E129 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on N-gram novelty share, for High prior AI familiarity

*No estimate mapped.*

### E130 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Keystroke / char ratio, for Low prior AI familiarity

*No estimate mapped.*

### E131 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Deletion rate, for Low prior AI familiarity

*No estimate mapped.*

### E132 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Paste detected, for Low prior AI familiarity

*No estimate mapped.*

### E133 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Words, for Low prior AI familiarity

*No estimate mapped.*

### E134 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Seconds per word, for Low prior AI familiarity

*No estimate mapped.*

### E135 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Cut detected, for Low prior AI familiarity

*No estimate mapped.*

### E136 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to AI baseline, for Low prior AI familiarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E136_1 | main | text | OLS with topic fixed effects, standardized outcomes for low prior AI familiarity |  |  |  |  |  |  | 276 | 0.125 | 0.125 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 72 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125 and 0.236 standard deviations.” |  |

*Why est_E136_1 is the main estimate:* Only printed numeric estimate for this subset ITT.

### E137 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Typos flag, for Low prior AI familiarity

*No estimate mapped.*

### E138 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Peer originality, for Low prior AI familiarity

*No estimate mapped.*

### E139 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Creativity index, for Low prior AI familiarity

*No estimate mapped.*

### E140 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical Yule's K, for Low prior AI familiarity

*No estimate mapped.*

### E141 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical TTR, for Low prior AI familiarity

*No estimate mapped.*

### E142 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on N-gram novelty share, for Low prior AI familiarity

*No estimate mapped.*

### E143 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Keystroke / char ratio, for High prior AI familiarity

*No estimate mapped.*

### E144 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Deletion rate, for High prior AI familiarity

*No estimate mapped.*

### E145 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Paste detected, for High prior AI familiarity

*No estimate mapped.*

### E146 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Words, for High prior AI familiarity

*No estimate mapped.*

### E147 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Seconds per word, for High prior AI familiarity

*No estimate mapped.*

### E148 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Cut detected, for High prior AI familiarity

*No estimate mapped.*

### E149 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to AI baseline, for High prior AI familiarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E149_1 | main | text | 2SLS regression instrumented by assignment, standardized outcomes for high prior AI familiarity |  |  |  |  |  |  | 588 | 0.659 | 0.659 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 72 ✓ “In the high-familiarity sample (N = 588), assignment to AI assistance increased similarity to the AI benchmark by 0.492 standard deviations, while the corresponding CACE estimate was 0.659 standard deviations.” |  |

*Why est_E149_1 is the main estimate:* Only printed numeric estimate for this subset CACE.

### E150 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Typos flag, for High prior AI familiarity

*No estimate mapped.*

### E151 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Peer originality, for High prior AI familiarity

*No estimate mapped.*

### E152 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Creativity index, for High prior AI familiarity

*No estimate mapped.*

### E153 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical Yule's K, for High prior AI familiarity

*No estimate mapped.*

### E154 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical TTR, for High prior AI familiarity

*No estimate mapped.*

### E155 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on N-gram novelty share, for High prior AI familiarity

*No estimate mapped.*

### E156 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Keystroke / char ratio, for Low prior AI familiarity

*No estimate mapped.*

### E157 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Deletion rate, for Low prior AI familiarity

*No estimate mapped.*

### E158 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Paste detected, for Low prior AI familiarity

*No estimate mapped.*

### E159 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Words, for Low prior AI familiarity

*No estimate mapped.*

### E160 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Seconds per word, for Low prior AI familiarity

*No estimate mapped.*

### E161 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Cut detected, for Low prior AI familiarity

*No estimate mapped.*

### E162 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Similarity to AI baseline, for Low prior AI familiarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E162_1 | main | text | 2SLS regression instrumented by assignment, standardized outcomes for low prior AI familiarity |  |  |  |  |  |  | 276 | 0.236 | 0.236 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 72 ✓ “In the low-familiarity sample (N = 276), the analogous estimates were 0.125 and 0.236 standard deviations.” |  |

*Why est_E162_1 is the main estimate:* Only printed numeric estimate for this subset CACE.

### E163 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Typos flag, for Low prior AI familiarity

*No estimate mapped.*

### E164 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Peer originality, for Low prior AI familiarity

*No estimate mapped.*

### E165 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Creativity index, for Low prior AI familiarity

*No estimate mapped.*

### E166 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical Yule's K, for Low prior AI familiarity

*No estimate mapped.*

### E167 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on Lexical TTR, for Low prior AI familiarity

*No estimate mapped.*

### E168 — In Open-ended summary task, AI assistance (AI only) versus Baseline Control on N-gram novelty share, for Low prior AI familiarity

*No estimate mapped.*

### Estimands without a number

- E48: Exhibits are figures without explicit printed numbers.
- E49: Exhibits are figures without explicit printed numbers.
- E50: Exhibits are figures without explicit printed numbers.
- E51: Exhibits are figures without explicit printed numbers.
- E52: Exhibits are figures without explicit printed numbers.
- E53: Exhibits are figures without explicit printed numbers.
- E54: Exhibits are figures without explicit printed numbers.
- E55: Exhibits are figures without explicit printed numbers.
- E56: Exhibits are figures without explicit printed numbers.
- E57: Exhibits are figures without explicit printed numbers.
- E58: Exhibits are figures without explicit printed numbers.
- E59: Exhibits are figures without explicit printed numbers.
- E60: Exhibits are figures without explicit printed numbers.
- E61: Exhibits are figures without explicit printed numbers.
- E62: Exhibits are figures without explicit printed numbers.
- E63: Exhibits are figures without explicit printed numbers.
- E64: Exhibits are figures without explicit printed numbers.
- E65: Exhibits are figures without explicit printed numbers.
- E66: Exhibits are figures without explicit printed numbers.
- E67: Exhibits are figures without explicit printed numbers.
- E68: Exhibits are figures without explicit printed numbers.
- E69: Exhibits are figures without explicit printed numbers.
- E70: Exhibits are figures without explicit printed numbers.
- E71: Exhibits are figures without explicit printed numbers.
- E72: Exhibits are figures without explicit printed numbers.
- E73: Exhibits are figures without explicit printed numbers.
- E74: Exhibits are figures without explicit printed numbers.
- E75: Exhibits are figures without explicit printed numbers.
- E76: Exhibits are figures without explicit printed numbers.
- E77: Exhibits are figures without explicit printed numbers.
- E78: Exhibits are figures without explicit printed numbers.
- E79: Exhibits are figures without explicit printed numbers.
- E80: Exhibits are figures without explicit printed numbers.
- E81: Exhibits are figures without explicit printed numbers.
- E82: Exhibits are figures without explicit printed numbers.
- E83: Exhibits are figures without explicit printed numbers.
- E84: Exhibits are figures without explicit printed numbers.
- E93: Exhibits are figures without explicit printed numbers.
- E94: Exhibits are figures without explicit printed numbers.
- E100: Exhibits are figures without explicit printed numbers.
- E101: Exhibits are figures without explicit printed numbers.
- E102: Exhibits are figures without explicit printed numbers.
- E103: Exhibits are figures without explicit printed numbers.
- E104: Exhibits are figures without explicit printed numbers.
- E105: Exhibits are figures without explicit printed numbers.
- E106: Exhibits are figures without explicit printed numbers.
- E107: Exhibits are figures without explicit printed numbers.
- E108: Exhibits are figures without explicit printed numbers.
- E109: Exhibits are figures without explicit printed numbers.
- E110: Exhibits are figures without explicit printed numbers.
- E111: Exhibits are figures without explicit printed numbers.
- E112: Exhibits are figures without explicit printed numbers.
- E113: Exhibits are figures without explicit printed numbers.
- E114: Exhibits are figures without explicit printed numbers.
- E115: Exhibits are figures without explicit printed numbers.
- E116: Exhibits are figures without explicit printed numbers.
- E117: Exhibits are figures without explicit printed numbers.
- E118: Exhibits are figures without explicit printed numbers.
- E119: Exhibits are figures without explicit printed numbers.
- E120: Exhibits are figures without explicit printed numbers.
- E121: Exhibits are figures without explicit printed numbers.
- E122: Exhibits are figures without explicit printed numbers.
- E124: Exhibits are figures without explicit printed numbers.
- E125: Exhibits are figures without explicit printed numbers.
- E126: Exhibits are figures without explicit printed numbers.
- E127: Exhibits are figures without explicit printed numbers.
- E128: Exhibits are figures without explicit printed numbers.
- E129: Exhibits are figures without explicit printed numbers.
- E130: Exhibits are figures without explicit printed numbers.
- E131: Exhibits are figures without explicit printed numbers.
- E132: Exhibits are figures without explicit printed numbers.
- E133: Exhibits are figures without explicit printed numbers.
- E134: Exhibits are figures without explicit printed numbers.
- E135: Exhibits are figures without explicit printed numbers.
- E137: Exhibits are figures without explicit printed numbers.
- E138: Exhibits are figures without explicit printed numbers.
- E139: Exhibits are figures without explicit printed numbers.
- E140: Exhibits are figures without explicit printed numbers.
- E141: Exhibits are figures without explicit printed numbers.
- E142: Exhibits are figures without explicit printed numbers.
- E143: Exhibits are figures without explicit printed numbers.
- E144: Exhibits are figures without explicit printed numbers.
- E145: Exhibits are figures without explicit printed numbers.
- E146: Exhibits are figures without explicit printed numbers.
- E147: Exhibits are figures without explicit printed numbers.
- E148: Exhibits are figures without explicit printed numbers.
- E150: Exhibits are figures without explicit printed numbers.
- E151: Exhibits are figures without explicit printed numbers.
- E152: Exhibits are figures without explicit printed numbers.
- E153: Exhibits are figures without explicit printed numbers.
- E154: Exhibits are figures without explicit printed numbers.
- E155: Exhibits are figures without explicit printed numbers.
- E156: Exhibits are figures without explicit printed numbers.
- E157: Exhibits are figures without explicit printed numbers.
- E158: Exhibits are figures without explicit printed numbers.
- E159: Exhibits are figures without explicit printed numbers.
- E160: Exhibits are figures without explicit printed numbers.
- E161: Exhibits are figures without explicit printed numbers.
- E163: Exhibits are figures without explicit printed numbers.
- E164: Exhibits are figures without explicit printed numbers.
- E165: Exhibits are figures without explicit printed numbers.
- E166: Exhibits are figures without explicit printed numbers.
- E167: Exhibits are figures without explicit printed numbers.
- E168: Exhibits are figures without explicit printed numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 9 ✓) |
| identification_strategy | "random_assignment" (p. 10 ✓) |
| experimental_design | "across_person" (p. 11 ✓) |
| unit_of_analysis | "individual" (p. 10 ✓) |
| data_source | ["experimental_data"] (p. 9 ✓) |
| period_start_year | null (p. 9 ✓) |
| period_start_month | null |
| period_end_year | null (p. 9 ✓) |
| period_end_month | null |
| sample_size | 1718 (p. 26 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| incentivized | "yes" (p. 26 ✓) |
| focus_topic | "other" [proposed: Survey data quality and detection of AI-assisted responses] (p. 4 ✗) |
| focus_topic_secondary | [] (p. 4 ✗) |
| focus_dimension | ["supply"] (p. 16 ✓) |
| study_notes | "The study tests a framework to detect AI usage among human survey respondents using an embedded AI writing assistant. It also benchmarks detection against synthetic AI agents completing the survey." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Open-ended summary task" |
| task_label | "summarizing_synthesis" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "Participants read short articles and summarized them." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Baseline Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "participants recruited through CloudResearch Connect" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 428 (p. 12 ✓) |
| arm_description | "Instructed not to use external AI tools" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null (p. 10 ✓) |
| ai_role | "none" (p. 10 ✓) |
| is_agentic | null (p. 10 ✓) |
| ai_measure | null (p. 10 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI assistance (AI only)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "participants recruited through CloudResearch Connect" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 436 (p. 12 ✓) |
| arm_description | "Optional embedded AI writing assistant" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini" (p. 41 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI assistance + employer intent" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "participants recruited through CloudResearch Connect" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 416 (p. 12 ✓) |
| arm_description | "Embedded AI writing assistant with long-term automation framing (employer intent)" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini" (p. 41 ✓) |
| ai_role | "open_ended_assistance" (p. 26 ✓) |
| is_agentic | false (p. 26 ✓) |
| ai_measure | "experimental_access" (p. 26 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI assistance (low quality)" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "participants recruited through CloudResearch Connect" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 438 (p. 12 ✓) |
| arm_description | "Low-quality embedded AI writing assistant" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini" (p. 41 ✓) |
| ai_role | "open_ended_assistance" (p. 26 ✓) |
| is_agentic | false (p. 26 ✓) |
| ai_measure | "experimental_access" (p. 26 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "GPT AI agent" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "scripted browser-based agent" (p. 13 ✓) |
| sample_population_type | "other" [proposed: synthetic AI agents] (p. 13 ✓) |
| sample_expertise | "not_applicable" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["online, unspecified"] (p. 13 ✓) |
| n_arm | 406 (p. 20 ✓) |
| arm_description | "Scripted browser-based agent using gpt-4o-mini" (p. 14 ✓) |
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
| sample_population | "open-weight Qwen3-4B-Instruct-2507-4bit model" (p. 45 ✓) |
| sample_population_type | "other" [proposed: synthetic AI agents] (p. 45 ✓) |
| sample_expertise | "not_applicable" (p. 45 ✓) |
| sample_representativeness | "non_representative_sample" (p. 45 ✓) |
| countries | ["online, unspecified"] (p. 45 ✓) |
| n_arm | 553 (p. 46 ✓) |
| arm_description | "Scripted browser-based agent using Qwen3 4B" (p. 20 ✓) |
| arm_notes | null |
| ai_model | "Qwen3-4B-Instruct-2507-4bit" (p. 45 ✓) |
| ai_role | "ai_only" (p. 45 ✓) |
| is_agentic | true (p. 45 ✓) |
| ai_measure | "experimental_access" (p. 45 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 111 result row(s) (30 reference-arm rows, 94 marked main). Quotes found: 284/286.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Submitted written response | full sample |  | reference | ✓ |  | 87.2 |  |  |  |  | Table A.2, col Difference, row Submitted written response |
| T1 | T1 | C | Submitted written response | full sample |  | main | ✓ |  | 90.4 |  | +3.2 pp |  | 0.11 | Table A.2, col Difference, row Submitted written response |
| T1 | T1 | C | Submitted written response | full sample |  | robustness |  |  |  |  | +3.2 pp |  | 0.11 | Table A.3, col Retention difference, row Submitted written response |
| T1 | C |  | Final survey completion | full sample |  | reference | ✓ |  | 85.8 |  |  |  |  | Table A.2, col Difference, row Final survey completion |
| T1 | T1 | C | Final survey completion | full sample |  | main | ✓ |  | 87.2 |  | +1.4 pp |  | 0.519 | Table A.2, col Difference, row Final survey completion |
| T1 | T1 | C | Final survey completion | full sample |  | robustness |  |  |  |  | +1.4 pp |  | 0.519 | Table A.3, col Retention difference, row Final survey completion |
| T1 | C |  | Final completion among text submitters | full sample |  | reference | ✓ |  | 98.4 |  |  |  |  | Table A.2, col Difference, row Final completion among text submitters |
| T1 | T1 | C | Final completion among text submitters | full sample |  | main | ✓ |  | 96.5 |  | -1.9 pp |  | 0.09 | Table A.2, col Difference, row Final completion among text submitters |
| T1 | T1 | C | Final completion among text submitters | full sample |  | robustness |  |  |  |  | -1.9 pp |  | 0.09 | Table A.3, col Retention difference, row Final completion among text submitters |
| T1 | T2 | C | Submitted written response | full sample |  | main | ✓ |  |  |  | -1.2 pp |  | 0.643 | Table A.3, col Retention difference, row Submitted written response |
| T1 | T2 | C | Final survey completion | full sample |  | main | ✓ |  |  |  | -2.6 pp |  | 0.294 | Table A.3, col Retention difference, row Final survey completion |
| T1 | T2 | C | Final completion among text submitters | full sample |  | main | ✓ |  |  |  | -1.6 pp |  | 0.127 | Table A.3, col Retention difference, row Final completion among text submitters |
| T1 | T3 | C | Submitted written response | full sample |  | main | ✓ |  |  |  | +2.6 pp |  | 0.199 | Table A.3, col Retention difference, row Submitted written response |
| T1 | T3 | C | Final survey completion | full sample |  | main | ✓ |  |  |  | +1.7 pp |  | 0.459 | Table A.3, col Retention difference, row Final survey completion |
| T1 | T3 | C | Final completion among text submitters | full sample |  | main | ✓ |  |  |  | -1.1 pp |  | 0.355 | Table A.3, col Retention difference, row Final completion among text submitters |
| T1 | C |  | Submitted written response | Female |  | reference | ✓ |  | 88.4 |  |  |  |  | Table A.4, col AI - Control, row Female |
| T1 | T1 | C | Submitted written response | Female |  | main | ✓ |  | 88.6 |  | +0.2 pp |  | 0.088 | Table A.4, col AI - Control, row Female |
| T1 | C |  | Submitted written response | Age 46 or older |  | reference | ✓ |  | 85.4 |  |  |  |  | Table A.4, col AI - Control, row Age 46 or older |
| T1 | T1 | C | Submitted written response | Age 46 or older |  | main | ✓ |  | 91.2 |  | +5.8 pp |  | 0.267 | Table A.4, col AI - Control, row Age 46 or older |
| T1 | C |  | Submitted written response | No bachelor’s degree |  | reference | ✓ |  | 85.5 |  |  |  |  | Table A.4, col AI - Control, row No bachelor’s degree |
| T1 | T1 | C | Submitted written response | No bachelor’s degree |  | main | ✓ |  | 88.2 |  | +2.7 pp |  | 0.771 | Table A.4, col AI - Control, row No bachelor’s degree |
| T1 | C |  | Submitted written response | Non-White |  | reference | ✓ |  | 88.1 |  |  |  |  | Table A.4, col AI - Control, row Non-White |
| T1 | T1 | C | Submitted written response | Non-White |  | main | ✓ |  | 90.6 |  | +2.6 pp |  | 0.802 | Table A.4, col AI - Control, row Non-White |
| T1 | C |  | Submitted written response | Hispanic/Latino |  | reference | ✓ |  | 93.5 |  |  |  |  | Table A.4, col AI - Control, row Hispanic/Latino |
| T1 | T1 | C | Submitted written response | Hispanic/Latino |  | main | ✓ |  | 97.3 |  | +3.8 pp |  | 0.92 | Table A.4, col AI - Control, row Hispanic/Latino |
| T1 | C |  | Submitted written response | Not currently working |  | reference | ✓ |  | 87.8 |  |  |  |  | Table A.4, col AI - Control, row Not currently working |
| T1 | T1 | C | Submitted written response | Not currently working |  | main | ✓ |  | 88.3 |  | +0.5 pp |  | 0.427 | Table A.4, col AI - Control, row Not currently working |
| T1 | C |  | Final survey completion | Female |  | reference | ✓ |  | 86.5 |  |  |  |  | Table A.4, col AI - Control, row Female |
| T1 | T1 | C | Final survey completion | Female |  | main | ✓ |  | 85.4 |  | -1.2 pp |  | 0.172 | Table A.4, col AI - Control, row Female |
| T1 | C |  | Final survey completion | Age 46 or older |  | reference | ✓ |  | 83.4 |  |  |  |  | Table A.4, col AI - Control, row Age 46 or older |
| T1 | T1 | C | Final survey completion | Age 46 or older |  | main | ✓ |  | 86.3 |  | +2.9 pp |  | 0.583 | Table A.4, col AI - Control, row Age 46 or older |
| T1 | C |  | Final survey completion | No bachelor’s degree |  | reference | ✓ |  | 83.6 |  |  |  |  | Table A.4, col AI - Control, row No bachelor’s degree |
| T1 | T1 | C | Final survey completion | No bachelor’s degree |  | main | ✓ |  | 85.2 |  | +1.6 pp |  | 0.996 | Table A.4, col AI - Control, row No bachelor’s degree |
| T1 | C |  | Final survey completion | Non-White |  | reference | ✓ |  | 86.9 |  |  |  |  | Table A.4, col AI - Control, row Non-White |
| T1 | T1 | C | Final survey completion | Non-White |  | main | ✓ |  | 87.5 |  | +0.6 pp |  | 0.766 | Table A.4, col AI - Control, row Non-White |
| T1 | C |  | Final survey completion | Hispanic/Latino |  | reference | ✓ |  | 91.3 |  |  |  |  | Table A.4, col AI - Control, row Hispanic/Latino |
| T1 | T1 | C | Final survey completion | Hispanic/Latino |  | main | ✓ |  | 94.6 |  | +3.3 pp |  | 0.754 | Table A.4, col AI - Control, row Hispanic/Latino |
| T1 | C |  | Final survey completion | Not currently working |  | reference | ✓ |  | 86.5 |  |  |  |  | Table A.4, col AI - Control, row Not currently working |
| T1 | T1 | C | Final survey completion | Not currently working |  | main | ✓ |  | 85.8 |  | -0.7 pp |  | 0.57 | Table A.4, col AI - Control, row Not currently working |
| T1 | C |  | Keystroke / char ratio | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Key/char, row AI assistance |
| T1 | T1 | C | Keystroke / char ratio | full sample |  | main | ✓ | 436 |  |  | -1.037*** | 0.058 | *** | Table A.7, col Key/char, row AI assistance |
| T1 | T1 | C | Keystroke / char ratio | full sample |  | supporting |  |  |  |  | 1.040 |  |  | text |
| T1 | T1 | C | Keystroke / char ratio | full sample |  | robustness |  | 436 |  |  | -1.037*** | 0.058 | *** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Key/char, row AI assistance |
| T1 | C |  | Deletion rate | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Delete rate, row AI assistance |
| T1 | T1 | C | Deletion rate | full sample |  | main | ✓ | 436 |  |  | -0.788*** | 0.063 | *** | Table A.7, col Delete rate, row AI assistance |
| T1 | T1 | C | Deletion rate | full sample |  | robustness |  | 436 |  |  | -0.788*** | 0.063 | *** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Delete rate, row AI assistance |
| T1 | C |  | Paste detected | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Paste, row AI assistance |
| T1 | T1 | C | Paste detected | full sample |  | main | ✓ | 436 |  |  | 0.805*** | 0.062 | *** | Table A.7, col Paste, row AI assistance |
| T1 | T1 | C | Paste detected | full sample |  | robustness |  | 436 |  |  | 0.805*** | 0.062 | *** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Paste, row AI assistance |
| T1 | C |  | Words | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Words, row AI assistance |
| T1 | T1 | C | Words | full sample |  | main | ✓ | 436 |  |  | 0.403*** | 0.066 | *** | Table A.7, col Words, row AI assistance |
| T1 | T1 | C | Words | full sample |  | robustness |  | 436 |  |  | 0.403*** | 0.066 | *** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Words, row AI assistance |
| T1 | C |  | Seconds per word | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Sec./word, row AI assistance |
| T1 | T1 | C | Seconds per word | full sample |  | main | ✓ | 436 |  |  | -0.200*** | 0.07 | *** | Table A.7, col Sec./word, row AI assistance |
| T1 | T1 | C | Seconds per word | full sample |  | robustness |  | 436 |  |  | -0.200*** | 0.07 | *** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Sec./word, row AI assistance |
| T1 | C |  | Cut detected | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Cut, row AI assistance |
| T1 | T1 | C | Cut detected | full sample |  | main | ✓ | 436 |  |  | -0.056 | 0.069 |  | Table A.7, col Cut, row AI assistance |
| T1 | T1 | C | Cut detected | full sample |  | robustness |  | 436 |  |  | -0.056 | 0.069 |  | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Cut, row AI assistance |
| T1 | C |  | Similarity to AI baseline | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col AI sim., row AI assistance |
| T1 | T1 | C | Similarity to AI baseline | full sample |  | main | ✓ | 436 |  |  | 0.383*** | 0.065 | *** | Table A.7, col AI sim., row AI assistance |
| T1 | T1 | C | Similarity to AI baseline | full sample |  | robustness |  | 436 |  |  | 0.383*** | 0.065 | *** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col AI sim., row AI assistance |
| T1 | C |  | Typos flag | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Typos, row AI assistance |
| T1 | T1 | C | Typos flag | full sample |  | main | ✓ | 436 |  |  | -0.515*** | 0.066 | *** | Table A.7, col Typos, row AI assistance |
| T1 | T1 | C | Typos flag | full sample |  | robustness |  | 436 |  |  | -0.515*** | 0.066 | *** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Typos, row AI assistance |
| T1 | C |  | Peer originality | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Peer orig., row AI assistance |
| T1 | T1 | C | Peer originality | full sample |  | main | ✓ | 436 |  |  | -0.161** | 0.068 | ** | Table A.7, col Peer orig., row AI assistance |
| T1 | T1 | C | Peer originality | full sample |  | robustness |  | 436 |  |  | -0.213*** | 0.068 | *** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Peer orig., row AI assistance |
| T1 | C |  | Creativity index | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Creativ. index, row AI assistance |
| T1 | T1 | C | Creativity index | full sample |  | main | ✓ | 436 |  |  | -0.357*** | 0.066 | *** | Table A.7, col Creativ. index, row AI assistance |
| T1 | T1 | C | Creativity index | full sample |  | robustness |  | 436 |  |  | -0.381*** | 0.066 | *** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Creativ. index, row AI assistance |
| T1 | C |  | Lexical Yule's K | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col Yule’s K, row AI assistance |
| T1 | T1 | C | Lexical Yule's K | full sample |  | main | ✓ | 436 |  |  | -0.278*** | 0.065 | *** | Table A.7, col Yule’s K, row AI assistance |
| T1 | T1 | C | Lexical Yule's K | full sample |  | robustness |  | 436 |  |  | -0.278*** | 0.065 | *** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col Yule’s K, row AI assistance |
| T1 | C |  | Lexical TTR | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col TTR, row AI assistance |
| T1 | T1 | C | Lexical TTR | full sample |  | main | ✓ | 436 |  |  | 0.137** | 0.066 | ** | Table A.7, col TTR, row AI assistance |
| T1 | T1 | C | Lexical TTR | full sample |  | robustness |  | 436 |  |  | 0.137** | 0.066 | ** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col TTR, row AI assistance |
| T1 | C |  | N-gram novelty share | full sample |  | reference | ✓ | 428 |  |  |  |  |  | Table A.7, col N-gram nov., row AI assistance |
| T1 | T1 | C | N-gram novelty share | full sample |  | main | ✓ | 436 |  |  | -0.329*** | 0.066 | *** | Table A.7, col N-gram nov., row AI assistance |
| T1 | T1 | C | N-gram novelty share | full sample |  | robustness |  | 436 |  |  | -0.329*** | 0.066 | *** | Table A.9, panel Panel A. AI assistance vs Baseline Control, col N-gram nov., row AI assistance |
| T1 | T1 | C | Keystroke / char ratio | full sample |  | main | ✓ | 436 |  |  | -1.539*** | 0.083 | *** | Table A.8, col Key/char, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Deletion rate | full sample |  | main | ✓ | 436 |  |  | -1.169*** | 0.093 | *** | Table A.8, col Delete rate, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Paste detected | full sample |  | main | ✓ | 436 |  |  | 1.194*** | 0.093 | *** | Table A.8, col Paste, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Words | full sample |  | main | ✓ | 436 |  |  | 0.598*** | 0.098 | *** | Table A.8, col Words, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Seconds per word | full sample |  | main | ✓ | 436 |  |  | -0.297*** | 0.104 | *** | Table A.8, col Sec./word, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Cut detected | full sample |  | main | ✓ | 436 |  |  | -0.083 | 0.103 |  | Table A.8, col Cut, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Similarity to AI baseline | full sample |  | main | ✓ | 436 |  |  | 0.568*** | 0.096 | *** | Table A.8, col AI sim., row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Typos flag | full sample |  | main | ✓ | 436 |  |  | -0.765*** | 0.097 | *** | Table A.8, col Typos, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Peer originality | full sample |  | main | ✓ | 436 |  |  | -0.240** | 0.101 | ** | Table A.8, col Peer orig., row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Creativity index | full sample |  | main | ✓ | 436 |  |  | -0.530*** | 0.097 | *** | Table A.8, col Creativ. index, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Lexical Yule's K | full sample |  | main | ✓ | 436 |  |  | -0.413*** | 0.096 | *** | Table A.8, col Yule’s K, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | Lexical TTR | full sample |  | main | ✓ | 436 |  |  | 0.204** | 0.097 | ** | Table A.8, col TTR, row Actual AI use (2SLS CACE) |
| T1 | T1 | C | N-gram novelty share | full sample |  | main | ✓ | 436 |  |  | -0.488*** | 0.096 | *** | Table A.8, col N-gram nov., row Actual AI use (2SLS CACE) |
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
| T1 | T4 | C | Lexical Yule's K | full sample |  | main | ✓ | 406 |  |  | -0.835*** | 0.058 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col Yule’s K, row AI agent |
| T1 | T4 | C | Lexical TTR | full sample |  | main | ✓ | 406 |  |  | 0.456*** | 0.063 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col TTR, row AI agent |
| T1 | T4 | C | N-gram novelty share | full sample |  | main | ✓ | 406 |  |  | -1.075*** | 0.053 | *** | Table A.9, panel Panel B. AI agent vs Baseline Control, col N-gram nov., row AI agent |
| T1 | C |  | Similarity to AI baseline | High prior AI familiarity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | High prior AI familiarity |  | main | ✓ |  |  |  | 0.492 |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | High prior AI familiarity |  | main | ✓ |  |  |  | 0.659 |  |  | text |
| T1 | C |  | Similarity to AI baseline | Low prior AI familiarity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | Low prior AI familiarity |  | main | ✓ |  |  |  | 0.125 |  |  | text |
| T1 | T1 | C | Similarity to AI baseline | Low prior AI familiarity |  | main | ✓ |  |  |  | 0.236 |  |  | text |

### Checks: 51 failing, 322 warnings

- **fail** `study.focus_topic` quote_not_found: quote not found in the PDF text (p. 4): "response authorship as an ongoing measurement problem for survey research"
- **fail** `study.focus_topic_secondary` quote_not_found: quote not found in the PDF text (p. 4): "response authorship as an ongoing measurement problem for survey research"
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 2677 exceeds sample_size 1718
- **fail** `tasks[0].results[79]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[80]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[81]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[82]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[83]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[84]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[85]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[86]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[87]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[88]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[89]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[90]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[91]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[107]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[110]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[1].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[2].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[4].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[5].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[7].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[8].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[9].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[10].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[11].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[12].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[13].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[14].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[16].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[18].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[20].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[22].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[24].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[26].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[28].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[30].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[32].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[34].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[36].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `tasks[0].results[38].effect_type` not_in_options: 'difference' is not a category of effect_type
- **fail** `estimates[est_E4_1]` source_cell_mismatch: effect -1.2 is not printed in the cited cell “+3.2 pp” (Table A.3, row “Submitted written response”, column “Retention difference”)
- **fail** `estimates[est_E5_1]` source_cell_mismatch: effect -2.6 is not printed in the cited cell “+1.4 pp” (Table A.3, row “Final survey completion”, column “Retention difference”)
- **fail** `estimates[est_E6_1]` source_cell_mismatch: effect -1.6 is not printed in the cited cell “-1.9 pp” (Table A.3, row “Final completion among text submitters”, column “Retention difference”)
- **fail** `estimates[est_E7_1]` source_cell_mismatch: effect 2.6 is not printed in the cited cell “+3.2 pp” (Table A.3, row “Submitted written response”, column “Retention difference”)
- **fail** `estimates[est_E8_1]` source_cell_mismatch: effect 1.7 is not printed in the cited cell “+1.4 pp” (Table A.3, row “Final survey completion”, column “Retention difference”)
- **fail** `estimates[est_E9_1]` source_cell_mismatch: effect -1.1 is not printed in the cited cell “-1.9 pp” (Table A.3, row “Final completion among text submitters”, column “Retention difference”)
- **fail** `estimates[est_E1_2]` duplicate_source_cell: 3 estimates cite the same cell (Table A.3, row 0, column 2): est_E1_2, est_E4_1, est_E7_1
- **fail** `estimates[est_E2_2]` duplicate_source_cell: 3 estimates cite the same cell (Table A.3, row 3, column 2): est_E2_2, est_E5_1, est_E8_1
- **fail** `estimates[est_E3_2]` duplicate_source_cell: 3 estimates cite the same cell (Table A.3, row 6, column 2): est_E3_2, est_E6_1, est_E9_1
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].stats:n` number_on_page_not_in_quote: n = 428 is on the cited page but not in the quote
- **warn** `tasks[0].results[74].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[74].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].stats:n` number_on_page_not_in_quote: n = 436 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].effect:n_obs` number_on_page_not_in_quote: n_obs = 864 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 6 of 6; outcomes 17 of 20
- estimands: 147 in both runs, 21 only here, 26 only in r2
- estimates: 43 stable, 0 with a differing field, 38 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 45/48
- design cells over 0 runs and the primary: 63 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
