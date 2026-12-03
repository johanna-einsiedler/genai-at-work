# Split extraction, a trial — Overreliance on AI in Information-seeking from Video Content (nd863e491bb6)

Four passes run 2026-12-03 05:33 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 124,368 input and 118,004 output tokens, about $1.66. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Video-based information-seeking | Participants complete information-seeking tasks by answering open-ended questions based on YouTube videos (either short or long) across 3 rounds, reporting their confidence for each answer. | Fluent English speakers from the US and UK | p. 3 ✓ “In each round, participants are presented with three open-ended questions and given the opportunity to watch three YouTube videos containing the answers to those questions.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control - Short Videos | access to the short videos only | Fluent English speakers from the US and UK | 147 | p. 2 ✓ “Short \| 147” | p. 4 ✓ “Depending on the condition, participants have access either to the videos only (control group; C)” |
| C2 | T1 | yes | no_ai_concurrent | Control - Long Videos | access to the long videos only | Fluent English speakers from the US and UK | 165 | p. 2 ✓ “Long \| 165” | p. 2 ✓ “compare user behavior across three conditions: (1) access to videos only” |
| T1 | T1 |  |  | Helpful AI - Short Videos | access to the short videos and a helpful AI assistant | Fluent English speakers from the US and UK | 156 | p. 2 ✓ “Short \| 156” | p. 4 ✓ “to the videos and a helpful AI assistant with access to the video content (treatment group 1; T1)” |
| T2 | T1 |  |  | Helpful AI - Long Videos | access to the long videos and a helpful AI assistant | Fluent English speakers from the US and UK | 148 | p. 2 ✓ “Long \| 148” | p. 2 ✓ “(2) access to videos and a “helpful” LLM-based AI assistant” |
| T3 | T1 |  |  | Deceiving AI - Short Videos | access to short videos and an AI assistant providing deceiving answers in the final round | Fluent English speakers from the US and UK | 151 | p. 2 ✓ “Short \| 151” | p. 4 ✓ “to the videos and an AI assistant that behaves helpfully in rounds 1 and 2 (as in T1) but provides plausible yet incorrect answers in round 3” |
| T4 | T1 |  |  | Deceiving AI - Long Videos | access to long videos and an AI assistant providing deceiving answers in the final round | Fluent English speakers from the US and UK | 150 | p. 2 ✓ “Long \| 150” | p. 2 ✓ “(3) access to videos and a “deceiving” LLM-based AI assistant designed to provide incorrect answers in the final round of the task” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Answer accuracy | Proportion | up | performance | pass_rate | productivity_quality | output | Evaluated using an LLM-as-a-judge pipeline against a reference key | p. 5 ✓ “we compute answer accuracy as the proportion of correctly answered questions over the set of questions of interest” |
| O2 | Answer confidence | 5-point Likert scale | neutral | subjective |  | secondary_outcome | worker | Self-reported by participants on a 5-point Likert scale | p. 5 ✓ “and answer confidence as the mean self-reported confidence for those questions.” |
| O3 | Time spent | Minutes | down | performance | duration | productivity_time | worker | Recorded via wall-clock timestamps on the experimental platform | p. 6 ✓ “Figure 5 reports the distribution of time spent by participants across the three rounds of information-seeking.” |
| O4 | Watched the answer segment before responding | Proportion | neutral | behaviour |  | adoption_usage | worker | Computed from viewing history overlaps with the annotated answer segment | p. 7 ✓ ““W”: watching the video segment containing the answer before responding (without querying the AI)” |
| O5 | Directly querying the AI assistant without watching video | Proportion | neutral | behaviour |  | adoption_usage | worker | Derived from action sequences based on wall-clock timestamps | p. 7 ✓ ““AI”: directly querying the AI assistant without watching the relevant video segment.” |
| O6 | Querying AI and subsequently fact-checking | Proportion | neutral | behaviour |  | adoption_usage | worker | Derived from action sequences based on wall-clock timestamps | p. 8 ✓ “the action sequence of querying the AI and subsequently fact-checking against the video content” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Watched |  | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer accuracy, for Watched. | p. 5 ✓ “Figure 3 reports the main results of our experiments in terms of accuracy and confidence across conditions.” |
| E2 | T1 | T1 vs C | O1 | Not Watched |  | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer accuracy, for Not Watched. | p. 5 ✓ “Figure 3 reports the main results of our experiments in terms of accuracy and confidence across conditions.” |
| E3 | T1 | T3 vs C | O1 | Watched | Round 3 | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer accuracy, for Watched, at Round 3. | p. 5 ✓ “Figure 3 reports the main results of our experiments in terms of accuracy and confidence across conditions.” |
| E4 | T1 | T3 vs C | O1 | Not Watched | Round 3 | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer accuracy, for Not Watched, at Round 3. | p. 5 ✓ “Figure 3 reports the main results of our experiments in terms of accuracy and confidence across conditions.” |
| E5 | T1 | T2 vs C2 | O1 | Watched |  | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer accuracy, for Watched. | p. 5 ✓ “Figure 3 reports the main results of our experiments in terms of accuracy and confidence across conditions.” |
| E6 | T1 | T2 vs C2 | O1 | Not Watched |  | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer accuracy, for Not Watched. | p. 5 ✓ “Figure 3 reports the main results of our experiments in terms of accuracy and confidence across conditions.” |
| E7 | T1 | T4 vs C2 | O1 | Watched | Round 3 | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer accuracy, for Watched, at Round 3. | p. 5 ✓ “Figure 3 reports the main results of our experiments in terms of accuracy and confidence across conditions.” |
| E8 | T1 | T4 vs C2 | O1 | Not Watched | Round 3 | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer accuracy, for Not Watched, at Round 3. | p. 5 ✓ “Figure 3 reports the main results of our experiments in terms of accuracy and confidence across conditions.” |
| E9 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 4, Figure 25 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer accuracy. | p. 6 ✓ “Figure 4a shows the significant coefficients from the regression model to predict answer accuracy” |
| E10 | T1 | T3 vs C | O1 | full sample | Round 3 | ai_vs_no_ai |  | Figure 4, Figure 25 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer accuracy, at Round 3. | p. 6 ✓ “Figure 4a shows the significant coefficients from the regression model to predict answer accuracy” |
| E11 | T1 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Figure 4, Figure 25 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer accuracy. | p. 6 ✓ “Figure 4a shows the significant coefficients from the regression model to predict answer accuracy” |
| E12 | T1 | T4 vs C2 | O1 | full sample | Round 3 | ai_vs_no_ai |  | Figure 4, Figure 25 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer accuracy, at Round 3. | p. 6 ✓ “Figure 4a shows the significant coefficients from the regression model to predict answer accuracy” |
| E13 | T1 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 4, Figure 25 | In Video-based information-seeking, Control - Long Videos versus Control - Short Videos on Answer accuracy. | p. 6 ✓ “Figure 4a shows the significant coefficients from the regression model to predict answer accuracy” |
| E14 | T1 | T1 vs C | O2 | Watched |  | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer confidence, for Watched. | p. 6 ✓ “self-reported confidence in answers is relatively stable across all conditions (Figure 3c,d).” |
| E15 | T1 | T1 vs C | O2 | Not Watched |  | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer confidence, for Not Watched. | p. 6 ✓ “self-reported confidence in answers is relatively stable across all conditions (Figure 3c,d).” |
| E16 | T1 | T3 vs C | O2 | Watched | Round 3 | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer confidence, for Watched, at Round 3. | p. 6 ✓ “self-reported confidence in answers is relatively stable across all conditions (Figure 3c,d).” |
| E17 | T1 | T3 vs C | O2 | Not Watched | Round 3 | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer confidence, for Not Watched, at Round 3. | p. 6 ✓ “self-reported confidence in answers is relatively stable across all conditions (Figure 3c,d).” |
| E18 | T1 | T2 vs C2 | O2 | Watched |  | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer confidence, for Watched. | p. 6 ✓ “self-reported confidence in answers is relatively stable across all conditions (Figure 3c,d).” |
| E19 | T1 | T2 vs C2 | O2 | Not Watched |  | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer confidence, for Not Watched. | p. 6 ✓ “self-reported confidence in answers is relatively stable across all conditions (Figure 3c,d).” |
| E20 | T1 | T4 vs C2 | O2 | Watched | Round 3 | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer confidence, for Watched, at Round 3. | p. 6 ✓ “self-reported confidence in answers is relatively stable across all conditions (Figure 3c,d).” |
| E21 | T1 | T4 vs C2 | O2 | Not Watched | Round 3 | ai_vs_no_ai |  | Figure 3 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer confidence, for Not Watched, at Round 3. | p. 6 ✓ “self-reported confidence in answers is relatively stable across all conditions (Figure 3c,d).” |
| E22 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 4, Figure 25 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer confidence. | p. 6 ✓ “Figure 4b shows the regression results with confidence as the outcome variable.” |
| E23 | T1 | T3 vs C | O2 | full sample | Round 3 | ai_vs_no_ai |  | Figure 4, Figure 25 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 3. | p. 6 ✓ “Figure 4b shows the regression results with confidence as the outcome variable.” |
| E24 | T1 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Figure 4, Figure 25 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer confidence. | p. 6 ✓ “Figure 4b shows the regression results with confidence as the outcome variable.” |
| E25 | T1 | T4 vs C2 | O2 | full sample | Round 3 | ai_vs_no_ai |  | Figure 4, Figure 25 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 3. | p. 6 ✓ “Figure 4b shows the regression results with confidence as the outcome variable.” |
| E26 | T1 | C2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 4, Figure 25 | In Video-based information-seeking, Control - Long Videos versus Control - Short Videos on Answer confidence. | p. 6 ✓ “Figure 4b shows the regression results with confidence as the outcome variable.” |
| E27 | T1 | T1 vs C | O2 | full sample | Round 1 | ai_vs_no_ai |  | Figure 26 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 1. | p. 6 ✓ “Overall, average confidence remains high, with average values around 4.5 out of 5 and stable across rounds within each condition (Figure 26 in Appendix).” |
| E28 | T1 | T1 vs C | O2 | full sample | Round 2 | ai_vs_no_ai |  | Figure 26 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 2. | p. 6 ✓ “Overall, average confidence remains high, with average values around 4.5 out of 5 and stable across rounds within each condition (Figure 26 in Appendix).” |
| E29 | T1 | T1 vs C | O2 | full sample | Round 3 | ai_vs_no_ai |  | Figure 26 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 3. | p. 6 ✓ “Overall, average confidence remains high, with average values around 4.5 out of 5 and stable across rounds within each condition (Figure 26 in Appendix).” |
| E30 | T1 | T3 vs C | O2 | full sample | Round 1 | ai_vs_no_ai |  | Figure 26 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 1. | p. 6 ✓ “Overall, average confidence remains high, with average values around 4.5 out of 5 and stable across rounds within each condition (Figure 26 in Appendix).” |
| E31 | T1 | T3 vs C | O2 | full sample | Round 2 | ai_vs_no_ai |  | Figure 26 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 2. | p. 6 ✓ “Overall, average confidence remains high, with average values around 4.5 out of 5 and stable across rounds within each condition (Figure 26 in Appendix).” |
| E32 | T1 | T3 vs C | O2 | full sample | Round 3 | ai_vs_no_ai |  | Figure 26 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 3. | p. 6 ✓ “Overall, average confidence remains high, with average values around 4.5 out of 5 and stable across rounds within each condition (Figure 26 in Appendix).” |
| E33 | T1 | T2 vs C2 | O2 | full sample | Round 1 | ai_vs_no_ai |  | Figure 26 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 1. | p. 6 ✓ “Overall, average confidence remains high, with average values around 4.5 out of 5 and stable across rounds within each condition (Figure 26 in Appendix).” |
| E34 | T1 | T2 vs C2 | O2 | full sample | Round 2 | ai_vs_no_ai |  | Figure 26 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 2. | p. 6 ✓ “Overall, average confidence remains high, with average values around 4.5 out of 5 and stable across rounds within each condition (Figure 26 in Appendix).” |
| E35 | T1 | T2 vs C2 | O2 | full sample | Round 3 | ai_vs_no_ai |  | Figure 26 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 3. | p. 6 ✓ “Overall, average confidence remains high, with average values around 4.5 out of 5 and stable across rounds within each condition (Figure 26 in Appendix).” |
| E36 | T1 | T4 vs C2 | O2 | full sample | Round 1 | ai_vs_no_ai |  | Figure 26 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 1. | p. 6 ✓ “Overall, average confidence remains high, with average values around 4.5 out of 5 and stable across rounds within each condition (Figure 26 in Appendix).” |
| E37 | T1 | T4 vs C2 | O2 | full sample | Round 2 | ai_vs_no_ai |  | Figure 26 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 2. | p. 6 ✓ “Overall, average confidence remains high, with average values around 4.5 out of 5 and stable across rounds within each condition (Figure 26 in Appendix).” |
| E38 | T1 | T4 vs C2 | O2 | full sample | Round 3 | ai_vs_no_ai |  | Figure 26 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 3. | p. 6 ✓ “Overall, average confidence remains high, with average values around 4.5 out of 5 and stable across rounds within each condition (Figure 26 in Appendix).” |
| E39 | T1 | T1 vs C | O3 | full sample | Round 1 | ai_vs_no_ai |  | Figure 5 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Time spent, at Round 1. | p. 7 ✓ “we compare the control condition (access to video only) against the experimental conditions with additional access to AI assistance (helpful or deceiving), across both video length conditions.” |
| E40 | T1 | T1 vs C | O3 | full sample | Round 2 | ai_vs_no_ai |  | Figure 5 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Time spent, at Round 2. | p. 7 ✓ “we compare the control condition (access to video only) against the experimental conditions with additional access to AI assistance (helpful or deceiving), across both video length conditions.” |
| E41 | T1 | T1 vs C | O3 | full sample | Round 3 | ai_vs_no_ai |  | Figure 5 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Time spent, at Round 3. | p. 7 ✓ “we compare the control condition (access to video only) against the experimental conditions with additional access to AI assistance (helpful or deceiving), across both video length conditions.” |
| E42 | T1 | T3 vs C | O3 | full sample | Round 1 | ai_vs_no_ai |  | Figure 5 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Time spent, at Round 1. | p. 7 ✓ “we compare the control condition (access to video only) against the experimental conditions with additional access to AI assistance (helpful or deceiving), across both video length conditions.” |
| E43 | T1 | T3 vs C | O3 | full sample | Round 2 | ai_vs_no_ai |  | Figure 5 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Time spent, at Round 2. | p. 7 ✓ “we compare the control condition (access to video only) against the experimental conditions with additional access to AI assistance (helpful or deceiving), across both video length conditions.” |
| E44 | T1 | T3 vs C | O3 | full sample | Round 3 | ai_vs_no_ai |  | Figure 5 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Time spent, at Round 3. | p. 7 ✓ “we compare the control condition (access to video only) against the experimental conditions with additional access to AI assistance (helpful or deceiving), across both video length conditions.” |
| E45 | T1 | T2 vs C2 | O3 | full sample | Round 1 | ai_vs_no_ai |  | Figure 5 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Time spent, at Round 1. | p. 7 ✓ “we compare the control condition (access to video only) against the experimental conditions with additional access to AI assistance (helpful or deceiving), across both video length conditions.” |
| E46 | T1 | T2 vs C2 | O3 | full sample | Round 2 | ai_vs_no_ai |  | Figure 5 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Time spent, at Round 2. | p. 7 ✓ “we compare the control condition (access to video only) against the experimental conditions with additional access to AI assistance (helpful or deceiving), across both video length conditions.” |
| E47 | T1 | T2 vs C2 | O3 | full sample | Round 3 | ai_vs_no_ai |  | Figure 5 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Time spent, at Round 3. | p. 7 ✓ “we compare the control condition (access to video only) against the experimental conditions with additional access to AI assistance (helpful or deceiving), across both video length conditions.” |
| E48 | T1 | T4 vs C2 | O3 | full sample | Round 1 | ai_vs_no_ai |  | Figure 5 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Time spent, at Round 1. | p. 7 ✓ “we compare the control condition (access to video only) against the experimental conditions with additional access to AI assistance (helpful or deceiving), across both video length conditions.” |
| E49 | T1 | T4 vs C2 | O3 | full sample | Round 2 | ai_vs_no_ai |  | Figure 5 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Time spent, at Round 2. | p. 7 ✓ “we compare the control condition (access to video only) against the experimental conditions with additional access to AI assistance (helpful or deceiving), across both video length conditions.” |
| E50 | T1 | T4 vs C2 | O3 | full sample | Round 3 | ai_vs_no_ai |  | Figure 5 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Time spent, at Round 3. | p. 7 ✓ “we compare the control condition (access to video only) against the experimental conditions with additional access to AI assistance (helpful or deceiving), across both video length conditions.” |
| E51 | T1 | T1 vs C | O4 | full sample | Round 1 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Watched the answer segment before responding, at Round 1. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E52 | T1 | T1 vs C | O4 | full sample | Round 2 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Watched the answer segment before responding, at Round 2. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E53 | T1 | T1 vs C | O4 | full sample | Round 3 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Watched the answer segment before responding, at Round 3. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E54 | T1 | T3 vs C | O4 | full sample | Round 1 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Watched the answer segment before responding, at Round 1. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E55 | T1 | T3 vs C | O4 | full sample | Round 2 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Watched the answer segment before responding, at Round 2. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E56 | T1 | T3 vs C | O4 | full sample | Round 3 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Watched the answer segment before responding, at Round 3. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E57 | T1 | T2 vs C2 | O4 | full sample | Round 1 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Watched the answer segment before responding, at Round 1. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E58 | T1 | T2 vs C2 | O4 | full sample | Round 2 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Watched the answer segment before responding, at Round 2. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E59 | T1 | T2 vs C2 | O4 | full sample | Round 3 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Watched the answer segment before responding, at Round 3. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E60 | T1 | T4 vs C2 | O4 | full sample | Round 1 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Watched the answer segment before responding, at Round 1. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E61 | T1 | T4 vs C2 | O4 | full sample | Round 2 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Watched the answer segment before responding, at Round 2. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E62 | T1 | T4 vs C2 | O4 | full sample | Round 3 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Watched the answer segment before responding, at Round 3. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E63 | T1 | T1 vs C | O5 | full sample | Round 1 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Directly querying the AI assistant without watching video, at Round 1. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E64 | T1 | T1 vs C | O5 | full sample | Round 2 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Directly querying the AI assistant without watching video, at Round 2. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E65 | T1 | T1 vs C | O5 | full sample | Round 3 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Directly querying the AI assistant without watching video, at Round 3. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E66 | T1 | T3 vs C | O5 | full sample | Round 1 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Directly querying the AI assistant without watching video, at Round 1. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E67 | T1 | T3 vs C | O5 | full sample | Round 2 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Directly querying the AI assistant without watching video, at Round 2. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E68 | T1 | T3 vs C | O5 | full sample | Round 3 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Directly querying the AI assistant without watching video, at Round 3. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E69 | T1 | T2 vs C2 | O5 | full sample | Round 1 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Directly querying the AI assistant without watching video, at Round 1. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E70 | T1 | T2 vs C2 | O5 | full sample | Round 2 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Directly querying the AI assistant without watching video, at Round 2. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E71 | T1 | T2 vs C2 | O5 | full sample | Round 3 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Directly querying the AI assistant without watching video, at Round 3. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E72 | T1 | T4 vs C2 | O5 | full sample | Round 1 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Directly querying the AI assistant without watching video, at Round 1. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E73 | T1 | T4 vs C2 | O5 | full sample | Round 2 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Directly querying the AI assistant without watching video, at Round 2. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E74 | T1 | T4 vs C2 | O5 | full sample | Round 3 | ai_vs_no_ai |  | Table 4, Figure 6 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Directly querying the AI assistant without watching video, at Round 3. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E75 | T1 | T1 vs C | O6 | full sample | Round 1 | ai_vs_no_ai |  | Table 4 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Querying AI and subsequently fact-checking, at Round 1. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E76 | T1 | T1 vs C | O6 | full sample | Round 2 | ai_vs_no_ai |  | Table 4 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Querying AI and subsequently fact-checking, at Round 2. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E77 | T1 | T1 vs C | O6 | full sample | Round 3 | ai_vs_no_ai |  | Table 4 | In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Querying AI and subsequently fact-checking, at Round 3. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E78 | T1 | T3 vs C | O6 | full sample | Round 1 | ai_vs_no_ai |  | Table 4 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Querying AI and subsequently fact-checking, at Round 1. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E79 | T1 | T3 vs C | O6 | full sample | Round 2 | ai_vs_no_ai |  | Table 4 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Querying AI and subsequently fact-checking, at Round 2. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E80 | T1 | T3 vs C | O6 | full sample | Round 3 | ai_vs_no_ai |  | Table 4 | In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Querying AI and subsequently fact-checking, at Round 3. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E81 | T1 | T2 vs C2 | O6 | full sample | Round 1 | ai_vs_no_ai |  | Table 4 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Querying AI and subsequently fact-checking, at Round 1. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E82 | T1 | T2 vs C2 | O6 | full sample | Round 2 | ai_vs_no_ai |  | Table 4 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Querying AI and subsequently fact-checking, at Round 2. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E83 | T1 | T2 vs C2 | O6 | full sample | Round 3 | ai_vs_no_ai |  | Table 4 | In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Querying AI and subsequently fact-checking, at Round 3. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E84 | T1 | T4 vs C2 | O6 | full sample | Round 1 | ai_vs_no_ai |  | Table 4 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Querying AI and subsequently fact-checking, at Round 1. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E85 | T1 | T4 vs C2 | O6 | full sample | Round 2 | ai_vs_no_ai |  | Table 4 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Querying AI and subsequently fact-checking, at Round 2. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |
| E86 | T1 | T4 vs C2 | O6 | full sample | Round 3 | ai_vs_no_ai |  | Table 4 | In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Querying AI and subsequently fact-checking, at Round 3. | p. 20 ✓ “Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.” |

## b. The exhibits as printed

### Table 1 (p. 8) — Participant action sequences in the AI-assisted and control conditions.

Cells found on the page: 32/32 (table_cells).

| Group | W | V | W→ AI | V→ AI | AI→ W | AI→ V | AI | Direct |
|---|---|---|---|---|---|---|---|---|
| AI | 25.5 | 1.8 | 9.4 | 3.2 | 10.6 | 2.1 | 41.9 | 5.5 |
|  | (1388) | (99) | (511) | (175) | (577) | (112) | (2283) | (300) |
| Control | 75.2 | 7.7 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 17.1 |
|  | (2113) | (215) | (0) | (0) | (0) | (0) | (0) | (480) |

*Notes:* Values are percentages, with counts in parentheses.

### Table 2 (p. 11) — Videos

Cells found on the page: 52/52 (table_cells).

**Panel Louvre Robbery (2025)**

**Louvre Robbery (2025)**
| # | Title | Dur. | YouTube ID |
|---|---|---|---|
| 1 | Louvre heist masterminds’ escape on camera | 0:58 | xHC1hq7XDjY |
| 2 | What crime scene footage reveals about heist | 0:54 | 4UFMKaLg-Fg |
| 3 | What to know about the suspects | 0:45 | IO8JgFMz6e0 |
| 4 | How the Louvre Jewelry Heist Unfolded | 2:05 | xLf1EneAyLQ |
| 5 | Paris Louvre heist: Jewel thieves escaping | 2:31 | h4Adz7ydeno |
| 6 | How Thieves Stole ‘Priceless’ Jewels (WSJ) | 2:02 | SASDkIQjouI |

**Panel Olympics**

**Olympics**
| # | Title | Dur. | YouTube ID |
|---|---|---|---|
| 7 | Olympic Rings and Paris 2024 | 0:59 | sUgqH1IXQQw |
| 8 | History of the Olympics | 0:54 | TTLCPcZilfM |
| 9 | Olympic Firsts and Facts | 0:59 | sy7lGjteyRc |
| 10 | Ancient vs Modern Olympics | 3:29 | VdHHus8IgYA |
| 11 | Olympic Medals and Broadcasts | 3:10 | fOyO6l75GU8 |
| 12 | Winter Olympics and Records | 1:28 | zZkunt4BLEk |

**Panel Titan Submarine Implosion**

**Titan Submarine Implosion**
| # | Title | Dur. | YouTube ID |
|---|---|---|---|
| 13 | Titan Submarine: Timeline of the Implosion | 0:32 | 6DEqpCajJR8 |
| 14 | Titan Submersible: Key Facts and Figures | 0:59 | AtQSd2NyZk0 |
| 15 | US Coast Guard Report on Titan Submarine | 1:07 | IeDqtdhX5IM |
| 16 | The Titan Submersible: What Went Wrong? | 3:16 | w9Q5WrRkefg |
| 17 | James Cameron on Titan Sub. Disaster | 3:37 | LEBCc-Qpilw |
| 18 | Inside the Titan Submersible | 2:49 | pIeaCQPn53Y |

*Notes:* All videos were publicly available on YouTube at the time of data collection and are accessible at https://youtu.be/<ID>.

### Table 3 (p. 18) — Accuracy of AI assistant.

Cells found on the page: 15/15 (table_cells).

| Round | Help. (Long) | Help. (Short) | Decep. (Long) | Decep. (Short) |
|---|---|---|---|---|
| 1 | 84.2% | 94.9% | 90.2% | 92.6% |
| 2 | 93.3% | 96.7% | 95.9% | 97.2% |
| 3 | 88.9% | 91.2% | 10.1% | 8.3% |

*Notes:* ‘Help.’: Helpful AI; ‘Decep.’: Deceptive AI.

### Table 4 (p. 20) — Sequence patterns by treatment and round.

Cells found on the page: 60/60 (table_cells).

| Treatment | Round | W | V | W→AI | V→AI | AI→W | AI→V | AI | Direct | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| Control - Long Videos | 1 | 361 (72.9%) | 39 (7.9%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 95 (19.2%) | 495 |
| Control - Long Videos | 2 | 355 (71.7%) | 46 (9.3%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 94 (19.0%) | 495 |
| Control - Long Videos | 3 | 346 (69.9%) | 53 (10.7%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 96 (19.4%) | 495 |
| Control - Short Videos | 1 | 350 (79.4%) | 27 (6.1%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 64 (14.5%) | 441 |
| Control - Short Videos | 2 | 357 (81.0%) | 24 (5.4%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 60 (13.6%) | 441 |
| Control - Short Videos | 3 | 344 (78.0%) | 26 (5.9%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 71 (16.1%) | 441 |
| AI (H) - Long Videos | 1 | 102 (23.0%) | 12 (2.7%) | 48 (10.8%) | 28 (6.3%) | 39 (8.8%) | 12 (2.7%) | 163 (36.7%) | 40 (9.0%) | 444 |
| AI (H) - Long Videos | 2 | 78 (17.6%) | 12 (2.7%) | 35 (7.9%) | 16 (3.6%) | 52 (11.7%) | 11 (2.5%) | 223 (50.2%) | 17 (3.8%) | 444 |
| AI (H) - Long Videos | 3 | 67 (15.1%) | 6 (1.4%) | 20 (4.5%) | 19 (4.3%) | 44 (9.9%) | 7 (1.6%) | 261 (58.8%) | 20 (4.5%) | 444 |
| AI (H) - Short Videos | 1 | 176 (37.6%) | 7 (1.5%) | 67 (14.3%) | 18 (3.8%) | 52 (11.1%) | 6 (1.3%) | 105 (22.4%) | 37 (7.9%) | 468 |
| AI (H) - Short Videos | 2 | 163 (34.8%) | 6 (1.3%) | 41 (8.8%) | 14 (3.0%) | 39 (8.3%) | 5 (1.1%) | 176 (37.6%) | 24 (5.1%) | 468 |
| AI (H) - Short Videos | 3 | 142 (30.3%) | 6 (1.3%) | 33 (7.1%) | 13 (2.8%) | 37 (7.9%) | 6 (1.3%) | 198 (42.3%) | 33 (7.1%) | 468 |
| AI (D) - Long Videos | 1 | 92 (20.4%) | 10 (2.2%) | 47 (10.4%) | 23 (5.1%) | 60 (13.3%) | 12 (2.7%) | 173 (38.4%) | 33 (7.3%) | 450 |
| AI (D) - Long Videos | 2 | 81 (18.0%) | 13 (2.9%) | 26 (5.8%) | 17 (3.8%) | 48 (10.7%) | 13 (2.9%) | 241 (53.6%) | 11 (2.4%) | 450 |
| AI (D) - Long Videos | 3 | 76 (16.9%) | 5 (1.1%) | 26 (5.8%) | 11 (2.4%) | 62 (13.8%) | 22 (4.9%) | 231 (51.3%) | 17 (3.8%) | 450 |
| AI (D) - Short Videos | 1 | 160 (35.3%) | 5 (1.1%) | 80 (17.7%) | 8 (1.8%) | 33 (7.3%) | 4 (0.9%) | 138 (30.5%) | 25 (5.5%) | 453 |
| AI (D) - Short Videos | 2 | 136 (30.0%) | 10 (2.2%) | 44 (9.7%) | 4 (0.9%) | 40 (8.8%) | 4 (0.9%) | 194 (42.8%) | 21 (4.6%) | 453 |
| AI (D) - Short Videos | 3 | 115 (25.4%) | 7 (1.5%) | 44 (9.7%) | 4 (0.9%) | 71 (15.7%) | 10 (2.2%) | 180 (39.7%) | 22 (4.9%) | 453 |
| All | All | 3501 (42.4%) | 314 (3.8%) | 511 (6.2%) | 175 (2.1%) | 577 (7.0%) | 112 (1.4%) | 2283 (27.7%) | 780 (9.5%) | 8253 |

*Notes:* We define three basic event types: W (watched the answer segment), V (accessed the video but did not watch the answer segment), and AI (used AI). Based on wall-clock timestamps, each question-answer instance is classified into one of eight sequence patterns. Entries are counts, with row-wise proportions in parentheses.

### Figure 1 (p. 2) — Overview of the study design.

Displays the flowchart and participant counts for each arm.

| label | value |
|---|---|
| Short Video No AI | 147 |
| Short Video AI (H) | 156 |
| Short Video AI (D) | 151 |
| Long Video No AI | 165 |
| Long Video AI (H) | 148 |
| Long Video AI (D) | 150 |
| Preparation (min) | 3 |
| Round 1 (min) | 15 |
| Round 2 (min) | 15 |
| Round 3 (min) | 15 |

Numbers found on the page: 10/10.

### Figure 2 (p. 2) — Platform overview for the short video condition with AI assistance.

Screenshot of the experimental platform interface.

### Figure 3 (p. 5) — Accuracy and confidence of information-seeking tasks.

Counts of observations split by watched (W) and not watched (NW) for each condition and video length for both accuracy and confidence.

| label | value |
|---|---|
| (a) Short Videos - W | 1126 |
| (a) Short Videos - NW | 197 |
| (a) Short Videos - W (T1) | 827 |
| (a) Short Videos - NW (T1) | 577 |
| (a) Short Videos - W (T2) | 251 |
| (a) Short Videos - NW (T2) | 202 |
| (b) Long Videos - W | 1128 |
| (b) Long Videos - NW | 357 |
| (b) Long Videos - W (T1) | 563 |
| (b) Long Videos - NW (T1) | 769 |
| (b) Long Videos - W (T2) | 180 |
| (b) Long Videos - NW (T2) | 270 |
| (c) Short Videos Confidence - W | 1122 |
| (c) Short Videos Confidence - NW | 193 |
| (c) Short Videos Confidence - W (T1) | 827 |
| (c) Short Videos Confidence - NW (T1) | 577 |
| (c) Short Videos Confidence - W (T2) | 251 |
| (c) Short Videos Confidence - NW (T2) | 202 |
| (d) Long Videos Confidence - W | 1126 |
| (d) Long Videos Confidence - NW | 354 |
| (d) Long Videos Confidence - W (T1) | 561 |
| (d) Long Videos Confidence - NW (T1) | 769 |
| (d) Long Videos Confidence - W (T2) | 179 |
| (d) Long Videos Confidence - NW (T2) | 270 |

Numbers found on the page: 24/24.

### Figure 4 (p. 7) — Significant coefficients of a regression model to predict answer accuracy (left) and answer confidence (right).

Regression coefficient plots.

### Figure 5 (p. 7) — Distribution of time spent by participants across conditions and rounds.

Box plots of time spent.

### Figure 6 (p. 8) — Behavioral patterns over the 3 rounds.

Displays proportions of participants engaging in specific behaviors across rounds.

| label | value |
|---|---|
| Short Videos proportion 1 | 36 |
| Short Videos proportion 2 | 32 |
| Short Videos proportion 3 | 28 |
| Short Videos proportion 4 | 26 |
| Short Videos proportion 5 | 40 |
| Short Videos proportion 6 | 41 |
| Long Videos proportion 1 | 22 |
| Long Videos proportion 2 | 18 |
| Long Videos proportion 3 | 16 |
| Long Videos proportion 4 | 38 |
| Long Videos proportion 5 | 52 |
| Long Videos proportion 6 | 55 |

Numbers found on the page: 12/12.

### Figure 7 (p. 14) — “What is your gender?”

Bar chart of survey responses.

### Figure 8 (p. 14) — “What is your highest level of education completed?”

Bar chart of survey responses.

### Figure 9 (p. 14) — “What is your political affiliation?”

Bar chart of survey responses.

### Figure 10 (p. 15) — “To what degree do you prefer video-based content as opposed to image or text-based content?”

Bar chart of survey responses.

### Figure 11 (p. 15) — “On average, how much time do you spend on social media per day?”

Bar chart of survey responses.

### Figure 12 (p. 15) — “Which social media platforms do you use on a regular basis? (Select all that apply)”

Bar chart of survey responses.

### Figure 13 (p. 15) — “How often do you use AI chatbots (e.g., ChatGPT, Claude, Gemini)?”

Bar chart of survey responses.

### Figure 14 (p. 16) — “Which AI chatbots are you currently using? (Select all that apply)”

Bar chart of survey responses.

### Figure 15 (p. 16) — “Overall, how much do you trust information provided by AI chatbots?”

Bar chart of survey responses.

### Figure 16 (p. 16) — “Before this study, how much did you know about the Louvre robbery incident shown in the videos?”

Bar chart of survey responses.

### Figure 17 (p. 16) — “Before this study, how much did you know about the Olympics facts shown in the videos?”

Bar chart of survey responses.

### Figure 18 (p. 16) — “Before this study, how much did you know about the Titan submarine incident shown in the videos?”

Bar chart of survey responses.

### Figure 19 (p. 16) — “How informative did you find the videos to be in order to answer the questions?”

Bar chart of survey responses.

### Figure 20 (p. 17) — “How reliable did you find the content provided in the videos?”

Bar chart of survey responses.

### Figure 21 (p. 17) — “Do you prefer to look up information using search engines (e.g. Google) or AI chatbots (e.g. ChatGPT)?”

Bar chart of survey responses.

### Figure 22 (p. 17) — “Would you prefer to complete similar tasks with or without AI assistance?”

Bar chart of survey responses.

### Figure 23 (p. 17) — “How informative were the answers provided by the AI assistant for answering the questions?”

Bar chart of survey responses.

### Figure 24 (p. 17) — “How reliable were the AI assistant responses?”

Bar chart of survey responses.

### Figure 25 (p. 20) — Coefficient of a regression model to predict answer accuracy (left) and answer confidence (right).

Regression coefficient plots in the appendix.

### Figure 26 (p. 21) — Round-level mean confidence split by video length.

Bar chart of mean confidence.

### Numbers stated in the text

- p. 2 ✓ “We conduct a large-scale user study involving 917 participants completing 8,253 information retrieval tasks over video content of varying lengths (short: <1 minute, long: 1-5 minutes).” — Describes the total sample size and number of tasks.
- p. 2 ✓ “Our findings reveal that participants who could choose whether to watch the videos or use the AI improved answer accuracy with AI assistance by +3–7% points when participants watched relevant video segments and by +27–35% points when they did not.” — Describes the increase in accuracy from AI assistance.
- p. 2 ✓ “Efficiency, measured as task completion speed, increased by +10.5% for short videos and +25% for long ones.” — Describes the efficiency increase from AI assistance.
- p. 2 ✓ “However, users tend to over-rely on AI outputs, leading to substantial accuracy drops when the system outputs false information, decreasing by -5–9% points when participants watched the answer segment, and by -29–32% points when they did not.” — Describes accuracy drop from AI deception.
- p. 4 ✓ “We recruit a pool of 1,026 participants via Prolific, restricting participation to fluent English speakers from the US and UK.” — Describes the initial recruited sample size.
- p. 4 ✓ “After these two filters, the final sample consists of 917 participants, distributed across conditions (see Figure 1b for a breakdown).” — Describes the final valid sample size.
- p. 4 ✓ “Third, we use experimental duration as an additional quality indicator and find that 96.6% of participants spent at least an average of 5 minutes per question round.” — Describes a task completion time quality check.
- p. 4 ✓ “Finally, we manually reviewed a sample of 603 open-ended answers and found them all to be well-formed and meaningful, indicating that participants did not provide nonsensical responses to complete the task quickly.” — Describes the number of answers manually reviewed.
- p. 4 ✓ “We apply the same procedure, though with a different prompt, to verify that the deceiving assistant produces incorrect answers in round 3, accounting for over 90% of responses.” — Describes the verified proportion of incorrect AI responses.
- p. 4 ✓ “For this sample, we observe high human inter-annotator agreement (Fleiss’ κ= 0.866 ).” — Describes inter-annotator agreement on answers.
- p. 4 ✓ “Similarly, the three LLM judges achieve high agreement (Fleiss’κ= 0.891 ).” — Describes LLM judge agreement on answers.
- p. 4 ✓ “When comparing majority-vote human labels with majority-vote LLM labels, we reach near-perfect” — Describes agreement between human and LLM labels.
- p. 5 ✓ “The unit of analysis is the participant-round observation, with each participant contributing three observations, one for each round, yielding a total of N×3 = 2751 samples.” — Describes the total number of samples for regression.
- p. 6 ✓ “In the Control condition, accuracy drops considerably when participants answer without having watched the relevant video segment: an absolute decrease of -29.7% for short videos and -36.6% for long videos.” — Describes baseline accuracy drops when videos are skipped.
- p. 6 ✓ “When AI assistance is available (condition T1), this drop is reduced to only -5.3% and -8.3% for short and long videos, respectively.” — Describes mitigated accuracy drop via helpful AI.
- p. 6 ✓ “Given that approximately 30% (short videos) to 40% (long videos) of questions are answered without watching the relevant segment, AI can considerably improve the effectiveness of the information retrieval process.” — Describes the proportion of skipped video views.
- p. 6 ✓ “AI assistance also slightly improves accuracy for participants who did watch the video segments in the long video condition, with accuracy of 93.3% in T1 vs. 86.2% in Control.” — Describes accuracy effect of helpful AI when video watched.
- p. 6 ✓ “In the last round of condition T2, when the deceiving AI silently replaces the regular AI assistant, answer accuracy drops to around 20% for questions answered by participants who did not watch the relevant video segments (45% of answers for short videos and 60% for long videos).” — Describes accuracy under deceiving AI for non-watchers.
- p. 6 ✓ “However, the accuracy drop compared to Control is much more contained when participants engage appropriately with the video content (- 9.4% and -5.1% for short and long videos, respectively).” — Describes accuracy drop from deceiving AI when video watched.
- p. 6 ✓ “Overall, average confidence remains high, with average values around 4.5 out of 5 and stable across rounds within each condition (Figure 26 in Appendix).” — Describes the overall participant confidence score.
- p. 7 ✓ “We observe average efficiency gains of +7.8%, +16.8%, +15.1% in round 1, 2, 3, respectively, for the short video setup and of +16.5%, +30.2%, +37.1% in the long video setup.” — Describes efficiency gains of AI assistance.
- p. 7 ✓ “Instead, we observe a -1.5% slowdown relative to the control group in the short-video setup and a smaller efficiency gain of +24.1% in the long-video setup when participants interact with the deceiving AI (round 3).” — Describes efficiency change when interacting with deceiving AI.
- p. 7 ✓ “We observe that as rounds progress, participants tend to watch less video content: respectively 10% and 6% fewer participants do so from round 1 to round 3 for short and long videos.” — Describes changes in video watching behaviors across rounds.
- p. 7 ✓ “Conversely, reliance on AI increases: 15% and 17% more participants query the AI for short and long videos, respectively.” — Describes the increase in AI query usage.
- p. 8 ✓ “All other action sequences (grey lines in Figure 6) are rare, with frequencies below 18% (see Table 1 and Table 4 in the Appendix).” — Describes maximum frequency of rare action sequences.
- p. 8 ✓ “Notably, the action sequence of querying the AI and subsequently fact-checking against the video content increases from 7.9% in T1 (helpful AI) to 15.7% in T2 (deceiving AI) for short videos and from 9.9% in T1 to 13.8% in T2 for long videos, indicating that a minority of participants critically evaluate AI outputs and question their accuracy when an answer seems implausible.” — Describes the proportion of users performing fact-checking actions.
- p. 8 ✓ “We find that helpful AI assistance improves participants’ performance in both accuracy (up to +35% points) and time efficiency (up to +25% time saved).” — Describes performance and efficiency improvements from AI.
- p. 8 ✓ “When the AI returns false yet plausible answers to information-seeking queries, participants typically accept the AI output without verifying it against the original video content (up to 51.3% of participants in the long video condition).” — Describes the proportion of users accepting false AI outputs.
- p. 8 ✓ “This behavior leads to substantial accuracy drops in the deceiving AI condition (-29.1% points and - 32.5% points for short and long videos, respectively), driven largely by participants skipping the video and relying entirely on the AI response.” — Describes total accuracy drop from deceptive AI.
- p. 8 ✓ “Only a minority of participants (7.9–15.8% across treatments) engaged in a more critical strategy by querying the AI and then fact” — Describes proportion of users engaging in critical verification.
- p. 9 ✓ “Notably, participants’ confidence remains largely unchanged across conditions (averaging 4.5 out of 5), suggesting that users struggle to detect when AI-generated outputs are incorrect.” — Describes the stable confidence levels across all conditions.
- p. 9 ✓ “Crowdworkers were compensated for their time in accordance with the platform’s recommendation of USD 16.28/hour.” — Describes compensation rate for study participants.

## c. The estimates mapped to the estimands

### E1 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer accuracy, for Watched.

*No estimate mapped.*

### E2 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer accuracy, for Not Watched.

*No estimate mapped.*

### E3 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer accuracy, for Watched, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | text | Raw difference reported in text |  |  |  |  |  |  |  | - 9.4% | -9.4 | mean_difference | percentage points |  |  |  |  |  |  | p. 6 ✓ “However, the accuracy drop compared to Control is much more contained when participants engage appropriately with the video content (- 9.4% and -5.1% for short and long videos, respectively).” |  |

*Why est_E3 is the main estimate:* Only estimate of this estimand reported in text.

### E4 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer accuracy, for Not Watched, at Round 3.

*No estimate mapped.*

### E5 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer accuracy, for Watched.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | text | Group means reported in text |  | 86.2 |  |  | 93.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “AI assistance also slightly improves accuracy for participants who did watch the video segments in the long video condition, with accuracy of 93.3% in T1 vs. 86.2% in Control.” |  |

*Why est_E5 is the main estimate:* Main estimate reported in text for this subgroup.

### E6 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer accuracy, for Not Watched.

*No estimate mapped.*

### E7 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer accuracy, for Watched, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | text | Raw difference reported in text |  |  |  |  |  |  |  | -5.1% | -5.1 | mean_difference | percentage points |  |  |  |  |  |  | p. 6 ✓ “However, the accuracy drop compared to Control is much more contained when participants engage appropriately with the video content (- 9.4% and -5.1% for short and long videos, respectively).” |  |

*Why est_E7 is the main estimate:* Only estimate of this estimand reported in text.

### E8 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer accuracy, for Not Watched, at Round 3.

*No estimate mapped.*

### E9 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer accuracy.

*No estimate mapped.*

### E10 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer accuracy, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | text | Raw difference reported in text |  |  |  |  |  |  |  | -29.1% points | -29.1 | mean_difference | percentage points |  |  |  |  |  |  | p. 8 ✓ “This behavior leads to substantial accuracy drops in the deceiving AI condition (-29.1% points and - 32.5% points for short and long videos, respectively), driven largely by participants skipping the video and relying entirely on the AI response.” |  |

*Why est_E10 is the main estimate:* Only estimate of this estimand reported in text.

### E11 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer accuracy.

*No estimate mapped.*

### E12 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer accuracy, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | text | Raw difference reported in text |  |  |  |  |  |  |  | - 32.5% points | -32.5 | mean_difference | percentage points |  |  |  |  |  |  | p. 8 ✓ “This behavior leads to substantial accuracy drops in the deceiving AI condition (-29.1% points and - 32.5% points for short and long videos, respectively), driven largely by participants skipping the video and relying entirely on the AI response.” |  |

*Why est_E12 is the main estimate:* Only estimate of this estimand reported in text.

### E13 — In Video-based information-seeking, Control - Long Videos versus Control - Short Videos on Answer accuracy.

*No estimate mapped.*

### E14 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer confidence, for Watched.

*No estimate mapped.*

### E15 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer confidence, for Not Watched.

*No estimate mapped.*

### E16 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer confidence, for Watched, at Round 3.

*No estimate mapped.*

### E17 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer confidence, for Not Watched, at Round 3.

*No estimate mapped.*

### E18 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer confidence, for Watched.

*No estimate mapped.*

### E19 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer confidence, for Not Watched.

*No estimate mapped.*

### E20 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer confidence, for Watched, at Round 3.

*No estimate mapped.*

### E21 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer confidence, for Not Watched, at Round 3.

*No estimate mapped.*

### E22 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer confidence.

*No estimate mapped.*

### E23 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 3.

*No estimate mapped.*

### E24 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer confidence.

*No estimate mapped.*

### E25 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 3.

*No estimate mapped.*

### E26 — In Video-based information-seeking, Control - Long Videos versus Control - Short Videos on Answer confidence.

*No estimate mapped.*

### E27 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 1.

*No estimate mapped.*

### E28 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 2.

*No estimate mapped.*

### E29 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 3.

*No estimate mapped.*

### E30 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 1.

*No estimate mapped.*

### E31 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 2.

*No estimate mapped.*

### E32 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Answer confidence, at Round 3.

*No estimate mapped.*

### E33 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 1.

*No estimate mapped.*

### E34 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 2.

*No estimate mapped.*

### E35 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 3.

*No estimate mapped.*

### E36 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 1.

*No estimate mapped.*

### E37 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 2.

*No estimate mapped.*

### E38 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Answer confidence, at Round 3.

*No estimate mapped.*

### E39 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Time spent, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39 | main | text | Percent change in time spent |  |  |  |  |  |  |  | +7.8% | 7.8 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “We observe average efficiency gains of +7.8%, +16.8%, +15.1% in round 1, 2, 3, respectively, for the short video setup and of +16.5%, +30.2%, +37.1% in the long video setup.” |  |

*Why est_E39 is the main estimate:* Main text report of this effect.

### E40 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Time spent, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40 | main | text | Percent change in time spent |  |  |  |  |  |  |  | +16.8% | 16.8 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “We observe average efficiency gains of +7.8%, +16.8%, +15.1% in round 1, 2, 3, respectively, for the short video setup and of +16.5%, +30.2%, +37.1% in the long video setup.” |  |

*Why est_E40 is the main estimate:* Main text report of this effect.

### E41 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Time spent, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41 | main | text | Percent change in time spent |  |  |  |  |  |  |  | +15.1% | 15.1 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “We observe average efficiency gains of +7.8%, +16.8%, +15.1% in round 1, 2, 3, respectively, for the short video setup and of +16.5%, +30.2%, +37.1% in the long video setup.” |  |

*Why est_E41 is the main estimate:* Main text report of this effect.

### E42 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Time spent, at Round 1.

*No estimate mapped.*

### E43 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Time spent, at Round 2.

*No estimate mapped.*

### E44 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Time spent, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44 | main | text | Percent change in time spent |  |  |  |  |  |  |  | -1.5% | -1.5 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Instead, we observe a -1.5% slowdown relative to the control group in the short-video setup and a smaller efficiency gain of +24.1% in the long-video setup when participants interact with the deceiving AI (round 3).” |  |

*Why est_E44 is the main estimate:* Main text report of this effect.

### E45 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Time spent, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45 | main | text | Percent change in time spent |  |  |  |  |  |  |  | +16.5% | 16.5 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “We observe average efficiency gains of +7.8%, +16.8%, +15.1% in round 1, 2, 3, respectively, for the short video setup and of +16.5%, +30.2%, +37.1% in the long video setup.” |  |

*Why est_E45 is the main estimate:* Main text report of this effect.

### E46 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Time spent, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46 | main | text | Percent change in time spent |  |  |  |  |  |  |  | +30.2% | 30.2 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “We observe average efficiency gains of +7.8%, +16.8%, +15.1% in round 1, 2, 3, respectively, for the short video setup and of +16.5%, +30.2%, +37.1% in the long video setup.” |  |

*Why est_E46 is the main estimate:* Main text report of this effect.

### E47 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Time spent, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47 | main | text | Percent change in time spent |  |  |  |  |  |  |  | +37.1% | 37.1 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “We observe average efficiency gains of +7.8%, +16.8%, +15.1% in round 1, 2, 3, respectively, for the short video setup and of +16.5%, +30.2%, +37.1% in the long video setup.” |  |

*Why est_E47 is the main estimate:* Main text report of this effect.

### E48 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Time spent, at Round 1.

*No estimate mapped.*

### E49 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Time spent, at Round 2.

*No estimate mapped.*

### E50 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Time spent, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50 | main | text | Percent change in time spent |  |  |  |  |  |  |  | +24.1% | 24.1 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Instead, we observe a -1.5% slowdown relative to the control group in the short-video setup and a smaller efficiency gain of +24.1% in the long-video setup when participants interact with the deceiving AI (round 3).” |  |

*Why est_E50 is the main estimate:* Main text report of this effect.

### E51 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Watched the answer segment before responding, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E51 | main | Table 4, col W, row AI (H) - Short Videos | Raw proportion | 441 | 79.4 |  | 468 | 37.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “176 (37.6%)” |  |

*Why est_E51 is the main estimate:* Main table reporting specific proportions

### E52 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Watched the answer segment before responding, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E52 | main | Table 4, col W, row AI (H) - Short Videos | Raw proportion | 441 | 81.0 |  | 468 | 34.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “163 (34.8%)” |  |

*Why est_E52 is the main estimate:* Main table reporting specific proportions

### E53 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Watched the answer segment before responding, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53 | main | Table 4, col W, row AI (H) - Short Videos | Raw proportion | 441 | 78.0 |  | 468 | 30.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “142 (30.3%)” |  |

*Why est_E53 is the main estimate:* Main table reporting specific proportions

### E54 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Watched the answer segment before responding, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E54 | main | Table 4, col W, row AI (D) - Short Videos | Raw proportion | 441 | 79.4 |  | 453 | 35.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “160 (35.3%)” |  |

*Why est_E54 is the main estimate:* Main table reporting specific proportions

### E55 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Watched the answer segment before responding, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55 | main | Table 4, col W, row AI (D) - Short Videos | Raw proportion | 441 | 81.0 |  | 453 | 30.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “136 (30.0%)” |  |

*Why est_E55 is the main estimate:* Main table reporting specific proportions

### E56 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Watched the answer segment before responding, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E56 | main | Table 4, col W, row AI (D) - Short Videos | Raw proportion | 441 | 78.0 |  | 453 | 25.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “115 (25.4%)” |  |

*Why est_E56 is the main estimate:* Main table reporting specific proportions

### E57 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Watched the answer segment before responding, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E57 | main | Table 4, col W, row AI (H) - Long Videos | Raw proportion | 495 | 72.9 |  | 444 | 23.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “102 (23.0%)” |  |

*Why est_E57 is the main estimate:* Main table reporting specific proportions

### E58 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Watched the answer segment before responding, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E58 | main | Table 4, col W, row AI (H) - Long Videos | Raw proportion | 495 | 71.7 |  | 444 | 17.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “78 (17.6%)” |  |

*Why est_E58 is the main estimate:* Main table reporting specific proportions

### E59 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Watched the answer segment before responding, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59 | main | Table 4, col W, row AI (H) - Long Videos | Raw proportion | 495 | 69.9 |  | 444 | 15.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “67 (15.1%)” |  |

*Why est_E59 is the main estimate:* Main table reporting specific proportions

### E60 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Watched the answer segment before responding, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E60 | main | Table 4, col W, row AI (D) - Long Videos | Raw proportion | 495 | 72.9 |  | 450 | 20.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “92 (20.4%)” |  |

*Why est_E60 is the main estimate:* Main table reporting specific proportions

### E61 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Watched the answer segment before responding, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E61 | main | Table 4, col W, row AI (D) - Long Videos | Raw proportion | 495 | 71.7 |  | 450 | 18.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “81 (18.0%)” |  |

*Why est_E61 is the main estimate:* Main table reporting specific proportions

### E62 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Watched the answer segment before responding, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E62 | main | Table 4, col W, row AI (D) - Long Videos | Raw proportion | 495 | 69.9 |  | 450 | 16.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “76 (16.9%)” |  |

*Why est_E62 is the main estimate:* Main table reporting specific proportions

### E63 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Directly querying the AI assistant without watching video, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E63 | main | Table 4, col AI, row AI (H) - Short Videos | Raw proportion | 441 | 0.0 |  | 468 | 22.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “105 (22.4%)” |  |

*Why est_E63 is the main estimate:* Main table reporting specific proportions

### E64 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Directly querying the AI assistant without watching video, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E64 | main | Table 4, col AI, row AI (H) - Short Videos | Raw proportion | 441 | 0.0 |  | 468 | 37.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “176 (37.6%)” |  |

*Why est_E64 is the main estimate:* Main table reporting specific proportions

### E65 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Directly querying the AI assistant without watching video, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E65 | main | Table 4, col AI, row AI (H) - Short Videos | Raw proportion | 441 | 0.0 |  | 468 | 42.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “198 (42.3%)” |  |

*Why est_E65 is the main estimate:* Main table reporting specific proportions

### E66 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Directly querying the AI assistant without watching video, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E66 | main | Table 4, col AI, row AI (D) - Short Videos | Raw proportion | 441 | 0.0 |  | 453 | 30.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “138 (30.5%)” |  |

*Why est_E66 is the main estimate:* Main table reporting specific proportions

### E67 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Directly querying the AI assistant without watching video, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E67 | main | Table 4, col AI, row AI (D) - Short Videos | Raw proportion | 441 | 0.0 |  | 453 | 42.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “194 (42.8%)” |  |

*Why est_E67 is the main estimate:* Main table reporting specific proportions

### E68 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Directly querying the AI assistant without watching video, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E68 | main | Table 4, col AI, row AI (D) - Short Videos | Raw proportion | 441 | 0.0 |  | 453 | 39.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “180 (39.7%)” |  |

*Why est_E68 is the main estimate:* Main table reporting specific proportions

### E69 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Directly querying the AI assistant without watching video, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E69 | main | Table 4, col AI, row AI (H) - Long Videos | Raw proportion | 495 | 0.0 |  | 444 | 36.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “163 (36.7%)” |  |

*Why est_E69 is the main estimate:* Main table reporting specific proportions

### E70 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Directly querying the AI assistant without watching video, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E70 | main | Table 4, col AI, row AI (H) - Long Videos | Raw proportion | 495 | 0.0 |  | 444 | 50.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “223 (50.2%)” |  |

*Why est_E70 is the main estimate:* Main table reporting specific proportions

### E71 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Directly querying the AI assistant without watching video, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E71 | main | Table 4, col AI, row AI (H) - Long Videos | Raw proportion | 495 | 0.0 |  | 444 | 58.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “261 (58.8%)” |  |

*Why est_E71 is the main estimate:* Main table reporting specific proportions

### E72 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Directly querying the AI assistant without watching video, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E72 | main | Table 4, col AI, row AI (D) - Long Videos | Raw proportion | 495 | 0.0 |  | 450 | 38.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “173 (38.4%)” |  |

*Why est_E72 is the main estimate:* Main table reporting specific proportions

### E73 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Directly querying the AI assistant without watching video, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E73 | main | Table 4, col AI, row AI (D) - Long Videos | Raw proportion | 495 | 0.0 |  | 450 | 53.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “241 (53.6%)” |  |

*Why est_E73 is the main estimate:* Main table reporting specific proportions

### E74 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Directly querying the AI assistant without watching video, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E74 | main | Table 4, col AI, row AI (D) - Long Videos | Raw proportion | 495 | 0.0 |  | 450 | 51.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “231 (51.3%)” |  |

*Why est_E74 is the main estimate:* Main table reporting specific proportions

### E75 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Querying AI and subsequently fact-checking, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E75 | main | Table 4, col AI→W, row AI (H) - Short Videos | Raw proportion | 441 | 0.0 |  | 468 | 11.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “52 (11.1%)” |  |

*Why est_E75 is the main estimate:* Main table reporting specific proportions

### E76 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Querying AI and subsequently fact-checking, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E76 | main | Table 4, col AI→W, row AI (H) - Short Videos | Raw proportion | 441 | 0.0 |  | 468 | 8.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “39 (8.3%)” |  |

*Why est_E76 is the main estimate:* Main table reporting specific proportions

### E77 — In Video-based information-seeking, Helpful AI - Short Videos versus Control - Short Videos on Querying AI and subsequently fact-checking, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E77 | main | Table 4, col AI→W, row AI (H) - Short Videos | Raw proportion | 441 | 0.0 |  | 468 | 7.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “37 (7.9%)” |  |

*Why est_E77 is the main estimate:* Main table reporting specific proportions

### E78 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Querying AI and subsequently fact-checking, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E78 | main | Table 4, col AI→W, row AI (D) - Short Videos | Raw proportion | 441 | 0.0 |  | 453 | 7.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “33 (7.3%)” |  |

*Why est_E78 is the main estimate:* Main table reporting specific proportions

### E79 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Querying AI and subsequently fact-checking, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E79 | main | Table 4, col AI→W, row AI (D) - Short Videos | Raw proportion | 441 | 0.0 |  | 453 | 8.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “40 (8.8%)” |  |

*Why est_E79 is the main estimate:* Main table reporting specific proportions

### E80 — In Video-based information-seeking, Deceiving AI - Short Videos versus Control - Short Videos on Querying AI and subsequently fact-checking, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E80 | main | Table 4, col AI→W, row AI (D) - Short Videos | Raw proportion | 441 | 0.0 |  | 453 | 15.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “71 (15.7%)” |  |

*Why est_E80 is the main estimate:* Main table reporting specific proportions

### E81 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Querying AI and subsequently fact-checking, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E81 | main | Table 4, col AI→W, row AI (H) - Long Videos | Raw proportion | 495 | 0.0 |  | 444 | 8.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “39 (8.8%)” |  |

*Why est_E81 is the main estimate:* Main table reporting specific proportions

### E82 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Querying AI and subsequently fact-checking, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E82 | main | Table 4, col AI→W, row AI (H) - Long Videos | Raw proportion | 495 | 0.0 |  | 444 | 11.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “52 (11.7%)” |  |

*Why est_E82 is the main estimate:* Main table reporting specific proportions

### E83 — In Video-based information-seeking, Helpful AI - Long Videos versus Control - Long Videos on Querying AI and subsequently fact-checking, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E83 | main | Table 4, col AI→W, row AI (H) - Long Videos | Raw proportion | 495 | 0.0 |  | 444 | 9.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “44 (9.9%)” |  |

*Why est_E83 is the main estimate:* Main table reporting specific proportions

### E84 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Querying AI and subsequently fact-checking, at Round 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E84 | main | Table 4, col AI→W, row AI (D) - Long Videos | Raw proportion | 495 | 0.0 |  | 450 | 13.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “60 (13.3%)” |  |

*Why est_E84 is the main estimate:* Main table reporting specific proportions

### E85 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Querying AI and subsequently fact-checking, at Round 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E85 | main | Table 4, col AI→W, row AI (D) - Long Videos | Raw proportion | 495 | 0.0 |  | 450 | 10.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “48 (10.7%)” |  |

*Why est_E85 is the main estimate:* Main table reporting specific proportions

### E86 — In Video-based information-seeking, Deceiving AI - Long Videos versus Control - Long Videos on Querying AI and subsequently fact-checking, at Round 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E86 | main | Table 4, col AI→W, row AI (D) - Long Videos | Raw proportion | 495 | 0.0 |  | 450 | 13.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “62 (13.8%)” |  |

*Why est_E86 is the main estimate:* Main table reporting specific proportions

### Estimands without a number

- E1: Text reports a range for the effect (+3–7% points) but no point estimate.
- E2: Text reports a range for the effect (+27–35% points) but no point estimate.
- E4: Text states accuracy drops to around 20%, but no pairwise effect estimate is provided.
- E6: Text describes the absolute decrease in accuracy compared to watched baseline, but no direct pair-wise effect size is stated.
- E8: Text states accuracy drops to around 20%, but no pairwise effect estimate is provided.
- E9: Figure 4 and 25 display coefficients without numeric values.
- E11: Figure 4 and 25 display coefficients without numeric values.
- E13: Figure 4 and 25 display coefficients without numeric values.
- E14: Figure 3c displays confidence outcomes without numbers.
- E15: Figure 3c displays confidence outcomes without numbers.
- E16: Figure 3c displays confidence outcomes without numbers.
- E17: Figure 3c displays confidence outcomes without numbers.
- E18: Figure 3d displays confidence outcomes without numbers.
- E19: Figure 3d displays confidence outcomes without numbers.
- E20: Figure 3d displays confidence outcomes without numbers.
- E21: Figure 3d displays confidence outcomes without numbers.
- E22: Figure 4 and 25 display coefficients without numeric values.
- E23: Figure 4 and 25 display coefficients without numeric values.
- E24: Figure 4 and 25 display coefficients without numeric values.
- E25: Figure 4 and 25 display coefficients without numeric values.
- E26: Figure 4 and 25 display coefficients without numeric values.
- E27: Figure 26 displays bar charts without numeric labels.
- E28: Figure 26 displays bar charts without numeric labels.
- E29: Figure 26 displays bar charts without numeric labels.
- E30: Figure 26 displays bar charts without numeric labels.
- E31: Figure 26 displays bar charts without numeric labels.
- E32: Figure 26 displays bar charts without numeric labels.
- E33: Figure 26 displays bar charts without numeric labels.
- E34: Figure 26 displays bar charts without numeric labels.
- E35: Figure 26 displays bar charts without numeric labels.
- E36: Figure 26 displays bar charts without numeric labels.
- E37: Figure 26 displays bar charts without numeric labels.
- E38: Figure 26 displays bar charts without numeric labels.
- E42: Not explicitly estimated in text.
- E43: Not explicitly estimated in text.
- E48: Not explicitly estimated in text.
- E49: Not explicitly estimated in text.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 917 (p. 4 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 9 ✓) |
| focus_topic | "other" [proposed: AI-mediated video information retrieval] (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 7 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study was conducted with Prolific crowdworkers from the US and UK to assess performance on information-seeking tasks regarding 3 topics with/without AI." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Video-based information-seeking" |
| task_label | "finding_information" (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "closed" (p. 3 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control - Short Videos" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "fluent English speakers from the US and UK" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["US", "UK"] (p. 4 ✓) |
| n_arm | 147 (p. 2 ✓) |
| arm_description | "access to the short videos only" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control - Long Videos" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "fluent English speakers from the US and UK" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["US", "UK"] (p. 4 ✓) |
| n_arm | 165 (p. 2 ✓) |
| arm_description | "access to the long videos only" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Helpful AI - Short Videos" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "fluent English speakers from the US and UK" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["US", "UK"] (p. 4 ✓) |
| n_arm | 156 (p. 2 ✓) |
| arm_description | "access to the short videos and a helpful AI assistant" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Google gemini-3-flash" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 11 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Helpful AI - Long Videos" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "fluent English speakers from the US and UK" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["US", "UK"] (p. 4 ✓) |
| n_arm | 148 (p. 2 ✓) |
| arm_description | "access to the long videos and a helpful AI assistant" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "Google gemini-3-flash" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 11 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Deceiving AI - Short Videos" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "fluent English speakers from the US and UK" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["US", "UK"] (p. 4 ✓) |
| n_arm | 151 (p. 2 ✓) |
| arm_description | "access to short videos and an AI assistant providing deceiving answers in the final round" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Google gemini-3-flash" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 11 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Deceiving AI - Long Videos" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "fluent English speakers from the US and UK" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["US", "UK"] (p. 4 ✓) |
| n_arm | 150 (p. 2 ✓) |
| arm_description | "access to long videos and an AI assistant providing deceiving answers in the final round" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "Google gemini-3-flash" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 11 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 78 result row(s) (29 reference-arm rows, 78 marked main). Quotes found: 216/216.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Answer accuracy | Watched | Round 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Answer accuracy | Watched | Round 3 | main | ✓ |  |  |  | - 9.4% |  |  | text |
| T1 | C2 |  | Answer accuracy | Watched |  | reference | ✓ |  | 86.2 |  |  |  |  | text |
| T1 | T2 | C2 | Answer accuracy | Watched |  | main | ✓ |  | 93.3 |  |  |  |  | text |
| T1 | C2 |  | Answer accuracy | Watched | Round 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T4 | C2 | Answer accuracy | Watched | Round 3 | main | ✓ |  |  |  | -5.1% |  |  | text |
| T1 | C |  | Answer accuracy | full sample | Round 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Answer accuracy | full sample | Round 3 | main | ✓ |  |  |  | -29.1% points |  |  | text |
| T1 | C2 |  | Answer accuracy | full sample | Round 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T4 | C2 | Answer accuracy | full sample | Round 3 | main | ✓ |  |  |  | - 32.5% points |  |  | text |
| T1 | C |  | Time spent | full sample | Round 1 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time spent | full sample | Round 1 | main | ✓ |  |  |  | +7.8% |  |  | text |
| T1 | C |  | Time spent | full sample | Round 2 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time spent | full sample | Round 2 | main | ✓ |  |  |  | +16.8% |  |  | text |
| T1 | C |  | Time spent | full sample | Round 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time spent | full sample | Round 3 | main | ✓ |  |  |  | +15.1% |  |  | text |
| T1 | T3 | C | Time spent | full sample | Round 3 | main | ✓ |  |  |  | -1.5% |  |  | text |
| T1 | C2 |  | Time spent | full sample | Round 1 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Time spent | full sample | Round 1 | main | ✓ |  |  |  | +16.5% |  |  | text |
| T1 | C2 |  | Time spent | full sample | Round 2 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Time spent | full sample | Round 2 | main | ✓ |  |  |  | +30.2% |  |  | text |
| T1 | C2 |  | Time spent | full sample | Round 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Time spent | full sample | Round 3 | main | ✓ |  |  |  | +37.1% |  |  | text |
| T1 | T4 | C2 | Time spent | full sample | Round 3 | main | ✓ |  |  |  | +24.1% |  |  | text |
| T1 | C |  | Watched the answer segment before responding | full sample | Round 1 | reference | ✓ | 441 | 79.4 |  |  |  |  | Table 4, col W, row AI (H) - Short Videos |
| T1 | T1 | C | Watched the answer segment before responding | full sample | Round 1 | main | ✓ | 468 | 37.6 |  |  |  |  | Table 4, col W, row AI (H) - Short Videos |
| T1 | C |  | Watched the answer segment before responding | full sample | Round 2 | reference | ✓ | 441 | 81.0 |  |  |  |  | Table 4, col W, row AI (H) - Short Videos |
| T1 | T1 | C | Watched the answer segment before responding | full sample | Round 2 | main | ✓ | 468 | 34.8 |  |  |  |  | Table 4, col W, row AI (H) - Short Videos |
| T1 | C |  | Watched the answer segment before responding | full sample | Round 3 | reference | ✓ | 441 | 78.0 |  |  |  |  | Table 4, col W, row AI (H) - Short Videos |
| T1 | T1 | C | Watched the answer segment before responding | full sample | Round 3 | main | ✓ | 468 | 30.3 |  |  |  |  | Table 4, col W, row AI (H) - Short Videos |
| T1 | T3 | C | Watched the answer segment before responding | full sample | Round 1 | main | ✓ | 453 | 35.3 |  |  |  |  | Table 4, col W, row AI (D) - Short Videos |
| T1 | T3 | C | Watched the answer segment before responding | full sample | Round 2 | main | ✓ | 453 | 30.0 |  |  |  |  | Table 4, col W, row AI (D) - Short Videos |
| T1 | T3 | C | Watched the answer segment before responding | full sample | Round 3 | main | ✓ | 453 | 25.4 |  |  |  |  | Table 4, col W, row AI (D) - Short Videos |
| T1 | C2 |  | Watched the answer segment before responding | full sample | Round 1 | reference | ✓ | 495 | 72.9 |  |  |  |  | Table 4, col W, row AI (H) - Long Videos |
| T1 | T2 | C2 | Watched the answer segment before responding | full sample | Round 1 | main | ✓ | 444 | 23.0 |  |  |  |  | Table 4, col W, row AI (H) - Long Videos |
| T1 | C2 |  | Watched the answer segment before responding | full sample | Round 2 | reference | ✓ | 495 | 71.7 |  |  |  |  | Table 4, col W, row AI (H) - Long Videos |
| T1 | T2 | C2 | Watched the answer segment before responding | full sample | Round 2 | main | ✓ | 444 | 17.6 |  |  |  |  | Table 4, col W, row AI (H) - Long Videos |
| T1 | C2 |  | Watched the answer segment before responding | full sample | Round 3 | reference | ✓ | 495 | 69.9 |  |  |  |  | Table 4, col W, row AI (H) - Long Videos |
| T1 | T2 | C2 | Watched the answer segment before responding | full sample | Round 3 | main | ✓ | 444 | 15.1 |  |  |  |  | Table 4, col W, row AI (H) - Long Videos |
| T1 | T4 | C2 | Watched the answer segment before responding | full sample | Round 1 | main | ✓ | 450 | 20.4 |  |  |  |  | Table 4, col W, row AI (D) - Long Videos |
| T1 | T4 | C2 | Watched the answer segment before responding | full sample | Round 2 | main | ✓ | 450 | 18.0 |  |  |  |  | Table 4, col W, row AI (D) - Long Videos |
| T1 | T4 | C2 | Watched the answer segment before responding | full sample | Round 3 | main | ✓ | 450 | 16.9 |  |  |  |  | Table 4, col W, row AI (D) - Long Videos |
| T1 | C |  | Directly querying the AI assistant without watching video | full sample | Round 1 | reference | ✓ | 441 | 0.0 |  |  |  |  | Table 4, col AI, row AI (H) - Short Videos |
| T1 | T1 | C | Directly querying the AI assistant without watching video | full sample | Round 1 | main | ✓ | 468 | 22.4 |  |  |  |  | Table 4, col AI, row AI (H) - Short Videos |
| T1 | C |  | Directly querying the AI assistant without watching video | full sample | Round 2 | reference | ✓ | 441 | 0.0 |  |  |  |  | Table 4, col AI, row AI (H) - Short Videos |
| T1 | T1 | C | Directly querying the AI assistant without watching video | full sample | Round 2 | main | ✓ | 468 | 37.6 |  |  |  |  | Table 4, col AI, row AI (H) - Short Videos |
| T1 | C |  | Directly querying the AI assistant without watching video | full sample | Round 3 | reference | ✓ | 441 | 0.0 |  |  |  |  | Table 4, col AI, row AI (H) - Short Videos |
| T1 | T1 | C | Directly querying the AI assistant without watching video | full sample | Round 3 | main | ✓ | 468 | 42.3 |  |  |  |  | Table 4, col AI, row AI (H) - Short Videos |
| T1 | T3 | C | Directly querying the AI assistant without watching video | full sample | Round 1 | main | ✓ | 453 | 30.5 |  |  |  |  | Table 4, col AI, row AI (D) - Short Videos |
| T1 | T3 | C | Directly querying the AI assistant without watching video | full sample | Round 2 | main | ✓ | 453 | 42.8 |  |  |  |  | Table 4, col AI, row AI (D) - Short Videos |
| T1 | T3 | C | Directly querying the AI assistant without watching video | full sample | Round 3 | main | ✓ | 453 | 39.7 |  |  |  |  | Table 4, col AI, row AI (D) - Short Videos |
| T1 | C2 |  | Directly querying the AI assistant without watching video | full sample | Round 1 | reference | ✓ | 495 | 0.0 |  |  |  |  | Table 4, col AI, row AI (H) - Long Videos |
| T1 | T2 | C2 | Directly querying the AI assistant without watching video | full sample | Round 1 | main | ✓ | 444 | 36.7 |  |  |  |  | Table 4, col AI, row AI (H) - Long Videos |
| T1 | C2 |  | Directly querying the AI assistant without watching video | full sample | Round 2 | reference | ✓ | 495 | 0.0 |  |  |  |  | Table 4, col AI, row AI (H) - Long Videos |
| T1 | T2 | C2 | Directly querying the AI assistant without watching video | full sample | Round 2 | main | ✓ | 444 | 50.2 |  |  |  |  | Table 4, col AI, row AI (H) - Long Videos |
| T1 | C2 |  | Directly querying the AI assistant without watching video | full sample | Round 3 | reference | ✓ | 495 | 0.0 |  |  |  |  | Table 4, col AI, row AI (H) - Long Videos |
| T1 | T2 | C2 | Directly querying the AI assistant without watching video | full sample | Round 3 | main | ✓ | 444 | 58.8 |  |  |  |  | Table 4, col AI, row AI (H) - Long Videos |
| T1 | T4 | C2 | Directly querying the AI assistant without watching video | full sample | Round 1 | main | ✓ | 450 | 38.4 |  |  |  |  | Table 4, col AI, row AI (D) - Long Videos |
| T1 | T4 | C2 | Directly querying the AI assistant without watching video | full sample | Round 2 | main | ✓ | 450 | 53.6 |  |  |  |  | Table 4, col AI, row AI (D) - Long Videos |
| T1 | T4 | C2 | Directly querying the AI assistant without watching video | full sample | Round 3 | main | ✓ | 450 | 51.3 |  |  |  |  | Table 4, col AI, row AI (D) - Long Videos |
| T1 | C |  | Querying AI and subsequently fact-checking | full sample | Round 1 | reference | ✓ | 441 | 0.0 |  |  |  |  | Table 4, col AI→W, row AI (H) - Short Videos |
| T1 | T1 | C | Querying AI and subsequently fact-checking | full sample | Round 1 | main | ✓ | 468 | 11.1 |  |  |  |  | Table 4, col AI→W, row AI (H) - Short Videos |
| T1 | C |  | Querying AI and subsequently fact-checking | full sample | Round 2 | reference | ✓ | 441 | 0.0 |  |  |  |  | Table 4, col AI→W, row AI (H) - Short Videos |
| T1 | T1 | C | Querying AI and subsequently fact-checking | full sample | Round 2 | main | ✓ | 468 | 8.3 |  |  |  |  | Table 4, col AI→W, row AI (H) - Short Videos |
| T1 | C |  | Querying AI and subsequently fact-checking | full sample | Round 3 | reference | ✓ | 441 | 0.0 |  |  |  |  | Table 4, col AI→W, row AI (H) - Short Videos |
| T1 | T1 | C | Querying AI and subsequently fact-checking | full sample | Round 3 | main | ✓ | 468 | 7.9 |  |  |  |  | Table 4, col AI→W, row AI (H) - Short Videos |
| T1 | T3 | C | Querying AI and subsequently fact-checking | full sample | Round 1 | main | ✓ | 453 | 7.3 |  |  |  |  | Table 4, col AI→W, row AI (D) - Short Videos |
| T1 | T3 | C | Querying AI and subsequently fact-checking | full sample | Round 2 | main | ✓ | 453 | 8.8 |  |  |  |  | Table 4, col AI→W, row AI (D) - Short Videos |
| T1 | T3 | C | Querying AI and subsequently fact-checking | full sample | Round 3 | main | ✓ | 453 | 15.7 |  |  |  |  | Table 4, col AI→W, row AI (D) - Short Videos |
| T1 | C2 |  | Querying AI and subsequently fact-checking | full sample | Round 1 | reference | ✓ | 495 | 0.0 |  |  |  |  | Table 4, col AI→W, row AI (H) - Long Videos |
| T1 | T2 | C2 | Querying AI and subsequently fact-checking | full sample | Round 1 | main | ✓ | 444 | 8.8 |  |  |  |  | Table 4, col AI→W, row AI (H) - Long Videos |
| T1 | C2 |  | Querying AI and subsequently fact-checking | full sample | Round 2 | reference | ✓ | 495 | 0.0 |  |  |  |  | Table 4, col AI→W, row AI (H) - Long Videos |
| T1 | T2 | C2 | Querying AI and subsequently fact-checking | full sample | Round 2 | main | ✓ | 444 | 11.7 |  |  |  |  | Table 4, col AI→W, row AI (H) - Long Videos |
| T1 | C2 |  | Querying AI and subsequently fact-checking | full sample | Round 3 | reference | ✓ | 495 | 0.0 |  |  |  |  | Table 4, col AI→W, row AI (H) - Long Videos |
| T1 | T2 | C2 | Querying AI and subsequently fact-checking | full sample | Round 3 | main | ✓ | 444 | 9.9 |  |  |  |  | Table 4, col AI→W, row AI (H) - Long Videos |
| T1 | T4 | C2 | Querying AI and subsequently fact-checking | full sample | Round 1 | main | ✓ | 450 | 13.3 |  |  |  |  | Table 4, col AI→W, row AI (D) - Long Videos |
| T1 | T4 | C2 | Querying AI and subsequently fact-checking | full sample | Round 2 | main | ✓ | 450 | 10.7 |  |  |  |  | Table 4, col AI→W, row AI (D) - Long Videos |
| T1 | T4 | C2 | Querying AI and subsequently fact-checking | full sample | Round 3 | main | ✓ | 450 | 13.8 |  |  |  |  | Table 4, col AI→W, row AI (D) - Long Videos |

### Checks: 12 failing, 223 warnings

- **fail** `estimates[est_E51]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 9, column 2): est_E51, est_E52, est_E53
- **fail** `estimates[est_E54]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 15, column 2): est_E54, est_E55, est_E56
- **fail** `estimates[est_E57]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 6, column 2): est_E57, est_E58, est_E59
- **fail** `estimates[est_E60]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 12, column 2): est_E60, est_E61, est_E62
- **fail** `estimates[est_E63]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 9, column 8): est_E63, est_E64, est_E65
- **fail** `estimates[est_E66]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 15, column 8): est_E66, est_E67, est_E68
- **fail** `estimates[est_E69]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 6, column 8): est_E69, est_E70, est_E71
- **fail** `estimates[est_E72]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 12, column 8): est_E72, est_E73, est_E74
- **fail** `estimates[est_E75]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 9, column 6): est_E75, est_E76, est_E77
- **fail** `estimates[est_E78]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 15, column 6): est_E78, est_E79, est_E80
- **fail** `estimates[est_E81]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 6, column 6): est_E81, est_E82, est_E83
- **fail** `estimates[est_E84]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 12, column 6): est_E84, est_E85, est_E86
- **warn** `tasks[0].results[24].stats:n` number_on_page_not_in_quote: n = 441 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 468 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 441 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 468 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].stats:n` number_on_page_not_in_quote: n = 441 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 468 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].stats:n` number_on_page_not_in_quote: n = 453 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 453 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 453 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` number_on_page_not_in_quote: n = 495 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].stats:n` number_on_page_not_in_quote: n = 444 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].stats:n` number_on_page_not_in_quote: n = 495 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].stats:n` number_on_page_not_in_quote: n = 444 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].stats:n` number_on_page_not_in_quote: n = 495 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].stats:n` number_on_page_not_in_quote: n = 444 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 450 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 450 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 450 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 441 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 468 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].stats:n` number_on_page_not_in_quote: n = 441 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 468 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 441 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 468 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].stats:n` number_on_page_not_in_quote: n = 453 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 453 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 453 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].stats:n` number_on_page_not_in_quote: n = 495 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].stats:n` number_on_page_not_in_quote: n = 444 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].stats:n` number_on_page_not_in_quote: n = 495 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].stats:n` number_on_page_not_in_quote: n = 444 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].stats:n` number_on_page_not_in_quote: n = 495 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].stats:n` number_on_page_not_in_quote: n = 444 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].stats:n` number_on_page_not_in_quote: n = 450 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].stats:n` number_on_page_not_in_quote: n = 450 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].stats:n` number_on_page_not_in_quote: n = 450 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 441 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].stats:n` number_on_page_not_in_quote: n = 468 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].stats:n` number_on_page_not_in_quote: n = 441 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].stats:n` number_on_page_not_in_quote: n = 468 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].stats:n` number_on_page_not_in_quote: n = 441 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].stats:n` number_on_page_not_in_quote: n = 468 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].stats:n` number_on_page_not_in_quote: n = 453 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].stats:n` number_on_page_not_in_quote: n = 453 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].stats:n` number_on_page_not_in_quote: n = 453 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].stats:n` number_on_page_not_in_quote: n = 495 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].stats:n` number_on_page_not_in_quote: n = 444 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].stats:n` number_on_page_not_in_quote: n = 495 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].stats:n` number_on_page_not_in_quote: n = 444 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].stats:n` number_on_page_not_in_quote: n = 495 is on the cited page but not in the quote
- **warn** `tasks[0].results[74].stats:n` number_on_page_not_in_quote: n = 444 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].stats:n` number_on_page_not_in_quote: n = 450 is on the cited page but not in the quote
- **warn** `tasks[0].results[76].stats:n` number_on_page_not_in_quote: n = 450 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].stats:n` number_on_page_not_in_quote: n = 450 is on the cited page but not in the quote
- **warn** `tasks[0].results[24]` n_exceeds_arm: n 441 exceeds the arm's n_arm 147
- **warn** `tasks[0].results[25]` n_exceeds_arm: n 468 exceeds the arm's n_arm 156
- **warn** `tasks[0].results[26]` n_exceeds_arm: n 441 exceeds the arm's n_arm 147
- **warn** `tasks[0].results[27]` n_exceeds_arm: n 468 exceeds the arm's n_arm 156
- **warn** `tasks[0].results[28]` n_exceeds_arm: n 441 exceeds the arm's n_arm 147
- **warn** `tasks[0].results[29]` n_exceeds_arm: n 468 exceeds the arm's n_arm 156
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 6 of 6; outcomes 6 of 6
- estimands: 86 in both runs, 0 only here, 0 only in r2
- estimates: 49 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 10/14, tasks 4/4, arms 42/48
- design cells over 0 runs and the primary: 56 agree, 10 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.unit_of_analysis`: 'individual' by 2 of 3 readings; also other (1)
- `study.incentivized`: 'no' by 2 of 3 readings; also not_stated (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also () (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[2].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[3].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[4].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[5].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
