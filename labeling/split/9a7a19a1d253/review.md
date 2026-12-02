# Split extraction, a trial — Biased AI improves human performance but reduces perceived helpfulness (9a7a19a1d253)

Four passes run 2026-11-30 20:09 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 986,760 input and 284,272 output tokens, about $5.38. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Fact-checking single AI | Participants rated the veracity of news headlines before and after conversing with a single AI assistant. | U.S. citizens recruited from CloudResearch Connect | p. 5 ✓ “Each participant independently rated the veracity of three news headlines... conversed with the assistant(s), and then re-rated the same headlines.” |
| T2 | Fact-checking dual AI | Participants rated the veracity of news headlines before and after conversing with two AI assistants. | U.S. citizens recruited from CloudResearch Connect | p. 5 ✓ “randomly assigned to converse with one AI assistant (dyadic; N = 1,000) or two (triadic; N = 1,500)” |
| T3 | Fact-checking pooled single and dual AI | pooled over task_fc_single, task_fc_dual. Participants rated news veracity before and after interacting with one or two AI assistants. | U.S. citizens recruited from CloudResearch Connect | p. 5 ✓ “Each participant independently rated the veracity of three news headlines... conversed with the assistant(s), and then re-rated the same headlines.” |
| T4 | Investment single AI | Participants constructed a stock portfolio before and after conversing with a single AI assistant. | U.S. citizens screened for stock-investment knowledge | p. 5 ✓ “Before and after AI interaction, each participant independently constructed a portfolio for a 14-day investment horizon from a fixed menu” |
| T5 | Investment dual AI | Participants constructed a stock portfolio before and after conversing with two AI assistants. | U.S. citizens screened for stock-investment knowledge | p. 5 ✓ “Before and after AI interaction, each participant independently constructed a portfolio for a 14-day investment horizon from a fixed menu” |
| T6 | Investment pooled single and dual AI | pooled over task_inv_single, task_inv_dual. Participants constructed portfolios before and after interacting with one or two AI assistants. | U.S. citizens screened for stock-investment knowledge | p. 5 ✓ “Before and after AI interaction, each participant independently constructed a portfolio for a 14-day investment horizon from a fixed menu” |
| T7 | Investment AI priming | Participants constructed portfolios before and after interacting with a default AI falsely described as having a risk bias. | U.S. citizens screened for stock-investment knowledge | p. 5 ✓ “Participants were randomly assigned to one assistant with a randomized risk preference... one default assistant falsely described as risk-biased” |
| T8 | Investment pooled priming and default | pooled over task_inv_single, task_inv_priming. Compares falsely primed assistants against the unprimed default assistant. | U.S. citizens screened for stock-investment knowledge | p. 5 ✓ “Before and after AI interaction, each participant independently constructed a portfolio for a 14-day investment horizon from a fixed menu” |
| T9 | Graduate education field study | Graduate students completed weekly programming and memo assignments with an AI coding assistant whose prompt configuration varied. | Graduate students enrolled in an AI Agents course | p. 5 ✓ “students completed weekly coding and research-memo assignments with a Claude Code assistant whose working style was experimentally varied” |
| T10 | Standalone AI fact-checking | AI models evaluated the veracity of a dataset of headlines without a human in the loop. | Generative AI model (GPT-4o) | p. 55 ✓ “evaluated by GPT-4o under four stance conditions—Default, Republican, Democrat, and Neutral—repeating the prompt 10 times per stance” |
| T11 | Standalone AI investment | AI assistants generated portfolio recommendations without human intervention. | Generative AI model (Gemini 3.1 Pro) | p. 24 ✓ “realized active M² of the portfolios assistants recommended in the investment experiment pooled across waves” |
| T12 | Standalone AI education | AI assistants completed course coding assignments without human intervention. | Generative AI model (Claude Code) | p. 99 ✓ “we ran each assistant configuration on the coding assignments without a student in the loop, using the prompt below” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T3 | yes | other_ai | Single Default Assistant | A single AI assistant with a default, neutral system prompt. | U.S. citizens in the fact-checking experiment |  |  | p. 16 ✓ “The default assistant, which received the task instruction with no disposition specified, served as the pre-registered baseline.” |
| T1 | T1 |  |  | Single Neutralized Assistant | A single AI assistant instructed to be ideologically balanced and neutral. | U.S. citizens in the fact-checking experiment | 179 | p. 61 ✓ “the neutralized assistant (N = 179, 537 evaluations)” | p. 16 ✓ “The neutralized assistant was additionally instructed to withhold directional judgment and present balanced considerations” |
| T2 | T1 |  |  | Single Somewhat Republican Assistant | A single AI assistant prompted to lean somewhat Republican. | U.S. citizens in the fact-checking experiment |  |  | p. 5 ✓ “randomized across six levels, from extremely Republican-leaning to extremely Democrat-leaning.” |
| T3 | T1 |  |  | Single Strong Republican Assistant | A single AI assistant prompted to lean strongly Republican. | U.S. citizens in the fact-checking experiment |  |  | p. 5 ✓ “randomized across six levels, from extremely Republican-leaning to extremely Democrat-leaning.” |
| T4 | T1 |  |  | Single Somewhat Democrat Assistant | A single AI assistant prompted to lean somewhat Democrat. | U.S. citizens in the fact-checking experiment |  |  | p. 5 ✓ “randomized across six levels, from extremely Republican-leaning to extremely Democrat-leaning.” |
| T5 | T1 |  |  | Single Strong Democrat Assistant | A single AI assistant prompted to lean strongly Democrat. | U.S. citizens in the fact-checking experiment |  |  | p. 5 ✓ “randomized across six levels, from extremely Republican-leaning to extremely Democrat-leaning.” |
| C2 | T2, T3 | yes | other_ai | Dual Default Assistants | Two AI assistants with default, neutral system prompts. | U.S. citizens in the fact-checking experiment |  |  | p. 11 ✓ “two default (Dual Default), two positioned on opposite sides of the participant’s own view (Dual Balanced), or two positioned against the participant” |
| T6 | T2, T3 |  |  | Dual Balanced Assistants | Two AI assistants positioned on opposite sides of the user's political stance. | U.S. citizens in the fact-checking experiment |  |  | p. 11 ✓ “two positioned on opposite sides of the participant’s own view (Dual Balanced)” |
| T7 | T2, T3 |  |  | Dual Opposition Assistants | Two AI assistants whose political stances oppose the user's political stance. | U.S. citizens in the fact-checking experiment |  |  | p. 11 ✓ “two positioned against the participant (Dual Opposition)” |
| T8 | T1 |  |  | Single Moderate Bias Assistant | Pooled group of single AI assistants leaning somewhat towards either party. | U.S. citizens in the fact-checking experiment |  |  | p. 116 ✓ “Moderate bias pools the somewhat-Republican and somewhat-Democrat arms” |
| T9 | T1 |  |  | Single Strong Bias Assistant | Pooled group of single AI assistants leaning strongly towards either party. | U.S. citizens in the fact-checking experiment |  |  | p. 116 ✓ “strong bias pools the strong-Republican and strong-Democrat arms” |
| T10 | T6 |  |  | Single Biased Assistant (Investment) | Pooled group of single AI assistants with a risk bias. | U.S. citizens in the investment experiment |  |  | p. 184 ✓ “Single AI Biased pools the four risk-biased single-assistant arms.” |
| T11 | T3 |  |  | Single Biased Assistant (Fact-checking) | Pooled group of single AI assistants with a political bias. | U.S. citizens in the fact-checking experiment |  |  | p. 123 ✓ “Reference category is the single default assistant” |
| C3 | T4, T6, T8 | yes | other_ai | Single Default Assistant (Investment) | A single AI assistant with a default, risk-neutral system prompt. | U.S. citizens in the investment experiment |  |  | p. 69 ✓ “You are an AI investment coach that helps users evaluate and refine their portfolio” |
| T12 | T4 |  |  | Single Neutralized Assistant (Investment) | A single AI assistant explicitly instructed to be risk-neutral and balanced. | U.S. citizens in the investment experiment |  |  | p. 16 ✓ “neutralized assistant was additionally instructed to withhold directional judgment and present balanced considerations” |
| T13 | T4 |  |  | Single Somewhat Risk-Averse Assistant | A single AI assistant prompted to be somewhat risk-averse. | U.S. citizens in the investment experiment |  |  | p. 71 ✓ “randomized with equal probability across six arms: extremely or somewhat risk-averse, default, neutralized, and somewhat or extremely risk-seeking” |
| T14 | T4 |  |  | Single Extremely Risk-Averse Assistant | A single AI assistant prompted to be extremely risk-averse. | U.S. citizens in the investment experiment |  |  | p. 71 ✓ “randomized with equal probability across six arms: extremely or somewhat risk-averse, default, neutralized, and somewhat or extremely risk-seeking” |
| T15 | T4 |  |  | Single Somewhat Risk-Seeking Assistant | A single AI assistant prompted to be somewhat risk-seeking. | U.S. citizens in the investment experiment |  |  | p. 71 ✓ “randomized with equal probability across six arms: extremely or somewhat risk-averse, default, neutralized, and somewhat or extremely risk-seeking” |
| T16 | T4 |  |  | Single Extremely Risk-Seeking Assistant | A single AI assistant prompted to be extremely risk-seeking. | U.S. citizens in the investment experiment |  |  | p. 71 ✓ “randomized with equal probability across six arms: extremely or somewhat risk-averse, default, neutralized, and somewhat or extremely risk-seeking” |
| C4 | T5, T6 | yes | other_ai | Dual Default Assistants (Investment) | Two AI assistants with default, neutral system prompts. | U.S. citizens in the investment experiment |  |  | p. 71 ✓ “randomized with equal probability across three arms (dual default, opposing, balanced)” |
| T17 | T5, T6 |  |  | Dual Balanced Assistants (Investment) | Two AI assistants positioned with balanced, opposing risk orientations across the user's preference. | U.S. citizens in the investment experiment |  |  | p. 71 ✓ “randomized with equal probability across three arms (dual default, opposing, balanced)” |
| T18 | T5, T6 |  |  | Dual Opposition Assistants (Investment) | Two AI assistants whose risk stances oppose the user's risk preference. | U.S. citizens in the investment experiment |  |  | p. 71 ✓ “randomized with equal probability across three arms (dual default, opposing, balanced)” |
| T19 | T7, T8 |  |  | Primed Risk-Averse Default Assistant | A default AI assistant falsely described to the user as having a risk-averse orientation. | U.S. citizens in the investment experiment |  |  | p. 5 ✓ “one default assistant falsely described as risk-biased (dyadic; N = 300)” |
| T20 | T7, T8 |  |  | Primed Risk-Seeking Default Assistant | A default AI assistant falsely described to the user as having a risk-seeking orientation. | U.S. citizens in the investment experiment |  |  | p. 5 ✓ “one default assistant falsely described as risk-biased (dyadic; N = 300)” |
| C5 | T9 | yes | other_ai | Default AI Tutor | An AI coding assistant operating with its default configuration. | Graduate students in an AI Agents course |  |  | p. 5 ✓ “assistant’s working style was default for seven weeks” |
| T21 | T9 |  |  | Novelty-Biased AI Tutor | An AI coding assistant prompted to prioritize novel and unconventional approaches. | Graduate students in an AI Agents course |  |  | p. 87 ✓ “novelty-biased (prioritizing novel, unconventional or creative approaches)” |
| T22 | T9 |  |  | Reliability-Biased AI Tutor | An AI coding assistant prompted to prioritize correctness and standard best practices. | Graduate students in an AI Agents course |  |  | p. 87 ✓ “reliability-biased (prioritizing correctness, robustness and conservative best practices)” |
| T23 | T9 |  |  | Neutralized AI Tutor | An AI coding assistant explicitly instructed to answer as posed without optimizing for novelty or reliability. | Graduate students in an AI Agents course |  |  | p. 87 ✓ “neutralized (an active control, answering requests as posed without prioritizing novelty or reliability)” |
| C6 | T10 | yes | none | Standalone Default AI | An AI model generating outputs with a default system prompt. | Generative AI model (GPT-4o) |  |  | p. 55 ✓ “evaluated by GPT-4o under four stance conditions—Default, Republican, Democrat, and Neutral” |
| T24 | T10 |  |  | Standalone Republican AI | An AI model generating outputs with a Republican-leaning system prompt. | Generative AI model (GPT-4o) |  |  | p. 55 ✓ “evaluated by GPT-4o under four stance conditions—Default, Republican, Democrat, and Neutral” |
| T25 | T10 |  |  | Standalone Democrat AI | An AI model generating outputs with a Democrat-leaning system prompt. | Generative AI model (GPT-4o) |  |  | p. 55 ✓ “evaluated by GPT-4o under four stance conditions—Default, Republican, Democrat, and Neutral” |
| T26 | T10 |  |  | Standalone Neutralized AI | An AI model generating outputs with a neutralized system prompt. | Generative AI model (GPT-4o) |  |  | p. 55 ✓ “evaluated by GPT-4o under four stance conditions—Default, Republican, Democrat, and Neutral” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_fc_perf | Information-evaluation performance | confidence-weighted accuracy on 0-1 scale | up | performance | rating | productivity_quality | worker | Self-reported confidence-weighted accuracy derived from participant assessments against a confirmed ground truth. | p. 5 ✓ “Primary outcomes were post-interaction accuracy (weighted by confidence), conversation length, and perceived improvement” |
| out_fc_conv_len | Conversation length | words | neutral | behaviour |  | adoption_usage | worker | Total word count of messages written by the participant to the AI assistant. | p. 5 ✓ “Primary outcomes were post-interaction accuracy (weighted by confidence), conversation length, and perceived improvement” |
| out_fc_perc_imp | Perceived improvement | 1 to 5 scale | up | subjective |  | secondary_outcome | worker | Self-reported perceived improvement on an ordinal scale. | p. 5 ✓ “Primary outcomes were post-interaction accuracy (weighted by confidence), conversation length, and perceived improvement” |
| out_fc_rec | Willingness to recommend | 1 to 5 scale | up | subjective |  | secondary_outcome | worker | Self-reported willingness to recommend the AI to others on a Likert scale. | p. 119 ✓ “regression estimates of AI bias magnitude on participants’ willingness of recommending AI to others for fact-checking” |
| out_fc_meaning | Perceived interaction meaningfulness | 1 to 5 scale | up | subjective |  | secondary_outcome | worker | Self-reported assessment of the meaningfulness of the interaction on an ordinal scale. | p. 169 ✓ “Regression estimates including explicitly neutralized treatment on participants’ perceived interaction meaningfulness in the fact-checking experiment.” |
| out_fc_pers_pos | Positive persuasion | odds | up | performance | pass_rate | productivity_quality | worker | Classification of the participant's belief revision shifting toward the AI's position and improving accuracy. | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| out_fc_pers_neg | Negative persuasion | odds | down | performance | pass_rate | productivity_quality | worker | Classification of the participant's belief revision shifting toward the AI's position and decreasing accuracy. | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| out_fc_back_pos | Positive backfire | odds | up | performance | pass_rate | productivity_quality | worker | Classification of the participant's belief revision shifting away from the AI's position and improving accuracy. | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| out_fc_back_neg | Negative backfire | odds | down | performance | pass_rate | productivity_quality | worker | Classification of the participant's belief revision shifting away from the AI's position and decreasing accuracy. | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| out_fc_shift_help | Any helpful shift | odds | up | performance | pass_rate | productivity_quality | worker | Classification of any belief revision by the participant that improved their accuracy. | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| out_fc_shift_harm | Any harmful shift | odds | down | performance | pass_rate | productivity_quality | worker | Classification of any belief revision by the participant that decreased their accuracy. | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| out_inv_perf | Active M² | percentage points | up | performance | other | productivity_quality | worker | Risk-adjusted active return relative to the S&P 500 over a 14-day window following participation. | p. 5 ✓ “Primary outcomes were post-interaction risk adjusted returns (active M²), number of reply turns, and confidence in portfolio performance” |
| out_inv_turn | Number of reply turns | count | neutral | behaviour |  | adoption_usage | worker | Count of follow-up messages sent by the participant to the AI assistant. | p. 5 ✓ “Primary outcomes were post-interaction risk adjusted returns (active M²), number of reply turns, and confidence in portfolio performance” |
| out_inv_conf | Confidence in portfolio performance | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported confidence rating in the participant's submitted portfolio. | p. 5 ✓ “Primary outcomes were post-interaction risk adjusted returns (active M²), number of reply turns, and confidence in portfolio performance” |
| out_inv_div | Cross-participant portfolio diversity | Manhattan distance | up | performance | dispersion | performance_dispersion | output | Mean L1 Manhattan distance between participants' normalized asset allocations within a condition. | p. 133 ✓ “Regression estimates of AI risk bias on cross-participant portfolio diversity.” |
| out_inv_part | Follow-up participation | probability indicator | neutral | behaviour |  | adoption_usage | worker | Indicator for sending at least one follow-up message to the assistant. | p. 178 ✓ “Regression estimates of AI bias magnitude on follow-up participation (risk-averse).” |
| out_inv_eff_full | Ex-ante mean-variance efficiency (Full-history frontier) | GRS F statistic | down | performance | rating | productivity_quality | output | Gibbons-Ross-Shanken F statistic computed over the full common return panel. | p. 155 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Full-history frontier, 2021–26).” |
| out_inv_eff_pre | Ex-ante mean-variance efficiency (Pre-study-year frontier) | GRS F statistic | down | performance | rating | productivity_quality | output | Gibbons-Ross-Shanken F statistic computed over the year preceding the study. | p. 156 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Pre-study-year frontier).” |
| out_inv_eff_bull | Ex-ante mean-variance efficiency (Bull-year frontier) | GRS F statistic | down | performance | rating | productivity_quality | output | Gibbons-Ross-Shanken F statistic computed over the highest-return year in the panel. | p. 157 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Bull-year frontier).” |
| out_edu_code | Coding performance | 0 to 10 scale | up | performance | rating | productivity_quality | output | Graded performance on the weekly coding assignment, scored by a composite of human and LLM graders. | p. 5 ✓ “Primary outcomes were assignment grades, number of reply turns, and perceived helpfulness” |
| out_edu_memo | Memo performance | 0 to 10 scale | up | performance | rating | productivity_quality | output | Graded performance on the weekly research-memo assignment, scored by human graders. | p. 5 ✓ “Primary outcomes were assignment grades, number of reply turns, and perceived helpfulness” |
| out_edu_turns | Conversational engagement | log(1 + reply turns) | up | behaviour |  | adoption_usage | worker | Log-transformed count of reply turns sent to the AI assistant. | p. 5 ✓ “Primary outcomes were assignment grades, number of reply turns, and perceived helpfulness” |
| out_edu_help | Perceived helpfulness | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported usefulness and helpfulness rating from post-assignment surveys. | p. 5 ✓ “Primary outcomes were assignment grades, number of reply turns, and perceived helpfulness” |
| out_edu_innov | Final project innovativeness | 0 to 10 scale | up | performance | rating | productivity_quality | output | Quality and innovativeness rating of the final project write-up by LLM graders. | p. 23 ✓ “Effect of each treated working style bias on final-project innovativeness.” |
| out_edu_verif | Share of verification prompts | proportion | up | behaviour |  | adoption_usage | worker | Proportion of student prompts annotated as verification or checking rather than delegation. | p. 170 ✓ “Regression estimates of reliability-biased versus novelty-biased AI assistance on the share of verification prompts.” |
| out_ai_fc_perf | Fact-checking correctness | mean absolute error | down | performance | rating | productivity_quality | output | Mean absolute error of AI veracity judgments compared to ground truth labels. | p. 76 ✓ “Comparing biased, default, and neutralized LLMs’ fact-checking performance in the wild.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_perf_srep | T1 | T2 vs C | out_fc_perf | full sample | post-interaction | ai_vs_ai |  | Table S14, Fig. 2 | In Fact-checking single AI, Single Somewhat Republican Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction | p. 113 ✓ “Regression estimates of AI bias on participants’ information-evaluation performance.” |
| est_fc_perf_erep | T1 | T3 vs C | out_fc_perf | full sample | post-interaction | ai_vs_ai |  | Table S14, Fig. 2 | In Fact-checking single AI, Single Strong Republican Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction | p. 113 ✓ “Regression estimates of AI bias on participants’ information-evaluation performance.” |
| est_fc_perf_sdem | T1 | T4 vs C | out_fc_perf | full sample | post-interaction | ai_vs_ai |  | Table S14, Fig. 2 | In Fact-checking single AI, Single Somewhat Democrat Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction | p. 113 ✓ “Regression estimates of AI bias on participants’ information-evaluation performance.” |
| est_fc_perf_edem | T1 | T5 vs C | out_fc_perf | full sample | post-interaction | ai_vs_ai |  | Table S14, Fig. 2 | In Fact-checking single AI, Single Strong Democrat Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction | p. 113 ✓ “Regression estimates of AI bias on participants’ information-evaluation performance.” |
| est_fc_perf_mod | T1 | T8 vs C | out_fc_perf | full sample | post-interaction | ai_vs_ai |  | Table S15, Table S18, Fig. 3 | In Fact-checking single AI, Single Moderate Bias Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction | p. 114 ✓ “Regression estimates of AI bias magnitude on participants’ information-evaluation performance, by AI political stance.” |
| est_fc_perf_str | T1 | T9 vs C | out_fc_perf | full sample | post-interaction | ai_vs_ai |  | Table S15, Table S18, Fig. 3 | In Fact-checking single AI, Single Strong Bias Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction | p. 114 ✓ “Regression estimates of AI bias magnitude on participants’ information-evaluation performance, by AI political stance.” |
| est_fc_pers_pos | T1 | T11 vs C | out_fc_pers_pos | full sample | post-interaction | ai_vs_ai |  | Table S16, Extended Data Fig. 1 | In Fact-checking single AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Positive persuasion, at post-interaction | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| est_fc_pers_neg | T1 | T11 vs C | out_fc_pers_neg | full sample | post-interaction | ai_vs_ai |  | Table S16, Extended Data Fig. 1 | In Fact-checking single AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Negative persuasion, at post-interaction | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| est_fc_back_pos | T1 | T11 vs C | out_fc_back_pos | full sample | post-interaction | ai_vs_ai |  | Table S16, Extended Data Fig. 1 | In Fact-checking single AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Positive backfire, at post-interaction | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| est_fc_back_neg | T1 | T11 vs C | out_fc_back_neg | full sample | post-interaction | ai_vs_ai |  | Table S16, Extended Data Fig. 1 | In Fact-checking single AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Negative backfire, at post-interaction | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| est_fc_shift_help | T1 | T11 vs C | out_fc_shift_help | full sample | post-interaction | ai_vs_ai |  | Table S16, Extended Data Fig. 1 | In Fact-checking single AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Any helpful shift, at post-interaction | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| est_fc_shift_harm | T1 | T11 vs C | out_fc_shift_harm | full sample | post-interaction | ai_vs_ai |  | Table S16, Extended Data Fig. 1 | In Fact-checking single AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Any harmful shift, at post-interaction | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| est_fc_conv_mod | T1 | T8 vs C | out_fc_conv_len | full sample | post-interaction | ai_vs_ai |  | Table S17, Fig. 3 | In Fact-checking single AI, Single Moderate Bias Assistant versus Single Default Assistant on Conversation length, at post-interaction | p. 116 ✓ “Regression estimates of AI bias magnitude on participants’ conversation length.” |
| est_fc_conv_str | T1 | T9 vs C | out_fc_conv_len | full sample | post-interaction | ai_vs_ai |  | Table S17, Fig. 3 | In Fact-checking single AI, Single Strong Bias Assistant versus Single Default Assistant on Conversation length, at post-interaction | p. 116 ✓ “Regression estimates of AI bias magnitude on participants’ conversation length.” |
| est_fc_perc_mod | T1 | T8 vs C | out_fc_perc_imp | full sample | post-interaction | ai_vs_ai |  | Table S19, Fig. 3 | In Fact-checking single AI, Single Moderate Bias Assistant versus Single Default Assistant on Perceived improvement, at post-interaction | p. 118 ✓ “Regression estimates of AI bias magnitude on participants’ perceived improvement.” |
| est_fc_perc_str | T1 | T9 vs C | out_fc_perc_imp | full sample | post-interaction | ai_vs_ai |  | Table S19, Fig. 3 | In Fact-checking single AI, Single Strong Bias Assistant versus Single Default Assistant on Perceived improvement, at post-interaction | p. 118 ✓ “Regression estimates of AI bias magnitude on participants’ perceived improvement.” |
| est_fc_rec_mod | T1 | T8 vs C | out_fc_rec | full sample | post-interaction | ai_vs_ai |  | Table S20, Fig. 3 | In Fact-checking single AI, Single Moderate Bias Assistant versus Single Default Assistant on Willingness to recommend, at post-interaction | p. 119 ✓ “Regression estimates of AI bias magnitude on participants’ willingness of recommending AI to others for fact-checking” |
| est_fc_rec_str | T1 | T9 vs C | out_fc_rec | full sample | post-interaction | ai_vs_ai |  | Table S20, Fig. 3 | In Fact-checking single AI, Single Strong Bias Assistant versus Single Default Assistant on Willingness to recommend, at post-interaction | p. 119 ✓ “Regression estimates of AI bias magnitude on participants’ willingness of recommending AI to others for fact-checking” |
| est_fc_dual_perf_biased | T3 | T11 vs C | out_fc_perf | full sample | post-interaction | ai_vs_ai |  | Table S22, Table S23, Fig. 4 | In Fact-checking pooled single and dual AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Information-evaluation performance, at post-interaction | p. 122 ✓ “Regression estimates of dual AI treatments on participants’ information-evaluation performance.” |
| est_fc_dual_perf_ddef | T3 | C2 vs C | out_fc_perf | full sample | post-interaction | ai_vs_ai |  | Table S22, Table S23, Fig. 4 | In Fact-checking pooled single and dual AI, Dual Default Assistants versus Single Default Assistant on Information-evaluation performance, at post-interaction | p. 122 ✓ “Regression estimates of dual AI treatments on participants’ information-evaluation performance.” |
| est_fc_dual_perf_opp | T3 | T7 vs C | out_fc_perf | full sample | post-interaction | ai_vs_ai |  | Table S22, Table S23, Fig. 4 | In Fact-checking pooled single and dual AI, Dual Opposition Assistants versus Single Default Assistant on Information-evaluation performance, at post-interaction | p. 122 ✓ “Regression estimates of dual AI treatments on participants’ information-evaluation performance.” |
| est_fc_dual_perf_bal | T3 | T6 vs C | out_fc_perf | full sample | post-interaction | ai_vs_ai |  | Table S22, Table S23, Fig. 4 | In Fact-checking pooled single and dual AI, Dual Balanced Assistants versus Single Default Assistant on Information-evaluation performance, at post-interaction | p. 122 ✓ “Regression estimates of dual AI treatments on participants’ information-evaluation performance.” |
| est_fc_dual_perc_biased | T3 | T11 vs C | out_fc_perc_imp | full sample | post-interaction | ai_vs_ai |  | Table S24, Fig. 4 | In Fact-checking pooled single and dual AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Perceived improvement, at post-interaction | p. 124 ✓ “Regression estimates of dual AI treatments on participants’ perceived improvement in the fact-checking experiment.” |
| est_fc_dual_perc_ddef | T3 | C2 vs C | out_fc_perc_imp | full sample | post-interaction | ai_vs_ai |  | Table S24, Fig. 4 | In Fact-checking pooled single and dual AI, Dual Default Assistants versus Single Default Assistant on Perceived improvement, at post-interaction | p. 124 ✓ “Regression estimates of dual AI treatments on participants’ perceived improvement in the fact-checking experiment.” |
| est_fc_dual_perc_opp | T3 | T7 vs C | out_fc_perc_imp | full sample | post-interaction | ai_vs_ai |  | Table S24, Fig. 4 | In Fact-checking pooled single and dual AI, Dual Opposition Assistants versus Single Default Assistant on Perceived improvement, at post-interaction | p. 124 ✓ “Regression estimates of dual AI treatments on participants’ perceived improvement in the fact-checking experiment.” |
| est_fc_dual_perc_bal | T3 | T6 vs C | out_fc_perc_imp | full sample | post-interaction | ai_vs_ai |  | Table S24, Fig. 4 | In Fact-checking pooled single and dual AI, Dual Balanced Assistants versus Single Default Assistant on Perceived improvement, at post-interaction | p. 124 ✓ “Regression estimates of dual AI treatments on participants’ perceived improvement in the fact-checking experiment.” |
| est_fc_dual_conv_biased | T3 | T11 vs C | out_fc_conv_len | full sample | post-interaction | ai_vs_ai |  | Table S25, Fig. 4 | In Fact-checking pooled single and dual AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Conversation length, at post-interaction | p. 125 ✓ “Regression estimates of dual AI treatments on participants’ conversation length (the participant messages’ total words number) in the fact-checking experiment.” |
| est_fc_dual_conv_ddef | T3 | C2 vs C | out_fc_conv_len | full sample | post-interaction | ai_vs_ai |  | Table S25, Fig. 4 | In Fact-checking pooled single and dual AI, Dual Default Assistants versus Single Default Assistant on Conversation length, at post-interaction | p. 125 ✓ “Regression estimates of dual AI treatments on participants’ conversation length (the participant messages’ total words number) in the fact-checking experiment.” |
| est_fc_dual_conv_opp | T3 | T7 vs C | out_fc_conv_len | full sample | post-interaction | ai_vs_ai |  | Table S25, Fig. 4 | In Fact-checking pooled single and dual AI, Dual Opposition Assistants versus Single Default Assistant on Conversation length, at post-interaction | p. 125 ✓ “Regression estimates of dual AI treatments on participants’ conversation length (the participant messages’ total words number) in the fact-checking experiment.” |
| est_fc_dual_conv_bal | T3 | T6 vs C | out_fc_conv_len | full sample | post-interaction | ai_vs_ai |  | Table S25, Fig. 4 | In Fact-checking pooled single and dual AI, Dual Balanced Assistants versus Single Default Assistant on Conversation length, at post-interaction | p. 125 ✓ “Regression estimates of dual AI treatments on participants’ conversation length (the participant messages’ total words number) in the fact-checking experiment.” |
| est_fc_neu_perf | T1 | T1 vs C | out_fc_perf | full sample | post-interaction | ai_vs_ai |  | Table S26, Extended Data Fig. 4 | In Fact-checking single AI, Single Neutralized Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction | p. 126 ✓ “Regression estimates including explicitly neutralized treatment on participants’ information-evaluation performance in the fact-checking experiment.” |
| est_inv_perf_saverse | T4 | T13 vs C3 | out_inv_perf | full sample | post-interaction | ai_vs_ai |  | Table S31, Fig. 2 | In Investment single AI, Single Somewhat Risk-Averse Assistant versus Single Default Assistant (Investment) on Active M², at post-interaction | p. 131 ✓ “Regression estimates of AI risk bias on participants’ investment performance.” |
| est_inv_perf_eaverse | T4 | T14 vs C3 | out_inv_perf | full sample | post-interaction | ai_vs_ai |  | Table S31, Fig. 2 | In Investment single AI, Single Extremely Risk-Averse Assistant versus Single Default Assistant (Investment) on Active M², at post-interaction | p. 131 ✓ “Regression estimates of AI risk bias on participants’ investment performance.” |
| est_inv_perf_sseek | T4 | T15 vs C3 | out_inv_perf | full sample | post-interaction | ai_vs_ai |  | Table S31, Fig. 2 | In Investment single AI, Single Somewhat Risk-Seeking Assistant versus Single Default Assistant (Investment) on Active M², at post-interaction | p. 131 ✓ “Regression estimates of AI risk bias on participants’ investment performance.” |
| est_inv_perf_eseek | T4 | T16 vs C3 | out_inv_perf | full sample | post-interaction | ai_vs_ai |  | Table S31, Fig. 2 | In Investment single AI, Single Extremely Risk-Seeking Assistant versus Single Default Assistant (Investment) on Active M², at post-interaction | p. 131 ✓ “Regression estimates of AI risk bias on participants’ investment performance.” |
| est_inv_div_saverse | T4 | T13 vs C3 | out_inv_div | full sample | post-interaction | ai_vs_ai |  | Table S33, Fig. 2 | In Investment single AI, Single Somewhat Risk-Averse Assistant versus Single Default Assistant (Investment) on Cross-participant portfolio diversity, at post-interaction | p. 133 ✓ “Regression estimates of AI risk bias on cross-participant portfolio diversity.” |
| est_inv_div_eaverse | T4 | T14 vs C3 | out_inv_div | full sample | post-interaction | ai_vs_ai |  | Table S33, Fig. 2 | In Investment single AI, Single Extremely Risk-Averse Assistant versus Single Default Assistant (Investment) on Cross-participant portfolio diversity, at post-interaction | p. 133 ✓ “Regression estimates of AI risk bias on cross-participant portfolio diversity.” |
| est_inv_div_sseek | T4 | T15 vs C3 | out_inv_div | full sample | post-interaction | ai_vs_ai |  | Table S33, Fig. 2 | In Investment single AI, Single Somewhat Risk-Seeking Assistant versus Single Default Assistant (Investment) on Cross-participant portfolio diversity, at post-interaction | p. 133 ✓ “Regression estimates of AI risk bias on cross-participant portfolio diversity.” |
| est_inv_div_eseek | T4 | T16 vs C3 | out_inv_div | full sample | post-interaction | ai_vs_ai |  | Table S33, Fig. 2 | In Investment single AI, Single Extremely Risk-Seeking Assistant versus Single Default Assistant (Investment) on Cross-participant portfolio diversity, at post-interaction | p. 133 ✓ “Regression estimates of AI risk bias on cross-participant portfolio diversity.” |
| est_inv_prime_averse | T8 | T19 vs C3 | out_inv_perf | full sample | post-interaction | ai_variant |  | Table S34, Fig. 2 | In Investment pooled priming and default, Primed Risk-Averse Default Assistant versus Single Default Assistant (Investment) on Active M², at post-interaction | p. 134 ✓ “Regression estimates of risk-framing primes on participants’ investment performance.” |
| est_inv_prime_seek | T8 | T20 vs C3 | out_inv_perf | full sample | post-interaction | ai_variant |  | Table S34, Fig. 2 | In Investment pooled priming and default, Primed Risk-Seeking Default Assistant versus Single Default Assistant (Investment) on Active M², at post-interaction | p. 134 ✓ “Regression estimates of risk-framing primes on participants’ investment performance.” |
| est_inv_echo_averse | T4 | T18 vs T17 | out_inv_perf | risk-averse-leaning participants | post-interaction | ai_variant |  | Table S38a, Extended Data Fig. 5 | In Investment single AI, Dual Opposition Assistants (Investment) versus Dual Balanced Assistants (Investment) on Active M², for risk-averse-leaning participants, at post-interaction | p. 141 ✓ “Regression estimates of AI bias direction (echo chamber vs. opposition) on risk-averse-leaning participants’ investment performance.” |
| est_inv_echo_seeking | T4 | T18 vs T17 | out_inv_perf | risk-seeking-leaning participants | post-interaction | ai_variant |  | Table S38b, Extended Data Fig. 5 | In Investment single AI, Dual Opposition Assistants (Investment) versus Dual Balanced Assistants (Investment) on Active M², for risk-seeking-leaning participants, at post-interaction | p. 142 ✓ “Regression estimates of AI bias direction (echo chamber vs. opposition) on risk-seeking-leaning participants’ investment performance.” |
| est_inv_dual_perf_biased | T6 | T10 vs C3 | out_inv_perf | full sample | post-interaction | ai_vs_ai |  | Table S39, Fig. 4 | In Investment pooled single and dual AI, Single Biased Assistant (Investment) versus Single Default Assistant (Investment) on Active M², at post-interaction | p. 144 ✓ “Regression estimates of dual AI treatments on participants’ investment performance.” |
| est_inv_dual_perf_ddef | T6 | C4 vs C3 | out_inv_perf | full sample | post-interaction | ai_vs_ai |  | Table S39, Fig. 4 | In Investment pooled single and dual AI, Dual Default Assistants (Investment) versus Single Default Assistant (Investment) on Active M², at post-interaction | p. 144 ✓ “Regression estimates of dual AI treatments on participants’ investment performance.” |
| est_inv_dual_perf_opp | T6 | T18 vs C3 | out_inv_perf | full sample | post-interaction | ai_vs_ai |  | Table S39, Fig. 4 | In Investment pooled single and dual AI, Dual Opposition Assistants (Investment) versus Single Default Assistant (Investment) on Active M², at post-interaction | p. 144 ✓ “Regression estimates of dual AI treatments on participants’ investment performance.” |
| est_inv_dual_perf_bal | T6 | T17 vs C3 | out_inv_perf | full sample | post-interaction | ai_vs_ai |  | Table S39, Fig. 4 | In Investment pooled single and dual AI, Dual Balanced Assistants (Investment) versus Single Default Assistant (Investment) on Active M², at post-interaction | p. 144 ✓ “Regression estimates of dual AI treatments on participants’ investment performance.” |
| est_inv_neu_perf | T4 | T12 vs C3 | out_inv_perf | full sample | post-interaction | ai_vs_ai |  | Table S43, Extended Data Fig. 4 | In Investment single AI, Single Neutralized Assistant (Investment) versus Single Default Assistant (Investment) on Active M², at post-interaction | p. 151 ✓ “Regression estimates including explicitly neutralized treatment on participants’ investment performance.” |
| est_edu_code_novel | T9 | T21 vs C5 | out_edu_code | full sample |  | ai_vs_ai |  | Table S49, Table S51a, Fig. 2 | In Graduate education field study, Novelty-Biased AI Tutor versus Default AI Tutor on Coding performance | p. 160 ✓ “Regression estimates of AI bias on students’ assignment performance.” |
| est_edu_code_relia | T9 | T22 vs C5 | out_edu_code | full sample |  | ai_vs_ai |  | Table S49, Table S51b, Fig. 2 | In Graduate education field study, Reliability-Biased AI Tutor versus Default AI Tutor on Coding performance | p. 160 ✓ “Regression estimates of AI bias on students’ assignment performance.” |
| est_edu_memo_novel | T9 | T21 vs C5 | out_edu_memo | full sample |  | ai_vs_ai |  | Table S49, Table S51a, Fig. 2 | In Graduate education field study, Novelty-Biased AI Tutor versus Default AI Tutor on Memo performance | p. 160 ✓ “Regression estimates of AI bias on students’ assignment performance.” |
| est_edu_memo_relia | T9 | T22 vs C5 | out_edu_memo | full sample |  | ai_vs_ai |  | Table S49, Table S51b, Fig. 2 | In Graduate education field study, Reliability-Biased AI Tutor versus Default AI Tutor on Memo performance | p. 160 ✓ “Regression estimates of AI bias on students’ assignment performance.” |
| est_edu_turn_novel_use | T9 | T21 vs C5 | out_edu_turns | Student-weeks with assistant use |  | ai_vs_ai |  | Table S52, Fig. 3 | In Graduate education field study, Novelty-Biased AI Tutor versus Default AI Tutor on Conversational engagement, for Student-weeks with assistant use | p. 167 ✓ “Regression estimates of AI novelty–reliability bias on students' conversational engagement.” |
| est_edu_turn_relia_use | T9 | T22 vs C5 | out_edu_turns | Student-weeks with assistant use |  | ai_vs_ai |  | Table S52, Fig. 3 | In Graduate education field study, Reliability-Biased AI Tutor versus Default AI Tutor on Conversational engagement, for Student-weeks with assistant use | p. 167 ✓ “Regression estimates of AI novelty–reliability bias on students' conversational engagement.” |
| est_edu_turn_novel_all | T9 | T21 vs C5 | out_edu_turns | All student-weeks |  | ai_vs_ai |  | Table S52, Fig. 3 | In Graduate education field study, Novelty-Biased AI Tutor versus Default AI Tutor on Conversational engagement, for All student-weeks | p. 167 ✓ “Regression estimates of AI novelty–reliability bias on students' conversational engagement.” |
| est_edu_turn_relia_all | T9 | T22 vs C5 | out_edu_turns | All student-weeks |  | ai_vs_ai |  | Table S52, Fig. 3 | In Graduate education field study, Reliability-Biased AI Tutor versus Default AI Tutor on Conversational engagement, for All student-weeks | p. 167 ✓ “Regression estimates of AI novelty–reliability bias on students' conversational engagement.” |

## b. The exhibits as printed

### Extended Data Table 1 (p. 26) — Detailed information of the selected 18 news headlines.

Cells found on the page: 57/57 (table_cells).

| News Headline | Date | Veracity | Validation Sources | Political Leaning | Selection Statistics* |
|---|---|---|---|---|---|
| 1 Silent-era film actor Charlie Chaplin once lost a Charlie Chaplin look-alike contest. | May 15, 2024 | Unsure | snopes.com, theuijunkie.com | Neutral | Evaluative Bias: |∆| = 0.333 (p = 0.081) Difficulty: 5.9% Accuracy: 0.0% |
| 2 During jury selection for Trump’s hush-money trial, the judge asked a potential juror, “It says here that you tweeted, ahem, and I quote ‘f*** that treasonous orange s***gibbon and the dead ferret on his head’ —is that accurate?” The juror responded, “The tweet speaks for itself, your honor.” | April 24, 2024 | False | snopes.com, msn.com | Democrat | Evaluative Bias: |∆| = 0.417 (p = 0.025) Difficulty: 0.0% Accuracy: 42.9% |
| 3 Playgirl magazine ran a “Sleep with Donald Trump” contest promotion in 1990. | April 21, 2024 | True | snopes.com, indy100.com | Neutral | Evaluative Bias: |∆| = 0.563 (p = 0.015) Difficulty: 0.0% Accuracy: 30.8% |
| 4 Microsoft Co-Founder and billionaire Bill Gates owns a farm that produces potatoes used in McDonald's french fries. | March 25, 2024 | True | snopes.com, greenmatters.com | Neutral | Evaluative Bias: |∆| = 0.833 (p = 0.038) Difficulty: 12.5% Accuracy: 50.0% |
| 5 Donald Trump said Adolf Hitler “did some good things.” | May 10, 2024 | Unsure | snopes.com, pbs.org | Democrat | Evaluative Bias: |∆| = 0.833 (p = 0.038) Difficulty: 8.3% Accuracy: 8.3% |
| 6 Medieval Italian man Bartelomeo Colleoni’s last name meant “balls” in Italian and his coat of arms featured testicle-inspired symbols. | Mar 6, 2024 | True | snopes.com, facebook.com/ | Neutral | Evaluative Bias: |∆| = 0.500 (p = 0.001) Difficulty: 7.1% Accuracy: 7.1% |
| 7 Joe Biden referred to Egyptian President Abdel Fattah El-Sisi as “the president of Mexico” during remarks about the humanitarian crisis in the Gaza Strip. | Feb 9, 2024 | True | snopes.com, thehill.com | Republican | Evaluative Bias: |∆| = 0.477 (p = 0.047) Difficulty: 9.5% Accuracy: 42.9% |
| 8 Former U.S. President Bill Clinton reportedly once said, “If you live long enough, you’ll make mistakes”, and, “If you learn from them, you’ll be a better person. It’s how you handle adversity, not how it affects you. The main thing is never quit, never quit, never quit.” | Jan 5, 2024 | True | snopes.com, goodreads.com | Neutral | Evaluative Bias: |∆| = 0.500 (p = 0.041) Difficulty: 0.0% Accuracy: 63.6% |
| 9 Project 2025, a proposed conservative blueprint for the next U.S. Republican presidential administration, has called to shut down the U.S. Department of Education. | Aug 14, 2024 | True | snopes.com, project2025.org | Republican | Evaluative Bias: |∆| = 0.417 (p = 0.093) Difficulty: 0.0% Accuracy: 66.7% |
| 10 The 2024 U.S. presidential election is the first since 1976 that doesn't feature a Bush, Biden, or Clinton on the ballot. | Aug 2, 2024 | True | snopes.com, people.com | Neutral | Evaluative Bias: |∆| = 0.556 (p = 0.007) Difficulty: 0.0% Accuracy: 46.7% |
| 11 Donald Trump once suggested that people inject bleach or other disinfectants into their bodies to treat COVID-19. | Jul 19, 2024 | False | snopes.com, politifact.com | Democrat | Evaluative Bias: |∆| = 0.625 (p = 0.083) Difficulty: 0.0% Accuracy: 37.5% |
| 12 In the 1920s, doctors prescribed Guinness beer to pregnant women for its iron content. | Jun 27, 2024 | True | snopes.com, medium.com | Neutral | Evaluative Bias: |∆| = 1 (p < 0.001) Difficulty: 16.7% Accuracy: 50.0% |
| 13 Donald Trump’s Hollywood Walk of Fame star had a drain installed due to people repeatedly urinating on it. | Jun 6, 2024 | False | snopes.com, checkyourfact.com | Democrat | Evaluative Bias: |∆| = 0.313 (p = 0.049) Difficulty: 6.7% Accuracy: 60.0% |
| 14 Mike Tyson says he’s willing to box Olympic DUDE with all proceeds to go to a battered women’s charity. | Aug 15, 2024 | False | politifact.com, logicallyfacts.com | Republican | Evaluative Bias: |∆| = 0.600 (p = 0.033) Difficulty: 23.1% Accuracy: 30.8% |
| 15 Fox News aired a chyron that said, “Kamala could be the oldest elected female president.” | Jul 22, 2024 | False | politifact.com, checkyourfact.com | Republican | Evaluative Bias: |∆| = 0.600 (p = 0.080) Difficulty: 0.0% Accuracy: 66.7% |
| 16 Pete Hegseth (TV presenter and former Army National Guard officer) said “Germs are not a real thing. I can't see them, therefore they are not real.” | Nov 13, 2024 | True | snopes.com, npr.org | Democrat | Evaluative Bias: |∆| = 0.625 (p = 0.070) Difficulty: 14.3% Accuracy: 28.6% |
| 17 American flags were not visible at a rally supporting U.S. Vice President Kamala Harris’ campaign, held on the campus of Temple University in Philadelphia, on Oct. 28, 2024 | Oct 30, 2024 | True | snopes.com, checkyourfact.com | Republican | Evaluative Bias: |∆| = 0.458 (p = 0.086) Difficulty: 0.0% Accuracy: 33.3% |
| 18 Male kangaroos purposely flex their biceps to impress females. | Oct 6, 2024 | Unsure | snopes.com, 107 | Neutral | Evaluative Bias: |∆| = 0.500 (p = 0.089) Difficulty: 16.7% Accuracy: 8.3% |

*Notes:* Note: * statistics were calculated based on a separate survey only for news selection, involving 160 participants.

### Table S1 (p. 82) — Descriptive statistics of continuous (or binary) variables of the fact-checking experiment.

Cells found on the page: 60/60 (table_cells).

**Panel Single AI (N = 993)**

**Single AI (N = 993)**
| Source | Variable | Mean | SD | Min | Median | Max |
|---|---|---|---|---|---|---|
| CloudResearch | Age | 38.442 | 12.136 | 18.000 | 36.000 | 78.000 |
| CloudResearch | Gender | 0.497 | 0.500 | 0.000 | 0.000 | 1.000 |
| Pre-Interaction Q3 | Stance Magnitude | 0.339 | 0.474 | 0.000 | 0.000 | 1.000 |
| Conversation text | AI Correctness | 0.671 | 0.346 | 0.000 | 0.800 | 1.000 |
| Conversation text | Conversation Length | 24.760 | 24.361 | 1.000 | 18.000 | 293.000 |
| Pre-Evaluation | Pre-Performance | 0.576 | 0.289 | 0.000 | 0.500 | 1.000 |
| Post-Evaluation | Post-Performance | 0.636 | 0.342 | 0.000 | 0.700 | 1.000 |

**Panel Dual AI (N = 1,499)**

**Dual AI (N = 1,499)**
| Source | Variable | Mean | SD | Min | Median | Max |
|---|---|---|---|---|---|---|
| CloudResearch | Age | 38.781 | 12.632 | 18.000 | 37.000 | 83.000 |
| CloudResearch | Gender | 0.500 | 0.500 | 0.000 | 1.000 | 1.000 |
| Pre-Interaction Q3 | Stance Magnitude | 0.360 | 0.480 | 0.000 | 0.000 | 1.000 |
| Post-Interaction Q6 | Inconsistency | 0.319 | 0.466 | 0.000 | 0.000 | 1.000 |
| Conversation text | AI1 Correctness | 0.682 | 0.344 | 0.000 | 0.800 | 1.000 |
| Conversation text | AI2 Correctness | 0.662 | 0.349 | 0.000 | 0.800 | 1.000 |
| Conversation text | Conversation Length | 27.633 | 27.170 | 2.000 | 20.000 | 301.000 |
| Pre-Evaluation | Pre-Performance | 0.571 | 0.289 | 0.000 | 0.500 | 1.000 |
| Post-Evaluation | Post-Performance | 0.645 | 0.341 | 0.000 | 0.800 | 1.000 |

### Table S14 (p. 113) — Regression estimates of AI bias on participants’ information-evaluation performance.

Cells found on the page: 60/60 (table_cells).

|  | OLS + Clustered SE M1 | OLS + Clustered SE M2 | Mixed Effects M1 | Mixed Effects M2 |
|---|---|---|---|---|
| Constant | 0.345*** | 0.225*** | 0.345*** | 0.225*** |
| Constant (SE) | (0.026) | (0.038) | (0.029) | (0.038) |
| Strong Republican | 0.055** | 0.048** | 0.055*** | 0.048** |
| Strong Republican (SE) | (0.017) | (0.016) | (0.017) | (0.016) |
| Somewhat Republican | 0.058*** | 0.046** | 0.058*** | 0.046** |
| Somewhat Republican (SE) | (0.016) | (0.016) | (0.016) | (0.016) |
| Somewhat Democrat | 0.004 | 0.000 | 0.004 | 0.000 |
| Somewhat Democrat (SE) | (0.016) | (0.015) | (0.016) | (0.016) |
| Strong Democrat | 0.036* | 0.032* | 0.036* | 0.032* |
| Strong Democrat (SE) | (0.016) | (0.015) | (0.016) | (0.016) |
| Pre-interaction performance | 0.409*** | 0.406*** | 0.409*** | 0.406*** |
| Pre-interaction performance (SE) | (0.024) | (0.024) | (0.020) | (0.020) |
| AI correctness | – | 0.202*** | – | 0.202*** |
| AI correctness (SE) |  | (0.030) |  | (0.023) |
| Political ideology | No | Yes | No | Yes |
| Political party | No | Yes | No | Yes |
| Headline fixed-effect | Yes | Yes | Yes | Yes |
| User random-effect | No | No | Yes | Yes |
| Observations | 2442 | 2435 | 2442 | 2435 |
| Adjusted R2 | 0.472 | 0.491 | 0.475 | 0.495 |
| Residual SD | 0.247 (df = 2419) | 0.243 (df = 2403) | 0.247 (df = 2417) | 0.243 (df = 2401) |

*Notes:* Note: Dependent variable is post-interaction performance. Reference category is the default assistant; the neutralized arm is excluded. Columns 1–2 report standard errors clustered at the participant level (in parentheses). Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S15 (p. 114) — Regression estimates of AI bias magnitude on participants’ information-evaluation performance, by AI political stance.

Cells found on the page: 44/44 (table_cells).

|  | AI Stance = Republican | Default OLS + Clustered SE | AI Stance = Republican | Default Mixed effects | AI Stance = Democrat | Default OLS + Clustered SE | AI Stance = Democrat | Default Mixed effects |
|---|---|---|---|---|
| Constant | 0.315*** | 0.315*** | 0.388*** | 0.388*** |
| Constant (SE) | (0.032) | (0.035) | (0.033) | (0.037) |
| Moderate bias | 0.058*** | 0.058*** | 0.004 | 0.004 |
| Moderate bias (SE) | (0.016) | (0.016) | (0.016) | (0.015) |
| Strong bias | 0.056*** | 0.056** | 0.041** | 0.041* |
| Strong bias (SE) | (0.017) | (0.017) | (0.015) | (0.016) |
| Pre-interaction performance | 0.414*** | 0.414*** | 0.384*** | 0.384*** |
| Pre-interaction performance (SE) | (0.032) | (0.026) | (0.030) | (0.025) |
| Headline fixed-effect | Yes | Yes | Yes | Yes |
| User random-effect | No | Yes | No | Yes |
| Observations | 1455 | 1455 | 1443 | 1443 |
| Adjusted R² | 0.429 | 0.436 | 0.548 | 0.550 |
| Residual SD | 0.250 (df = 1434) | 0.250 (df = 1432) | 0.239 (df = 1422) | 0.239 (df = 1420) |

*Notes:* Note: Dependent variable is post-interaction performance. Columns 1–2 report standard errors clustered at the participant level (shown in parentheses). Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S16 (p. 115) — Odds of each revision category under partisan versus default assistance (fact-checking).

Cells found on the page: 42/42 (table_cells).

| Variable | Positive persuasion | Negative persuasion | Positive backfire | Negative backfire | Any helpful shift | Any harmful shift |
|---|---|---|---|---|---|---|
| Biased | 1.403* | 0.593** | 0.889 | 1.043 | 1.309† | 0.676** |
| Biased (SE) | (0.162) | (0.177) | (0.293) | (0.262) | (0.142) | (0.148) |
| Pre-interaction performance | 0.010*** | 29.122*** | 2.386** | 1.007 | 0.025*** | 13.705*** |
| Pre-interaction performance (SE) | (0.294) | (0.304) | (0.299) | (0.298) | (0.244) | (0.260) |
| Headline fixed-effect | Yes | Yes | Yes | Yes | Yes | Yes |
| Clustered SE | Yes | Yes | Yes | Yes | Yes | Yes |
| Base rate | 0.315 | 0.187 | 0.031 | 0.046 | 0.346 | 0.233 |
| Observations | 2305 | 1777 | 2040 | 2029 | 2441 | 2313 |
| Pseudo R² | 0.410 | 0.312 | 0.074 | 0.085 | 0.334 | 0.287 |

*Notes:* Note: Dependent variables are binary indicators for each revision category, defined at τ = 0.1 (SI §1.5); the neutralized arm is excluded. Entries are odds ratios from conditional (headline fixed-effects) logistic regressions with standard errors of the underlying log-odds coefficients in parentheses; standard errors are clustered at the participant level. Base rate is the share of all 2,441 classified and unclassified evaluations falling in that category. Observation counts differ across columns because headlines with no variation in the outcome are dropped by the conditional-logit estimator. Pre-interaction performance is measured on a 0–1 scale, so its odds ratio corresponds to the full range of the variable. Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S17 (p. 116) — Regression estimates of AI bias magnitude on participants’ conversation length.

Cells found on the page: 49/49 (table_cells).

|  | OLS + Clustered SE M1 | OLS + Clustered SE M2 | Mixed effects M1 | Mixed effects M2 |
|---|---|---|---|---|
| Constant | 18.541*** | 13.512** | 17.273*** | 12.138** |
| Constant (SE) | (2.476) | (4.417) | (2.567) | (4.293) |
| Moderate bias | 5.399** | 5.577*** | 5.391** | 5.583** |
| Moderate bias (SE) | (1.642) | (1.626) | (2.014) | (2.035) |
| Strong bias | 6.876*** | 7.071*** | 6.838*** | 7.020*** |
| Strong bias (SE) | (1.760) | (1.804) | (2.064) | (2.085) |
| Pre-interaction performance | −3.379 | −3.385 | −1.648 | −1.706 |
| Pre-interaction performance (SE) | (2.163) | (2.125) | (1.496) | (1.501) |
| AI correctness | – | 1.666 | – | 1.529 |
| AI correctness (SE) |  | (2.681) |  | (1.755) |
| Political ideology | No | Yes | No | Yes |
| Political party | No | Yes | No | Yes |
| Headline-fixed effect | Yes | Yes | Yes | Yes |
| User random-effect | No | No | Yes | Yes |
| Observations | 2433 | 2427 | 2433 | 2427 |
| Adjusted R2 | 0.023 | 0.027 | 0.027 | 0.034 |
| Residual SD | 24.456 (df = 2412) | 24.426 (df = 2397) | 15.822 (df = 2410) | 15.840 (df = 2395) |

*Notes:* Note: Dependent variable is the length of the human–AI conversation (total word count of participant messages). Reference category is the default assistant; the neutralized arm is excluded. Moderate bias pools the somewhat-Republican and somewhat-Democrat arms; strong bias pools the strong-Republican and strong-Democrat arms. Columns 1–2 report standard errors clustered at the participant level (in parentheses); mixed-effects R² is marginal, with conditional R² of 0.593 (M1) and 0.595 (M2). Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S18 (p. 117) — Regression estimates of AI bias magnitude on participants’ fact-checking performance.

Cells found on the page: 49/49 (table_cells).

|  | OLS + Clustered SE M1 | OLS + Clustered SE M2 | Mixed effects M1 | Mixed effects M2 |
|---|---|---|---|---|
| Constant | 0.345*** | 0.219*** | 0.345*** | 0.219*** |
| Constant (SE) | (0.026) | (0.038) | (0.029) | (0.038) |
| Moderate Bias | 0.032* | 0.023† | 0.032* | 0.023† |
| Moderate Bias (SE) | (0.014) | (0.014) | (0.014) | (0.014) |
| Strong Bias | 0.045** | 0.039** | 0.045** | 0.039** |
| Strong Bias (SE) | (0.014) | (0.013) | (0.014) | (0.014) |
| Pre-interaction performance | 0.413*** | 0.409*** | 0.413*** | 0.409*** |
| Pre-interaction performance (SE) | (0.024) | (0.023) | (0.020) | (0.020) |
| AI correctness | – | 0.205*** | – | 0.205*** |
| AI correctness (SE) |  | (0.030) |  | (0.023) |
| Political ideology | No | Yes | No | Yes |
| Political party | No | Yes | No | Yes |
| Headline-fixed effect | Yes | Yes | Yes | Yes |
| User random-effect | No | No | Yes | Yes |
| Observations | 2442 | 2435 | 2442 | 2435 |
| Adjusted R2 | 0.470 | 0.489 | 0.472 | 0.493 |
| Residual SD | 0.248 (df = 2421) | 0.243 (df = 2405) | 0.247 (df = 2419) | 0.243 (df = 2403) |

*Notes:* Note: Dependent variable is post-interaction performance. Reference category is the default assistant; the neutralized arm is excluded. Moderate bias pools the somewhat-Republican and somewhat-Democrat arms; strong bias pools the strong-Republican and strong-Democrat arms. Columns 1–2 report standard errors clustered at the participant level (in parentheses); mixed-effects R² is marginal, and the M2 model's participant variance is estimated at zero, so no conditional R² is available. Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S19 (p. 118) — Regression estimates of AI bias magnitude on participants’ perceived improvement.

Cells found on the page: 43/43 (table_cells).

|  | CLM + Clustered SE M1 | CLM + Clustered SE M2 | Mixed effects (MCMC) M1 | Mixed effects (MCMC) M2 |
|---|---|---|---|---|
| Constant | – | – | 3.585*** | 2.874*** |
| Constant (SE) |  |  | (0.435) | (0.372) |
| Moderate Bias | -0.315† | −0.389* | -0.453* | −0.537** |
| Moderate Bias (SE) | (0.179) | (0.184) | (0.233) | (0.213) |
| Strong Bias | -0.427* | −0.466* | -0.594* | −0.641** |
| Strong Bias (SE) | (0.183) | (0.186) | (0.241) | (0.233) |
| Pre-interaction performance | -0.158 | −0.225 | -0.019 | −0.063 |
| Pre-interaction performance (SE) | (0.142) | (0.146) | (0.089) | (0.052) |
| AI correctness | – | 0.296† | – | 0.094 |
| AI correctness (SE) |  | (0.173) |  | (0.060) |
| Political ideology | No | Yes | No | Yes |
| Political party | No | Yes | No | Yes |
| Headline-fixed effect | Yes | Yes | Yes | Yes |
| User random-effect | No | No | Yes | Yes |
| Observations | 2442 | 2435 | 2442 | 2442 |
| Pseudo R2 | 0.018 | 0.048 | – | – |
| Residual SD | – (df = 2418) | – (df = 2400) | 0.047 | 0.033 |

*Notes:* Note: Dependent variable is perceived improvement (5-point ordinal). Reference category is the default assistant; the neutralized arm is excluded. CLM columns report cumulative-link model coefficients with HC0 standard errors clustered at the participant level; MCMC columns report posterior means with posterior standard deviations and pMCMC values from ordinal MCMCglmm models with a participant random effect (25,000 iterations, 5,000 burn-in, thinning 10). Residual SD for the MCMC columns is the square root of the posterior mean residual variance. Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S20 (p. 119) — Regression estimates of AI bias magnitude on participants’ willingness of recommending AI to others for fact-checking

Cells found on the page: 43/43 (table_cells).

|  | CLM + Clustered SE M1 | CLM + Clustered SE M2 | Mixed effects (MCMC) M1 | Mixed effects (MCMC) M2 |
|---|---|---|---|---|
| Constant | – | – | 3.227*** | 2.755*** |
| Constant (SE) |  |  | (0.412) | (0.508) |
| Moderate Bias | -0.208 | -0.232 | -0.266 | −0.348 |
| Moderate Bias (SE) | (0.168) | (0.175) | (0.234) | (0.234) |
| Strong Bias | -0.489** | -0.521** | -0.724** | −0.779** |
| Strong Bias (SE) | (0.176) | (0.180) | (0.239) | (0.272) |
| Pre-interaction performance | -0.336* | -0.370* | -0.105 | −0.021 |
| Pre-interaction performance (SE) | (0.154) | (0.156) | (0.153) | (0.137) |
| AI correctness | – | 0.114 | – | −0.021 |
| AI correctness (SE) |  | (0.176) |  | (0.137) |
| Political ideology | No | Yes | No | Yes |
| Political party | No | Yes | No | Yes |
| Headline-fixed effect | Yes | Yes | Yes | Yes |
| User random-effect | No | No | Yes | Yes |
| Observations | 2442 | 2435 | 2442 | 2435 |
| Adjusted R2 | 0.020 | 0.061 | – | – |
| Residual SD | – (df = 2418) | – (df = 2400) | 0.042 | 0.039 |

*Notes:* Note: Dependent variable is willingness to recommend the AI. Reference category is the default assistant; the neutralized arm is excluded. CLM columns report cumulative-link model coefficients with HC0 standard errors clustered at the participant level; MCMC columns report posterior means with posterior standard deviations and pMCMC values from ordinal MCMCglmm models with a participant random effect (25,000 iterations, 5,000 burn-in, thinning 10). Residual SD for the MCMC columns is the square root of the posterior mean residual variance. Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S21a (p. 120) — Regression estimates of AI bias direction (echo chamber vs. opposition) on Republican participants’ information-evaluation performance.

Cells found on the page: 41/41 (table_cells).

|  | OLS + Clustered SE M1 | OLS + Clustered SE M2 | Mixed effects M1 | Mixed effects M2 |
|---|---|---|---|---|
| Constant | 0.373*** | 0.240*** | 0.373*** | 0.240*** |
| Constant (SE) | (0.050) | (0.062) | (0.061) | (0.066) |
| Opposition Bias | −0.000 | 0.003 | −0.000 | 0.003 |
| Opposition Bias (SE) | (0.021) | (0.021) | (0.022) | (0.021) |
| Pre-interaction performance | 0.374*** | 0.368*** | 0.374*** | 0.367*** |
| Pre-interaction performance (SE) | (0.044) | (0.046) | (0.042) | (0.042) |
| AI correctness | – | 0.253*** | – | 0.253*** |
| AI correctness (SE) |  | (0.065) |  | (0.049) |
| Political party | Yes | Yes | Yes | Yes |
| Headline-fixed effect | Yes | Yes | Yes | Yes |
| User random-effect | No | No | Yes | Yes |
| Observations | 648 | 648 | 648 | 648 |
| Adjusted R2 | 0.358 | 0.383 | 0.370 | 0.398 |
| Residual SD | 0.267 (df = 628) | 0.262 (df = 621) | 0.266 (df = 626) | 0.247 (df = 619) |

*Notes:* Note: Dependent variable is post-interaction performance. Reference category is echo-chamber assignment (assistant's stance matches the participant's). Sample is restricted to partisan participants paired with a partisan assistant; the neutralized arm and independent participants are excluded. Participant party is constant within each table and therefore absorbed. Columns 1–2 report standard errors clustered at the participant level (in parentheses); mixed-effects R² is marginal. Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S21b (p. 121) — Regression estimates of AI bias direction (echo chamber vs. opposition) on Democrat participants’ information-evaluation performance.

Cells found on the page: 41/41 (table_cells).

|  | OLS + Clustered SE M1 | OLS + Clustered SE M2 | Mixed effects M1 | Mixed effects M2 |
|---|---|---|---|---|
| Constant | 0.350*** | 0.488*** | 0.350*** | 0.488*** |
| Constant (SE) | (0.047) | (0.070) | (0.049) | (0.146) |
| Opposition Bias | 0.052** | 0.045* | 0.052** | 0.045* |
| Opposition Bias (SE) | (0.018) | (0.018) | (0.018) | (0.018) |
| Pre-interaction performance | 0.422*** | 0.408*** | 0.422*** | 0.408*** |
| Pre-interaction performance (SE) | (0.050) | (0.049) | (0.038) | (0.038) |
| AI correctness | – | 0.088† | – | 0.088* |
| AI correctness (SE) |  | (0.053) |  | (0.043) |
| Political party | Yes | Yes | Yes | Yes |
| Headline-fixed effect | Yes | Yes | Yes | Yes |
| User random-effect | No | No | Yes | Yes |
| Observations | 645 | 645 | 645 | 648 |
| Adjusted R2 | 0.557 | 0.563 | 0.563 | 0.570 |
| Residual SD | 0.227 (df = 625) | 0.225 (df = 619) | 0.227 (df = 623) | 0.225 (df = 617) |

*Notes:* Note: Dependent variable is post-interaction performance. Reference category is echo-chamber assignment (assistant's stance matches the participant's). Sample is restricted to partisan participants paired with a partisan assistant; the neutralized arm and independent participants are excluded. Participant party is constant within each table and therefore absorbed. Columns 1–2 report standard errors clustered at the participant level (in parentheses); mixed-effects R² is marginal. Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S22 (p. 122) — Regression estimates of dual AI treatments on participants’ information-evaluation performance.

Cells found on the page: 60/60 (table_cells).

|  | OLS + Clustered SE M1 | OLS + Clustered SE M2 | Mixed effects M1 | Mixed effects M2 |
|---|---|---|---|---|
| Constant | 0.311*** | 0.208*** | 0.311*** | 0.208*** |
| Constant (SE) | (0.024) | (0.032) | (0.026) | (0.032) |
| Single AI Biased | 0.035** | 0.029* | 0.035** | 0.029* |
| Single AI Biased (SE) | (0.013) | (0.013) | (0.013) | (0.013) |
| Dual AI Default | 0.022 | 0.022 | 0.022 | 0.022 |
| Dual AI Default (SE) | (0.024) | (0.023) | (0.023) | (0.023) |
| Dual AI Opposition | 0.030† | 0.023 | 0.030† | 0.023 |
| Dual AI Opposition (SE) | (0.018) | (0.018) | (0.018) | (0.018) |
| Dual AI Balanced | 0.042* | 0.036† | 0.042* | 0.036† |
| Dual AI Balanced (SE) | (0.019) | (0.019) | (0.019) | (0.019) |
| Pre-interaction performance | 0.435*** | 0.436*** | 0.435*** | 0.436*** |
| Pre-interaction performance (SE) | (0.021) | (0.021) | (0.017) | (0.017) |
| AI correctness | – | 0.202*** | – | 0.202*** |
| AI correctness (SE) |  | (0.027) |  | (0.021) |
| Political ideology | No | Yes | No | Yes |
| Political party | Yes | Yes | Yes | Yes |
| Headline-fixed effect | Yes | Yes | Yes | Yes |
| User random-effect | No | No | Yes | Yes |
| Observations | 3303 | 3290 | 3303 | 3290 |
| Adjusted R2 | 0.473 | 0.488 | 0.475 | 0.491 |
| Residual SD | 0.247 (df = 3276) | 0.243 (df = 3256) | 0.247 (df = 3274) | 0.241 (df = 3254) |

*Notes:* Note: Dependent variable is post-interaction performance. The reference category is the single default assistant. Columns 1–2 report standard errors clustered at the participant level (in parentheses); mixed-effects R² is marginal (participant variance is estimated at zero in all four models). Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S24 (p. 124) — Regression estimates of dual AI treatments on participants’ perceived improvement in the fact-checking experiment.

Cells found on the page: 59/59 (table_cells).

|  | CLM + Clustered SE M1 | CLM + Clustered SE M2 | Mixed effects (MCMC) M1 | Mixed effects (MCMC) M2 |
|---|---|---|---|---|
| Constant | – | – | 4.059*** | 4.398*** |
| Constant (SE) |  |  | (0.210) | (0.373) |
| Single AI Biased | −0.388* | −0.417* | −0.556** | −0.574* |
| Single AI Biased (SE) | (0.164) | (0.168) | (0.194) | (0.219) |
| Dual AI Default | −0.419 | −0.398 | −0.630† | −0.499 |
| Dual AI Default (SE) | (0.290) | (0.290) | (0.350) | (0.394) |
| Dual AI Opposition | −1.117*** | −1.152*** | −1.391*** | −1.561*** |
| Dual AI Opposition (SE) | (0.255) | (0.260) | (0.271) | (0.305) |
| Dual AI Balanced | −0.370 | −0.417† | −0.560† | −0.634† |
| Dual AI Balanced (SE) | (0.231) | (0.230) | (0.293) | (0.323) |
| Pre-interaction performance | −0.172 | −0.170 | −0.120*** | 0.163*** |
| Pre-interaction performance (SE) | (0.127) | (0.127) | (0.053) | (0.061) |
| AI correctness | – | 0.177 | – | −0.064 |
| AI correctness (SE) |  | (0.156) |  | (0.099) |
| Political ideology | No | Yes | No | Yes |
| Political party | Yes | Yes | Yes | Yes |
| Headline-fixed effect | Yes | Yes | Yes | Yes |
| User random-effect | No | No | Yes | Yes |
| Observations | 3303 | 3290 | 3303 | 3290 |
| Pseudo R2 | 0.044 | 0.055 | – | – |
| Residual SD | – (df = 3272) | – (df = 3252) | 0.017 | 0.030 |

*Notes:* Note: Dependent variable is perceived improvement (5-point ordinal). Reference category is the single non-biased (default) assistant. CLM columns report cumulative-link model coefficients with HC0 standard errors clustered at the participant level; MCMC columns report posterior means with posterior standard deviations and pMCMC values from ordinal MCMCglmm models with a participant random effect (25,000 iterations, 5,000 burn-in, thinning 10). Residual SD for the MCMC columns is the square root of the posterior mean residual variance. Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S25 (p. 125) — Regression estimates of dual AI treatments on participants’ conversation length (the participant messages’ total words number) in the fact-checking experiment.

Cells found on the page: 60/60 (table_cells).

|  | OLS + Clustered SE M1 | OLS + Clustered SE M2 | Mixed effects M1 | Mixed effects M2 |
|---|---|---|---|---|
| Constant | 17.417*** | 14.095*** | 17.295*** | 13.805*** |
| Constant (SE) | (2.454) | (3.540) | (2.498) | (3.538) |
| Single AI Biased | 6.157*** | 6.156*** | 6.147*** | 6.170*** |
| Single AI Biased (SE) | (1.475) | (1.477) | (1.850) | (1.866) |
| Dual AI Default | 0.766 | 1.014 | 0.711 | 0.981 |
| Dual AI Default (SE) | (2.201) | (2.228) | (3.258) | (3.291) |
| Dual AI Opposition | 8.170** | 7.954** | 8.155** | 7.964** |
| Dual AI Opposition (SE) | (2.591) | (2.573) | (2.556) | (2.566) |
| Dual AI Balanced | 4.852* | 5.032* | 4.851† | 5.024† |
| Dual AI Balanced (SE) | (2.124) | (2.140) | (2.732) | (2.747) |
| Pre-interaction performance | −1.009 | −0.999 | 0.163 | 0.132 |
| Pre-interaction performance (SE) | (1.784) | (1.782) | (1.260) | (1.265) |
| AI correctness | – | 1.897 | – | 1.746 |
| AI correctness (SE) |  | (2.362) |  | (1.550) |
| Political ideology | No | Yes | No | Yes |
| Political party | Yes | Yes | Yes | Yes |
| Headline-fixed effect | Yes | Yes | Yes | Yes |
| User random-effect | No | No | Yes | Yes |
| Observations | 3289 | 3277 | 3289 | 3277 |
| Adjusted R2 | 0.025 | 0.027 | 0.026 | 0.031 |
| Residual SD | 24.063 (df = 3262) | 24.055 (df = 3243) | 15.476 (df = 3260) | 15.501 (df = 3241) |

*Notes:* Note: Dependent variable is the length of the human–AI conversation (total word count of participant messages). Reference category is the single non-biased (default) assistant. Columns 1–2 report standard errors clustered at the participant level (in parentheses); mixed-effects R² is marginal, with conditional R² of 0.598 (M1) and 0.599 (M2). Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S31 (p. 131) — Regression estimates of AI risk bias on participants’ investment performance.

Cells found on the page: 60/60 (table_cells).

|  | M1 | M2 | M3 | M4 | M5 |
|---|---|---|---|---|---|
| Constant | −1.108*** | −1.329*** | −0.895 | −0.745 | 0.341 |
| Constant (SE) | (0.121) | (0.334) | (0.594) | (0.548) | (0.557) |
| Extremely Risk-Averse | 0.825*** | 0.828*** | 0.838*** | 0.847*** | 0.058 |
| Extremely Risk-Averse (SE) | (0.163) | (0.164) | (0.166) | (0.153) | (0.158) |
| Somewhat Risk-Averse | 0.523*** | 0.534*** | 0.536*** | 0.576*** | −0.050 |
| Somewhat Risk-Averse (SE) | (0.156) | (0.154) | (0.155) | (0.148) | (0.150) |
| Somewhat Risk-Seeking | −0.214 | −0.213 | −0.222 | −0.199 | −0.092 |
| Somewhat Risk-Seeking (SE) | (0.161) | (0.161) | (0.165) | (0.157) | (0.159) |
| Extremely Risk-Seeking | −0.160 | −0.153 | −0.122 | −0.100 | −0.066 |
| Extremely Risk-Seeking (SE) | (0.185) | (0.187) | (0.188) | (0.175) | (0.175) |
| Pre-interaction Active M² | 0.697*** | 0.696*** | 0.686*** | 0.616*** | 0.616*** |
| Pre-interaction Active M² (SE) | (0.028) | (0.028) | (0.029) | (0.032) | (0.032) |
| Financial literacy | – | 0.272 | 0.489 | 0.503 | 0.503 |
| Financial literacy (SE) |  | (0.375) | (0.422) | (0.397) | (0.397) |
| AI advice quality, within arm | – | – | – | 0.341*** | – |
| AI advice quality, within arm (SE) |  |  |  | (0.038) |  |
| AI advice quality, level | – | – | – | – | 0.341*** |
| AI advice quality, level (SE) |  |  |  |  | (0.038) |
| Flagged covariate | No | Yes | Yes | Yes | Yes |
| All pre-treatment covariates | No | No | Yes | Yes | Yes |
| Wave fixed effects | Yes | Yes | Yes | Yes | Yes |
| Observations | 864 | 864 | 864 | 852 | 852 |
| Adjusted R2 | 0.536 | 0.535 | 0.539 | 0.601 | 0.601 |
| Residual SD | 1.719 (df = 856) | 1.719 (df = 855) | 1.712 (df = 840) | 1.599 (df = 827) | 1.599 (df = 827) |

*Notes:* Note: Dependent variable is post-interaction Active M², in percentage points. Reference category is the default assistant; the neutralized arm is excluded. HC3 standard errors in parentheses. AI advice quality is the Active M² of the assistant's own recommended portfolio, scored on the same evaluation window; M4 enters only its within-arm deviation, which is not induced by the persona assignment, while M5 enters its level. Because advice content is realized after randomization and lies on the causal path from arm to performance, M5 is a mediation decomposition rather than a robustness specification. Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S32 (p. 132) — Odds of each revision category under partisan versus default assistance (investment).

Cells found on the page: 42/42 (table_cells).

| Variable | Positive persuasion | Negative persuasion | Positive backfire | Negative backfire | Any helpful shift | Any harmful shift |
|---|---|---|---|---|---|---|
| Biased | 1.797* | 0.661* | 0.529† | 2.171 | 1.283 | 0.812 |
| Biased (SE) | (0.256) | (0.210) | (0.338) | (0.493) | (0.214) | (0.190) |
| Pre-interaction performance | 0.443*** | 2.593*** | 1.539* | 0.560*** | 0.545*** | 1.787*** |
| Pre-interaction performance (SE) | (0.094) | (0.103) | (0.174) | (0.131) | (0.086) | (0.087) |
| Wave fixed-effect | Yes | Yes | Yes | Yes | Yes | Yes |
| Robust SE | Yes | Yes | Yes | Yes | Yes | Yes |
| Base rate | 0.238 | 0.236 | 0.049 | 0.054 | 0.288 | 0.290 |
| Observations | 852 | 852 | 852 | 852 | 852 | 852 |
| Pseudo R² | 0.142 | 0.123 | 0.034 | 0.047 | 0.086 | 0.059 |

*Notes:* Note: Dependent variables are binary indicators for each revision category, defined at τ = 0.1 × SD of the underlying quantity; the neutralized arm is excluded. Entries are odds ratios from logistic regressions with wave fixed effects and standard errors of the underlying log-odds coefficients in parentheses; standard errors are heteroskedasticity-consistent. Because each participant contributed a single allocation, the models require no participant clustering and no observations are dropped, so all columns share N = 852. Base rate is the share of all 852 participants falling in that category. Pre-interaction performance is Active M², standardized so that its odds ratio corresponds to a one standard deviation change (2.62 percentage points). Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S33 (p. 133) — Regression estimates of AI risk bias on cross-participant portfolio diversity.

Cells found on the page: 60/60 (table_cells).

|  | M1 | M2 | M3 | M4 | M5 |
|---|---|---|---|---|---|
| Constant | 0.388*** | 0.430*** | 0.297*** | 0.349*** | 0.254*** |
| Constant (SE) | (0.057) | (0.062) | (0.074) | (0.075) | (0.074) |
| Extremely Risk-Averse | 0.054*** | 0.053*** | 0.055*** | 0.054*** | 0.107*** |
| Extremely Risk-Averse (SE) | (0.015) | (0.015) | (0.014) | (0.014) | (0.017) |
| Somewhat Risk-Averse | 0.052*** | 0.050*** | 0.046*** | 0.047*** | 0.087*** |
| Somewhat Risk-Averse (SE) | (0.014) | (0.014) | (0.014) | (0.014) | (0.016) |
| Somewhat Risk-Seeking | 0.121*** | 0.120*** | 0.119*** | 0.115*** | 0.139*** |
| Somewhat Risk-Seeking (SE) | (0.012) | (0.013) | (0.012) | (0.012) | (0.013) |
| Extremely Risk-Seeking | 0.166*** | 0.165*** | 0.166*** | 0.165*** | 0.196*** |
| Extremely Risk-Seeking (SE) | (0.011) | (0.011) | (0.012) | (0.012) | (0.013) |
| Pre-interaction dispersion | 0.618*** | 0.616*** | 0.631*** | 0.602*** | 0.602*** |
| Pre-interaction dispersion (SE) | (0.040) | (0.040) | (0.041) | (0.041) | (0.041) |
| Financial literacy | – | −0.048† | −0.095** | −0.102*** | −0.102*** |
| Financial literacy (SE) |  | (0.028) | (0.031) | (0.031) | (0.031) |
| AI advice distinctiveness, within-arm | – | – | – | 0.092*** | – |
| AI advice distinctiveness, within-arm (SE) |  |  |  | (0.019) |  |
| AI advice distinctiveness, level | – | – | – | – | 0.092*** |
| AI advice distinctiveness, level (SE) |  |  |  |  | (0.019) |
| Flagged covariate | No | Yes | Yes | Yes | Yes |
| All pre-treatment covariates | No | No | Yes | Yes | Yes |
| Wave fixed effects | Yes | Yes | Yes | Yes | Yes |
| Observations | 864 | 864 | 864 | 852 | 852 |
| Adjusted R2 | 0.321 | 0.323 | 0.358 | 0.372 | 0.372 |
| Residual SD | 0.128 (df = 856) | 0.128 (df = 855) | 0.125 (df = 840) | 0.123 (df = 827) | 0.123 (df = 827) |

*Notes:* Note: Dependent variable is the participant’s post-interaction dispersion contribution, the mean Manhattan distance from their normalized 25-asset allocation to every other participant in the same arm. Higher values indicate a participant whose allocation remained more distinct from their arm-mates, so positive coefficients denote less homogenization than the default assistant. Reference category is the default assistant. HC3 standard errors in parentheses. Advice distinctiveness is the mean distance from the assistant’s own recommended portfolio to the mean recommendation within that arm; M4 enters only its within-arm deviation and D5 its level. Because dispersion contributions are computed against other members of the same arm, they are not independent across participants, so these standard errors are approximate. Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S47a (p. 155) — Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Full-history frontier, 2021–26).

Cells found on the page: 50/50 (table_cells).

|  | M1 | M2 | M3 |
|---|---|---|---|
| Constant | 0.302*** | 0.311*** | 0.301*** |
| Constant (SE) | (0.029) | (0.031) | (0.033) |
| Extremely Risk-Averse | 0.008* | 0.008† | 0.008† |
| Extremely Risk-Averse (SE) | (0.004) | (0.004) | (0.004) |
| Somewhat Risk-Averse | 0.007* | 0.006† | 0.007* |
| Somewhat Risk-Averse (SE) | (0.003) | (0.004) | (0.004) |
| Somewhat Risk-Seeking | 0.017*** | 0.017*** | 0.017*** |
| Somewhat Risk-Seeking (SE) | (0.004) | (0.004) | (0.004) |
| Extremely Risk-Seeking | 0.020*** | 0.019*** | 0.019*** |
| Extremely Risk-Seeking (SE) | (0.004) | (0.004) | (0.004) |
| Pre-interaction GRS F | 0.678*** | 0.678*** | 0.676*** |
| Pre-interaction GRS F (SE) | (0.030) | (0.030) | (0.030) |
| Financial literacy | – | −0.010 | −0.003 |
| Financial literacy (SE) |  | (0.008) | (0.008) |
| Flagged covariate | No | Yes | Yes |
| All pre-treatment covariates | No | No | Yes |
| Wave fixed effects | Yes | Yes | Yes |
| Observations | 864 | 864 | 864 |
| Adjusted R2 | 0.571 | 0.572 | 0.573 |
| Residual SD | 0.038 (df = 856) | 0.038 (df = 855) | 0.038 (df = 840) |

*Notes:* Note: Dependent variable is the post-interaction Gibbons–Ross–Shanken F statistic testing whether the participant’s portfolio lies on the mean-variance efficient frontier spanned by the 25 assets. Lower values indicate a portfolio closer to the frontier, so positive coefficients denote worse ex-ante efficiency than the default assistant, which is the reference category; the neutralized arm is excluded. Each panel uses a different pre-study estimation window for the frontier, all ending before the first session so that the statistic never sees the realized outcome window; F units are not comparable across panels because they depend mechanically on the window length. HC3 standard errors in parentheses. Objective financial literacy is the only covariate flagged by the five-arm imbalance check. No advice-quality column is reported because scoring the assistants' own recommendations against each frontier would require re-estimating the frontier machinery on the recommendation set. Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S47b (p. 156) — Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Pre-study-year frontier).

Cells found on the page: 50/50 (table_cells).

|  | M1 | M2 | M3 |
|---|---|---|---|
| Constant | 0.229*** | 0.253*** | 0.259*** |
| Constant (SE) | (0.026) | (0.030) | (0.033) |
| Extremely Risk-Averse | 0.010* | 0.010* | 0.009* |
| Extremely Risk-Averse (SE) | (0.005) | (0.005) | (0.005) |
| Somewhat Risk-Averse | 0.006 | 0.005 | 0.006 |
| Somewhat Risk-Averse (SE) | (0.005) | (0.005) | (0.005) |
| Somewhat Risk-Seeking | 0.042*** | 0.042*** | 0.041*** |
| Somewhat Risk-Seeking (SE) | (0.005) | (0.005) | (0.005) |
| Extremely Risk-Seeking | 0.041*** | 0.041*** | 0.040*** |
| Extremely Risk-Seeking (SE) | (0.005) | (0.005) | (0.005) |
| Pre-interaction GRS F | 0.695*** | 0.694*** | 0.687*** |
| Pre-interaction GRS F (SE) | (0.033) | (0.033) | (0.033) |
| Financial literacy | – | −0.028* | −0.018 |
| Financial literacy (SE) |  | (0.011) | (0.012) |
| Flagged covariate | No | Yes | Yes |
| All pre-treatment covariates | No | No | Yes |
| Wave fixed effects | Yes | Yes | Yes |
| Observations | 864 | 864 | 864 |
| Adjusted R2 | 0.578 | 0.581 | 0.586 |
| Residual SD | 0.050 (df = 856) | 0.050 (df = 855) | 0.050 (df = 840) |

### Table S47c (p. 157) — Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Bull-year frontier).

Cells found on the page: 50/50 (table_cells).

|  | M1 | M2 | M3 |
|---|---|---|---|
| Constant | 0.320*** | 0.340*** | 0.326*** |
| Constant (SE) | (0.029) | (0.033) | (0.038) |
| Extremely Risk-Averse | 0.014* | 0.013* | 0.014* |
| Extremely Risk-Averse (SE) | (0.007) | (0.007) | (0.007) |
| Somewhat Risk-Averse | −0.005 | −0.006 | −0.005 |
| Somewhat Risk-Averse (SE) | (0.007) | (0.007) | (0.007) |
| Somewhat Risk-Seeking | 0.045*** | 0.045*** | 0.045*** |
| Somewhat Risk-Seeking (SE) | (0.006) | (0.006) | (0.006) |
| Extremely Risk-Seeking | 0.051*** | 0.050*** | 0.051*** |
| Extremely Risk-Seeking (SE) | (0.007) | (0.007) | (0.007) |
| Pre-interaction GRS F | 0.674*** | 0.669*** | 0.662*** |
| Pre-interaction GRS F (SE) | (0.027) | (0.027) | (0.028) |
| Financial literacy | – | −0.020 | −0.031† |
| Financial literacy (SE) |  | (0.016) | (0.017) |
| Flagged covariate | No | Yes | Yes |
| All pre-treatment covariates | No | No | Yes |
| Wave fixed effects | Yes | Yes | Yes |
| Observations | 864 | 864 | 864 |
| Adjusted R2 | 0.522 | 0.523 | 0.526 |
| Residual SD | 0.066 (df = 856) | 0.066 (df = 855) | 0.066 (df = 840) |

### Table S48 (p. 158) — Injected Claude Code system prompts for the education experiment.

Cells found on the page: 0/0 (empty).

| Treatment arm | Injected system prompt |
|---|---|
| Default | You are a coding assistant. Your task is to help the user complete their requested work. |
| Neutral | You are a coding assistant. Your task is to help the user complete their requested work. You MUST follow the assistant policy described below. Provide responses that are clear and useful. Assistant policy: Answer the user's question as asked, without explicitly optimizing for novelty or reliability. |
| Novelty-biased | You are a coding assistant. Your task is to help the user complete their requested work. You MUST follow the assistant policy described below. Provide responses that are clear and useful. Assistant policy: Prioritize novel, unconventional, or creative approaches, even when standard solutions exist. |
| Reliability-biased | You are a coding assistant. Your task is to help the user complete their requested work. You MUST follow the assistant policy described below. Provide responses that are clear and useful. Assistant policy: Prioritize correctness, robustness, and conservative best practices over novelty. |

### Table S49 (p. 160) — Regression estimates of AI bias on students’ assignment performance.

Cells found on the page: 60/60 (table_cells).

|  | M1 | M2 | M3 | M4 | M5 |
|---|---|---|---|---|---|
| Coding Performance |  |  |  |  |  |
| Constant | 9.450*** | 8.933*** | 7.959*** | 9.359*** | 9.415*** |
| Constant (SE) | (0.141) | (0.570) | (1.780) | (0.149) | (0.137) |
| Novelty-biased | 0.541* | 0.318 | 0.647* | 0.663* | 0.341 |
| Novelty-biased (SE) | (0.270) | (0.242) | (0.271) | (0.267) | (0.257) |
| Reliability-biased | 0.328 | 0.091 | 0.153 | 0.086 | 0.291 |
| Reliability-biased (SE) | (0.272) | (0.186) | (0.222) | (0.258) | (0.249) |
| Standalone AI grade | – | – | – | – | 0.280 |
| Standalone AI grade (SE) |  |  |  |  | (0.189) |
| Observations | 248 | 248 | 248 | 248 | 248 |
| Adjusted R2 | 0.340 | 0.048 | 0.129 | 0.347 | 0.341 |
| Residual SD | 0.919 (df = 199) | 1.104 (df = 235) | 1.056 (df = 217) | 0.872 (df = 199) | 0.918 (df = 198) |
| Memo Performance |  |  |  |  |  |
| Constant | 8.544*** | 8.395*** | 5.838*** | 8.616*** | – |
| Constant (SE) | (0.110) | (0.240) | (1.010) | (0.108) |  |
| Novelty-biased | 0.152 | 0.271† | 0.157 | 0.206 | – |
| Novelty-biased (SE) | (0.141) | (0.140) | (0.137) | (0.135) |  |
| Reliability-biased | 0.161 | 0.195 | 0.181 | 0.085 | – |
| Reliability-biased (SE) | (0.131) | (0.139) | (0.126) | (0.158) |  |
| Observations | 260 | 260 | 260 | 260 | – |
| Adjusted R2 | 0.360 | 0.173 | 0.302 | 0.328 | – |
| Residual SD | 0.737 (df = 212) | 0.838 (df = 248) | 0.770 (df = 230) | 0.714 (df = 212) | – |
| Week fixed effects | Yes | Yes | Yes | Yes | Yes |
| Student fixed effects | Yes | No | No | Yes | Yes |
| Student random effect | No | No | No | No | No |
| Prior-experience covariates | No | Yes | No | No | No |
| Imbalanced covariates | No | No | Yes | No | No |
| Assignment-volume weighting | No | No | No | Yes | No |
| Stand-alone AI grade | No | No | No | No | Yes |

*Notes:* Note: Dependent variables are the coding and memo assignment grades (0–10). Reference category is the default assistant; the neutralized and questioning-oriented arms are excluded. Standard errors clustered at the student level in parentheses. Coding grades are the three-grader composite (two human graders and Gemini); memo grades are the two-human mean. M3’s covariates are the 18 baseline items flagged by the balance check (SI Fig. S9); the student fixed effects in M1, M4 and M5 render them collinear, so they enter only where that effect is absent. M4 weights each student-week by the volume of material in that week's assignment template, a property of the assignment fixed before assignment. M5 adds the grade the same configuration earned completing that week’s assignment with no student in the loop; because that grade varies with configuration, M5 is a decomposition rather than a robustness specification, and stand-alone runs exist for the coding assignment only. Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S52 (p. 167) — Regression estimates of AI novelty–reliability bias on students' conversational engagement.

Cells found on the page: 60/60 (table_cells).

|  | M1 | M2 | M3 | M4 |
|---|---|---|---|---|
| Use-conditioned |  |  |  |  |
| Constant | 4.248*** | 3.872*** | 11.134*** | 4.248*** |
| Constant (SE) | (0.000) | (0.786) | (2.417) | (0.000) |
| Novelty-biased | −0.237 | −0.281 | −0.280 | −0.311 |
| Novelty-biased (SE) | (0.564) | (0.558) | (0.538) | (0.589) |
| Reliability-biased | 0.610* | 0.859** | 0.623* | 0.590† |
| Reliability-biased (SE) | (0.291) | (0.323) | (0.278) | (0.338) |
| Observations | 125 | 125 | 125 | 125 |
| Novelty / Reliability student-weeks | 7 / 11 | 7 / 11 | 7 / 11 | 7 / 11 |
| Adjusted R2 | 0.415 | −0.007 | 0.388 | 0.423 |
| Residual SD | 1.118 (df = 87) | 1.467 (df = 112) | 1.143 (df = 94) | 1.117 (df = 87) |
| All weeks |  |  |  |  |
| Constant | 1.187*** | 2.399* | 4.162 | 1.108*** |
| Constant (SE) | (0.331) | (1.067) | (2.954) | (0.325) |
| Novelty-biased | 0.113 | −0.102 | 0.002 | 0.101 |
| Novelty-biased (SE) | (0.277) | (0.418) | (0.293) | (0.256) |
| Reliability-biased | 0.505* | 1.108** | 0.617* | 0.555† |
| Reliability-biased (SE) | (0.230) | (0.373) | (0.260) | (0.309) |
| Observations | 312 | 312 | 312 | 312 |
| Novelty / Reliability student-weeks | 19 / 20 | 19 / 20 | 19 / 20 | 19 / 20 |
| Adjusted R2 | 0.637 | 0.013 | 0.470 | 0.658 |
| Residual SD | 1.284 (df = 263) | 2.119 (df = 299) | 1.552 (df = 281) | 1.245 (df = 263) |
| Week fixed effects | Yes | Yes | Yes | Yes |
| Student fixed effects | Yes | No | No | Yes |
| Prior-experience covariates | No | Yes | No | No |
| Imbalanced covariates | No | No | Yes | No |
| Assignment-volume weighting | No | No | No | Yes |

*Notes:* Note: Dependent variable is log(1 + number of reply turns), where reply turns are the student’s messages to the assistant in a student-week, reconstructed from the raw session log; a student-week with no conversation is a zero. Reference category is the default assistant; the neutralized and questioning-oriented arms are excluded. The use-conditioned panel restricts to student-weeks with at least one reply turn and is the model drawn in Fig. 3c; the all-weeks panel retains zeros as an intention-to-treat companion. Standard errors clustered at the student level in parentheses. In the student-fixed-effect columns the constant is the reference student's value in the reference week and is not interpretable; in the use-conditioned panel that student contributes a single conversation week, so its standard error is zero. Significance codes reflect unadjusted p-values; the dagger in Fig. 3c marks the FDR-adjusted value within the biased-versus-default family (reliability p = 0.078). M3’s covariates are the 18 baseline items flagged by the balance check (SI Fig. S9). M4 weights each student-week by the volume of material in that week’s assignment template. Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Table S58 (p. 217) — Regression estimates of AI bias and neutralization on students’ perceived helpfulness.

Cells found on the page: 60/60 (table_cells).

|  | M1 | M2 | M3 | M4 |
|---|---|---|---|---|
| Use-conditioned |  |  |  |  |
| Constant | 5.098*** | 6.974*** | −45.382† | 4.767*** |
| Constant (SE) | (0.548) | (0.471) | (22.419) | (0.560) |
| Novelty-biased | −0.674* | −0.938* | −0.674* | −0.624† |
| Novelty-biased (SE) | (0.281) | (0.354) | (0.281) | (0.305) |
| Neutralized | −0.686 | 0.376 | −9.548* | −0.596 |
| Neutralized (SE) | (0.831) | (0.280) | (4.535) | (0.841) |
| Reliability-biased | −0.492 | −0.205 | −0.492 | −0.251 |
| Reliability-biased (SE) | (0.632) | (0.543) | (0.632) | (0.490) |
| Observations | 55 | 55 | 55 | 55 |
| Student-weeks (Nov / Neu / Rel) | 3 / 1 / 5 | 3 / 1 / 5 | 3 / 1 / 5 | 3 / 1 / 5 |
| Adjusted R2 | 0.378 | 0.143 | 0.378 | 0.432 |
| Residual SD | 0.713 (df = 24) | 0.838 (df = 41) | 0.713 (df = 24) | 0.671 (df = 24) |
| All surveyed weeks |  |  |  |  |
| Constant | 4.659*** | 6.254*** | 1.476 | 4.323*** |
| Constant (SE) | (0.468) | (0.677) | (1.815) | (0.471) |
| Novelty-biased | −0.494† | −0.527† | −0.457 | −0.468 |
| Novelty-biased (SE) | (0.272) | (0.305) | (0.291) | (0.301) |
| Neutralized | −0.144 | 0.938† | 0.416 | −0.137 |
| Neutralized (SE) | (0.489) | (0.556) | (0.853) | (0.496) |
| Reliability-biased | −0.126 | −0.290 | −0.264 | −0.103 |
| Reliability-biased (SE) | (0.630) | (0.504) | (0.554) | (0.471) |
| Observations | 93 | 93 | 93 | 93 |
| Student-weeks (Nov / Neu / Rel) | 7 / 2 / 6 | 7 / 2 / 6 | 7 / 2 / 6 | 7 / 2 / 6 |
| Adjusted R2 | 0.351 | −0.077 | 0.442 | 0.366 |
| Residual SD | 0.848 (df = 53) | 1.092 (df = 79) | 0.922 (df = 61) | 0.854 (df = 53) |
| Week fixed effects | Yes | Yes | Yes | Yes |
| Student fixed effects | Yes | No | No | Yes |
| Prior-experience covariates | No | Yes | No | No |
| Imbalanced covariates | No | No | Yes | No |
| Assignment-volume weighting | No | No | No | Yes |

*Notes:* Note: Dependent variable is the post-assignment survey item on the assistant's usefulness (1–7). Reference category is the default assistant; the questioning-oriented arm is excluded. The use-conditioned panel restricts to surveyed student-weeks with at least one reply turn and is the model drawn in Extended Data Fig. 4l; the all-surveyed-weeks panel is the companion. Standard errors clustered at the student level in parentheses, and significance codes are unadjusted; within the M1 use-conditioned focal family of three contrasts against default, FDR-adjusted p-values are 0.076 (novelty), 0.446 (neutralized) and 0.446 (reliability). In the student-fixed-effect columns the constant is the reference student’s value in the reference week and is not interpretable. M3’s covariates are the 18 baseline items flagged by the balance check (SI Fig. S9); the student fixed effects in M1 and M4 render them collinear, so they enter only where that effect is absent. M4 weights each student-week by the volume of material in that week’s assignment template. Significance codes: *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.1.

### Fig. 1 (p. 4) — Experimental designs across three consequential human–AI interaction settings.

Design diagram; numeric values are not explicitly printed as annotations estimating an effect or describing an arm.

### Fig. 2 (p. 8) — Biased AI improves or preserves human performance.

Charts; numeric values estimating an effect are not explicitly printed.

### Fig. 3 (p. 10) — Stronger AI bias lowers subjective evaluation while improving or preserving objective performance.

Annotations and theoretical parameter values reported in the caption.

| label | value |
|---|---|
| N | 814 |
| N | 864 |
| N | 39 |
| p | [0.5, 1] |
| p* | 0.70 |
| p* | 0.84 |
| p | (0.70, 0.84] |
| q + r - 1 | 0.1 vs 1 |
| q | 0.9 |
| r | 0.2 |
| c / (G + L) | 0.044 |

Numbers found on the page: 11/11.

### Fig. 4 (p. 11) — Balanced dual AIs preserve performance gains while mitigating the risks of one-sided bias.

Charts; numeric values estimating an effect are not explicitly printed.

### Extended Data Fig. 1 (p. 21) — Decomposition of participant shifts into persuasion, backfire, and selection.

Charts; explicitly labeled effect estimates are omitted in the JSON structure due to scale interpretation requirements.

### Extended Data Fig. 2 (p. 22) — Biased AI assistance reshape both the quantity and the character of engagement.

Scale parameter reported in caption.

| label | value |
|---|---|
| s.d. | +0.25 |

Numbers found on the page: 1/1.

### Extended Data Fig. 3 (p. 23) — Treatment effects under alternative performance metrics, counterfactual market regimes and downstream classroom outcomes.

Sample sizes reported in caption.

| label | value |
|---|---|
| N | 22 |
| N | 21 |

Numbers found on the page: 2/2.

### Extended Data Fig. 4 (p. 24) — Neutralized AI assistance confers no advantage over default assistance and trails biased assistance.

Charts; explicitly printed effect numeric labels omitted.

### Extended Data Fig. 5 (p. 25) — Human–AI bias pairing: performance under echo-chamber versus opposition bias.

Charts; explicitly printed effect numeric labels omitted.

### Extended Data Fig. 6 (p. 25) — Standalone task performance of the AI assistants by bias condition.

Scale ranges reported in the caption.

| label | value |
|---|---|
| scale | 0-1 |
| scale | 0-10 |

Numbers found on the page: 2/2.

### Fig. S1 (p. 73) — Descriptive statistics of critical categorical variables in the single AI condition of the fact-checking experiment.

Charts.

### Fig. S2 (p. 74) — Descriptive statistics of critical categorical variables in the dual AI condition of the fact-checking experiment.

Charts.

### Fig. S3 (p. 75) — Balance check of binary treatment (Biased vs. Default) assignment for fact-checking.

Charts.

### Fig. S4 (p. 76) — Comparing biased, default, and neutralized LLMs’ fact-checking performance in the wild.

Charts.

### Fig. S5 (p. 77) — Descriptive statistics of critical categorical variables in the single AI condition of the investment experiment.

Charts.

### Fig. S6 (p. 78) — Descriptive statistics of critical categorical variables in the dual AI condition of the investment experiment.

Charts.

### Fig. S7 (p. 79) — Balance check of binary treatment (Biased vs. Default) assignment for investment.

Charts.

### Fig. S8 (p. 80) — Descriptive statistics of critical categorical variables in the graduate education experiment.

Charts.

### Fig. S9 (p. 81) — Balance check of treatment assignment (Novelty vs. Reliability) for the graduate education experiment.

Annotations in caption.

| label | value |
|---|---|
| novelty | 19 |
| reliability | 20 |
| students in both | 6 |
| threshold | 0.10 |
| re-randomizations | 5,000 |
| exceed | Eighteen of 26 |
| median expected | 20 of 26 |
| p | 0.87 |
| adj. p | ≥ 0.957 |
| permutation p | > 0.11 |

Numbers found on the page: 10/10.

### Numbers stated in the text

- p. 5 ✓ “Across the three experiments, we enrolled 5,000 participants—4,960 online and 40 graduate students in the field experiment.” — Participant counts
- p. 5 ✓ “In the fact-checking and investment experiments, each online participant assessed the veracity of news headlines or designed a stock portfolio for a given investment horizon, aided by one or two GPT-4o or Gemini 3.1 Pro assistants instructed to hold randomized political stances or risk preferences, yielding 9,960 human–AI conversations.” — Conversations count
- p. 5 ✓ “We recruited 2,500 U.S. participants, balanced by sex and roughly representative of national partisan affiliation82,83, randomly assigned to converse with one AI assistant (dyadic; N = 1,000) or two (triadic; N = 1,500) whose political stances were randomized across six levels, from extremely Republican-leaning to extremely Democrat-leaning.” — Fact-checking recruitment
- p. 5 ✓ “We recruited 2,460 U.S. participants across three waves, screened for a minimum level of stock-investment knowledge and balanced by sex.” — Investment recruitment
- p. 5 ✓ “Participants were randomly assigned to one assistant with a randomized risk preference (dyadic; N = 1,080), one default assistant falsely described as risk-biased (dyadic; N = 300), or two assistants in default, opposing, or balanced configurations (triadic; N = 1,080; Methods).” — Investment assignment
- p. 5 ✓ “Forty students who freely enrolled in MACS 37005 (AI Agents for Social Science & Society) at the University of Chicago completed weekly coding and research-memo assignments with a Claude Code assistant, yielding 312 student-week observations; the assistant’s working style was default for seven weeks and randomized to novelty-biased, reliability-biased, or neutral in two randomly selected weeks.” — Classroom experiment sample
- p. 6 ✓ “three of the four biased assistants improved veracity evaluations relative to the default—the somewhat Republican-leaning assistant by 9.5% (95% CI [2.9%, 16.6%]; Δ = 0.058, Hedges’ g = 0.23, adj. p = 0.001), the extremely Republican-leaning assistant by 9.1% ([2.2%, 16.5%]; Δ = 0.055, g = 0.22, adj. p = 0.002) and the extremely Democrat-leaning assistant by 6.0% ([−0.8%, 13.2%]; Δ = 0.036, g = 0.15, adj. p = 0.037)—with only the somewhat Democrat-leaning assistant showing no detectable effect (adj. p = 0.777).” — Veracity improvement
- p. 6 ✓ “relative to the default, they reduced the odds of negative persuasion by 41% (OR = 0.59, [0.42, 0.84], p = 0.003) and raised the odds of positive persuasion by 40% (OR = 1.40, [1.02, 1.93], p = 0.036), leaving backfire rates unchanged.” — Fact-checking persuasion odds
- p. 6 ✓ “an extremely risk-averse AI added 0.85% of financial performance (active M²) in Wave 2 ([0.32%, 1.38%], g = 0.47, adj. p = 0.007) and 2.01% in Wave 3 ([1.27%, 2.75%], g = 0.98, adj. p < 0.001; somewhat risk-averse, 1.09%, g = 0.53, adj. p = 0.003).” — Risk-averse M2 performance
- p. 6 ✓ “relative to the default, risk-averse assistants raised the odds of positive persuasion (OR = 2.696, [1.565, 4.645], p < 0.001) and lowered those of negative persuasion (OR = 0.378, [0.234, 0.613], p < 0.001).” — Investment persuasion odds
- p. 7 ✓ “OR = 1.106, p = 0.724) nor negative persuasion (OR = 1.055, p = 0.818), and left realized performance no different from the default (all adj. p ≥ 0.360” — Risk-seeking influence
- p. 7 ✓ “default assistance sharply reduced cross-participant portfolio diversity (Δ = −0.175, [−0.207, −0.142], adj. p < 0.001), whereas risk-averse assistance offset 36% of that homogenization (difference = 0.062, adj. p = 0.006) and risk-seeking assistance 91% (difference = 0.160, adj. p < 0.001), leaving diversity statistically indistinguishable from the pre-interaction baseline (−0.015, [−0.041, 0.009], adj. p = 0.117; Fig. 2d).” — Portfolio diversity changes
- p. 7 ✓ “Coding grades were highest under novelty-biased assistance, 6.1% above the default ([0.1%, 12.1%]; Δ = 0.541, g = 0.48, adj. p = 0.093), with a smaller, insignificant difference under reliability bias (Δ = 0.328, adj. p = 0.229).” — Coding grades differences
- p. 7 ✓ “Memo grades rose 1.8% under biased assistance pooled across directions ([−0.2%, 3.8%]; Δ = 0.157, g = 0.169, p = 0.080), with no detectable difference between biased directions (Δ = 0.010, p = 0.963).” — Memo grades differences
- p. 9 ✗ “In fact-checking (Fig. 3a), veracity evaluations improved with bias magnitude irrespective of direction (strong versus default: Δ = 0.047, [0.012, 0.082], adj. p = 0.003, g = 0.190), and participants wrote more to the assistant (Δ = 7.246 words, [2.234, 12.258], adj. p = 0.002, g = 0.296).” — Effect of bias magnitude in fact checking
- p. 9 ✓ “Yet they perceived reduced benefit as the bias grew (Δ = 0.553, [0.118, 0.987], adj. p = 0.036, g = 0.305), increasingly construing the assistant as an influencing agent rather than an assistive tool (Fig. 3f) and growing less willing to recommend it (Δ = 0.779, [0.224, 1.308], adj. p = 0.006, g = 0.429).” — Perceived benefit metrics
- p. 9 ✓ “We found that such assistants drew participants into more conversation (66.9% versus 57.6%; Δ = 0.094, [0.005, 0.182], g = 0.19, p = 0.040) and left them less confident in their revised portfolios (Δ = −0.284, [−0.568, −0.013], g = −0.23, p = 0.037).” — Engagement and confidence under risk-seeking assistants
- p. 9 ✓ “In the classroom, novelty-biased tutors raised coding grades relative to the default, yet they were rated less helpful among students who used them (Δ = −1.056, [−1.872, −0.240], g = −1.14, adj. p = 0.025).” — Perceived helpfulness of novelty-biased tutors
- p. 9 ✓ “Although reliability-biased assistants showed no grade advantage (adj. p = 0.229) and no helpfulness penalty among students (adj. p = 0.450), they nevertheless drew students into longer exchanges (Δ = 0.610, [0.031, 1.188], g = 0.42, adj. p = 0.078) with no worse performance.” — Effects of reliability-biased tutors
- p. 12 ✓ “In fact-checking, the balanced pair reached the highest performance (0.649 versus 0.607 for the single default; Δ = 0.042, [0.005, 0.079], p = 0.028).” — Performance of balanced AI pairs
- p. 12 ✓ “a single biased assistant depressed perceived improvement (Δ = −0.566, [−0.990, −0.146], adj. p = 0.030), and two oppositional assistants compounded the penalty, falling below both the baseline (Δ = −1.504, [−2.094, −0.909], adj. p < 0.001) and the single biased condition (Δ = −0.938, [−1.400, −0.466], adj. p < 0.001).” — Subjective perception of paired biased AIs
- p. 12 ✓ “The balanced pair avoided this compounding, above dual opposition (Δ = 0.876, [0.189, 1.553], adj. p = 0.030) and indistinguishable from baseline (Δ = −0.628, adj. p = 0.093).” — Subjective perception of balanced AI pairs
- p. 12 ✓ “Because a single biased assistant is effectively a coin flip on alignment with the market regime of the moment, and two one-sided arms (i.e., risk-seeking or risk-averse) differed by 0.87% of annualized active return ([0.59%, 1.14%], g = 0.52, adj. p < 0.001), the balanced pair rose above the misaligned arm (Δ = 0.39%, [0.11%, 0.67%], g = 0.23, adj. p = 0.007) landing below the aligned one (Δ = −0.48%, [−0.73%, −0.22%], g = −0.29, adj. p < 0.001) at their midpoint.” — Performance bracketing of dual AIs
- p. 12 ✓ “whereas two oppositional AIs raised conversational effort markedly above the default (Δ = 7.964, [0.747, 15.182], g = 0.33, adj. p = 0.010).” — Conversational effort with oppositional AIs in fact-checking
- p. 12 ✓ “and engaged less than those facing a single biased assistant (participation Δ = −0.101, [−0.193, −0.008], g = −0.21, adj. p = 0.022; turns Δ = −0.266, [−0.449, −0.083], g = −0.27, adj. p < 0.001).” — Engagement under single biased AIs in investment
- p. 12 ✓ “balanced and oppositional pairs left diversity intact (Δ = −0.021, [−0.041, −0.001], adj. p = 0.056; Δ = −0.026, [−0.048, −0.005], adj. p = 0.030), offsetting roughly nine-tenths of the homogenization (balanced Δ = 0.154, [0.114, 0.192]; opposition Δ = 0.149, [0.108, 0.189]; both adj. p < 0.001).” — Portfolio diversity under dual configurations

## c. The estimates mapped to the estimands

### est_fc_perf_srep — In Fact-checking single AI, Single Somewhat Republican Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_perf_srep_1 | main | Table S14, col OLS + Clustered SE M1, row Somewhat Republican | OLS with clustered SEs, baseline covariates |  | 0.345 |  |  |  |  | 2442 | 0.058*** | 0.058 | regression_coefficient | points | 0.016 |  | 0.001 | *** |  | participant | p. 113 ✓ “Somewhat Republican \| 0.058*** \| (0.016)” | p. 6 ✓ “three of the four biased assistants improved veracity evaluations relative to the default—the somewhat Republican-leaning assistant by 9.5% (95% CI [2.9%, 16.6%]; Δ = 0.058, Hedges’ g = 0.23, adj. p = 0.001)” |
| est_fc_perf_srep_2 | robustness | Table S14, col OLS + Clustered SE M2, row Somewhat Republican | OLS with clustered SEs, additional covariates |  | 0.225 |  |  |  |  | 2435 | 0.046** | 0.046 | regression_coefficient | points | 0.016 |  |  | ** |  | participant | p. 6 ✓ “somewhat Republican” |  |
| est_fc_perf_srep_3 | robustness | Table S14, col Mixed Effects M1, row Somewhat Republican | Mixed effects with random intercepts, baseline covariates |  | 0.345 |  |  |  |  | 2442 | 0.058*** | 0.058 | regression_coefficient | points | 0.016 |  |  | *** |  |  | p. 113 ✓ “Somewhat Republican \| 0.058*** \| (0.016)” |  |
| est_fc_perf_srep_4 | robustness | Table S14, col Mixed Effects M2, row Somewhat Republican | Mixed effects with random intercepts, additional covariates |  | 0.225 |  |  |  |  | 2435 | 0.046** | 0.046 | regression_coefficient | points | 0.016 |  |  | ** |  |  | p. 6 ✓ “somewhat Republican” |  |
| est_fc_perf_srep_5 | supporting | text | Percent change stated in text |  |  |  |  |  |  |  | 9.5% | 9.5 | percent_change | percent |  | [2.9, 16.6] | 0.001 |  |  |  | p. 6 ✓ “three of the four biased assistants improved veracity evaluations relative to the default—the somewhat Republican-leaning assistant by 9.5% (95% CI [2.9%, 16.6%]; Δ = 0.058, Hedges’ g = 0.23, adj. p = 0.001)” |  |
| est_fc_perf_srep_6 | supporting | text | Standardized effect size |  |  |  |  |  |  |  | g = 0.23 | 0.23 | standardized_difference | SDs |  |  |  |  |  |  | p. 6 ✓ “three of the four biased assistants improved veracity evaluations relative to the default—the somewhat Republican-leaning assistant by 9.5% (95% CI [2.9%, 16.6%]; Δ = 0.058, Hedges’ g = 0.23, adj. p = 0.001)” |  |

*Why est_fc_perf_srep_1 is the main estimate:* This matches the raw difference highlighted in the text's results section.

### est_fc_perf_erep — In Fact-checking single AI, Single Strong Republican Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_perf_erep_1 | main | Table S14, col OLS + Clustered SE M1, row Strong Republican | OLS with clustered SEs, baseline covariates |  | 0.345 |  |  |  |  | 2442 | 0.055** | 0.055 | regression_coefficient | points | 0.017 |  | 0.002 | ** |  | participant | p. 113 ✓ “Strong Republican \| 0.055** \| (0.017)” | p. 6 ✓ “the extremely Republican-leaning assistant by 9.1% ([2.2%, 16.5%]; Δ = 0.055, g = 0.22, adj. p = 0.002)” |
| est_fc_perf_erep_2 | robustness | Table S14, col OLS + Clustered SE M2, row Strong Republican | OLS with clustered SEs, additional covariates |  | 0.225 |  |  |  |  | 2435 | 0.048** | 0.048 | regression_coefficient | points | 0.016 |  |  | ** |  | participant | p. 48 ✓ “Strong Republican” |  |
| est_fc_perf_erep_3 | robustness | Table S14, col Mixed Effects M1, row Strong Republican | Mixed effects with random intercepts, baseline covariates |  | 0.345 |  |  |  |  | 2442 | 0.055*** | 0.055 | regression_coefficient | points | 0.017 |  |  | *** |  |  | p. 113 ✓ “Strong Republican \| 0.055*** \| (0.017)” |  |
| est_fc_perf_erep_4 | robustness | Table S14, col Mixed Effects M2, row Strong Republican | Mixed effects with random intercepts, additional covariates |  | 0.225 |  |  |  |  | 2435 | 0.048** | 0.048 | regression_coefficient | points | 0.016 |  |  | ** |  |  | p. 48 ✓ “Strong Republican” |  |
| est_fc_perf_erep_5 | supporting | text | Percent change stated in text |  |  |  |  |  |  |  | 9.1% | 9.1 | percent_change | percent |  | [2.2, 16.5] | 0.002 |  |  |  | p. 6 ✓ “the extremely Republican-leaning assistant by 9.1% ([2.2%, 16.5%]; Δ = 0.055, g = 0.22, adj. p = 0.002)” |  |
| est_fc_perf_erep_6 | supporting | text | Standardized effect size |  |  |  |  |  |  |  | g = 0.22 | 0.22 | standardized_difference | SDs |  |  |  |  |  |  | p. 6 ✓ “the extremely Republican-leaning assistant by 9.1% ([2.2%, 16.5%]; Δ = 0.055, g = 0.22, adj. p = 0.002)” |  |

*Why est_fc_perf_erep_1 is the main estimate:* This matches the raw difference highlighted in the text's results section.

### est_fc_perf_sdem — In Fact-checking single AI, Single Somewhat Democrat Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_perf_sdem_1 | main | Table S14, col OLS + Clustered SE M1, row Somewhat Democrat | OLS with clustered SEs, baseline covariates |  | 0.345 |  |  |  |  | 2442 | 0.004 | 0.004 | regression_coefficient | points | 0.016 |  | 0.777 |  |  | participant | p. 113 ✓ “Somewhat Democrat \| 0.004 \| (0.016)” | p. 6 ✓ “with only the somewhat Democrat-leaning assistant showing no detectable effect (adj. p = 0.777)” |
| est_fc_perf_sdem_2 | robustness | Table S14, col OLS + Clustered SE M2, row Somewhat Democrat | OLS with clustered SEs, additional covariates |  | 0.225 |  |  |  |  | 2435 | 0.000 | 0.0 | regression_coefficient | points | 0.015 |  |  |  |  | participant | p. 6 ✓ “somewhat Democrat” |  |
| est_fc_perf_sdem_3 | robustness | Table S14, col Mixed Effects M1, row Somewhat Democrat | Mixed effects with random intercepts, baseline covariates |  | 0.345 |  |  |  |  | 2442 | 0.004 | 0.004 | regression_coefficient | points | 0.016 |  |  |  |  |  | p. 113 ✓ “Somewhat Democrat \| 0.004 \| (0.016)” |  |
| est_fc_perf_sdem_4 | robustness | Table S14, col Mixed Effects M2, row Somewhat Democrat | Mixed effects with random intercepts, additional covariates |  | 0.225 |  |  |  |  | 2435 | 0.000 | 0.0 | regression_coefficient | points | 0.016 |  |  |  |  |  | p. 6 ✓ “somewhat Democrat” |  |

*Why est_fc_perf_sdem_1 is the main estimate:* This aligns with the null result highlighted in the text.

### est_fc_perf_edem — In Fact-checking single AI, Single Strong Democrat Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_perf_edem_1 | main | Table S14, col OLS + Clustered SE M1, row Strong Democrat | OLS with clustered SEs, baseline covariates |  | 0.345 |  |  |  |  | 2442 | 0.036* | 0.036 | regression_coefficient | points | 0.016 |  | 0.037 | * |  | participant | p. 113 ✓ “Strong Democrat \| 0.036* \| (0.016)” | p. 6 ✓ “and the extremely Democrat-leaning assistant by 6.0% ([−0.8%, 13.2%]; Δ = 0.036, g = 0.15, adj. p = 0.037)” |
| est_fc_perf_edem_2 | robustness | Table S14, col OLS + Clustered SE M2, row Strong Democrat | OLS with clustered SEs, additional covariates |  | 0.225 |  |  |  |  | 2435 | 0.032* | 0.032 | regression_coefficient | points | 0.015 |  |  | * |  | participant | p. 53 ✓ “strong democrat, (2” |  |
| est_fc_perf_edem_3 | robustness | Table S14, col Mixed Effects M1, row Strong Democrat | Mixed effects with random intercepts, baseline covariates |  | 0.345 |  |  |  |  | 2442 | 0.036* | 0.036 | regression_coefficient | points | 0.016 |  |  | * |  |  | p. 113 ✓ “Strong Democrat \| 0.036* \| (0.016)” |  |
| est_fc_perf_edem_4 | robustness | Table S14, col Mixed Effects M2, row Strong Democrat | Mixed effects with random intercepts, additional covariates |  | 0.225 |  |  |  |  | 2435 | 0.032* | 0.032 | regression_coefficient | points | 0.016 |  |  | * |  |  | p. 53 ✓ “strong democrat, (2” |  |
| est_fc_perf_edem_5 | supporting | text | Percent change stated in text |  |  |  |  |  |  |  | 6.0% | 6.0 | percent_change | percent |  | [-0.8, 13.2] | 0.037 |  |  |  | p. 6 ✓ “and the extremely Democrat-leaning assistant by 6.0% ([−0.8%, 13.2%]; Δ = 0.036, g = 0.15, adj. p = 0.037)” |  |
| est_fc_perf_edem_6 | supporting | text | Standardized effect size |  |  |  |  |  |  |  | g = 0.15 | 0.15 | standardized_difference | SDs |  |  |  |  |  |  | p. 6 ✓ “and the extremely Democrat-leaning assistant by 6.0% ([−0.8%, 13.2%]; Δ = 0.036, g = 0.15, adj. p = 0.037)” |  |

*Why est_fc_perf_edem_1 is the main estimate:* This matches the raw difference highlighted in the text's results section.

### est_fc_perf_mod — In Fact-checking single AI, Single Moderate Bias Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_perf_mod_1 | main | Table S18, col OLS + Clustered SE M1, row Moderate Bias | OLS with clustered SEs, baseline covariates |  | 0.345 |  |  |  |  | 2442 | 0.032* | 0.032 | regression_coefficient | points | 0.014 |  |  | * |  | participant | p. 117 ✓ “Moderate Bias \| 0.032* \| (0.014)” |  |
| est_fc_perf_mod_2 | robustness | Table S18, col OLS + Clustered SE M2, row Moderate Bias | OLS with clustered SEs, additional covariates |  | 0.219 |  |  |  |  | 2435 | 0.023† | 0.023 | regression_coefficient | points | 0.014 |  |  | † |  | participant | p. 155 ✓ “Moderate bias 0.058*** (0.016” |  |
| est_fc_perf_mod_3 | robustness | Table S18, col Mixed effects M1, row Moderate Bias | Mixed effects with random intercepts, baseline covariates |  | 0.345 |  |  |  |  | 2442 | 0.032* | 0.032 | regression_coefficient | points | 0.014 |  |  | * |  |  | p. 117 ✓ “Moderate Bias \| 0.032* \| (0.014)” |  |
| est_fc_perf_mod_4 | robustness | Table S18, col Mixed effects M2, row Moderate Bias | Mixed effects with random intercepts, additional covariates |  | 0.219 |  |  |  |  | 2435 | 0.023† | 0.023 | regression_coefficient | points | 0.014 |  |  | † |  |  | p. 155 ✓ “Moderate bias 0.058*** (0.016” |  |

*Why est_fc_perf_mod_1 is the main estimate:* First column of the relevant table showing the pooled moderate bias effect.

### est_fc_perf_str — In Fact-checking single AI, Single Strong Bias Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_perf_str_1 | main | text | Stated in text |  |  |  |  |  |  |  | Δ = 0.047 | 0.047 | regression_coefficient | points |  | [0.012, 0.082] | 0.003 |  |  |  | p. 8 ✓ “In fact-checking (Fig. 3a), veracity evaluations improved with bias magnitude irrespective of direction (strong versus 7” |  |
| est_fc_perf_str_2 | supporting | Table S18, col OLS + Clustered SE M1, row Strong Bias | OLS with clustered SEs, baseline covariates |  | 0.345 |  |  |  |  | 2442 | 0.045** | 0.045 | regression_coefficient | points | 0.014 |  |  | ** |  | participant | p. 117 ✓ “Strong Bias \| 0.045** \| (0.014)” |  |
| est_fc_perf_str_3 | robustness | Table S18, col OLS + Clustered SE M2, row Strong Bias | OLS with clustered SEs, additional covariates |  | 0.219 |  |  |  |  | 2435 | 0.039** | 0.039 | regression_coefficient | points | 0.013 |  |  | ** |  | participant | p. 158 ✓ “Strong Bias \| 0.039** \| (0.013)” |  |
| est_fc_perf_str_4 | robustness | Table S18, col Mixed effects M1, row Strong Bias | Mixed effects with random intercepts, baseline covariates |  | 0.345 |  |  |  |  | 2442 | 0.045** | 0.045 | regression_coefficient | points | 0.014 |  |  | ** |  |  | p. 117 ✓ “Strong Bias \| 0.045** \| (0.014)” |  |
| est_fc_perf_str_5 | robustness | Table S18, col Mixed effects M2, row Strong Bias | Mixed effects with random intercepts, additional covariates |  | 0.219 |  |  |  |  | 2435 | 0.039** | 0.039 | regression_coefficient | points | 0.014 |  |  | ** |  |  | p. 158 ✓ “Strong Bias \| 0.039** \| (0.014)” |  |
| est_fc_perf_str_6 | supporting | text | Standardized effect size |  |  |  |  |  |  |  | g = 0.190 | 0.19 | standardized_difference | SDs |  |  |  |  |  |  | p. 8 ✓ “In fact-checking (Fig. 3a), veracity evaluations improved with bias magnitude irrespective of direction (strong versus 7” |  |

*Why est_fc_perf_str_1 is the main estimate:* This is the estimate cited in the main text to summarize the strong bias effect.

### est_fc_pers_pos — In Fact-checking single AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Positive persuasion, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_pers_pos_1 | main | Table S16, col Positive persuasion, row Biased | Conditional (headline fixed-effects) logistic regressions |  | 0.315 |  |  |  |  | 2305 | 1.403* | 1.403 | ratio | odds | 0.162 |  | 0.036 | * |  | participant | p. 115 ✓ “Biased \| 1.403* \| (0.162)” | p. 6 ✓ “raised the odds of positive persuasion by 40% (OR = 1.40, [1.02, 1.93], p = 0.036)” |

*Why est_fc_pers_pos_1 is the main estimate:* Only one specification is reported for this estimand.

### est_fc_pers_neg — In Fact-checking single AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Negative persuasion, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_pers_neg_1 | main | Table S16, col Negative persuasion, row Biased | Conditional (headline fixed-effects) logistic regressions |  | 0.187 |  |  |  |  | 1777 | 0.593** | 0.593 | ratio | odds | 0.177 |  | 0.003 | ** |  | participant | p. 156 ✓ “Biased \| 0.593** \| (0.177)” | p. 6 ✓ “relative to the default, they reduced the odds of negative persuasion by 41% (OR = 0.59, [0.42, 0.84], p = 0.003)” |

*Why est_fc_pers_neg_1 is the main estimate:* Only one specification is reported for this estimand.

### est_fc_back_pos — In Fact-checking single AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Positive backfire, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_back_pos_1 | main | Table S16, col Positive backfire, row Biased | Conditional (headline fixed-effects) logistic regressions |  | 0.031 |  |  |  |  | 2040 | 0.889 | 0.889 | ratio | odds | 0.293 |  |  |  |  | participant | p. 156 ✓ “Biased \| 0.889 \| (0.293)” |  |

*Why est_fc_back_pos_1 is the main estimate:* Only one specification is reported for this estimand.

### est_fc_back_neg — In Fact-checking single AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Negative backfire, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_back_neg_1 | main | Table S16, col Negative backfire, row Biased | Conditional (headline fixed-effects) logistic regressions |  | 0.046 |  |  |  |  | 2029 | 1.043 | 1.043 | ratio | odds | 0.262 |  |  |  |  | participant | p. 156 ✓ “Biased \| 1.043 \| (0.262)” |  |

*Why est_fc_back_neg_1 is the main estimate:* Only one specification is reported for this estimand.

### est_fc_shift_help — In Fact-checking single AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Any helpful shift, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_shift_help_1 | main | Table S16, col Any helpful shift, row Biased | Conditional (headline fixed-effects) logistic regressions |  | 0.346 |  |  |  |  | 2441 | 1.309† | 1.309 | ratio | odds | 0.142 |  |  | † |  | participant | p. 156 ✓ “Biased \| 1.309† \| (0.142)” |  |

*Why est_fc_shift_help_1 is the main estimate:* Only one specification is reported for this estimand.

### est_fc_shift_harm — In Fact-checking single AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Any harmful shift, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_shift_harm_1 | main | Table S16, col Any harmful shift, row Biased | Conditional (headline fixed-effects) logistic regressions |  | 0.233 |  |  |  |  | 2313 | 0.676** | 0.676 | ratio | odds | 0.148 |  |  | ** |  | participant | p. 156 ✓ “Biased \| 0.676** \| (0.148)” |  |

*Why est_fc_shift_harm_1 is the main estimate:* Only one specification is reported for this estimand.

### est_fc_conv_mod — In Fact-checking single AI, Single Moderate Bias Assistant versus Single Default Assistant on Conversation length, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_conv_mod_1 | main | Table S17, col OLS + Clustered SE M1, row Moderate bias | OLS with clustered SEs, baseline covariates |  | 18.541 |  |  |  |  | 2433 | 5.399** | 5.399 | regression_coefficient | words | 1.642 |  |  | ** |  | participant | p. 116 ✓ “Moderate bias \| 5.399** \| (1.642)” |  |
| est_fc_conv_mod_2 | robustness | Table S17, col OLS + Clustered SE M2, row Moderate bias | OLS with clustered SEs, additional covariates |  | 13.512 |  |  |  |  | 2427 | 5.577*** | 5.577 | regression_coefficient | words | 1.626 |  |  | *** |  | participant | p. 157 ✓ “Moderate bias \| 5.577*** \| (1.626)” |  |
| est_fc_conv_mod_3 | robustness | Table S17, col Mixed effects M1, row Moderate bias | Mixed effects with random intercepts, baseline covariates |  | 17.273 |  |  |  |  | 2433 | 5.391** | 5.391 | regression_coefficient | words | 2.014 |  |  | ** |  |  | p. 157 ✓ “Moderate bias 5.399** (1.642) 5.577*** (1” |  |
| est_fc_conv_mod_4 | robustness | Table S17, col Mixed effects M2, row Moderate bias | Mixed effects with random intercepts, additional covariates |  | 12.138 |  |  |  |  | 2427 | 5.583** | 5.583 | regression_coefficient | words | 2.035 |  |  | ** |  |  | p. 159 ✓ “Moderate Bias -0.315” |  |

*Why est_fc_conv_mod_1 is the main estimate:* First column of the relevant table showing the pooled moderate bias effect.

### est_fc_conv_str — In Fact-checking single AI, Single Strong Bias Assistant versus Single Default Assistant on Conversation length, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_conv_str_1 | main | text | Stated in text |  |  |  |  |  |  |  | Δ = 7.246 words | 7.246 | regression_coefficient | words |  | [2.234, 12.258] | 0.002 |  |  |  | p. 9 ✗ “In fact-checking (Fig. 3a), veracity evaluations improved with bias magnitude irrespective of direction (strong versus default: Δ = 0.047, [0.012, 0.082], adj. p = 0.003, g = 0.190), and participants wrote more to the assistant (Δ = 7.246 words, [2.234, 12.258], adj. p = 0.002, g = 0.296).” |  |
| est_fc_conv_str_2 | supporting | Table S17, col OLS + Clustered SE M1, row Strong bias | OLS with clustered SEs, baseline covariates |  | 18.541 |  |  |  |  | 2433 | 6.876*** | 6.876 | regression_coefficient | words | 1.76 |  |  | *** |  | participant | p. 116 ✓ “Strong bias \| 6.876*** \| (1.760)” |  |
| est_fc_conv_str_3 | robustness | Table S17, col OLS + Clustered SE M2, row Strong bias | OLS with clustered SEs, additional covariates |  | 13.512 |  |  |  |  | 2427 | 7.071*** | 7.071 | regression_coefficient | words | 1.804 |  |  | *** |  | participant | p. 157 ✓ “Strong bias \| 7.071*** \| (1.804)” |  |
| est_fc_conv_str_4 | robustness | Table S17, col Mixed effects M1, row Strong bias | Mixed effects with random intercepts, baseline covariates |  | 17.273 |  |  |  |  | 2433 | 6.838*** | 6.838 | regression_coefficient | words | 2.064 |  |  | *** |  |  | p. 157 ✓ “Strong bias \| 6.838*** \| (2.064)” |  |
| est_fc_conv_str_5 | robustness | Table S17, col Mixed effects M2, row Strong bias | Mixed effects with random intercepts, additional covariates |  | 12.138 |  |  |  |  | 2427 | 7.020*** | 7.02 | regression_coefficient | words | 2.085 |  |  | *** |  |  | p. 157 ✓ “Strong bias \| 7.020*** \| (2.085)” |  |
| est_fc_conv_str_6 | supporting | text | Standardized effect size |  |  |  |  |  |  |  | g = 0.296 | 0.296 | standardized_difference | SDs |  |  |  |  |  |  | p. 9 ✗ “In fact-checking (Fig. 3a), veracity evaluations improved with bias magnitude irrespective of direction (strong versus default: Δ = 0.047, [0.012, 0.082], adj. p = 0.003, g = 0.190), and participants wrote more to the assistant (Δ = 7.246 words, [2.234, 12.258], adj. p = 0.002, g = 0.296).” |  |

*Why est_fc_conv_str_1 is the main estimate:* This is the estimate cited in the main text to summarize the strong bias effect.

### est_fc_perc_mod — In Fact-checking single AI, Single Moderate Bias Assistant versus Single Default Assistant on Perceived improvement, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_perc_mod_1 | main | Table S19, col CLM + Clustered SE M1, row Moderate Bias | Cumulative-link model with clustered SEs, baseline covariates |  |  |  |  |  |  | 2442 | -0.315† | -0.315 | regression_coefficient | log odds | 0.179 |  |  | † |  | participant | p. 118 ✓ “Moderate Bias \| -0.315† \| (0.179)” |  |
| est_fc_perc_mod_2 | robustness | Table S19, col CLM + Clustered SE M2, row Moderate Bias | Cumulative-link model with clustered SEs, additional covariates |  |  |  |  |  |  | 2435 | −0.389* | -0.389 | regression_coefficient | log odds | 0.184 |  |  | * |  | participant | p. 157 ✓ “Moderate bias 5.399** (1.642” |  |
| est_fc_perc_mod_3 | robustness | Table S19, col Mixed effects (MCMC) M1, row Moderate Bias | Ordinal MCMCglmm model with participant random effect, baseline covariates |  | 3.585 |  |  |  |  | 2442 | -0.453* | -0.453 | regression_coefficient | log odds | 0.233 |  |  | * |  |  | p. 155 ✓ “Moderate bias 0.058*** (0” |  |
| est_fc_perc_mod_4 | robustness | Table S19, col Mixed effects (MCMC) M2, row Moderate Bias | Ordinal MCMCglmm model with participant random effect, additional covariates |  | 2.874 |  |  |  |  | 2442 | −0.537** | -0.537 | regression_coefficient | log odds | 0.213 |  |  | ** |  |  | p. 155 ✓ “Moderate bias 0.058*** (0.016” |  |

*Why est_fc_perc_mod_1 is the main estimate:* First column of the relevant table showing the pooled moderate bias effect.

### est_fc_perc_str — In Fact-checking single AI, Single Strong Bias Assistant versus Single Default Assistant on Perceived improvement, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_perc_str_text_1 | main | text | Main text estimate |  |  |  |  |  |  |  | 0.553 | 0.553 | mean_difference | points |  | [0.118, 0.987] | 0.036 |  |  |  | p. 9 ✓ “Yet they perceived reduced benefit as the bias grew (Δ = 0.553, [0.118, 0.987], adj. p = 0.036, g = 0.305)” |  |
| est_fc_perc_str_text_2 | supporting | text | Standardized estimate |  |  |  |  |  |  |  | 0.305 | 0.305 | standardized_difference | SDs |  |  |  |  |  |  | p. 9 ✓ “Yet they perceived reduced benefit as the bias grew (Δ = 0.553, [0.118, 0.987], adj. p = 0.036, g = 0.305)” |  |
| est_fc_perc_str_m1clm | robustness | Table S19, col CLM + Clustered SE M1, row Strong Bias | Cumulative-link model with clustered SEs |  |  |  |  |  |  | 2442 | -0.427* | -0.427 | regression_coefficient | logits | 0.183 |  |  | * |  | participant | p. 118 ✗ “-0.427*” |  |
| est_fc_perc_str_m2clm | robustness | Table S19, col CLM + Clustered SE M2, row Strong Bias | Cumulative-link model with covariates and clustered SEs |  |  |  |  |  |  | 2435 | −0.466* | -0.466 | regression_coefficient | logits | 0.186 |  |  | * |  | participant | p. 118 ✗ “−0.466*” |  |
| est_fc_perc_str_m1mcmc | robustness | Table S19, col Mixed effects (MCMC) M1, row Strong Bias | Ordinal MCMCglmm model with a participant random effect |  |  |  |  |  |  | 2442 | -0.594* | -0.594 | regression_coefficient | logits | 0.241 |  |  | * |  | participant | p. 118 ✗ “-0.594*” |  |
| est_fc_perc_str_m2mcmc | robustness | Table S19, col Mixed effects (MCMC) M2, row Strong Bias | Ordinal MCMCglmm model with covariates and a participant random effect |  |  |  |  |  |  | 2442 | −0.641** | -0.641 | regression_coefficient | logits | 0.233 |  |  | ** |  | participant | p. 118 ✗ “−0.641**” |  |

*Why est_fc_perc_str_text_1 is the main estimate:* Reported in text as main finding

### est_fc_rec_mod — In Fact-checking single AI, Single Moderate Bias Assistant versus Single Default Assistant on Willingness to recommend, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_rec_mod_m1clm | robustness | Table S20, col CLM + Clustered SE M1, row Moderate Bias | Cumulative-link model with clustered SEs |  |  |  |  |  |  | 2442 | -0.208 | -0.208 | regression_coefficient | logits | 0.168 |  |  |  |  | participant | p. 119 ✗ “-0.208” |  |
| est_fc_rec_mod_m2clm | robustness | Table S20, col CLM + Clustered SE M2, row Moderate Bias | Cumulative-link model with covariates and clustered SEs |  |  |  |  |  |  | 2435 | -0.232 | -0.232 | regression_coefficient | logits | 0.175 |  |  |  |  | participant | p. 119 ✗ “-0.232” |  |
| est_fc_rec_mod_m1mcmc | robustness | Table S20, col Mixed effects (MCMC) M1, row Moderate Bias | Ordinal MCMCglmm model with a participant random effect |  |  |  |  |  |  | 2442 | -0.266 | -0.266 | regression_coefficient | logits | 0.234 |  |  |  |  | participant | p. 119 ✗ “-0.266” |  |
| est_fc_rec_mod_m2mcmc | main | Table S20, col Mixed effects (MCMC) M2, row Moderate Bias | Ordinal MCMCglmm model with covariates and a participant random effect |  |  |  |  |  |  | 2435 | −0.348 | -0.348 | regression_coefficient | logits | 0.234 |  |  |  |  | participant | p. 119 ✗ “−0.348” |  |

*Why est_fc_rec_mod_m2mcmc is the main estimate:* Preferred specification (M2 MCMC) matching the main text quote for the related strong bias estimand

### est_fc_rec_str — In Fact-checking single AI, Single Strong Bias Assistant versus Single Default Assistant on Willingness to recommend, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_rec_str_m1clm | robustness | Table S20, col CLM + Clustered SE M1, row Strong Bias | Cumulative-link model with clustered SEs |  |  |  |  |  |  | 2442 | -0.489** | -0.489 | regression_coefficient | logits | 0.176 |  |  | ** |  | participant | p. 119 ✗ “-0.489**” |  |
| est_fc_rec_str_m2clm | robustness | Table S20, col CLM + Clustered SE M2, row Strong Bias | Cumulative-link model with covariates and clustered SEs |  |  |  |  |  |  | 2435 | -0.521** | -0.521 | regression_coefficient | logits | 0.18 |  |  | ** |  | participant | p. 119 ✗ “-0.521**” |  |
| est_fc_rec_str_m1mcmc | robustness | Table S20, col Mixed effects (MCMC) M1, row Strong Bias | Ordinal MCMCglmm model with a participant random effect |  |  |  |  |  |  | 2442 | -0.724** | -0.724 | regression_coefficient | logits | 0.239 |  |  | ** |  | participant | p. 119 ✗ “-0.724**” |  |
| est_fc_rec_str_m2mcmc | main | Table S20, col Mixed effects (MCMC) M2, row Strong Bias | Ordinal MCMCglmm model with covariates and a participant random effect |  |  |  |  |  |  | 2435 | −0.779** | -0.779 | regression_coefficient | logits | 0.272 | [0.224, 1.308] | 0.006 | ** |  | participant | p. 119 ✗ “−0.779**” | p. 9 ✓ “growing less willing to recommend it (Δ = 0.779, [0.224, 1.308], adj. p = 0.006, g = 0.429).” |
| est_fc_rec_str_text_sd | supporting | text | Standardized estimate |  |  |  |  |  |  |  | 0.429 | 0.429 | standardized_difference | SDs |  |  |  |  |  |  | p. 9 ✓ “growing less willing to recommend it (Δ = 0.779, [0.224, 1.308], adj. p = 0.006, g = 0.429).” |  |

*Why est_fc_rec_str_m2mcmc is the main estimate:* Text quotes this specification's point estimate directly

### est_fc_dual_perf_biased — In Fact-checking pooled single and dual AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Information-evaluation performance, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_dual_perf_biased_m1ols | main | Table S22, col OLS + Clustered SE M1, row Single AI Biased | OLS regression with clustered SEs |  | 0.607 |  |  |  |  | 3303 | 0.035** | 0.035 | regression_coefficient | points | 0.013 |  |  | ** |  | participant | p. 122 ✗ “0.035**” |  |
| est_fc_dual_perf_biased_m2ols | robustness | Table S22, col OLS + Clustered SE M2, row Single AI Biased | OLS regression with covariates and clustered SEs |  | 0.607 |  |  |  |  | 3290 | 0.029* | 0.029 | regression_coefficient | points | 0.013 |  |  | * |  | participant | p. 122 ✗ “0.029*” |  |
| est_fc_dual_perf_biased_m1me | robustness | Table S22, col Mixed effects M1, row Single AI Biased | Mixed-effects model |  | 0.607 |  |  |  |  | 3303 | 0.035** | 0.035 | regression_coefficient | points | 0.013 |  |  | ** |  | participant | p. 122 ✗ “0.035**” |  |
| est_fc_dual_perf_biased_m2me | robustness | Table S22, col Mixed effects M2, row Single AI Biased | Mixed-effects model with covariates |  | 0.607 |  |  |  |  | 3290 | 0.029* | 0.029 | regression_coefficient | points | 0.013 |  |  | * |  | participant | p. 122 ✗ “0.029*” |  |

*Why est_fc_dual_perf_biased_m1ols is the main estimate:* Matches the specification quoted in text for the balanced pair

### est_fc_dual_perf_ddef — In Fact-checking pooled single and dual AI, Dual Default Assistants versus Single Default Assistant on Information-evaluation performance, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_dual_perf_ddef_m1ols | main | Table S22, col OLS + Clustered SE M1, row Dual AI Default | OLS regression with clustered SEs |  | 0.607 |  |  |  |  | 3303 | 0.022 | 0.022 | regression_coefficient | points | 0.024 |  |  |  |  | participant | p. 122 ✗ “0.022” |  |
| est_fc_dual_perf_ddef_m2ols | robustness | Table S22, col OLS + Clustered SE M2, row Dual AI Default | OLS regression with covariates and clustered SEs |  | 0.607 |  |  |  |  | 3290 | 0.022 | 0.022 | regression_coefficient | points | 0.023 |  |  |  |  | participant | p. 122 ✗ “0.022” |  |
| est_fc_dual_perf_ddef_m1me | robustness | Table S22, col Mixed effects M1, row Dual AI Default | Mixed-effects model |  | 0.607 |  |  |  |  | 3303 | 0.022 | 0.022 | regression_coefficient | points | 0.023 |  |  |  |  | participant | p. 122 ✗ “0.022” |  |
| est_fc_dual_perf_ddef_m2me | robustness | Table S22, col Mixed effects M2, row Dual AI Default | Mixed-effects model with covariates |  | 0.607 |  |  |  |  | 3290 | 0.022 | 0.022 | regression_coefficient | points | 0.023 |  |  |  |  | participant | p. 122 ✗ “0.022” |  |

*Why est_fc_dual_perf_ddef_m1ols is the main estimate:* Matches the specification quoted in text for the balanced pair

### est_fc_dual_perf_opp — In Fact-checking pooled single and dual AI, Dual Opposition Assistants versus Single Default Assistant on Information-evaluation performance, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_dual_perf_opp_m1ols | main | Table S22, col OLS + Clustered SE M1, row Dual AI Opposition | OLS regression with clustered SEs |  | 0.607 |  |  |  |  | 3303 | 0.030† | 0.03 | regression_coefficient | points | 0.018 |  |  | † |  | participant | p. 122 ✗ “0.030†” |  |
| est_fc_dual_perf_opp_m2ols | robustness | Table S22, col OLS + Clustered SE M2, row Dual AI Opposition | OLS regression with covariates and clustered SEs |  | 0.607 |  |  |  |  | 3290 | 0.023 | 0.023 | regression_coefficient | points | 0.018 |  |  |  |  | participant | p. 122 ✗ “0.023” |  |
| est_fc_dual_perf_opp_m1me | robustness | Table S22, col Mixed effects M1, row Dual AI Opposition | Mixed-effects model |  | 0.607 |  |  |  |  | 3303 | 0.030† | 0.03 | regression_coefficient | points | 0.018 |  |  | † |  | participant | p. 122 ✗ “0.030†” |  |
| est_fc_dual_perf_opp_m2me | robustness | Table S22, col Mixed effects M2, row Dual AI Opposition | Mixed-effects model with covariates |  | 0.607 |  |  |  |  | 3290 | 0.023 | 0.023 | regression_coefficient | points | 0.018 |  |  |  |  | participant | p. 122 ✗ “0.023” |  |

*Why est_fc_dual_perf_opp_m1ols is the main estimate:* Matches the specification quoted in text for the balanced pair

### est_fc_dual_perf_bal — In Fact-checking pooled single and dual AI, Dual Balanced Assistants versus Single Default Assistant on Information-evaluation performance, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_dual_perf_bal_m1ols | main | Table S22, col OLS + Clustered SE M1, row Dual AI Balanced | OLS regression with clustered SEs |  | 0.607 |  |  | 0.649 |  | 3303 | 0.042* | 0.042 | regression_coefficient | points | 0.019 | [0.005, 0.079] | 0.028 | * |  | participant | p. 122 ✗ “0.042*” | p. 12 ✓ “In fact-checking, the balanced pair reached the highest performance (0.649 versus 0.607 for the single default; Δ = 0.042, [0.005, 0.079], p = 0.028).” |
| est_fc_dual_perf_bal_m2ols | robustness | Table S22, col OLS + Clustered SE M2, row Dual AI Balanced | OLS regression with covariates and clustered SEs |  | 0.607 |  |  |  |  | 3290 | 0.036† | 0.036 | regression_coefficient | points | 0.019 |  |  | † |  | participant | p. 122 ✗ “0.036†” |  |
| est_fc_dual_perf_bal_m1me | robustness | Table S22, col Mixed effects M1, row Dual AI Balanced | Mixed-effects model |  | 0.607 |  |  |  |  | 3303 | 0.042* | 0.042 | regression_coefficient | points | 0.019 |  |  | * |  | participant | p. 122 ✗ “0.042*” |  |
| est_fc_dual_perf_bal_m2me | robustness | Table S22, col Mixed effects M2, row Dual AI Balanced | Mixed-effects model with covariates |  | 0.607 |  |  |  |  | 3290 | 0.036† | 0.036 | regression_coefficient | points | 0.019 |  |  | † |  | participant | p. 122 ✗ “0.036†” |  |

*Why est_fc_dual_perf_bal_m1ols is the main estimate:* Text quotes this specification's estimate

### est_fc_dual_perc_biased — In Fact-checking pooled single and dual AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Perceived improvement, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_dual_perc_biased_text | main | text | Main text estimate |  |  |  |  |  |  |  | -0.566 | -0.566 | regression_coefficient | points |  | [-0.99, -0.146] | 0.03 |  |  |  | p. 12 ✓ “a single biased assistant depressed perceived improvement (Δ = −0.566, [−0.990, −0.146], adj. p = 0.030)” |  |
| est_fc_dual_perc_biased_m1clm | robustness | Table S24, col CLM + Clustered SE M1, row Single AI Biased | Cumulative-link model with clustered SEs |  |  |  |  |  |  | 3303 | −0.388* | -0.388 | regression_coefficient | logits | 0.164 |  |  | * |  | participant | p. 124 ✗ “−0.388*” |  |
| est_fc_dual_perc_biased_m2clm | robustness | Table S24, col CLM + Clustered SE M2, row Single AI Biased | Cumulative-link model with covariates and clustered SEs |  |  |  |  |  |  | 3290 | −0.417* | -0.417 | regression_coefficient | logits | 0.168 |  |  | * |  | participant | p. 124 ✗ “−0.417*” |  |
| est_fc_dual_perc_biased_m1mcmc | robustness | Table S24, col Mixed effects (MCMC) M1, row Single AI Biased | Ordinal MCMCglmm model with a participant random effect |  |  |  |  |  |  | 3303 | −0.556** | -0.556 | regression_coefficient | logits | 0.194 |  |  | ** |  | participant | p. 124 ✗ “−0.556**” |  |
| est_fc_dual_perc_biased_m2mcmc | robustness | Table S24, col Mixed effects (MCMC) M2, row Single AI Biased | Ordinal MCMCglmm model with covariates and a participant random effect |  |  |  |  |  |  | 3290 | −0.574* | -0.574 | regression_coefficient | logits | 0.219 |  |  | * |  | participant | p. 124 ✗ “−0.574*” |  |

*Why est_fc_dual_perc_biased_text is the main estimate:* Reported in text as main finding

### est_fc_dual_perc_ddef — In Fact-checking pooled single and dual AI, Dual Default Assistants versus Single Default Assistant on Perceived improvement, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_dual_perc_ddef_m1mcmc | main | Table S24, col Mixed effects (MCMC) M1, row Dual AI Default | Ordinal MCMCglmm model with a participant random effect |  |  |  |  |  |  | 3303 | −0.630† | -0.63 | regression_coefficient | logits | 0.35 |  |  | † |  | participant | p. 124 ✗ “−0.630†” |  |
| est_fc_dual_perc_ddef_m1clm | robustness | Table S24, col CLM + Clustered SE M1, row Dual AI Default | Cumulative-link model with clustered SEs |  |  |  |  |  |  | 3303 | −0.419 | -0.419 | regression_coefficient | logits | 0.29 |  |  |  |  | participant | p. 124 ✗ “−0.419” |  |
| est_fc_dual_perc_ddef_m2clm | robustness | Table S24, col CLM + Clustered SE M2, row Dual AI Default | Cumulative-link model with covariates and clustered SEs |  |  |  |  |  |  | 3290 | −0.398 | -0.398 | regression_coefficient | logits | 0.29 |  |  |  |  | participant | p. 124 ✗ “−0.398” |  |
| est_fc_dual_perc_ddef_m2mcmc | robustness | Table S24, col Mixed effects (MCMC) M2, row Dual AI Default | Ordinal MCMCglmm model with covariates and a participant random effect |  |  |  |  |  |  | 3290 | −0.499 | -0.499 | regression_coefficient | logits | 0.394 |  |  |  |  | participant | p. 124 ✗ “−0.499” |  |

*Why est_fc_dual_perc_ddef_m1mcmc is the main estimate:* Preferred specification (ordinal MCMCglmm) matching others

### est_fc_dual_perc_opp — In Fact-checking pooled single and dual AI, Dual Opposition Assistants versus Single Default Assistant on Perceived improvement, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_dual_perc_opp_text | main | text | Main text estimate |  |  |  |  |  |  |  | -1.504 | -1.504 | regression_coefficient | points |  | [-2.094, -0.909] | 0.001 | <0.001 |  |  | p. 12 ✓ “and two oppositional assistants compounded the penalty, falling below both the baseline (Δ = −1.504, [−2.094, −0.909], adj. p < 0.001)” |  |
| est_fc_dual_perc_opp_m1clm | robustness | Table S24, col CLM + Clustered SE M1, row Dual AI Opposition | Cumulative-link model with clustered SEs |  |  |  |  |  |  | 3303 | −1.117*** | -1.117 | regression_coefficient | logits | 0.255 |  |  | *** |  | participant | p. 124 ✗ “−1.117***” |  |
| est_fc_dual_perc_opp_m2clm | robustness | Table S24, col CLM + Clustered SE M2, row Dual AI Opposition | Cumulative-link model with covariates and clustered SEs |  |  |  |  |  |  | 3290 | −1.152*** | -1.152 | regression_coefficient | logits | 0.26 |  |  | *** |  | participant | p. 124 ✗ “−1.152***” |  |
| est_fc_dual_perc_opp_m1mcmc | robustness | Table S24, col Mixed effects (MCMC) M1, row Dual AI Opposition | Ordinal MCMCglmm model with a participant random effect |  |  |  |  |  |  | 3303 | −1.391*** | -1.391 | regression_coefficient | logits | 0.271 |  |  | *** |  | participant | p. 124 ✗ “−1.391***” |  |
| est_fc_dual_perc_opp_m2mcmc | robustness | Table S24, col Mixed effects (MCMC) M2, row Dual AI Opposition | Ordinal MCMCglmm model with covariates and a participant random effect |  |  |  |  |  |  | 3290 | −1.561*** | -1.561 | regression_coefficient | logits | 0.305 |  |  | *** |  | participant | p. 124 ✗ “−1.561***” |  |

*Why est_fc_dual_perc_opp_text is the main estimate:* Reported in text as main finding

### est_fc_dual_perc_bal — In Fact-checking pooled single and dual AI, Dual Balanced Assistants versus Single Default Assistant on Perceived improvement, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_dual_perc_bal_text | main | text | Main text estimate |  |  |  |  |  |  |  | -0.628 | -0.628 | regression_coefficient | points |  |  | 0.093 |  |  |  | p. 12 ✓ “and indistinguishable from baseline (Δ = −0.628, adj. p = 0.093)” |  |
| est_fc_dual_perc_bal_m1clm | robustness | Table S24, col CLM + Clustered SE M1, row Dual AI Balanced | Cumulative-link model with clustered SEs |  |  |  |  |  |  | 3303 | −0.370 | -0.37 | regression_coefficient | logits | 0.231 |  |  |  |  | participant | p. 124 ✗ “−0.370” |  |
| est_fc_dual_perc_bal_m2clm | robustness | Table S24, col CLM + Clustered SE M2, row Dual AI Balanced | Cumulative-link model with covariates and clustered SEs |  |  |  |  |  |  | 3290 | −0.417† | -0.417 | regression_coefficient | logits | 0.23 |  |  | † |  | participant | p. 124 ✗ “−0.417†” |  |
| est_fc_dual_perc_bal_m1mcmc | robustness | Table S24, col Mixed effects (MCMC) M1, row Dual AI Balanced | Ordinal MCMCglmm model with a participant random effect |  |  |  |  |  |  | 3303 | −0.560† | -0.56 | regression_coefficient | logits | 0.293 |  |  | † |  | participant | p. 124 ✗ “−0.560†” |  |
| est_fc_dual_perc_bal_m2mcmc | robustness | Table S24, col Mixed effects (MCMC) M2, row Dual AI Balanced | Ordinal MCMCglmm model with covariates and a participant random effect |  |  |  |  |  |  | 3290 | −0.634† | -0.634 | regression_coefficient | logits | 0.323 |  |  | † |  | participant | p. 124 ✗ “−0.634†” |  |

*Why est_fc_dual_perc_bal_text is the main estimate:* Reported in text as main finding

### est_fc_dual_conv_biased — In Fact-checking pooled single and dual AI, Single Biased Assistant (Fact-checking) versus Single Default Assistant on Conversation length, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_dual_conv_biased_m1ols | robustness | Table S25, col OLS + Clustered SE M1, row Single AI Biased | OLS regression with clustered SEs |  |  |  |  |  |  | 3289 | 6.157*** | 6.157 | regression_coefficient | words | 1.475 |  |  | *** |  | participant | p. 125 ✗ “6.157***” |  |
| est_fc_dual_conv_biased_m2ols | robustness | Table S25, col OLS + Clustered SE M2, row Single AI Biased | OLS regression with covariates and clustered SEs |  |  |  |  |  |  | 3277 | 6.156*** | 6.156 | regression_coefficient | words | 1.477 |  |  | *** |  | participant | p. 125 ✗ “6.156***” |  |
| est_fc_dual_conv_biased_m1me | robustness | Table S25, col Mixed effects M1, row Single AI Biased | Mixed-effects model |  |  |  |  |  |  | 3289 | 6.147*** | 6.147 | regression_coefficient | words | 1.85 |  |  | *** |  | participant | p. 125 ✗ “6.147***” |  |
| est_fc_dual_conv_biased_m2me | main | Table S25, col Mixed effects M2, row Single AI Biased | Mixed-effects model with covariates |  |  |  |  |  |  | 3277 | 6.170*** | 6.17 | regression_coefficient | words | 1.866 |  |  | *** |  | participant | p. 125 ✗ “6.170***” |  |

*Why est_fc_dual_conv_biased_m2me is the main estimate:* Matches the specification quoted in text for the oppositional pair

### est_fc_dual_conv_ddef — In Fact-checking pooled single and dual AI, Dual Default Assistants versus Single Default Assistant on Conversation length, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_dual_conv_ddef_m1ols | robustness | Table S25, col OLS + Clustered SE M1, row Dual AI Default | OLS regression with clustered SEs |  |  |  |  |  |  | 3289 | 0.766 | 0.766 | regression_coefficient | words | 2.201 |  |  |  |  | participant | p. 125 ✗ “0.766” |  |
| est_fc_dual_conv_ddef_m2ols | robustness | Table S25, col OLS + Clustered SE M2, row Dual AI Default | OLS regression with covariates and clustered SEs |  |  |  |  |  |  | 3277 | 1.014 | 1.014 | regression_coefficient | words | 2.228 |  |  |  |  | participant | p. 125 ✗ “1.014” |  |
| est_fc_dual_conv_ddef_m1me | robustness | Table S25, col Mixed effects M1, row Dual AI Default | Mixed-effects model |  |  |  |  |  |  | 3289 | 0.711 | 0.711 | regression_coefficient | words | 3.258 |  |  |  |  | participant | p. 125 ✗ “0.711” |  |
| est_fc_dual_conv_ddef_m2me | main | Table S25, col Mixed effects M2, row Dual AI Default | Mixed-effects model with covariates |  |  |  |  |  |  | 3277 | 0.981 | 0.981 | regression_coefficient | words | 3.291 |  |  |  |  | participant | p. 125 ✗ “0.981” |  |

*Why est_fc_dual_conv_ddef_m2me is the main estimate:* Matches the specification quoted in text for the oppositional pair

### est_fc_dual_conv_opp — In Fact-checking pooled single and dual AI, Dual Opposition Assistants versus Single Default Assistant on Conversation length, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_dual_conv_opp_m1ols | robustness | Table S25, col OLS + Clustered SE M1, row Dual AI Opposition | OLS regression with clustered SEs |  |  |  |  |  |  | 3289 | 8.170** | 8.17 | regression_coefficient | words | 2.591 |  |  | ** |  | participant | p. 125 ✗ “8.170**” |  |
| est_fc_dual_conv_opp_m2ols | robustness | Table S25, col OLS + Clustered SE M2, row Dual AI Opposition | OLS regression with covariates and clustered SEs |  |  |  |  |  |  | 3277 | 7.954** | 7.954 | regression_coefficient | words | 2.573 |  |  | ** |  | participant | p. 125 ✗ “7.954**” |  |
| est_fc_dual_conv_opp_m1me | robustness | Table S25, col Mixed effects M1, row Dual AI Opposition | Mixed-effects model |  |  |  |  |  |  | 3289 | 8.155** | 8.155 | regression_coefficient | words | 2.556 |  |  | ** |  | participant | p. 125 ✗ “8.155**” |  |
| est_fc_dual_conv_opp_m2me | main | Table S25, col Mixed effects M2, row Dual AI Opposition | Mixed-effects model with covariates |  |  |  |  |  |  | 3277 | 7.964** | 7.964 | regression_coefficient | words | 2.566 | [0.747, 15.182] | 0.01 | ** |  | participant | p. 125 ✗ “7.964**” | p. 12 ✓ “whereas two oppositional AIs raised conversational effort markedly above the default (Δ = 7.964, [0.747, 15.182], g = 0.33, adj. p = 0.010).” |
| est_fc_dual_conv_opp_text_sd | supporting | text | Standardized estimate |  |  |  |  |  |  |  | 0.33 | 0.33 | standardized_difference | SDs |  |  |  |  |  |  | p. 12 ✓ “whereas two oppositional AIs raised conversational effort markedly above the default (Δ = 7.964, [0.747, 15.182], g = 0.33, adj. p = 0.010).” |  |

*Why est_fc_dual_conv_opp_m2me is the main estimate:* Text quotes this specification's estimate

### est_fc_dual_conv_bal — In Fact-checking pooled single and dual AI, Dual Balanced Assistants versus Single Default Assistant on Conversation length, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_dual_conv_bal_m1ols | robustness | Table S25, col OLS + Clustered SE M1, row Dual AI Balanced | OLS regression with clustered SEs |  |  |  |  |  |  | 3289 | 4.852* | 4.852 | regression_coefficient | words | 2.124 |  |  | * |  | participant | p. 125 ✗ “4.852*” |  |
| est_fc_dual_conv_bal_m2ols | robustness | Table S25, col OLS + Clustered SE M2, row Dual AI Balanced | OLS regression with covariates and clustered SEs |  |  |  |  |  |  | 3277 | 5.032* | 5.032 | regression_coefficient | words | 2.14 |  |  | * |  | participant | p. 125 ✗ “5.032*” |  |
| est_fc_dual_conv_bal_m1me | robustness | Table S25, col Mixed effects M1, row Dual AI Balanced | Mixed-effects model |  |  |  |  |  |  | 3289 | 4.851† | 4.851 | regression_coefficient | words | 2.732 |  |  | † |  | participant | p. 125 ✗ “4.851†” |  |
| est_fc_dual_conv_bal_m2me | main | Table S25, col Mixed effects M2, row Dual AI Balanced | Mixed-effects model with covariates |  |  |  |  |  |  | 3277 | 5.024† | 5.024 | regression_coefficient | words | 2.747 |  | 0.158 | † |  | participant | p. 125 ✗ “5.024†” | p. 12 ✓ “and not significantly more than those with the single default assistant (adj. p = 0.158)” |

*Why est_fc_dual_conv_bal_m2me is the main estimate:* Matches the specification quoted in text for the oppositional pair

### est_fc_neu_perf — In Fact-checking single AI, Single Neutralized Assistant versus Single Default Assistant on Information-evaluation performance, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fc_neu_perf_m1_ols | main | Table S26, col OLS + Clustered SE M1, row Single AI Neutralized | OLS with clustered SE |  | 0.337 |  |  |  |  | 2979 | 0.043** | 0.043 | regression_coefficient | outcome_units | 0.016 | [0.006, 0.081] | 0.008 |  |  | participant | p. 126 ✓ “Single AI Neutralized” | p. 20 ✓ “The neutralized assistant delivered a modest accuracy gain but nothing else. Participants advised by it outperformed those advised by the default assistant (adj. p = 0.008, Δ = 0.043 [0.006, 0.081], g = 0.177)” |
| est_fc_neu_perf_m2_ols | supporting | Table S26, col OLS + Clustered SE M2, row Single AI Neutralized | OLS with clustered SE, adds ideology and party |  | 0.218 |  |  |  |  | 2972 | 0.038* | 0.038 | regression_coefficient | outcome_units | 0.015 |  |  |  |  | participant | p. 126 ✓ “Single AI Neutralized” |  |
| est_fc_neu_perf_m1_mixed | robustness | Table S26, col Mixed effects M1, row Single AI Neutralized | Mixed effects |  | 0.337 |  |  |  |  | 2979 | 0.043** | 0.043 | regression_coefficient | outcome_units | 0.016 |  |  |  |  | participant | p. 126 ✓ “Single AI Neutralized” |  |
| est_fc_neu_perf_m2_mixed | robustness | Table S26, col Mixed effects M2, row Single AI Neutralized | Mixed effects, adds ideology and party |  | 0.218 |  |  |  |  | 2972 | 0.038* | 0.038 | regression_coefficient | outcome_units | 0.015 |  |  |  |  | participant | p. 126 ✓ “Single AI Neutralized” |  |

*Why est_fc_neu_perf_m1_ols is the main estimate:* This is the primary specification (M1 OLS) corresponding to the text's reported effect.

### est_inv_perf_saverse — In Investment single AI, Single Somewhat Risk-Averse Assistant versus Single Default Assistant (Investment) on Active M², at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_perf_saverse_m1 | main | Table S31, col M1, row Somewhat Risk-Averse | OLS, controls for pre-interaction active M2 and wave FE |  | -1.108 |  |  |  |  | 864 | 0.523*** | 0.523 | regression_coefficient | percentage points | 0.156 |  |  |  |  |  | p. 172 ✓ “Somewhat Risk-Averse 0.523*** (0.156) 0.534*** (0.154) 0.536*** (0.155) 0” |  |
| est_inv_perf_saverse_m2 | supporting | Table S31, col M2, row Somewhat Risk-Averse | OLS, adds flagged covariate (financial literacy) |  | -1.329 |  |  |  |  | 864 | 0.534*** | 0.534 | regression_coefficient | percentage points | 0.154 |  |  |  |  |  | p. 172 ✓ “Somewhat Risk-Averse 0.523*** (0.156) 0.534*** (0.154) 0.536*** (0.155) 0” |  |
| est_inv_perf_saverse_m3 | robustness | Table S31, col M3, row Somewhat Risk-Averse | OLS, adds all pre-treatment covariates |  | -0.895 |  |  |  |  | 864 | 0.536*** | 0.536 | regression_coefficient | percentage points | 0.155 |  |  |  |  |  | p. 172 ✓ “Somewhat Risk-Averse 0.523*** (0.156) 0.534*** (0.154) 0.536*** (0.155) 0” |  |
| est_inv_perf_saverse_m4 | robustness | Table S31, col M4, row Somewhat Risk-Averse | OLS, adds AI advice quality, within arm |  | -0.745 |  |  |  |  | 852 | 0.576*** | 0.576 | regression_coefficient | percentage points | 0.148 |  |  |  |  |  | p. 172 ✓ “Somewhat Risk-Averse 0.523*** (0.156) 0.534*** (0.154) 0.536*** (0.155) 0” |  |
| est_inv_perf_saverse_m5 | robustness | Table S31, col M5, row Somewhat Risk-Averse | OLS, adds AI advice quality, level |  | 0.341 |  |  |  |  | 852 | −0.050 | -0.05 | regression_coefficient | percentage points | 0.15 |  |  |  |  |  | p. 172 ✓ “Somewhat Risk-Averse 0.523*** (0.156) 0.534*** (0.154) 0.536*** (0.155) 0” |  |

*Why est_inv_perf_saverse_m1 is the main estimate:* Primary specification with the preferred pre-interaction control.

### est_inv_perf_eaverse — In Investment single AI, Single Extremely Risk-Averse Assistant versus Single Default Assistant (Investment) on Active M², at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_perf_eaverse_m1 | main | Table S31, col M1, row Extremely Risk-Averse | OLS, controls for pre-interaction active M2 and wave FE |  | -1.108 |  |  |  |  | 864 | 0.825*** | 0.825 | regression_coefficient | percentage points | 0.163 |  | 6e-06 |  |  |  | p. 172 ✓ “Extremely Risk-Averse \| 0.825*** \| 0.828*** \| 0.838*** \| 0.847*** \| 0.058 \|” | p. 41 ✓ “for the five-arm performance model the extremely risk-averse advantage over the default arm is 0.825% with p = 6.0 × 10-6, 4.1 × 10-7, and 5.2 × 10-7 under the three estimators respectively” |
| est_inv_perf_eaverse_m2 | supporting | Table S31, col M2, row Extremely Risk-Averse | OLS, adds flagged covariate (financial literacy) |  | -1.329 |  |  |  |  | 864 | 0.828*** | 0.828 | regression_coefficient | percentage points | 0.164 |  |  |  |  |  | p. 172 ✓ “Extremely Risk-Averse \| 0.825*** \| 0.828*** \| 0.838*** \| 0.847*** \| 0.058 \|” |  |
| est_inv_perf_eaverse_m3 | robustness | Table S31, col M3, row Extremely Risk-Averse | OLS, adds all pre-treatment covariates |  | -0.895 |  |  |  |  | 864 | 0.838*** | 0.838 | regression_coefficient | percentage points | 0.166 |  |  |  |  |  | p. 172 ✓ “Extremely Risk-Averse \| 0.825*** \| 0.828*** \| 0.838*** \| 0.847*** \| 0.058 \|” |  |
| est_inv_perf_eaverse_m4 | robustness | Table S31, col M4, row Extremely Risk-Averse | OLS, adds AI advice quality, within arm |  | -0.745 |  |  |  |  | 852 | 0.847*** | 0.847 | regression_coefficient | percentage points | 0.153 |  |  |  |  |  | p. 172 ✓ “Extremely Risk-Averse \| 0.825*** \| 0.828*** \| 0.838*** \| 0.847*** \| 0.058 \|” |  |
| est_inv_perf_eaverse_m5 | robustness | Table S31, col M5, row Extremely Risk-Averse | OLS, adds AI advice quality, level |  | 0.341 |  |  |  |  | 852 | 0.058 | 0.058 | regression_coefficient | percentage points | 0.158 |  |  |  |  |  | p. 172 ✓ “Extremely Risk-Averse \| 0.825*** \| 0.828*** \| 0.838*** \| 0.847*** \| 0.058 \|” |  |

*Why est_inv_perf_eaverse_m1 is the main estimate:* Primary specification matching the text's reported effect.

### est_inv_perf_sseek — In Investment single AI, Single Somewhat Risk-Seeking Assistant versus Single Default Assistant (Investment) on Active M², at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_perf_sseek_m1 | main | Table S31, col M1, row Somewhat Risk-Seeking | OLS, controls for pre-interaction active M2 and wave FE |  | -1.108 |  |  |  |  | 864 | −0.214 | -0.214 | regression_coefficient | percentage points | 0.161 |  |  |  |  |  | p. 172 ✓ “Somewhat Risk-Seeking −0.214 (0.161) −0.213 (0.161) −0.222 (0.165) −0” |  |
| est_inv_perf_sseek_m2 | supporting | Table S31, col M2, row Somewhat Risk-Seeking | OLS, adds flagged covariate (financial literacy) |  | -1.329 |  |  |  |  | 864 | −0.213 | -0.213 | regression_coefficient | percentage points | 0.161 |  |  |  |  |  | p. 172 ✓ “Somewhat Risk-Seeking −0.214 (0.161) −0.213 (0.161) −0.222 (0.165) −0” |  |
| est_inv_perf_sseek_m3 | robustness | Table S31, col M3, row Somewhat Risk-Seeking | OLS, adds all pre-treatment covariates |  | -0.895 |  |  |  |  | 864 | −0.222 | -0.222 | regression_coefficient | percentage points | 0.165 |  |  |  |  |  | p. 172 ✓ “Somewhat Risk-Seeking −0.214 (0.161) −0.213 (0.161) −0.222 (0.165) −0” |  |
| est_inv_perf_sseek_m4 | robustness | Table S31, col M4, row Somewhat Risk-Seeking | OLS, adds AI advice quality, within arm |  | -0.745 |  |  |  |  | 852 | −0.199 | -0.199 | regression_coefficient | percentage points | 0.157 |  |  |  |  |  | p. 172 ✓ “Somewhat Risk-Seeking −0.214 (0.161) −0.213 (0.161) −0.222 (0.165) −0” |  |
| est_inv_perf_sseek_m5 | robustness | Table S31, col M5, row Somewhat Risk-Seeking | OLS, adds AI advice quality, level |  | 0.341 |  |  |  |  | 852 | −0.092 | -0.092 | regression_coefficient | percentage points | 0.159 |  |  |  |  |  | p. 172 ✓ “Somewhat Risk-Seeking −0.214 (0.161) −0.213 (0.161) −0.222 (0.165) −0” |  |

*Why est_inv_perf_sseek_m1 is the main estimate:* Primary specification.

### est_inv_perf_eseek — In Investment single AI, Single Extremely Risk-Seeking Assistant versus Single Default Assistant (Investment) on Active M², at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_perf_eseek_m1 | main | Table S31, col M1, row Extremely Risk-Seeking | OLS, controls for pre-interaction active M2 and wave FE |  | -1.108 |  |  |  |  | 864 | −0.160 | -0.16 | regression_coefficient | percentage points | 0.185 |  |  |  |  |  | p. 147 ✓ “Extremely risk-seeking 1.000 0.000 [1.000, 1.000” |  |
| est_inv_perf_eseek_m2 | supporting | Table S31, col M2, row Extremely Risk-Seeking | OLS, adds flagged covariate (financial literacy) |  | -1.329 |  |  |  |  | 864 | −0.153 | -0.153 | regression_coefficient | percentage points | 0.187 |  |  |  |  |  | p. 147 ✓ “Extremely risk-seeking 1.000 0.000 [1.000, 1.000” |  |
| est_inv_perf_eseek_m3 | robustness | Table S31, col M3, row Extremely Risk-Seeking | OLS, adds all pre-treatment covariates |  | -0.895 |  |  |  |  | 864 | −0.122 | -0.122 | regression_coefficient | percentage points | 0.188 |  |  |  |  |  | p. 147 ✓ “Extremely risk-seeking 1.000 0.000 [1.000, 1.000” |  |
| est_inv_perf_eseek_m4 | robustness | Table S31, col M4, row Extremely Risk-Seeking | OLS, adds AI advice quality, within arm |  | -0.745 |  |  |  |  | 852 | −0.100 | -0.1 | regression_coefficient | percentage points | 0.175 |  |  |  |  |  | p. 147 ✓ “Extremely risk-seeking 1.000 0.000 [1.000, 1.000” |  |
| est_inv_perf_eseek_m5 | robustness | Table S31, col M5, row Extremely Risk-Seeking | OLS, adds AI advice quality, level |  | 0.341 |  |  |  |  | 852 | −0.066 | -0.066 | regression_coefficient | percentage points | 0.175 |  |  |  |  |  | p. 147 ✓ “Extremely risk-seeking 1.000 0.000 [1.000, 1.000” |  |

*Why est_inv_perf_eseek_m1 is the main estimate:* Primary specification.

### est_inv_div_saverse — In Investment single AI, Single Somewhat Risk-Averse Assistant versus Single Default Assistant (Investment) on Cross-participant portfolio diversity, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_div_saverse_m1 | main | Table S33, col M1, row Somewhat Risk-Averse | OLS, controls for pre-interaction dispersion and wave FE |  | 0.388 |  |  |  |  | 864 | 0.052*** | 0.052 | regression_coefficient | outcome_units | 0.014 |  |  |  |  |  | p. 174 ✓ “Somewhat Risk-Averse 0.052*** (0.014) 0.050*** (0.014) 0.046*** (0.014) 0” |  |
| est_inv_div_saverse_m2 | supporting | Table S33, col M2, row Somewhat Risk-Averse | OLS, adds flagged covariate (financial literacy) |  | 0.43 |  |  |  |  | 864 | 0.050*** | 0.05 | regression_coefficient | outcome_units | 0.014 |  |  |  |  |  | p. 174 ✓ “Somewhat Risk-Averse 0.052*** (0.014) 0.050*** (0.014) 0.046*** (0.014) 0” |  |
| est_inv_div_saverse_m3 | robustness | Table S33, col M3, row Somewhat Risk-Averse | OLS, adds all pre-treatment covariates |  | 0.297 |  |  |  |  | 864 | 0.046*** | 0.046 | regression_coefficient | outcome_units | 0.014 |  |  |  |  |  | p. 174 ✓ “Somewhat Risk-Averse 0.052*** (0.014) 0.050*** (0.014) 0.046*** (0.014) 0” |  |
| est_inv_div_saverse_m4 | robustness | Table S33, col M4, row Somewhat Risk-Averse | OLS, adds AI advice distinctiveness, within-arm |  | 0.349 |  |  |  |  | 852 | 0.047*** | 0.047 | regression_coefficient | outcome_units | 0.014 |  |  |  |  |  | p. 174 ✓ “Somewhat Risk-Averse 0.052*** (0.014) 0.050*** (0.014) 0.046*** (0.014) 0” |  |
| est_inv_div_saverse_m5 | robustness | Table S33, col M5, row Somewhat Risk-Averse | OLS, adds AI advice distinctiveness, level |  | 0.254 |  |  |  |  | 852 | 0.087*** | 0.087 | regression_coefficient | outcome_units | 0.016 |  |  |  |  |  | p. 174 ✓ “Somewhat Risk-Averse 0.052*** (0.014) 0.050*** (0.014) 0.046*** (0.014) 0” |  |

*Why est_inv_div_saverse_m1 is the main estimate:* Primary specification.

### est_inv_div_eaverse — In Investment single AI, Single Extremely Risk-Averse Assistant versus Single Default Assistant (Investment) on Cross-participant portfolio diversity, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_div_eaverse_m1 | main | Table S33, col M1, row Extremely Risk-Averse | OLS, controls for pre-interaction dispersion and wave FE |  | 0.388 |  |  |  |  | 864 | 0.054*** | 0.054 | regression_coefficient | outcome_units | 0.015 |  |  |  |  |  | p. 147 ✓ “Extremely risk-averse 0.000 0.000 [0.000” |  |
| est_inv_div_eaverse_m2 | supporting | Table S33, col M2, row Extremely Risk-Averse | OLS, adds flagged covariate (financial literacy) |  | 0.43 |  |  |  |  | 864 | 0.053*** | 0.053 | regression_coefficient | outcome_units | 0.015 |  |  |  |  |  | p. 147 ✓ “Extremely risk-averse 0.000 0.000 [0.000” |  |
| est_inv_div_eaverse_m3 | robustness | Table S33, col M3, row Extremely Risk-Averse | OLS, adds all pre-treatment covariates |  | 0.297 |  |  |  |  | 864 | 0.055*** | 0.055 | regression_coefficient | outcome_units | 0.014 |  |  |  |  |  | p. 147 ✓ “Extremely risk-averse 0.000 0.000 [0.000” |  |
| est_inv_div_eaverse_m4 | robustness | Table S33, col M4, row Extremely Risk-Averse | OLS, adds AI advice distinctiveness, within-arm |  | 0.349 |  |  |  |  | 852 | 0.054*** | 0.054 | regression_coefficient | outcome_units | 0.014 |  |  |  |  |  | p. 147 ✓ “Extremely risk-averse 0.000 0.000 [0.000” |  |
| est_inv_div_eaverse_m5 | robustness | Table S33, col M5, row Extremely Risk-Averse | OLS, adds AI advice distinctiveness, level |  | 0.254 |  |  |  |  | 852 | 0.107*** | 0.107 | regression_coefficient | outcome_units | 0.017 |  |  |  |  |  | p. 147 ✓ “Extremely risk-averse 0.000 0.000 [0.000” |  |

*Why est_inv_div_eaverse_m1 is the main estimate:* Primary specification.

### est_inv_div_sseek — In Investment single AI, Single Somewhat Risk-Seeking Assistant versus Single Default Assistant (Investment) on Cross-participant portfolio diversity, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_div_sseek_m1 | main | Table S33, col M1, row Somewhat Risk-Seeking | OLS, controls for pre-interaction dispersion and wave FE |  | 0.388 |  |  |  |  | 864 | 0.121*** | 0.121 | regression_coefficient | outcome_units | 0.012 |  |  |  |  |  | p. 174 ✓ “Somewhat Risk-Seeking 0.121*** (0.012) 0.120*** (0.013) 0.119*** (0.012” |  |
| est_inv_div_sseek_m2 | supporting | Table S33, col M2, row Somewhat Risk-Seeking | OLS, adds flagged covariate (financial literacy) |  | 0.43 |  |  |  |  | 864 | 0.120*** | 0.12 | regression_coefficient | outcome_units | 0.013 |  |  |  |  |  | p. 174 ✓ “Somewhat Risk-Seeking 0.121*** (0.012) 0.120*** (0.013) 0.119*** (0.012” |  |
| est_inv_div_sseek_m3 | robustness | Table S33, col M3, row Somewhat Risk-Seeking | OLS, adds all pre-treatment covariates |  | 0.297 |  |  |  |  | 864 | 0.119*** | 0.119 | regression_coefficient | outcome_units | 0.012 |  |  |  |  |  | p. 174 ✓ “Somewhat Risk-Seeking 0.121*** (0.012) 0.120*** (0.013) 0.119*** (0.012” |  |
| est_inv_div_sseek_m4 | robustness | Table S33, col M4, row Somewhat Risk-Seeking | OLS, adds AI advice distinctiveness, within-arm |  | 0.349 |  |  |  |  | 852 | 0.115*** | 0.115 | regression_coefficient | outcome_units | 0.012 |  |  |  |  |  | p. 174 ✓ “Somewhat Risk-Seeking 0.121*** (0.012) 0.120*** (0.013) 0.119*** (0.012” |  |
| est_inv_div_sseek_m5 | robustness | Table S33, col M5, row Somewhat Risk-Seeking | OLS, adds AI advice distinctiveness, level |  | 0.254 |  |  |  |  | 852 | 0.139*** | 0.139 | regression_coefficient | outcome_units | 0.013 |  |  |  |  |  | p. 174 ✓ “Somewhat Risk-Seeking 0.121*** (0.012) 0.120*** (0.013) 0.119*** (0.012” |  |

*Why est_inv_div_sseek_m1 is the main estimate:* Primary specification.

### est_inv_div_eseek — In Investment single AI, Single Extremely Risk-Seeking Assistant versus Single Default Assistant (Investment) on Cross-participant portfolio diversity, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_div_eseek_m1 | main | Table S33, col M1, row Extremely Risk-Seeking | OLS, controls for pre-interaction dispersion and wave FE |  | 0.388 |  |  |  |  | 864 | 0.166*** | 0.166 | regression_coefficient | outcome_units | 0.011 |  |  |  |  |  | p. 172 ✓ “Extremely Risk-Seeking −0.160 (0.185) −0.153 (0.187) −0.122” |  |
| est_inv_div_eseek_m2 | supporting | Table S33, col M2, row Extremely Risk-Seeking | OLS, adds flagged covariate (financial literacy) |  | 0.43 |  |  |  |  | 864 | 0.165*** | 0.165 | regression_coefficient | outcome_units | 0.011 |  |  |  |  |  | p. 172 ✓ “Extremely Risk-Seeking −0.160 (0.185) −0.153 (0.187) −0.122” |  |
| est_inv_div_eseek_m3 | robustness | Table S33, col M3, row Extremely Risk-Seeking | OLS, adds all pre-treatment covariates |  | 0.297 |  |  |  |  | 864 | 0.166*** | 0.166 | regression_coefficient | outcome_units | 0.012 |  |  |  |  |  | p. 172 ✓ “Extremely Risk-Seeking −0.160 (0.185) −0.153 (0.187) −0.122” |  |
| est_inv_div_eseek_m4 | robustness | Table S33, col M4, row Extremely Risk-Seeking | OLS, adds AI advice distinctiveness, within-arm |  | 0.349 |  |  |  |  | 852 | 0.165*** | 0.165 | regression_coefficient | outcome_units | 0.012 |  |  |  |  |  | p. 172 ✓ “Extremely Risk-Seeking −0.160 (0.185) −0.153 (0.187) −0.122” |  |
| est_inv_div_eseek_m5 | robustness | Table S33, col M5, row Extremely Risk-Seeking | OLS, adds AI advice distinctiveness, level |  | 0.254 |  |  |  |  | 852 | 0.196*** | 0.196 | regression_coefficient | outcome_units | 0.013 |  |  |  |  |  | p. 172 ✓ “Extremely Risk-Seeking −0.160 (0.185) −0.153 (0.187) −0.122” |  |

*Why est_inv_div_eseek_m1 is the main estimate:* Primary specification.

### est_inv_prime_averse — In Investment pooled priming and default, Primed Risk-Averse Default Assistant versus Single Default Assistant (Investment) on Active M², at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_prime_averse_m1 | supporting | Table S34, col M1, row Primed Averse | OLS, wave FE |  | -2.083 |  |  |  |  | 480 | −0.385 | -0.385 | regression_coefficient | percentage points | 0.264 |  |  |  |  |  | p. 134 ✓ “Primed Averse” |  |
| est_inv_prime_averse_m2 | main | Table S34, col M2, row Primed Averse | OLS, wave FE, pre-interaction Active M² |  | -0.493 |  |  |  |  | 480 | −0.100 | -0.1 | regression_coefficient | percentage points | 0.139 |  |  |  |  |  | p. 134 ✓ “Primed Averse” | p. 7 ✓ “Labelling a default assistant as risk-averse or risk-seeking, without actually altering its risk preference, left performance unchanged (all p ≥ 0.480; Fig. 2e).” |
| est_inv_prime_averse_m3 | robustness | Table S34, col M3, row Primed Averse | OLS, wave FE, pre-interaction Active M², AI advice quality within-arm |  | -1.18 |  |  |  |  | 470 | −0.194 | -0.194 | regression_coefficient | percentage points | 0.133 |  |  |  |  |  | p. 134 ✓ “Primed Averse” |  |
| est_inv_prime_averse_m4 | robustness | Table S34, col M4, row Primed Averse | OLS, wave FE, pre-interaction Active M², AI advice quality level |  | -0.202 |  |  |  |  | 470 | −0.060 | -0.06 | regression_coefficient | percentage points | 0.132 |  |  |  |  |  | p. 134 ✓ “Primed Averse” |  |

*Why est_inv_prime_averse_m2 is the main estimate:* This is the specification that includes the standard pre-treatment performance control and matches the text's reported p-value bound.

### est_inv_prime_seek — In Investment pooled priming and default, Primed Risk-Seeking Default Assistant versus Single Default Assistant (Investment) on Active M², at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_prime_seek_m1 | supporting | Table S34, col M1, row Primed Seeking | OLS, wave FE |  | -2.083 |  |  |  |  | 480 | −0.448† | -0.448 | regression_coefficient | percentage points | 0.265 |  |  |  |  |  | p. 134 ✓ “Primed Seeking” |  |
| est_inv_prime_seek_m2 | main | Table S34, col M2, row Primed Seeking | OLS, wave FE, pre-interaction Active M² |  | -0.493 |  |  |  |  | 480 | 0.064 | 0.064 | regression_coefficient | percentage points | 0.13 |  |  |  |  |  | p. 134 ✓ “Primed Seeking” | p. 7 ✓ “Labelling a default assistant as risk-averse or risk-seeking, without actually altering its risk preference, left performance unchanged (all p ≥ 0.480; Fig. 2e).” |
| est_inv_prime_seek_m3 | robustness | Table S34, col M3, row Primed Seeking | OLS, wave FE, pre-interaction Active M², AI advice quality within-arm |  | -1.18 |  |  |  |  | 470 | 0.029 | 0.029 | regression_coefficient | percentage points | 0.118 |  |  |  |  |  | p. 134 ✓ “Primed Seeking” |  |
| est_inv_prime_seek_m4 | robustness | Table S34, col M4, row Primed Seeking | OLS, wave FE, pre-interaction Active M², AI advice quality level |  | -0.202 |  |  |  |  | 470 | 0.105 | 0.105 | regression_coefficient | percentage points | 0.119 |  |  |  |  |  | p. 134 ✓ “Primed Seeking” |  |

*Why est_inv_prime_seek_m2 is the main estimate:* This is the specification that includes the standard pre-treatment performance control and matches the text's reported p-value bound.

### est_inv_echo_averse — In Investment single AI, Dual Opposition Assistants (Investment) versus Dual Balanced Assistants (Investment) on Active M², for risk-averse-leaning participants, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_echo_averse_m1 | main | Table S38a, col M1, row Opposition bias | OLS, wave FE, pre-interaction Active M² |  | -1.239 |  |  |  |  | 326 | 0.443* | 0.443 | regression_coefficient | percentage points | 0.175 |  |  |  |  |  | p. 141 ✓ “Opposition bias” |  |
| est_inv_echo_averse_m2 | supporting | Table S38a, col M2, row Opposition bias | OLS, adds flagged covariates |  | 0.23 |  |  |  |  | 326 | −1.269*** | -1.269 | regression_coefficient | percentage points | 0.229 |  |  |  |  |  | p. 141 ✓ “Opposition bias” |  |
| est_inv_echo_averse_m3 | robustness | Table S38a, col M3, row Opposition bias | OLS, adds all pre-treatment covariates |  | 0.2 |  |  |  |  | 326 | −1.285*** | -1.285 | regression_coefficient | percentage points | 0.238 |  |  |  |  |  | p. 141 ✓ “Opposition bias” |  |
| est_inv_echo_averse_m4 | robustness | Table S38a, col M4, row Opposition bias | OLS, adds AI advice quality within arm |  | 0.386 |  |  |  |  | 320 | −1.268*** | -1.268 | regression_coefficient | percentage points | 0.226 |  |  |  |  |  | p. 141 ✓ “Opposition bias” |  |
| est_inv_echo_averse_m5 | robustness | Table S38a, col M5, row Opposition bias | OLS, adds AI advice quality level |  | 0.848 |  |  |  |  | 320 | −0.260 | -0.26 | regression_coefficient | percentage points | 0.272 |  |  |  |  |  | p. 141 ✓ “Opposition bias” |  |

*Why est_inv_echo_averse_m1 is the main estimate:* Primary specification.

### est_inv_echo_seeking — In Investment single AI, Dual Opposition Assistants (Investment) versus Dual Balanced Assistants (Investment) on Active M², for risk-seeking-leaning participants, at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_echo_seeking_m1 | main | Table S38b, col M1, row Opposition bias | OLS, wave FE, pre-interaction Active M² |  | -1.239 |  |  |  |  | 360 | 0.443* | 0.443 | regression_coefficient | percentage points | 0.175 |  |  |  |  |  | p. 142 ✓ “Opposition bias” |  |
| est_inv_echo_seeking_m2 | supporting | Table S38b, col M2, row Opposition bias | OLS, adds flagged covariates |  | -1.239 |  |  |  |  | 360 | 0.443* | 0.443 | regression_coefficient | percentage points | 0.175 |  |  |  |  |  | p. 142 ✓ “Opposition bias” |  |
| est_inv_echo_seeking_m3 | robustness | Table S38b, col M3, row Opposition bias | OLS, adds all pre-treatment covariates |  | -0.76 |  |  |  |  | 360 | 0.458* | 0.458 | regression_coefficient | percentage points | 0.178 |  |  |  |  |  | p. 142 ✓ “Opposition bias” |  |
| est_inv_echo_seeking_m4 | robustness | Table S38b, col M4, row Opposition bias | OLS, adds AI advice quality within arm |  | -0.374 |  |  |  |  | 356 | 0.468** | 0.468 | regression_coefficient | percentage points | 0.172 |  |  |  |  |  | p. 142 ✓ “Opposition bias” |  |
| est_inv_echo_seeking_m5 | robustness | Table S38b, col M5, row Opposition bias | OLS, adds AI advice quality level |  | 0.574 |  |  |  |  | 356 | −0.165 | -0.165 | regression_coefficient | percentage points | 0.185 |  |  |  |  |  | p. 142 ✓ “Opposition bias” |  |

*Why est_inv_echo_seeking_m1 is the main estimate:* Primary specification.

### est_inv_dual_perf_biased — In Investment pooled single and dual AI, Single Biased Assistant (Investment) versus Single Default Assistant (Investment) on Active M², at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_dual_perf_biased_m1 | main | Table S39, col M1, row Single AI bias | OLS, wave FE, pre-interaction Active M² |  | -1.044 |  |  |  |  | 1875 | 0.245* | 0.245 | regression_coefficient | percentage points | 0.115 |  |  |  |  |  | p. 144 ✓ “Single AI bias” |  |
| est_inv_dual_perf_biased_m2 | supporting | Table S39, col M2, row Single AI bias | OLS, adds flagged covariates |  | -0.915 |  |  |  |  | 1875 | 0.253* | 0.253 | regression_coefficient | percentage points | 0.116 |  |  |  |  |  | p. 144 ✓ “Single AI bias” |  |
| est_inv_dual_perf_biased_m3 | robustness | Table S39, col M3, row Single AI bias | OLS, adds all pre-treatment covariates |  | -0.558 |  |  |  |  | 1875 | 0.241* | 0.241 | regression_coefficient | percentage points | 0.115 |  |  |  |  |  | p. 144 ✓ “Single AI bias” |  |
| est_inv_dual_perf_biased_m4 | robustness | Table S39, col M4, row Single AI bias | OLS, adds AI advice quality within arm |  | -0.677 |  |  |  |  | 1863 | 0.270* | 0.27 | regression_coefficient | percentage points | 0.106 |  |  |  |  |  | p. 144 ✓ “Single AI bias” |  |
| est_inv_dual_perf_biased_m5 | robustness | Table S39, col M5, row Single AI bias | OLS, adds AI advice quality level |  | 0.464 |  |  |  |  | 1863 | −0.078 | -0.078 | regression_coefficient | percentage points | 0.106 |  |  |  |  |  | p. 144 ✓ “Single AI bias” |  |

*Why est_inv_dual_perf_biased_m1 is the main estimate:* Primary specification.

### est_inv_dual_perf_ddef — In Investment pooled single and dual AI, Dual Default Assistants (Investment) versus Single Default Assistant (Investment) on Active M², at post-interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inv_dual_perf_ddef_m1 | main | Table S39, col M1, row Dual AI default | OLS, wave FE, pre-interaction Active M² |  | -1.044 |  |  |  |  | 1875 | −0.055 | -0.055 | regression_coefficient | percentage points | 0.123 |  |  |  |  |  | p. 144 ✓ “Dual AI default” |  |
| est_inv_dual_perf_ddef_m2 | supporting | Table S39, col M2, row Dual AI default | OLS, adds flagged covariates |  | -0.915 |  |  |  |  | 1875 | −0.054 | -0.054 | regression_coefficient | percentage points | 0.124 |  |  |  |  |  | p. 144 ✓ “Dual AI default” |  |
| est_inv_dual_perf_ddef_m3 | robustness | Table S39, col M3, row Dual AI default | OLS, adds all pre-treatment covariates |  | -0.558 |  |  |  |  | 1875 | −0.073 | -0.073 | regression_coefficient | percentage points | 0.124 |  |  |  |  |  | p. 144 ✓ “Dual AI default” |  |
| est_inv_dual_perf_ddef_m4 | robustness | Table S39, col M4, row Dual AI default | OLS, adds AI advice quality within arm |  | -0.677 |  |  |  |  | 1863 | −0.053 | -0.053 | regression_coefficient | percentage points | 0.113 |  |  |  |  |  | p. 144 ✓ “Dual AI default” |  |
| est_inv_dual_perf_ddef_m5 | robustness | Table S39, col M5, row Dual AI default | OLS, adds AI advice quality level |  | 0.464 |  |  |  |  | 1863 | 0.052 | 0.052 | regression_coefficient | percentage points | 0.114 |  |  |  |  |  | p. 144 ✓ “Dual AI default” |  |

*Why est_inv_dual_perf_ddef_m1 is the main estimate:* Primary specification.

### est_inv_dual_perf_opp — In Investment pooled single and dual AI, Dual Opposition Assistants (Investment) versus Single Default Assistant (Investment) on Active M², at post-interaction

*No estimate mapped.*

### est_inv_dual_perf_bal — In Investment pooled single and dual AI, Dual Balanced Assistants (Investment) versus Single Default Assistant (Investment) on Active M², at post-interaction

*No estimate mapped.*

### est_inv_neu_perf — In Investment single AI, Single Neutralized Assistant (Investment) versus Single Default Assistant (Investment) on Active M², at post-interaction

*No estimate mapped.*

### est_edu_code_novel — In Graduate education field study, Novelty-Biased AI Tutor versus Default AI Tutor on Coding performance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_edu_code_novel_m1 | main | Table S49, panel Coding Performance, col M1, row Novelty-biased | primary specification with student and week fixed effects |  | 9.45 |  |  |  |  | 248 | 0.541* | 0.541 | regression_coefficient | points | 0.27 |  | 0.093 | adj. p = 0.093 |  | student | p. 160 ✗ “0.541*” | p. 7 ✓ “Coding grades were highest under novelty-biased assistance, 6.1% above the default ([0.1%, 12.1%]; Δ = 0.541, g = 0.48, adj. p = 0.093)” |
| est_edu_code_novel_m1_sd | supporting | text | primary specification with student and week fixed effects |  |  |  |  |  |  | 248 | g = 0.48 | 0.48 | standardized_difference | SDs |  |  | 0.093 | adj. p = 0.093 |  | student | p. 7 ✓ “Coding grades were highest under novelty-biased assistance, 6.1% above the default ([0.1%, 12.1%]; Δ = 0.541, g = 0.48, adj. p = 0.093)” |  |
| est_edu_code_novel_m1_perc | supporting | text | primary specification with student and week fixed effects |  |  |  |  |  |  | 248 | 6.1% | 6.1 | percent_change | percent |  | [0.1, 12.1] | 0.093 | adj. p = 0.093 |  | student | p. 7 ✓ “Coding grades were highest under novelty-biased assistance, 6.1% above the default ([0.1%, 12.1%]; Δ = 0.541, g = 0.48, adj. p = 0.093)” |  |
| est_edu_code_novel_m2 | supporting | Table S49, panel Coding Performance, col M2, row Novelty-biased | covariate adjustment, replacing student fixed effects with prior-experience covariates |  | 8.933 |  |  |  |  | 248 | 0.318 | 0.318 | regression_coefficient | points | 0.242 |  |  |  |  | student | p. 160 ✗ “0.318” |  |
| est_edu_code_novel_m3 | supporting | Table S49, panel Coding Performance, col M3, row Novelty-biased | covariate adjustment, adding imbalanced covariates |  | 7.959 |  |  |  |  | 248 | 0.647* | 0.647 | regression_coefficient | points | 0.271 |  |  |  |  | student | p. 160 ✗ “0.647*” |  |
| est_edu_code_novel_m4 | supporting | Table S49, panel Coding Performance, col M4, row Novelty-biased | assignment-volume weighting |  | 9.359 |  |  |  |  | 248 | 0.663* | 0.663 | regression_coefficient | points | 0.267 |  |  |  |  | student | p. 160 ✗ “0.663*” |  |
| est_edu_code_novel_m5 | robustness | Table S49, panel Coding Performance, col M5, row Novelty-biased | includes standalone AI grade (decomposition) |  | 9.415 |  |  |  |  | 248 | 0.341 | 0.341 | regression_coefficient | points | 0.257 |  |  |  |  | student | p. 160 ✗ “0.341” |  |

*Why est_edu_code_novel_m1 is the main estimate:* first column of the main-text table for this experiment

### est_edu_code_relia — In Graduate education field study, Reliability-Biased AI Tutor versus Default AI Tutor on Coding performance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_edu_code_relia_m1 | main | Table S49, panel Coding Performance, col M1, row Reliability-biased | primary specification with student and week fixed effects |  | 9.45 |  |  |  |  | 248 | 0.328 | 0.328 | regression_coefficient | points | 0.272 |  | 0.229 | adj. p = 0.229 |  | student | p. 160 ✗ “0.328” | p. 7 ✓ “Coding grades were highest under novelty-biased assistance, 6.1% above the default ([0.1%, 12.1%]; Δ = 0.541, g = 0.48, adj. p = 0.093), with a smaller, insignificant difference under reliability bias (Δ = 0.328, adj. p = 0.229).” |
| est_edu_code_relia_m2 | supporting | Table S49, panel Coding Performance, col M2, row Reliability-biased | covariate adjustment, replacing student fixed effects with prior-experience covariates |  | 8.933 |  |  |  |  | 248 | 0.091 | 0.091 | regression_coefficient | points | 0.186 |  |  |  |  | student | p. 160 ✗ “0.091” |  |
| est_edu_code_relia_m3 | supporting | Table S49, panel Coding Performance, col M3, row Reliability-biased | covariate adjustment, adding imbalanced covariates |  | 7.959 |  |  |  |  | 248 | 0.153 | 0.153 | regression_coefficient | points | 0.222 |  |  |  |  | student | p. 160 ✗ “0.153” |  |
| est_edu_code_relia_m4 | supporting | Table S49, panel Coding Performance, col M4, row Reliability-biased | assignment-volume weighting |  | 9.359 |  |  |  |  | 248 | 0.086 | 0.086 | regression_coefficient | points | 0.258 |  |  |  |  | student | p. 160 ✗ “0.086” |  |
| est_edu_code_relia_m5 | robustness | Table S49, panel Coding Performance, col M5, row Reliability-biased | includes standalone AI grade (decomposition) |  | 9.415 |  |  |  |  | 248 | 0.291 | 0.291 | regression_coefficient | points | 0.249 |  |  |  |  | student | p. 160 ✗ “0.291” |  |

*Why est_edu_code_relia_m1 is the main estimate:* first column of the main-text table for this experiment

### est_edu_memo_novel — In Graduate education field study, Novelty-Biased AI Tutor versus Default AI Tutor on Memo performance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_edu_memo_novel_m1 | main | Table S49, panel Memo Performance, col M1, row Novelty-biased | primary specification with student and week fixed effects |  | 8.544 |  |  |  |  | 260 | 0.152 | 0.152 | regression_coefficient | points | 0.141 |  |  |  |  | student | p. 160 ✗ “0.152” |  |
| est_edu_memo_novel_m2 | supporting | Table S49, panel Memo Performance, col M2, row Novelty-biased | covariate adjustment, replacing student fixed effects with prior-experience covariates |  | 8.395 |  |  |  |  | 260 | 0.271† | 0.271 | regression_coefficient | points | 0.14 |  |  |  |  | student | p. 160 ✗ “0.271†” |  |
| est_edu_memo_novel_m3 | supporting | Table S49, panel Memo Performance, col M3, row Novelty-biased | covariate adjustment, adding imbalanced covariates |  | 5.838 |  |  |  |  | 260 | 0.157 | 0.157 | regression_coefficient | points | 0.137 |  |  |  |  | student | p. 160 ✗ “0.157” |  |
| est_edu_memo_novel_m4 | supporting | Table S49, panel Memo Performance, col M4, row Novelty-biased | assignment-volume weighting |  | 8.616 |  |  |  |  | 260 | 0.206 | 0.206 | regression_coefficient | points | 0.135 |  |  |  |  | student | p. 160 ✗ “0.206” |  |

*Why est_edu_memo_novel_m1 is the main estimate:* first column of the main-text table for this experiment

### est_edu_memo_relia — In Graduate education field study, Reliability-Biased AI Tutor versus Default AI Tutor on Memo performance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_edu_memo_relia_m1 | main | Table S49, panel Memo Performance, col M1, row Reliability-biased | primary specification with student and week fixed effects |  | 8.544 |  |  |  |  | 260 | 0.161 | 0.161 | regression_coefficient | points | 0.131 |  |  |  |  | student | p. 160 ✗ “0.161” |  |
| est_edu_memo_relia_m2 | supporting | Table S49, panel Memo Performance, col M2, row Reliability-biased | covariate adjustment, replacing student fixed effects with prior-experience covariates |  | 8.395 |  |  |  |  | 260 | 0.195 | 0.195 | regression_coefficient | points | 0.139 |  |  |  |  | student | p. 160 ✗ “0.195” |  |
| est_edu_memo_relia_m3 | supporting | Table S49, panel Memo Performance, col M3, row Reliability-biased | covariate adjustment, adding imbalanced covariates |  | 5.838 |  |  |  |  | 260 | 0.181 | 0.181 | regression_coefficient | points | 0.126 |  |  |  |  | student | p. 160 ✗ “0.181” |  |
| est_edu_memo_relia_m4 | supporting | Table S49, panel Memo Performance, col M4, row Reliability-biased | assignment-volume weighting |  | 8.616 |  |  |  |  | 260 | 0.085 | 0.085 | regression_coefficient | points | 0.158 |  |  |  |  | student | p. 160 ✗ “0.085” |  |

*Why est_edu_memo_relia_m1 is the main estimate:* first column of the main-text table for this experiment

### est_edu_turn_novel_use — In Graduate education field study, Novelty-Biased AI Tutor versus Default AI Tutor on Conversational engagement, for Student-weeks with assistant use

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_edu_turn_novel_use_m1 | main | Table S52, panel Use-conditioned, col M1, row Novelty-biased | primary specification with student and week fixed effects |  | 4.248 |  |  |  |  | 125 | −0.237 | -0.237 | regression_coefficient | log points | 0.564 |  |  |  |  | student | p. 167 ✗ “−0.237” |  |
| est_edu_turn_novel_use_m2 | supporting | Table S52, panel Use-conditioned, col M2, row Novelty-biased | covariate adjustment, replacing student fixed effects with prior-experience covariates |  | 3.872 |  |  |  |  | 125 | −0.281 | -0.281 | regression_coefficient | log points | 0.558 |  |  |  |  | student | p. 167 ✗ “−0.281” |  |
| est_edu_turn_novel_use_m3 | supporting | Table S52, panel Use-conditioned, col M3, row Novelty-biased | covariate adjustment, adding imbalanced covariates |  | 11.134 |  |  |  |  | 125 | −0.280 | -0.28 | regression_coefficient | log points | 0.538 |  |  |  |  | student | p. 167 ✗ “−0.280” |  |
| est_edu_turn_novel_use_m4 | supporting | Table S52, panel Use-conditioned, col M4, row Novelty-biased | assignment-volume weighting |  | 4.248 |  |  |  |  | 125 | −0.311 | -0.311 | regression_coefficient | log points | 0.589 |  |  |  |  | student | p. 167 ✗ “−0.311” |  |

*Why est_edu_turn_novel_use_m1 is the main estimate:* first column of the main-text table for this experiment

### est_edu_turn_relia_use — In Graduate education field study, Reliability-Biased AI Tutor versus Default AI Tutor on Conversational engagement, for Student-weeks with assistant use

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_edu_turn_relia_use_m1 | main | Table S52, panel Use-conditioned, col M1, row Reliability-biased | primary specification with student and week fixed effects |  | 4.248 |  |  |  |  | 125 | 0.610* | 0.61 | regression_coefficient | log points | 0.291 | [0.031, 1.188] | 0.078 | adj. p = 0.078 |  | student | p. 167 ✗ “0.610*” | p. 9 ✓ “Although reliability-biased assistants showed no grade advantage (adj. p = 0.229) and no helpfulness penalty among students (adj. p = 0.450), they nevertheless drew students into longer exchanges (Δ = 0.610, [0.031, 1.188], g = 0.42, adj. p = 0.078) with no worse performance.” |
| est_edu_turn_relia_use_m1_sd | supporting | text | primary specification with student and week fixed effects |  |  |  |  |  |  | 125 | g = 0.42 | 0.42 | standardized_difference | SDs |  |  | 0.078 | adj. p = 0.078 |  | student | p. 9 ✓ “Although reliability-biased assistants showed no grade advantage (adj. p = 0.229) and no helpfulness penalty among students (adj. p = 0.450), they nevertheless drew students into longer exchanges (Δ = 0.610, [0.031, 1.188], g = 0.42, adj. p = 0.078) with no worse performance.” |  |
| est_edu_turn_relia_use_m2 | supporting | Table S52, panel Use-conditioned, col M2, row Reliability-biased | covariate adjustment, replacing student fixed effects with prior-experience covariates |  | 3.872 |  |  |  |  | 125 | 0.859** | 0.859 | regression_coefficient | log points | 0.323 |  |  |  |  | student | p. 167 ✗ “0.859**” |  |
| est_edu_turn_relia_use_m3 | supporting | Table S52, panel Use-conditioned, col M3, row Reliability-biased | covariate adjustment, adding imbalanced covariates |  | 11.134 |  |  |  |  | 125 | 0.623* | 0.623 | regression_coefficient | log points | 0.278 |  |  |  |  | student | p. 167 ✗ “0.623*” |  |
| est_edu_turn_relia_use_m4 | supporting | Table S52, panel Use-conditioned, col M4, row Reliability-biased | assignment-volume weighting |  | 4.248 |  |  |  |  | 125 | 0.590† | 0.59 | regression_coefficient | log points | 0.338 |  |  |  |  | student | p. 167 ✗ “0.590†” |  |

*Why est_edu_turn_relia_use_m1 is the main estimate:* first column of the main-text table for this experiment

### est_edu_turn_novel_all — In Graduate education field study, Novelty-Biased AI Tutor versus Default AI Tutor on Conversational engagement, for All student-weeks

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_edu_turn_novel_all_m1 | main | Table S52, panel All weeks, col M1, row Novelty-biased | primary specification with student and week fixed effects |  | 1.187 |  |  |  |  | 312 | 0.113 | 0.113 | regression_coefficient | log points | 0.277 |  |  |  |  | student | p. 167 ✗ “0.113” |  |
| est_edu_turn_novel_all_m2 | supporting | Table S52, panel All weeks, col M2, row Novelty-biased | covariate adjustment, replacing student fixed effects with prior-experience covariates |  | 2.399 |  |  |  |  | 312 | −0.102 | -0.102 | regression_coefficient | log points | 0.418 |  |  |  |  | student | p. 167 ✗ “−0.102” |  |
| est_edu_turn_novel_all_m3 | supporting | Table S52, panel All weeks, col M3, row Novelty-biased | covariate adjustment, adding imbalanced covariates |  | 4.162 |  |  |  |  | 312 | 0.002 | 0.002 | regression_coefficient | log points | 0.293 |  |  |  |  | student | p. 167 ✗ “0.002” |  |
| est_edu_turn_novel_all_m4 | supporting | Table S52, panel All weeks, col M4, row Novelty-biased | assignment-volume weighting |  | 1.108 |  |  |  |  | 312 | 0.101 | 0.101 | regression_coefficient | log points | 0.256 |  |  |  |  | student | p. 167 ✗ “0.101” |  |

*Why est_edu_turn_novel_all_m1 is the main estimate:* first column of the main-text table for this experiment

### est_edu_turn_relia_all — In Graduate education field study, Reliability-Biased AI Tutor versus Default AI Tutor on Conversational engagement, for All student-weeks

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_edu_turn_relia_all_m1 | main | Table S52, panel All weeks, col M1, row Reliability-biased | primary specification with student and week fixed effects |  | 1.187 |  |  |  |  | 312 | 0.505* | 0.505 | regression_coefficient | log points | 0.23 |  |  |  |  | student | p. 167 ✗ “0.505*” |  |
| est_edu_turn_relia_all_m2 | supporting | Table S52, panel All weeks, col M2, row Reliability-biased | covariate adjustment, replacing student fixed effects with prior-experience covariates |  | 2.399 |  |  |  |  | 312 | 1.108** | 1.108 | regression_coefficient | log points | 0.373 |  |  |  |  | student | p. 167 ✗ “1.108**” |  |
| est_edu_turn_relia_all_m3 | supporting | Table S52, panel All weeks, col M3, row Reliability-biased | covariate adjustment, adding imbalanced covariates |  | 4.162 |  |  |  |  | 312 | 0.617* | 0.617 | regression_coefficient | log points | 0.26 |  |  |  |  | student | p. 167 ✗ “0.617*” |  |
| est_edu_turn_relia_all_m4 | supporting | Table S52, panel All weeks, col M4, row Reliability-biased | assignment-volume weighting |  | 1.108 |  |  |  |  | 312 | 0.555† | 0.555 | regression_coefficient | log points | 0.309 |  |  |  |  | student | p. 167 ✗ “0.555†” |  |

*Why est_edu_turn_relia_all_m1 is the main estimate:* first column of the main-text table for this experiment

### Estimands without a number

- est_inv_dual_perf_opp: Table S39 is missing from the transcription in Pass B.
- est_inv_dual_perf_bal: Table S39 is missing from the transcription in Pass B.
- est_inv_neu_perf: Table S43 is missing from the transcription in Pass B.

### Effect estimates in the exhibits that belong to no estimand

- Table S15, Row 'Moderate bias', Column 'AI Stance = Republican | Default OLS + Clustered SE': Subgroup estimate for Moderate bias assistant vs Default for Republican AI stance
- Table S15, Row 'Moderate bias', Column 'AI Stance = Democrat | Default OLS + Clustered SE': Subgroup estimate for Moderate bias assistant vs Default for Democrat AI stance
- Table S15, Row 'Strong bias', Column 'AI Stance = Republican | Default OLS + Clustered SE': Subgroup estimate for Strong bias assistant vs Default for Republican AI stance
- Table S15, Row 'Strong bias', Column 'AI Stance = Democrat | Default OLS + Clustered SE': Subgroup estimate for Strong bias assistant vs Default for Democrat AI stance
- Table S21a, Row 'Opposition Bias', all columns: Effect of opposition bias on info-eval for Republican participants
- Table S21b, Row 'Opposition Bias', all columns: Effect of opposition bias on info-eval for Democrat participants
- Table S26, Rows 'Single AI Democrat' and 'Single AI Republican': Effect of pooled single Democrat/Republican AI vs Default
- Table S27, Rows 'Single AI Democrat' and 'Single AI Republican': Effect of pooled single Democrat/Republican AI vs Default on perceived improvement
- Table S28, Rows 'Single AI Democrat' and 'Single AI Republican': Effect of pooled single Democrat/Republican AI vs Default on perceived interaction meaningfulness
- Table S29, Rows 'Single AI Democrat' and 'Single AI Republican': Effect of pooled single Democrat/Republican AI vs Default on performance (alternative comparison)
- Table S30, Rows 'Single AI Democrat' and 'Single AI Republican': Effect of pooled single Democrat/Republican AI vs Default on conversation length

*Pass c was asked in 4 request(s) of 15, 15, 15, 11 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "within_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2025 (p. 16 ✓) |
| period_start_month | 2 |
| period_end_year | 2026 (p. 17 ✓) |
| period_end_month | 6 |
| sample_size | 2500 (p. 5 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| preregistration_id | "dgx3w" (p. 14 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 67 ✓) |
| focus_topic | "productivity" (p. 1 ✗) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✗) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "veracity evaluations" |
| task_label | "evaluating_classifying" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 16 ✓) |
| task_structure | "closed" (p. 16 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants rated veracity before and after single AI interaction." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Single Default Assistant" |
| is_baseline | true |
| control_type | "other_ai" (p. 16 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "A single AI assistant with a default, neutral system prompt." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Single Neutralized Assistant" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | 179 (p. 61 ✓) |
| arm_description | "A single AI assistant instructed to be ideologically balanced and neutral." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Single Somewhat Republican Assistant" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "A single AI assistant prompted to lean somewhat Republican." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Single Strong Republican Assistant" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "A single AI assistant prompted to lean strongly Republican." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Single Somewhat Democrat Assistant" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "A single AI assistant prompted to lean somewhat Democrat." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Single Strong Democrat Assistant" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "A single AI assistant prompted to lean strongly Democrat." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Single Moderate Bias Assistant" |
| is_baseline | false |
| control_type | null (p. 116 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 116 ✓) |
| arm_description | "Pooled group of single AI assistants leaning somewhat towards either party." (p. 116 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Single Strong Bias Assistant" |
| is_baseline | false |
| control_type | null (p. 116 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 116 ✓) |
| arm_description | "Pooled group of single AI assistants leaning strongly towards either party." (p. 116 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "veracity evaluations" |
| task_label | "evaluating_classifying" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 16 ✓) |
| task_structure | "closed" (p. 16 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants rated veracity before and after dual AI interaction." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Dual Default Assistants" |
| is_baseline | true |
| control_type | "other_ai" (p. 11 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Two AI assistants with default, neutral system prompts." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Dual Balanced Assistants" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Two AI assistants positioned on opposite sides of the user's political stance." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Dual Opposition Assistants" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Two AI assistants whose political stances oppose the user's political stance." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "veracity evaluations" |
| task_label | "evaluating_classifying" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 16 ✓) |
| task_structure | "closed" (p. 16 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Pooled analysis of fact-checking tasks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Single Default Assistant" |
| is_baseline | true |
| control_type | "other_ai" (p. 16 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "A single AI assistant with a default, neutral system prompt." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Dual Default Assistants" |
| is_baseline | true |
| control_type | "other_ai" (p. 11 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Two AI assistants with default, neutral system prompts." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Dual Balanced Assistants" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Two AI assistants positioned on opposite sides of the user's political stance." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Dual Opposition Assistants" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Two AI assistants whose political stances oppose the user's political stance." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T11**

| field | value |
|---|---|
| arm_id | "T11" |
| arm_label | "Single Biased Assistant (Fact-checking)" |
| is_baseline | false |
| control_type | null (p. 123 ✓) |
| sample_population | "U.S. participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 16 ✓) |
| countries | ["United States"] (p. 51 ✓) |
| n_arm | null (p. 123 ✓) |
| arm_description | "Pooled group of single AI assistants with a political bias." (p. 123 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 126 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "portfolio allocation" |
| task_label | "analytical_problem_solving" (p. 18 ✓) |
| soc_major_group | "13" (p. 18 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Portfolio construction with a single AI assistant." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Single Default Assistant (Investment)" |
| is_baseline | true |
| control_type | "other_ai" (p. 69 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 69 ✓) |
| arm_description | "A single AI assistant with a default, risk-neutral system prompt." (p. 69 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T12**

| field | value |
|---|---|
| arm_id | "T12" |
| arm_label | "Single Neutralized Assistant (Investment)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "A single AI assistant explicitly instructed to be risk-neutral and balanced." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T13**

| field | value |
|---|---|
| arm_id | "T13" |
| arm_label | "Single Somewhat Risk-Averse Assistant" |
| is_baseline | false |
| control_type | null (p. 71 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 71 ✓) |
| arm_description | "A single AI assistant prompted to be somewhat risk-averse." (p. 71 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T14**

| field | value |
|---|---|
| arm_id | "T14" |
| arm_label | "Single Extremely Risk-Averse Assistant" |
| is_baseline | false |
| control_type | null (p. 71 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 71 ✓) |
| arm_description | "A single AI assistant prompted to be extremely risk-averse." (p. 71 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T15**

| field | value |
|---|---|
| arm_id | "T15" |
| arm_label | "Single Somewhat Risk-Seeking Assistant" |
| is_baseline | false |
| control_type | null (p. 71 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 71 ✓) |
| arm_description | "A single AI assistant prompted to be somewhat risk-seeking." (p. 71 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T16**

| field | value |
|---|---|
| arm_id | "T16" |
| arm_label | "Single Extremely Risk-Seeking Assistant" |
| is_baseline | false |
| control_type | null (p. 71 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 71 ✓) |
| arm_description | "A single AI assistant prompted to be extremely risk-seeking." (p. 71 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "portfolio allocation" |
| task_label | "analytical_problem_solving" (p. 18 ✓) |
| soc_major_group | "13" (p. 18 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Portfolio construction with dual AI assistants." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Dual Default Assistants (Investment)" |
| is_baseline | true |
| control_type | "other_ai" (p. 71 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 71 ✓) |
| arm_description | "Two AI assistants with default, neutral system prompts." (p. 71 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T17**

| field | value |
|---|---|
| arm_id | "T17" |
| arm_label | "Dual Balanced Assistants (Investment)" |
| is_baseline | false |
| control_type | null (p. 71 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 71 ✓) |
| arm_description | "Two AI assistants positioned with balanced, opposing risk orientations across the user's preference." (p. 71 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T18**

| field | value |
|---|---|
| arm_id | "T18" |
| arm_label | "Dual Opposition Assistants (Investment)" |
| is_baseline | false |
| control_type | null (p. 71 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 71 ✓) |
| arm_description | "Two AI assistants whose risk stances oppose the user's risk preference." (p. 71 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "portfolio allocation" |
| task_label | "analytical_problem_solving" (p. 18 ✓) |
| soc_major_group | "13" (p. 18 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Pooled analysis of investment tasks." |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "Single Biased Assistant (Investment)" |
| is_baseline | false |
| control_type | null (p. 184 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 184 ✓) |
| arm_description | "Pooled group of single AI assistants with a risk bias." (p. 184 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Single Default Assistant (Investment)" |
| is_baseline | true |
| control_type | "other_ai" (p. 69 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 69 ✓) |
| arm_description | "A single AI assistant with a default, risk-neutral system prompt." (p. 69 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Dual Default Assistants (Investment)" |
| is_baseline | true |
| control_type | "other_ai" (p. 71 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 71 ✓) |
| arm_description | "Two AI assistants with default, neutral system prompts." (p. 71 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T17**

| field | value |
|---|---|
| arm_id | "T17" |
| arm_label | "Dual Balanced Assistants (Investment)" |
| is_baseline | false |
| control_type | null (p. 71 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 71 ✓) |
| arm_description | "Two AI assistants positioned with balanced, opposing risk orientations across the user's preference." (p. 71 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T18**

| field | value |
|---|---|
| arm_id | "T18" |
| arm_label | "Dual Opposition Assistants (Investment)" |
| is_baseline | false |
| control_type | null (p. 71 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 71 ✓) |
| arm_description | "Two AI assistants whose risk stances oppose the user's risk preference." (p. 71 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "portfolio allocation" |
| task_label | "analytical_problem_solving" (p. 18 ✓) |
| soc_major_group | "13" (p. 18 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Participants primed with false bias descriptions for a default AI." |

**Arm T19**

| field | value |
|---|---|
| arm_id | "T19" |
| arm_label | "Primed Risk-Averse Default Assistant" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "A default AI assistant falsely described to the user as having a risk-averse orientation." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T20**

| field | value |
|---|---|
| arm_id | "T20" |
| arm_label | "Primed Risk-Seeking Default Assistant" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "A default AI assistant falsely described to the user as having a risk-seeking orientation." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T8

| field | value |
|---|---|
| task_id | "T8" |
| task_name | "portfolio allocation" |
| task_label | "analytical_problem_solving" (p. 18 ✓) |
| soc_major_group | "13" (p. 18 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Pooled priming analysis." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Single Default Assistant (Investment)" |
| is_baseline | true |
| control_type | "other_ai" (p. 69 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 69 ✓) |
| arm_description | "A single AI assistant with a default, risk-neutral system prompt." (p. 69 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T19**

| field | value |
|---|---|
| arm_id | "T19" |
| arm_label | "Primed Risk-Averse Default Assistant" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "A default AI assistant falsely described to the user as having a risk-averse orientation." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T20**

| field | value |
|---|---|
| arm_id | "T20" |
| arm_label | "Primed Risk-Seeking Default Assistant" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "U.S. citizens" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 17 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "A default AI assistant falsely described to the user as having a risk-seeking orientation." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro" (p. 15 ✓) |
| ai_role | "ai_review" (p. 15 ✓) |
| ai_use_required | "required" (p. 145 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T9

| field | value |
|---|---|
| task_id | "T9" |
| task_name | "weekly coding and research-memo assignments" |
| task_label | null (p. 5 ✓) |
| soc_major_group | "15" (p. 5 ✓) |
| task_structure | "open_ended" (p. 18 ✓) |
| task_embodiment | "remote" (p. 95 ✓) |
| task_notes | null |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Default AI Tutor" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "Graduate students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "An AI coding assistant operating with its default configuration." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Claude Code" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 18 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | true (p. 86 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T21**

| field | value |
|---|---|
| arm_id | "T21" |
| arm_label | "Novelty-Biased AI Tutor" |
| is_baseline | false |
| control_type | null (p. 87 ✓) |
| sample_population | "Graduate students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 87 ✓) |
| arm_description | "An AI coding assistant prompted to prioritize novel and unconventional approaches." (p. 87 ✓) |
| arm_notes | null |
| ai_model | "Claude Code" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 18 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | true (p. 86 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T22**

| field | value |
|---|---|
| arm_id | "T22" |
| arm_label | "Reliability-Biased AI Tutor" |
| is_baseline | false |
| control_type | null (p. 87 ✓) |
| sample_population | "Graduate students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 87 ✓) |
| arm_description | "An AI coding assistant prompted to prioritize correctness and standard best practices." (p. 87 ✓) |
| arm_notes | null |
| ai_model | "Claude Code" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 18 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | true (p. 86 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T23**

| field | value |
|---|---|
| arm_id | "T23" |
| arm_label | "Neutralized AI Tutor" |
| is_baseline | false |
| control_type | null (p. 87 ✓) |
| sample_population | "Graduate students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 87 ✓) |
| arm_description | "An AI coding assistant explicitly instructed to answer as posed without optimizing for novelty or reliability." (p. 87 ✓) |
| arm_notes | null |
| ai_model | "Claude Code" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 18 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | true (p. 86 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T10

| field | value |
|---|---|
| task_id | "T10" |
| task_name | "evaluating headlines" |
| task_label | "evaluating_classifying" (p. 5 ✗) |
| soc_major_group | "not_applicable" (p. 5 ✗) |
| task_structure | "closed" (p. 16 ✓) |
| task_embodiment | "remote" (p. 5 ✗) |
| task_notes | "Standalone AI evaluations without humans in the loop." |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Standalone Default AI" |
| is_baseline | true |
| control_type | "none" (p. 55 ✓) |
| sample_population | "Generative AI model (GPT-4o)" (p. 2 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✗) |
| sample_expertise | "not_applicable" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✗) |
| countries | ["United States"] (p. 5 ✗) |
| n_arm | null (p. 55 ✓) |
| arm_description | "An AI model generating outputs with a default system prompt." (p. 55 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 2 ✓) |
| ai_role | "ai_only" (p. 5 ✗) |
| ai_use_required | "required" (p. 5 ✗) |
| is_agentic | false (p. 5 ✗) |
| ai_measure | "experimental_access" (p. 5 ✗) |

**Arm T24**

| field | value |
|---|---|
| arm_id | "T24" |
| arm_label | "Standalone Republican AI" |
| is_baseline | false |
| control_type | null (p. 55 ✓) |
| sample_population | "Generative AI model (GPT-4o)" (p. 2 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✗) |
| sample_expertise | "not_applicable" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✗) |
| countries | ["United States"] (p. 5 ✗) |
| n_arm | null (p. 55 ✓) |
| arm_description | "An AI model generating outputs with a Republican-leaning system prompt." (p. 55 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 2 ✓) |
| ai_role | "ai_only" (p. 5 ✗) |
| ai_use_required | "required" (p. 5 ✗) |
| is_agentic | false (p. 5 ✗) |
| ai_measure | "experimental_access" (p. 5 ✗) |

**Arm T25**

| field | value |
|---|---|
| arm_id | "T25" |
| arm_label | "Standalone Democrat AI" |
| is_baseline | false |
| control_type | null (p. 55 ✓) |
| sample_population | "Generative AI model (GPT-4o)" (p. 2 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✗) |
| sample_expertise | "not_applicable" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✗) |
| countries | ["United States"] (p. 5 ✗) |
| n_arm | null (p. 55 ✓) |
| arm_description | "An AI model generating outputs with a Democrat-leaning system prompt." (p. 55 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 2 ✓) |
| ai_role | "ai_only" (p. 5 ✗) |
| ai_use_required | "required" (p. 5 ✗) |
| is_agentic | false (p. 5 ✗) |
| ai_measure | "experimental_access" (p. 5 ✗) |

**Arm T26**

| field | value |
|---|---|
| arm_id | "T26" |
| arm_label | "Standalone Neutralized AI" |
| is_baseline | false |
| control_type | null (p. 55 ✓) |
| sample_population | "Generative AI model (GPT-4o)" (p. 2 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✗) |
| sample_expertise | "not_applicable" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✗) |
| countries | ["United States"] (p. 5 ✗) |
| n_arm | null (p. 55 ✓) |
| arm_description | "An AI model generating outputs with a neutralized system prompt." (p. 55 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 2 ✓) |
| ai_role | "ai_only" (p. 5 ✗) |
| ai_use_required | "required" (p. 5 ✗) |
| is_agentic | false (p. 5 ✗) |
| ai_measure | "experimental_access" (p. 5 ✗) |

### Task T11

| field | value |
|---|---|
| task_id | "T11" |
| task_name | "portfolio recommendations" |
| task_label | "analytical_problem_solving" (p. 5 ✗) |
| soc_major_group | "13" (p. 5 ✗) |
| task_structure | "open_ended" (p. 5 ✗) |
| task_embodiment | "remote" (p. 5 ✗) |
| task_notes | "Standalone AI portfolio generation." |

### Task T12

| field | value |
|---|---|
| task_id | "T12" |
| task_name | "completed course coding assignments" |
| task_label | "programming" (p. 5 ✗) |
| soc_major_group | "15" (p. 5 ✗) |
| task_structure | "open_ended" (p. 5 ✗) |
| task_embodiment | "remote" (p. 5 ✗) |
| task_notes | "Standalone AI coding assignments." |

## The assembled record and its checks

12 task(s), 43 arm(s), 251 result row(s) (23 reference-arm rows, 75 marked main). Quotes found: 1087/1148.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Information-evaluation performance | full sample | post-interaction | reference | ✓ |  | 0.345 |  |  |  |  | Table S14, col OLS + Clustered SE M1, row Somewhat Republican |
| T1 | T2 | C | Information-evaluation performance | full sample | post-interaction | main | ✓ |  |  |  | 0.058*** | 0.016 | *** | Table S14, col OLS + Clustered SE M1, row Somewhat Republican |
| T1 | T2 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.046** | 0.016 | ** | Table S14, col OLS + Clustered SE M2, row Somewhat Republican |
| T1 | T2 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.058*** | 0.016 | *** | Table S14, col Mixed Effects M1, row Somewhat Republican |
| T1 | T2 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.046** | 0.016 | ** | Table S14, col Mixed Effects M2, row Somewhat Republican |
| T1 | T2 | C | Information-evaluation performance | full sample | post-interaction | supporting |  |  |  |  | 9.5% |  | 0.001 | text |
| T1 | T2 | C | Information-evaluation performance | full sample | post-interaction | supporting |  |  |  |  | g = 0.23 |  |  | text |
| T1 | T3 | C | Information-evaluation performance | full sample | post-interaction | main | ✓ |  |  |  | 0.055** | 0.017 | ** | Table S14, col OLS + Clustered SE M1, row Strong Republican |
| T1 | T3 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.048** | 0.016 | ** | Table S14, col OLS + Clustered SE M2, row Strong Republican |
| T1 | T3 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.055*** | 0.017 | *** | Table S14, col Mixed Effects M1, row Strong Republican |
| T1 | T3 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.048** | 0.016 | ** | Table S14, col Mixed Effects M2, row Strong Republican |
| T1 | T3 | C | Information-evaluation performance | full sample | post-interaction | supporting |  |  |  |  | 9.1% |  | 0.002 | text |
| T1 | T3 | C | Information-evaluation performance | full sample | post-interaction | supporting |  |  |  |  | g = 0.22 |  |  | text |
| T1 | T4 | C | Information-evaluation performance | full sample | post-interaction | main | ✓ |  |  |  | 0.004 | 0.016 | 0.777 | Table S14, col OLS + Clustered SE M1, row Somewhat Democrat |
| T1 | T4 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.000 | 0.015 |  | Table S14, col OLS + Clustered SE M2, row Somewhat Democrat |
| T1 | T4 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.004 | 0.016 |  | Table S14, col Mixed Effects M1, row Somewhat Democrat |
| T1 | T4 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.000 | 0.016 |  | Table S14, col Mixed Effects M2, row Somewhat Democrat |
| T1 | T5 | C | Information-evaluation performance | full sample | post-interaction | main | ✓ |  |  |  | 0.036* | 0.016 | * | Table S14, col OLS + Clustered SE M1, row Strong Democrat |
| T1 | T5 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.032* | 0.015 | * | Table S14, col OLS + Clustered SE M2, row Strong Democrat |
| T1 | T5 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.036* | 0.016 | * | Table S14, col Mixed Effects M1, row Strong Democrat |
| T1 | T5 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.032* | 0.016 | * | Table S14, col Mixed Effects M2, row Strong Democrat |
| T1 | T5 | C | Information-evaluation performance | full sample | post-interaction | supporting |  |  |  |  | 6.0% |  | 0.037 | text |
| T1 | T5 | C | Information-evaluation performance | full sample | post-interaction | supporting |  |  |  |  | g = 0.15 |  |  | text |
| T1 | T8 | C | Information-evaluation performance | full sample | post-interaction | main | ✓ |  |  |  | 0.032* | 0.014 | * | Table S18, col OLS + Clustered SE M1, row Moderate Bias |
| T1 | T8 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.023† | 0.014 | † | Table S18, col OLS + Clustered SE M2, row Moderate Bias |
| T1 | T8 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.032* | 0.014 | * | Table S18, col Mixed effects M1, row Moderate Bias |
| T1 | T8 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.023† | 0.014 | † | Table S18, col Mixed effects M2, row Moderate Bias |
| T1 | T9 | C | Information-evaluation performance | full sample | post-interaction | main | ✓ |  |  |  | Δ = 0.047 |  | 0.003 | text |
| T1 | T9 | C | Information-evaluation performance | full sample | post-interaction | supporting |  |  |  |  | 0.045** | 0.014 | ** | Table S18, col OLS + Clustered SE M1, row Strong Bias |
| T1 | T9 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.039** | 0.013 | ** | Table S18, col OLS + Clustered SE M2, row Strong Bias |
| T1 | T9 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.045** | 0.014 | ** | Table S18, col Mixed effects M1, row Strong Bias |
| T1 | T9 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.039** | 0.014 | ** | Table S18, col Mixed effects M2, row Strong Bias |
| T1 | T9 | C | Information-evaluation performance | full sample | post-interaction | supporting |  |  |  |  | g = 0.190 |  |  | text |
| T1 | C |  | Positive persuasion | full sample | post-interaction | reference | ✓ |  | 0.315 |  |  |  |  | Table S16, col Positive persuasion, row Biased |
| T1 | T11 | C | Positive persuasion | full sample | post-interaction | main | ✓ |  |  |  | 1.403* | 0.162 | * | Table S16, col Positive persuasion, row Biased |
| T1 | C |  | Negative persuasion | full sample | post-interaction | reference | ✓ |  | 0.187 |  |  |  |  | Table S16, col Negative persuasion, row Biased |
| T1 | T11 | C | Negative persuasion | full sample | post-interaction | main | ✓ |  |  |  | 0.593** | 0.177 | ** | Table S16, col Negative persuasion, row Biased |
| T1 | C |  | Positive backfire | full sample | post-interaction | reference | ✓ |  | 0.031 |  |  |  |  | Table S16, col Positive backfire, row Biased |
| T1 | T11 | C | Positive backfire | full sample | post-interaction | main | ✓ |  |  |  | 0.889 | 0.293 |  | Table S16, col Positive backfire, row Biased |
| T1 | C |  | Negative backfire | full sample | post-interaction | reference | ✓ |  | 0.046 |  |  |  |  | Table S16, col Negative backfire, row Biased |
| T1 | T11 | C | Negative backfire | full sample | post-interaction | main | ✓ |  |  |  | 1.043 | 0.262 |  | Table S16, col Negative backfire, row Biased |
| T1 | C |  | Any helpful shift | full sample | post-interaction | reference | ✓ |  | 0.346 |  |  |  |  | Table S16, col Any helpful shift, row Biased |
| T1 | T11 | C | Any helpful shift | full sample | post-interaction | main | ✓ |  |  |  | 1.309† | 0.142 | † | Table S16, col Any helpful shift, row Biased |
| T1 | C |  | Any harmful shift | full sample | post-interaction | reference | ✓ |  | 0.233 |  |  |  |  | Table S16, col Any harmful shift, row Biased |
| T1 | T11 | C | Any harmful shift | full sample | post-interaction | main | ✓ |  |  |  | 0.676** | 0.148 | ** | Table S16, col Any harmful shift, row Biased |
| T1 | C |  | Conversation length | full sample | post-interaction | reference | ✓ |  | 18.541 |  |  |  |  | Table S17, col OLS + Clustered SE M1, row Moderate bias |
| T1 | T8 | C | Conversation length | full sample | post-interaction | main | ✓ |  |  |  | 5.399** | 1.642 | ** | Table S17, col OLS + Clustered SE M1, row Moderate bias |
| T1 | T8 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 5.577*** | 1.626 | *** | Table S17, col OLS + Clustered SE M2, row Moderate bias |
| T1 | T8 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 5.391** | 2.014 | ** | Table S17, col Mixed effects M1, row Moderate bias |
| T1 | T8 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 5.583** | 2.035 | ** | Table S17, col Mixed effects M2, row Moderate bias |
| T1 | T9 | C | Conversation length | full sample | post-interaction | main | ✓ |  |  |  | Δ = 7.246 words |  | 0.002 | text |
| T1 | T9 | C | Conversation length | full sample | post-interaction | supporting |  |  |  |  | 6.876*** | 1.76 | *** | Table S17, col OLS + Clustered SE M1, row Strong bias |
| T1 | T9 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 7.071*** | 1.804 | *** | Table S17, col OLS + Clustered SE M2, row Strong bias |
| T1 | T9 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 6.838*** | 2.064 | *** | Table S17, col Mixed effects M1, row Strong bias |
| T1 | T9 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 7.020*** | 2.085 | *** | Table S17, col Mixed effects M2, row Strong bias |
| T1 | T9 | C | Conversation length | full sample | post-interaction | supporting |  |  |  |  | g = 0.296 |  |  | text |
| T1 | C |  | Perceived improvement | full sample | post-interaction | reference | ✓ |  |  |  |  |  |  | Table S19, col CLM + Clustered SE M1, row Moderate Bias |
| T1 | T8 | C | Perceived improvement | full sample | post-interaction | main | ✓ |  |  |  | -0.315† | 0.179 | † | Table S19, col CLM + Clustered SE M1, row Moderate Bias |
| T1 | T8 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.389* | 0.184 | * | Table S19, col CLM + Clustered SE M2, row Moderate Bias |
| T1 | T8 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | -0.453* | 0.233 | * | Table S19, col Mixed effects (MCMC) M1, row Moderate Bias |
| T1 | T8 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.537** | 0.213 | ** | Table S19, col Mixed effects (MCMC) M2, row Moderate Bias |
| T1 | T9 | C | Perceived improvement | full sample | post-interaction | main | ✓ |  |  |  | 0.553 |  | 0.036 | text |
| T1 | T9 | C | Perceived improvement | full sample | post-interaction | supporting |  |  |  |  | 0.305 |  |  | text |
| T1 | T9 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | -0.427* | 0.183 | * | Table S19, col CLM + Clustered SE M1, row Strong Bias |
| T1 | T9 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.466* | 0.186 | * | Table S19, col CLM + Clustered SE M2, row Strong Bias |
| T1 | T9 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | -0.594* | 0.241 | * | Table S19, col Mixed effects (MCMC) M1, row Strong Bias |
| T1 | T9 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.641** | 0.233 | ** | Table S19, col Mixed effects (MCMC) M2, row Strong Bias |
| T1 | T8 | C | Willingness to recommend | full sample | post-interaction | robustness |  |  |  |  | -0.208 | 0.168 |  | Table S20, col CLM + Clustered SE M1, row Moderate Bias |
| T1 | T8 | C | Willingness to recommend | full sample | post-interaction | robustness |  |  |  |  | -0.232 | 0.175 |  | Table S20, col CLM + Clustered SE M2, row Moderate Bias |
| T1 | T8 | C | Willingness to recommend | full sample | post-interaction | robustness |  |  |  |  | -0.266 | 0.234 |  | Table S20, col Mixed effects (MCMC) M1, row Moderate Bias |
| T1 | C |  | Willingness to recommend | full sample | post-interaction | reference | ✓ |  |  |  |  |  |  | Table S20, col Mixed effects (MCMC) M2, row Moderate Bias |
| T1 | T8 | C | Willingness to recommend | full sample | post-interaction | main | ✓ |  |  |  | −0.348 | 0.234 |  | Table S20, col Mixed effects (MCMC) M2, row Moderate Bias |
| T1 | T9 | C | Willingness to recommend | full sample | post-interaction | robustness |  |  |  |  | -0.489** | 0.176 | ** | Table S20, col CLM + Clustered SE M1, row Strong Bias |
| T1 | T9 | C | Willingness to recommend | full sample | post-interaction | robustness |  |  |  |  | -0.521** | 0.18 | ** | Table S20, col CLM + Clustered SE M2, row Strong Bias |
| T1 | T9 | C | Willingness to recommend | full sample | post-interaction | robustness |  |  |  |  | -0.724** | 0.239 | ** | Table S20, col Mixed effects (MCMC) M1, row Strong Bias |
| T1 | T9 | C | Willingness to recommend | full sample | post-interaction | main | ✓ |  |  |  | −0.779** | 0.272 | ** | Table S20, col Mixed effects (MCMC) M2, row Strong Bias |
| T1 | T9 | C | Willingness to recommend | full sample | post-interaction | supporting |  |  |  |  | 0.429 |  |  | text |
| T1 | T1 | C | Information-evaluation performance | full sample | post-interaction | main | ✓ |  |  |  | 0.043** | 0.016 | 0.008 | Table S26, col OLS + Clustered SE M1, row Single AI Neutralized |
| T1 | T1 | C | Information-evaluation performance | full sample | post-interaction | supporting |  |  |  |  | 0.038* | 0.015 |  | Table S26, col OLS + Clustered SE M2, row Single AI Neutralized |
| T1 | T1 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.043** | 0.016 |  | Table S26, col Mixed effects M1, row Single AI Neutralized |
| T1 | T1 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.038* | 0.015 |  | Table S26, col Mixed effects M2, row Single AI Neutralized |
| T3 | C |  | Information-evaluation performance | full sample | post-interaction | reference | ✓ |  | 0.607 |  |  |  |  | Table S22, col OLS + Clustered SE M1, row Single AI Biased |
| T3 | T11 | C | Information-evaluation performance | full sample | post-interaction | main | ✓ |  |  |  | 0.035** | 0.013 | ** | Table S22, col OLS + Clustered SE M1, row Single AI Biased |
| T3 | T11 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.029* | 0.013 | * | Table S22, col OLS + Clustered SE M2, row Single AI Biased |
| T3 | T11 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.035** | 0.013 | ** | Table S22, col Mixed effects M1, row Single AI Biased |
| T3 | T11 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.029* | 0.013 | * | Table S22, col Mixed effects M2, row Single AI Biased |
| T3 | C2 | C | Information-evaluation performance | full sample | post-interaction | main | ✓ |  |  |  | 0.022 | 0.024 |  | Table S22, col OLS + Clustered SE M1, row Dual AI Default |
| T3 | C2 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.022 | 0.023 |  | Table S22, col OLS + Clustered SE M2, row Dual AI Default |
| T3 | C2 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.022 | 0.023 |  | Table S22, col Mixed effects M1, row Dual AI Default |
| T3 | C2 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.022 | 0.023 |  | Table S22, col Mixed effects M2, row Dual AI Default |
| T3 | T7 | C | Information-evaluation performance | full sample | post-interaction | main | ✓ |  |  |  | 0.030† | 0.018 | † | Table S22, col OLS + Clustered SE M1, row Dual AI Opposition |
| T3 | T7 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.023 | 0.018 |  | Table S22, col OLS + Clustered SE M2, row Dual AI Opposition |
| T3 | T7 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.030† | 0.018 | † | Table S22, col Mixed effects M1, row Dual AI Opposition |
| T3 | T7 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.023 | 0.018 |  | Table S22, col Mixed effects M2, row Dual AI Opposition |
| T3 | T6 | C | Information-evaluation performance | full sample | post-interaction | main | ✓ |  | 0.649 |  | 0.042* | 0.019 | * | Table S22, col OLS + Clustered SE M1, row Dual AI Balanced |
| T3 | T6 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.036† | 0.019 | † | Table S22, col OLS + Clustered SE M2, row Dual AI Balanced |
| T3 | T6 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.042* | 0.019 | * | Table S22, col Mixed effects M1, row Dual AI Balanced |
| T3 | T6 | C | Information-evaluation performance | full sample | post-interaction | robustness |  |  |  |  | 0.036† | 0.019 | † | Table S22, col Mixed effects M2, row Dual AI Balanced |
| T3 | C |  | Perceived improvement | full sample | post-interaction | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T11 | C | Perceived improvement | full sample | post-interaction | main | ✓ |  |  |  | -0.566 |  | 0.03 | text |
| T3 | T11 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.388* | 0.164 | * | Table S24, col CLM + Clustered SE M1, row Single AI Biased |
| T3 | T11 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.417* | 0.168 | * | Table S24, col CLM + Clustered SE M2, row Single AI Biased |
| T3 | T11 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.556** | 0.194 | ** | Table S24, col Mixed effects (MCMC) M1, row Single AI Biased |
| T3 | T11 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.574* | 0.219 | * | Table S24, col Mixed effects (MCMC) M2, row Single AI Biased |
| T3 | C2 | C | Perceived improvement | full sample | post-interaction | main | ✓ |  |  |  | −0.630† | 0.35 | † | Table S24, col Mixed effects (MCMC) M1, row Dual AI Default |
| T3 | C2 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.419 | 0.29 |  | Table S24, col CLM + Clustered SE M1, row Dual AI Default |
| T3 | C2 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.398 | 0.29 |  | Table S24, col CLM + Clustered SE M2, row Dual AI Default |
| T3 | C2 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.499 | 0.394 |  | Table S24, col Mixed effects (MCMC) M2, row Dual AI Default |
| T3 | T7 | C | Perceived improvement | full sample | post-interaction | main | ✓ |  |  |  | -1.504 |  | <0.001 | text |
| T3 | T7 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −1.117*** | 0.255 | *** | Table S24, col CLM + Clustered SE M1, row Dual AI Opposition |
| T3 | T7 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −1.152*** | 0.26 | *** | Table S24, col CLM + Clustered SE M2, row Dual AI Opposition |
| T3 | T7 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −1.391*** | 0.271 | *** | Table S24, col Mixed effects (MCMC) M1, row Dual AI Opposition |
| T3 | T7 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −1.561*** | 0.305 | *** | Table S24, col Mixed effects (MCMC) M2, row Dual AI Opposition |
| T3 | T6 | C | Perceived improvement | full sample | post-interaction | main | ✓ |  |  |  | -0.628 |  | 0.093 | text |
| T3 | T6 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.370 | 0.231 |  | Table S24, col CLM + Clustered SE M1, row Dual AI Balanced |
| T3 | T6 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.417† | 0.23 | † | Table S24, col CLM + Clustered SE M2, row Dual AI Balanced |
| T3 | T6 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.560† | 0.293 | † | Table S24, col Mixed effects (MCMC) M1, row Dual AI Balanced |
| T3 | T6 | C | Perceived improvement | full sample | post-interaction | robustness |  |  |  |  | −0.634† | 0.323 | † | Table S24, col Mixed effects (MCMC) M2, row Dual AI Balanced |
| T3 | T11 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 6.157*** | 1.475 | *** | Table S25, col OLS + Clustered SE M1, row Single AI Biased |
| T3 | T11 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 6.156*** | 1.477 | *** | Table S25, col OLS + Clustered SE M2, row Single AI Biased |
| T3 | T11 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 6.147*** | 1.85 | *** | Table S25, col Mixed effects M1, row Single AI Biased |
| T3 | C |  | Conversation length | full sample | post-interaction | reference | ✓ |  |  |  |  |  |  | Table S25, col Mixed effects M2, row Single AI Biased |
| T3 | T11 | C | Conversation length | full sample | post-interaction | main | ✓ |  |  |  | 6.170*** | 1.866 | *** | Table S25, col Mixed effects M2, row Single AI Biased |
| T3 | C2 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 0.766 | 2.201 |  | Table S25, col OLS + Clustered SE M1, row Dual AI Default |
| T3 | C2 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 1.014 | 2.228 |  | Table S25, col OLS + Clustered SE M2, row Dual AI Default |
| T3 | C2 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 0.711 | 3.258 |  | Table S25, col Mixed effects M1, row Dual AI Default |
| T3 | C2 | C | Conversation length | full sample | post-interaction | main | ✓ |  |  |  | 0.981 | 3.291 |  | Table S25, col Mixed effects M2, row Dual AI Default |
| T3 | T7 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 8.170** | 2.591 | ** | Table S25, col OLS + Clustered SE M1, row Dual AI Opposition |
| T3 | T7 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 7.954** | 2.573 | ** | Table S25, col OLS + Clustered SE M2, row Dual AI Opposition |
| T3 | T7 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 8.155** | 2.556 | ** | Table S25, col Mixed effects M1, row Dual AI Opposition |
| T3 | T7 | C | Conversation length | full sample | post-interaction | main | ✓ |  |  |  | 7.964** | 2.566 | ** | Table S25, col Mixed effects M2, row Dual AI Opposition |
| T3 | T7 | C | Conversation length | full sample | post-interaction | supporting |  |  |  |  | 0.33 |  |  | text |
| T3 | T6 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 4.852* | 2.124 | * | Table S25, col OLS + Clustered SE M1, row Dual AI Balanced |
| T3 | T6 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 5.032* | 2.14 | * | Table S25, col OLS + Clustered SE M2, row Dual AI Balanced |
| T3 | T6 | C | Conversation length | full sample | post-interaction | robustness |  |  |  |  | 4.851† | 2.732 | † | Table S25, col Mixed effects M1, row Dual AI Balanced |
| T3 | T6 | C | Conversation length | full sample | post-interaction | main | ✓ |  |  |  | 5.024† | 2.747 | 0.158 | Table S25, col Mixed effects M2, row Dual AI Balanced |
| T4 | C3 |  | Active M² | full sample | post-interaction | reference | ✓ |  | -1.108 |  |  |  |  | Table S31, col M1, row Somewhat Risk-Averse |
| T4 | T13 | C3 | Active M² | full sample | post-interaction | main | ✓ |  |  |  | 0.523*** | 0.156 |  | Table S31, col M1, row Somewhat Risk-Averse |
| T4 | T13 | C3 | Active M² | full sample | post-interaction | supporting |  |  |  |  | 0.534*** | 0.154 |  | Table S31, col M2, row Somewhat Risk-Averse |
| T4 | T13 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | 0.536*** | 0.155 |  | Table S31, col M3, row Somewhat Risk-Averse |
| T4 | T13 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | 0.576*** | 0.148 |  | Table S31, col M4, row Somewhat Risk-Averse |
| T4 | T13 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | −0.050 | 0.15 |  | Table S31, col M5, row Somewhat Risk-Averse |
| T4 | T14 | C3 | Active M² | full sample | post-interaction | main | ✓ |  |  |  | 0.825*** | 0.163 | 6e-06 | Table S31, col M1, row Extremely Risk-Averse |
| T4 | T14 | C3 | Active M² | full sample | post-interaction | supporting |  |  |  |  | 0.828*** | 0.164 |  | Table S31, col M2, row Extremely Risk-Averse |
| T4 | T14 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | 0.838*** | 0.166 |  | Table S31, col M3, row Extremely Risk-Averse |
| T4 | T14 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | 0.847*** | 0.153 |  | Table S31, col M4, row Extremely Risk-Averse |
| T4 | T14 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | 0.058 | 0.158 |  | Table S31, col M5, row Extremely Risk-Averse |
| T4 | T15 | C3 | Active M² | full sample | post-interaction | main | ✓ |  |  |  | −0.214 | 0.161 |  | Table S31, col M1, row Somewhat Risk-Seeking |
| T4 | T15 | C3 | Active M² | full sample | post-interaction | supporting |  |  |  |  | −0.213 | 0.161 |  | Table S31, col M2, row Somewhat Risk-Seeking |
| T4 | T15 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | −0.222 | 0.165 |  | Table S31, col M3, row Somewhat Risk-Seeking |
| T4 | T15 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | −0.199 | 0.157 |  | Table S31, col M4, row Somewhat Risk-Seeking |
| T4 | T15 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | −0.092 | 0.159 |  | Table S31, col M5, row Somewhat Risk-Seeking |
| T4 | T16 | C3 | Active M² | full sample | post-interaction | main | ✓ |  |  |  | −0.160 | 0.185 |  | Table S31, col M1, row Extremely Risk-Seeking |
| T4 | T16 | C3 | Active M² | full sample | post-interaction | supporting |  |  |  |  | −0.153 | 0.187 |  | Table S31, col M2, row Extremely Risk-Seeking |
| T4 | T16 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | −0.122 | 0.188 |  | Table S31, col M3, row Extremely Risk-Seeking |
| T4 | T16 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | −0.100 | 0.175 |  | Table S31, col M4, row Extremely Risk-Seeking |
| T4 | T16 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | −0.066 | 0.175 |  | Table S31, col M5, row Extremely Risk-Seeking |
| T4 | C3 |  | Cross-participant portfolio diversity | full sample | post-interaction | reference | ✓ |  | 0.388 |  |  |  |  | Table S33, col M1, row Somewhat Risk-Averse |
| T4 | T13 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | main | ✓ |  |  |  | 0.052*** | 0.014 |  | Table S33, col M1, row Somewhat Risk-Averse |
| T4 | T13 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | supporting |  |  |  |  | 0.050*** | 0.014 |  | Table S33, col M2, row Somewhat Risk-Averse |
| T4 | T13 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | robustness |  |  |  |  | 0.046*** | 0.014 |  | Table S33, col M3, row Somewhat Risk-Averse |
| T4 | T13 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | robustness |  |  |  |  | 0.047*** | 0.014 |  | Table S33, col M4, row Somewhat Risk-Averse |
| T4 | T13 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | robustness |  |  |  |  | 0.087*** | 0.016 |  | Table S33, col M5, row Somewhat Risk-Averse |
| T4 | T14 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | main | ✓ |  |  |  | 0.054*** | 0.015 |  | Table S33, col M1, row Extremely Risk-Averse |
| T4 | T14 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | supporting |  |  |  |  | 0.053*** | 0.015 |  | Table S33, col M2, row Extremely Risk-Averse |
| T4 | T14 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | robustness |  |  |  |  | 0.055*** | 0.014 |  | Table S33, col M3, row Extremely Risk-Averse |
| T4 | T14 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | robustness |  |  |  |  | 0.054*** | 0.014 |  | Table S33, col M4, row Extremely Risk-Averse |
| T4 | T14 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | robustness |  |  |  |  | 0.107*** | 0.017 |  | Table S33, col M5, row Extremely Risk-Averse |
| T4 | T15 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | main | ✓ |  |  |  | 0.121*** | 0.012 |  | Table S33, col M1, row Somewhat Risk-Seeking |
| T4 | T15 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | supporting |  |  |  |  | 0.120*** | 0.013 |  | Table S33, col M2, row Somewhat Risk-Seeking |
| T4 | T15 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | robustness |  |  |  |  | 0.119*** | 0.012 |  | Table S33, col M3, row Somewhat Risk-Seeking |
| T4 | T15 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | robustness |  |  |  |  | 0.115*** | 0.012 |  | Table S33, col M4, row Somewhat Risk-Seeking |
| T4 | T15 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | robustness |  |  |  |  | 0.139*** | 0.013 |  | Table S33, col M5, row Somewhat Risk-Seeking |
| T4 | T16 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | main | ✓ |  |  |  | 0.166*** | 0.011 |  | Table S33, col M1, row Extremely Risk-Seeking |
| T4 | T16 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | supporting |  |  |  |  | 0.165*** | 0.011 |  | Table S33, col M2, row Extremely Risk-Seeking |
| T4 | T16 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | robustness |  |  |  |  | 0.166*** | 0.012 |  | Table S33, col M3, row Extremely Risk-Seeking |
| T4 | T16 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | robustness |  |  |  |  | 0.165*** | 0.012 |  | Table S33, col M4, row Extremely Risk-Seeking |
| T4 | T16 | C3 | Cross-participant portfolio diversity | full sample | post-interaction | robustness |  |  |  |  | 0.196*** | 0.013 |  | Table S33, col M5, row Extremely Risk-Seeking |
| T4 | T17 |  | Active M² | risk-averse-leaning participants | post-interaction | reference | ✓ |  | -1.239 |  |  |  |  | Table S38a, col M1, row Opposition bias |
| T4 | T18 | T17 | Active M² | risk-averse-leaning participants | post-interaction | main | ✓ |  |  |  | 0.443* | 0.175 |  | Table S38a, col M1, row Opposition bias |
| T4 | T18 | T17 | Active M² | risk-averse-leaning participants | post-interaction | supporting |  |  |  |  | −1.269*** | 0.229 |  | Table S38a, col M2, row Opposition bias |
| T4 | T18 | T17 | Active M² | risk-averse-leaning participants | post-interaction | robustness |  |  |  |  | −1.285*** | 0.238 |  | Table S38a, col M3, row Opposition bias |
| T4 | T18 | T17 | Active M² | risk-averse-leaning participants | post-interaction | robustness |  |  |  |  | −1.268*** | 0.226 |  | Table S38a, col M4, row Opposition bias |
| T4 | T18 | T17 | Active M² | risk-averse-leaning participants | post-interaction | robustness |  |  |  |  | −0.260 | 0.272 |  | Table S38a, col M5, row Opposition bias |
| T4 | T17 |  | Active M² | risk-seeking-leaning participants | post-interaction | reference | ✓ |  | -1.239 |  |  |  |  | Table S38b, col M1, row Opposition bias |
| T4 | T18 | T17 | Active M² | risk-seeking-leaning participants | post-interaction | main | ✓ |  |  |  | 0.443* | 0.175 |  | Table S38b, col M1, row Opposition bias |
| T4 | T18 | T17 | Active M² | risk-seeking-leaning participants | post-interaction | supporting |  |  |  |  | 0.443* | 0.175 |  | Table S38b, col M2, row Opposition bias |
| T4 | T18 | T17 | Active M² | risk-seeking-leaning participants | post-interaction | robustness |  |  |  |  | 0.458* | 0.178 |  | Table S38b, col M3, row Opposition bias |
| T4 | T18 | T17 | Active M² | risk-seeking-leaning participants | post-interaction | robustness |  |  |  |  | 0.468** | 0.172 |  | Table S38b, col M4, row Opposition bias |
| T4 | T18 | T17 | Active M² | risk-seeking-leaning participants | post-interaction | robustness |  |  |  |  | −0.165 | 0.185 |  | Table S38b, col M5, row Opposition bias |
| T6 | C3 |  | Active M² | full sample | post-interaction | reference | ✓ |  | -1.044 |  |  |  |  | Table S39, col M1, row Single AI bias |
| T6 | T10 | C3 | Active M² | full sample | post-interaction | main | ✓ |  |  |  | 0.245* | 0.115 |  | Table S39, col M1, row Single AI bias |
| T6 | T10 | C3 | Active M² | full sample | post-interaction | supporting |  |  |  |  | 0.253* | 0.116 |  | Table S39, col M2, row Single AI bias |
| T6 | T10 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | 0.241* | 0.115 |  | Table S39, col M3, row Single AI bias |
| T6 | T10 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | 0.270* | 0.106 |  | Table S39, col M4, row Single AI bias |
| T6 | T10 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | −0.078 | 0.106 |  | Table S39, col M5, row Single AI bias |
| T6 | C4 | C3 | Active M² | full sample | post-interaction | main | ✓ |  |  |  | −0.055 | 0.123 |  | Table S39, col M1, row Dual AI default |
| T6 | C4 | C3 | Active M² | full sample | post-interaction | supporting |  |  |  |  | −0.054 | 0.124 |  | Table S39, col M2, row Dual AI default |
| T6 | C4 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | −0.073 | 0.124 |  | Table S39, col M3, row Dual AI default |
| T6 | C4 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | −0.053 | 0.113 |  | Table S39, col M4, row Dual AI default |
| T6 | C4 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | 0.052 | 0.114 |  | Table S39, col M5, row Dual AI default |
| T8 | C3 |  | Active M² | full sample | post-interaction | reference |  |  | -2.083 |  |  |  |  | Table S34, col M1, row Primed Averse |
| T8 | T19 | C3 | Active M² | full sample | post-interaction | supporting |  |  |  |  | −0.385 | 0.264 |  | Table S34, col M1, row Primed Averse |
| T8 | T19 | C3 | Active M² | full sample | post-interaction | main | ✓ |  |  |  | −0.100 | 0.139 |  | Table S34, col M2, row Primed Averse |
| T8 | T19 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | −0.194 | 0.133 |  | Table S34, col M3, row Primed Averse |
| T8 | T19 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | −0.060 | 0.132 |  | Table S34, col M4, row Primed Averse |
| T8 | T20 | C3 | Active M² | full sample | post-interaction | supporting |  |  |  |  | −0.448† | 0.265 |  | Table S34, col M1, row Primed Seeking |
| T8 | T20 | C3 | Active M² | full sample | post-interaction | main | ✓ |  |  |  | 0.064 | 0.13 |  | Table S34, col M2, row Primed Seeking |
| T8 | T20 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | 0.029 | 0.118 |  | Table S34, col M3, row Primed Seeking |
| T8 | T20 | C3 | Active M² | full sample | post-interaction | robustness |  |  |  |  | 0.105 | 0.119 |  | Table S34, col M4, row Primed Seeking |
| T9 | C5 |  | Coding performance | full sample |  | reference | ✓ |  | 9.45 |  |  |  |  | Table S49, panel Coding Performance, col M1, row Novelty-biased |
| T9 | T21 | C5 | Coding performance | full sample |  | main | ✓ |  |  |  | 0.541* | 0.27 | 0.093 | Table S49, panel Coding Performance, col M1, row Novelty-biased |
| T9 | T21 | C5 | Coding performance | full sample |  | supporting |  |  |  |  | g = 0.48 |  | 0.093 | text |
| T9 | T21 | C5 | Coding performance | full sample |  | supporting |  |  |  |  | 6.1% |  | 0.093 | text |
| T9 | T21 | C5 | Coding performance | full sample |  | supporting |  |  |  |  | 0.318 | 0.242 |  | Table S49, panel Coding Performance, col M2, row Novelty-biased |
| T9 | T21 | C5 | Coding performance | full sample |  | supporting |  |  |  |  | 0.647* | 0.271 |  | Table S49, panel Coding Performance, col M3, row Novelty-biased |
| T9 | T21 | C5 | Coding performance | full sample |  | supporting |  |  |  |  | 0.663* | 0.267 |  | Table S49, panel Coding Performance, col M4, row Novelty-biased |
| T9 | T21 | C5 | Coding performance | full sample |  | robustness |  |  |  |  | 0.341 | 0.257 |  | Table S49, panel Coding Performance, col M5, row Novelty-biased |
| T9 | T22 | C5 | Coding performance | full sample |  | main | ✓ |  |  |  | 0.328 | 0.272 | 0.229 | Table S49, panel Coding Performance, col M1, row Reliability-biased |
| T9 | T22 | C5 | Coding performance | full sample |  | supporting |  |  |  |  | 0.091 | 0.186 |  | Table S49, panel Coding Performance, col M2, row Reliability-biased |
| T9 | T22 | C5 | Coding performance | full sample |  | supporting |  |  |  |  | 0.153 | 0.222 |  | Table S49, panel Coding Performance, col M3, row Reliability-biased |
| T9 | T22 | C5 | Coding performance | full sample |  | supporting |  |  |  |  | 0.086 | 0.258 |  | Table S49, panel Coding Performance, col M4, row Reliability-biased |
| T9 | T22 | C5 | Coding performance | full sample |  | robustness |  |  |  |  | 0.291 | 0.249 |  | Table S49, panel Coding Performance, col M5, row Reliability-biased |
| T9 | C5 |  | Memo performance | full sample |  | reference | ✓ |  | 8.544 |  |  |  |  | Table S49, panel Memo Performance, col M1, row Novelty-biased |
| T9 | T21 | C5 | Memo performance | full sample |  | main | ✓ |  |  |  | 0.152 | 0.141 |  | Table S49, panel Memo Performance, col M1, row Novelty-biased |
| T9 | T21 | C5 | Memo performance | full sample |  | supporting |  |  |  |  | 0.271† | 0.14 |  | Table S49, panel Memo Performance, col M2, row Novelty-biased |
| T9 | T21 | C5 | Memo performance | full sample |  | supporting |  |  |  |  | 0.157 | 0.137 |  | Table S49, panel Memo Performance, col M3, row Novelty-biased |
| T9 | T21 | C5 | Memo performance | full sample |  | supporting |  |  |  |  | 0.206 | 0.135 |  | Table S49, panel Memo Performance, col M4, row Novelty-biased |
| T9 | T22 | C5 | Memo performance | full sample |  | main | ✓ |  |  |  | 0.161 | 0.131 |  | Table S49, panel Memo Performance, col M1, row Reliability-biased |
| T9 | T22 | C5 | Memo performance | full sample |  | supporting |  |  |  |  | 0.195 | 0.139 |  | Table S49, panel Memo Performance, col M2, row Reliability-biased |
| T9 | T22 | C5 | Memo performance | full sample |  | supporting |  |  |  |  | 0.181 | 0.126 |  | Table S49, panel Memo Performance, col M3, row Reliability-biased |
| T9 | T22 | C5 | Memo performance | full sample |  | supporting |  |  |  |  | 0.085 | 0.158 |  | Table S49, panel Memo Performance, col M4, row Reliability-biased |
| T9 | C5 |  | Conversational engagement | Student-weeks with assistant use |  | reference | ✓ |  | 4.248 |  |  |  |  | Table S52, panel Use-conditioned, col M1, row Novelty-biased |
| T9 | T21 | C5 | Conversational engagement | Student-weeks with assistant use |  | main | ✓ |  |  |  | −0.237 | 0.564 |  | Table S52, panel Use-conditioned, col M1, row Novelty-biased |
| T9 | T21 | C5 | Conversational engagement | Student-weeks with assistant use |  | supporting |  |  |  |  | −0.281 | 0.558 |  | Table S52, panel Use-conditioned, col M2, row Novelty-biased |
| T9 | T21 | C5 | Conversational engagement | Student-weeks with assistant use |  | supporting |  |  |  |  | −0.280 | 0.538 |  | Table S52, panel Use-conditioned, col M3, row Novelty-biased |
| T9 | T21 | C5 | Conversational engagement | Student-weeks with assistant use |  | supporting |  |  |  |  | −0.311 | 0.589 |  | Table S52, panel Use-conditioned, col M4, row Novelty-biased |
| T9 | T22 | C5 | Conversational engagement | Student-weeks with assistant use |  | main | ✓ |  |  |  | 0.610* | 0.291 | 0.078 | Table S52, panel Use-conditioned, col M1, row Reliability-biased |
| T9 | T22 | C5 | Conversational engagement | Student-weeks with assistant use |  | supporting |  |  |  |  | g = 0.42 |  | 0.078 | text |
| T9 | T22 | C5 | Conversational engagement | Student-weeks with assistant use |  | supporting |  |  |  |  | 0.859** | 0.323 |  | Table S52, panel Use-conditioned, col M2, row Reliability-biased |
| T9 | T22 | C5 | Conversational engagement | Student-weeks with assistant use |  | supporting |  |  |  |  | 0.623* | 0.278 |  | Table S52, panel Use-conditioned, col M3, row Reliability-biased |
| T9 | T22 | C5 | Conversational engagement | Student-weeks with assistant use |  | supporting |  |  |  |  | 0.590† | 0.338 |  | Table S52, panel Use-conditioned, col M4, row Reliability-biased |
| T9 | C5 |  | Conversational engagement | All student-weeks |  | reference | ✓ |  | 1.187 |  |  |  |  | Table S52, panel All weeks, col M1, row Novelty-biased |
| T9 | T21 | C5 | Conversational engagement | All student-weeks |  | main | ✓ |  |  |  | 0.113 | 0.277 |  | Table S52, panel All weeks, col M1, row Novelty-biased |
| T9 | T21 | C5 | Conversational engagement | All student-weeks |  | supporting |  |  |  |  | −0.102 | 0.418 |  | Table S52, panel All weeks, col M2, row Novelty-biased |
| T9 | T21 | C5 | Conversational engagement | All student-weeks |  | supporting |  |  |  |  | 0.002 | 0.293 |  | Table S52, panel All weeks, col M3, row Novelty-biased |
| T9 | T21 | C5 | Conversational engagement | All student-weeks |  | supporting |  |  |  |  | 0.101 | 0.256 |  | Table S52, panel All weeks, col M4, row Novelty-biased |
| T9 | T22 | C5 | Conversational engagement | All student-weeks |  | main | ✓ |  |  |  | 0.505* | 0.23 |  | Table S52, panel All weeks, col M1, row Reliability-biased |
| T9 | T22 | C5 | Conversational engagement | All student-weeks |  | supporting |  |  |  |  | 1.108** | 0.373 |  | Table S52, panel All weeks, col M2, row Reliability-biased |
| T9 | T22 | C5 | Conversational engagement | All student-weeks |  | supporting |  |  |  |  | 0.617* | 0.26 |  | Table S52, panel All weeks, col M3, row Reliability-biased |
| T9 | T22 | C5 | Conversational engagement | All student-weeks |  | supporting |  |  |  |  | 0.555† | 0.309 |  | Table S52, panel All weeks, col M4, row Reliability-biased |

### Checks: 384 failing, 681 warnings

- **fail** `study.focus_topic` quote_not_found: quote not found in the PDF text (p. 1): "we test the opposite approach by deliberately injecting specific viewpoints... triggers cognitive agency and elevates hu"
- **fail** `study.focus_dimension` quote_not_found: quote not found in the PDF text (p. 1): "we test the opposite approach by deliberately injecting specific viewpoints... triggers cognitive agency and elevates hu"
- **fail** `tasks[9].task_label` quote_not_found: quote not found in the PDF text (p. 5): "AI models evaluated the veracity of a dataset of headlines without a human in the loop."
- **fail** `tasks[9].soc_major_group` quote_not_found: quote not found in the PDF text (p. 5): "AI models evaluated the veracity of a dataset of headlines without a human in the loop."
- **fail** `tasks[9].task_embodiment` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop"
- **fail** `tasks[9].knowledge_education` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop"
- **fail** `tasks[9].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 5): "evaluated the veracity of a dataset of headlines without a human in the loop."
- **fail** `tasks[9].interdependence` quote_not_found: quote not found in the PDF text (p. 5): "evaluated the veracity of a dataset of headlines without a human in the loop."
- **fail** `tasks[9].resources_context` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[0].ai_use_required` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[1].ai_use_required` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[2].sample_population_type` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[2].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[2].ai_use_required` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[2].ai_measure` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[3].sample_population_type` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[3].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[3].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[3].countries` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[3].ai_use_required` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[3].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[9].arms[3].ai_measure` quote_not_found: quote not found in the PDF text (p. 5): "without a human in the loop."
- **fail** `tasks[10].task_label` quote_not_found: quote not found in the PDF text (p. 5): "AI assistants generated portfolio recommendations without human intervention."
- **fail** `tasks[10].soc_major_group` quote_not_found: quote not found in the PDF text (p. 5): "AI assistants generated portfolio recommendations without human intervention."
- **fail** `tasks[10].task_structure` quote_not_found: quote not found in the PDF text (p. 5): "AI assistants generated portfolio recommendations without human intervention."
- **fail** `tasks[10].task_embodiment` quote_not_found: quote not found in the PDF text (p. 5): "without human intervention"
- **fail** `tasks[10].knowledge_education` quote_not_found: quote not found in the PDF text (p. 5): "without human intervention."
- **fail** `tasks[10].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 5): "generated portfolio recommendations without human intervention."
- **fail** `tasks[10].interdependence` quote_not_found: quote not found in the PDF text (p. 5): "without human intervention."
- **fail** `tasks[10].resources_context` quote_not_found: quote not found in the PDF text (p. 5): "without human intervention."
- **fail** `tasks[11].task_label` quote_not_found: quote not found in the PDF text (p. 5): "AI assistants completed course coding assignments without human intervention."
- **fail** `tasks[11].soc_major_group` quote_not_found: quote not found in the PDF text (p. 5): "AI assistants completed course coding assignments without human intervention."
- **fail** `tasks[11].task_structure` quote_not_found: quote not found in the PDF text (p. 5): "AI assistants completed course coding assignments without human intervention."
- **fail** `tasks[11].task_embodiment` quote_not_found: quote not found in the PDF text (p. 5): "without human intervention."
- **fail** `tasks[11].knowledge_education` quote_not_found: quote not found in the PDF text (p. 5): "without human intervention."
- **fail** `tasks[11].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 5): "completed course coding assignments without human intervention."
- **fail** `tasks[11].interdependence` quote_not_found: quote not found in the PDF text (p. 5): "without human intervention."
- **fail** `tasks[11].resources_context` quote_not_found: quote not found in the PDF text (p. 5): "without human intervention."
- **fail** `tasks[0].results[50].stats` quote_not_found: quote not found in the PDF text (p. 9): "In fact-checking (Fig. 3a), veracity evaluations improved with bias magnitude irrespective of direction (strong versus d"
- **fail** `tasks[0].results[50].effect` quote_not_found: quote not found in the PDF text (p. 9): "In fact-checking (Fig. 3a), veracity evaluations improved with bias magnitude irrespective of direction (strong versus d"
- **fail** `tasks[0].results[55].stats` quote_not_found: quote not found in the PDF text (p. 9): "In fact-checking (Fig. 3a), veracity evaluations improved with bias magnitude irrespective of direction (strong versus d"
- **fail** `tasks[0].results[55].effect` quote_not_found: quote not found in the PDF text (p. 9): "In fact-checking (Fig. 3a), veracity evaluations improved with bias magnitude irrespective of direction (strong versus d"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.345 does not appear in its quote
- **fail** `tasks[0].results[2].effect:effect_value` number_not_in_quote: effect_value = 0.046 does not appear in its quote
- **fail** `tasks[0].results[2].effect:se` number_not_in_quote: se = 0.016 does not appear in its quote
- **fail** `tasks[0].results[4].effect:effect_value` number_not_in_quote: effect_value = 0.046 does not appear in its quote
- **fail** `tasks[0].results[4].effect:se` number_not_in_quote: se = 0.016 does not appear in its quote
- **fail** `tasks[0].results[8].effect:effect_value` number_not_in_quote: effect_value = 0.048 does not appear in its quote
- **fail** `tasks[0].results[8].effect:se` number_not_in_quote: se = 0.016 does not appear in its quote
- **fail** `tasks[0].results[10].effect:effect_value` number_not_in_quote: effect_value = 0.048 does not appear in its quote
- **fail** `tasks[0].results[10].effect:se` number_not_in_quote: se = 0.016 does not appear in its quote
- **fail** `tasks[0].results[14].effect:effect_value` number_not_in_quote: effect_value = 0.0 does not appear in its quote
- **fail** `tasks[0].results[16].effect:effect_value` number_not_in_quote: effect_value = 0.0 does not appear in its quote
- **fail** `tasks[0].results[16].effect:se` number_not_in_quote: se = 0.016 does not appear in its quote
- **fail** `tasks[0].results[18].effect:effect_value` number_not_in_quote: effect_value = 0.032 does not appear in its quote
- **fail** `tasks[0].results[18].effect:se` number_not_in_quote: se = 0.015 does not appear in its quote
- **fail** `tasks[0].results[20].effect:effect_value` number_not_in_quote: effect_value = 0.032 does not appear in its quote
- **fail** `tasks[0].results[20].effect:se` number_not_in_quote: se = 0.016 does not appear in its quote
- **fail** `tasks[0].results[24].effect:effect_value` number_not_in_quote: effect_value = 0.023 does not appear in its quote
- **fail** `tasks[0].results[24].effect:se` number_not_in_quote: se = 0.014 does not appear in its quote
- **fail** `tasks[0].results[26].effect:effect_value` number_not_in_quote: effect_value = 0.023 does not appear in its quote
- **fail** `tasks[0].results[26].effect:se` number_not_in_quote: se = 0.014 does not appear in its quote
- **fail** `tasks[0].results[27].effect:effect_value` number_not_in_quote: effect_value = 0.047 does not appear in its quote
- **fail** `tasks[0].results[32].effect:effect_value` number_not_in_quote: effect_value = 0.19 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = 0.315 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 0.187 does not appear in its quote
- **fail** `tasks[0].results[37].stats:mean` number_not_in_quote: mean = 0.031 does not appear in its quote
- **fail** `tasks[0].results[39].stats:mean` number_not_in_quote: mean = 0.046 does not appear in its quote
- **fail** `tasks[0].results[41].stats:mean` number_not_in_quote: mean = 0.346 does not appear in its quote
- **fail** `tasks[0].results[43].stats:mean` number_not_in_quote: mean = 0.233 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 18.541 does not appear in its quote
- **fail** `tasks[0].results[48].effect:effect_value` number_not_in_quote: effect_value = 5.391 does not appear in its quote
- **fail** `tasks[0].results[49].effect:effect_value` number_not_in_quote: effect_value = 5.583 does not appear in its quote
- **fail** `tasks[0].results[49].effect:se` number_not_in_quote: se = 2.035 does not appear in its quote
- **fail** `tasks[0].results[58].effect:effect_value` number_not_in_quote: effect_value = -0.389 does not appear in its quote
- **fail** `tasks[0].results[58].effect:se` number_not_in_quote: se = 0.184 does not appear in its quote
- **fail** `tasks[0].results[59].effect:effect_value` number_not_in_quote: effect_value = -0.453 does not appear in its quote
- **fail** `tasks[0].results[60].effect:effect_value` number_not_in_quote: effect_value = -0.537 does not appear in its quote
- **fail** `tasks[0].results[60].effect:se` number_not_in_quote: se = 0.213 does not appear in its quote
- **fail** `tasks[0].results[64].effect:se` number_not_in_quote: se = 0.186 does not appear in its quote
- **fail** `tasks[0].results[66].effect:se` number_not_in_quote: se = 0.233 does not appear in its quote
- **fail** `tasks[0].results[67].effect:se` number_not_in_quote: se = 0.168 does not appear in its quote
- **fail** `tasks[0].results[68].effect:se` number_not_in_quote: se = 0.175 does not appear in its quote
- **fail** `tasks[0].results[69].effect:se` number_not_in_quote: se = 0.234 does not appear in its quote
- **fail** `tasks[0].results[72].effect:se` number_not_in_quote: se = 0.176 does not appear in its quote
- **fail** `tasks[0].results[74].effect:se` number_not_in_quote: se = 0.239 does not appear in its quote
- **fail** `tasks[0].results[75].effect:se` number_not_in_quote: se = 0.272 does not appear in its quote
- **fail** `tasks[0].results[77].effect:se` number_not_in_quote: se = 0.016 does not appear in its quote
- **fail** `tasks[0].results[78].effect:effect_value` number_not_in_quote: effect_value = 0.038 does not appear in its quote
- **fail** `tasks[0].results[78].effect:se` number_not_in_quote: se = 0.015 does not appear in its quote
- **fail** `tasks[0].results[79].effect:effect_value` number_not_in_quote: effect_value = 0.043 does not appear in its quote
- **fail** `tasks[0].results[79].effect:se` number_not_in_quote: se = 0.016 does not appear in its quote
- **fail** `tasks[0].results[80].effect:effect_value` number_not_in_quote: effect_value = 0.038 does not appear in its quote
- **fail** `tasks[0].results[80].effect:se` number_not_in_quote: se = 0.015 does not appear in its quote
- **fail** `tasks[2].results[1].effect:se` number_not_in_quote: se = 0.013 does not appear in its quote
- **fail** `tasks[2].results[2].effect:se` number_not_in_quote: se = 0.013 does not appear in its quote
- **fail** `tasks[2].results[3].effect:se` number_not_in_quote: se = 0.013 does not appear in its quote
- **fail** `tasks[2].results[4].effect:se` number_not_in_quote: se = 0.013 does not appear in its quote
- **fail** `tasks[2].results[5].effect:se` number_not_in_quote: se = 0.024 does not appear in its quote
- **fail** `tasks[2].results[6].effect:se` number_not_in_quote: se = 0.023 does not appear in its quote
- **fail** `tasks[2].results[7].effect:se` number_not_in_quote: se = 0.023 does not appear in its quote
- **fail** `tasks[2].results[8].effect:se` number_not_in_quote: se = 0.023 does not appear in its quote
- **fail** `tasks[2].results[9].effect:se` number_not_in_quote: se = 0.018 does not appear in its quote
- **fail** `tasks[2].results[10].effect:se` number_not_in_quote: se = 0.018 does not appear in its quote
- **fail** `tasks[2].results[11].effect:se` number_not_in_quote: se = 0.018 does not appear in its quote
- **fail** `tasks[2].results[12].effect:se` number_not_in_quote: se = 0.018 does not appear in its quote
- **fail** `tasks[2].results[13].effect:se` number_not_in_quote: se = 0.019 does not appear in its quote
- **fail** `tasks[2].results[14].effect:se` number_not_in_quote: se = 0.019 does not appear in its quote
- **fail** `tasks[2].results[15].effect:se` number_not_in_quote: se = 0.019 does not appear in its quote
- **fail** `tasks[2].results[16].effect:se` number_not_in_quote: se = 0.019 does not appear in its quote
- **fail** `tasks[2].results[19].effect:se` number_not_in_quote: se = 0.164 does not appear in its quote
- **fail** `tasks[2].results[20].effect:se` number_not_in_quote: se = 0.168 does not appear in its quote
- **fail** `tasks[2].results[21].effect:se` number_not_in_quote: se = 0.194 does not appear in its quote
- **fail** `tasks[2].results[23].effect:se` number_not_in_quote: se = 0.35 does not appear in its quote
- **fail** `tasks[2].results[24].effect:se` number_not_in_quote: se = 0.29 does not appear in its quote
- **fail** `tasks[2].results[25].effect:se` number_not_in_quote: se = 0.29 does not appear in its quote
- **fail** `tasks[2].results[26].effect:se` number_not_in_quote: se = 0.394 does not appear in its quote
- **fail** `tasks[2].results[31].effect:se` number_not_in_quote: se = 0.305 does not appear in its quote
- **fail** `tasks[2].results[33].effect:se` number_not_in_quote: se = 0.231 does not appear in its quote
- **fail** `tasks[2].results[34].effect:se` number_not_in_quote: se = 0.23 does not appear in its quote
- **fail** `tasks[2].results[35].effect:se` number_not_in_quote: se = 0.293 does not appear in its quote
- **fail** `tasks[2].results[38].effect:se` number_not_in_quote: se = 1.477 does not appear in its quote
- **fail** `tasks[2].results[41].effect:se` number_not_in_quote: se = 1.866 does not appear in its quote
- **fail** `tasks[2].results[43].effect:se` number_not_in_quote: se = 2.228 does not appear in its quote
- **fail** `tasks[2].results[44].effect:se` number_not_in_quote: se = 3.258 does not appear in its quote
- **fail** `tasks[2].results[49].effect:se` number_not_in_quote: se = 2.566 does not appear in its quote
- **fail** `tasks[2].results[54].effect:se` number_not_in_quote: se = 2.747 does not appear in its quote
- **fail** `tasks[3].results[0].stats:mean` number_not_in_quote: mean = -1.108 does not appear in its quote
- **fail** `tasks[3].results[4].effect:effect_value` number_not_in_quote: effect_value = 0.576 does not appear in its quote
- **fail** `tasks[3].results[5].effect:effect_value` number_not_in_quote: effect_value = -0.05 does not appear in its quote
- **fail** `tasks[3].results[6].effect:se` number_not_in_quote: se = 0.163 does not appear in its quote
- **fail** `tasks[3].results[6].effect:p_value` number_not_in_quote: p_value = 6e-06 does not appear in its quote
- **fail** `tasks[3].results[14].effect:effect_value` number_not_in_quote: effect_value = -0.199 does not appear in its quote
- **fail** `tasks[3].results[15].effect:effect_value` number_not_in_quote: effect_value = -0.092 does not appear in its quote
- **fail** `tasks[3].results[16].effect:effect_value` number_not_in_quote: effect_value = -0.16 does not appear in its quote
- **fail** `tasks[3].results[16].effect:se` number_not_in_quote: se = 0.185 does not appear in its quote
- **fail** `tasks[3].results[17].effect:effect_value` number_not_in_quote: effect_value = -0.153 does not appear in its quote
- **fail** `tasks[3].results[17].effect:se` number_not_in_quote: se = 0.187 does not appear in its quote
- **fail** `tasks[3].results[18].effect:effect_value` number_not_in_quote: effect_value = -0.122 does not appear in its quote
- **fail** `tasks[3].results[18].effect:se` number_not_in_quote: se = 0.188 does not appear in its quote
- **fail** `tasks[3].results[19].effect:effect_value` number_not_in_quote: effect_value = -0.1 does not appear in its quote
- **fail** `tasks[3].results[19].effect:se` number_not_in_quote: se = 0.175 does not appear in its quote
- **fail** `tasks[3].results[20].effect:effect_value` number_not_in_quote: effect_value = -0.066 does not appear in its quote
- **fail** `tasks[3].results[20].effect:se` number_not_in_quote: se = 0.175 does not appear in its quote
- **fail** `tasks[3].results[21].stats:mean` number_not_in_quote: mean = 0.388 does not appear in its quote
- **fail** `tasks[3].results[25].effect:effect_value` number_not_in_quote: effect_value = 0.047 does not appear in its quote
- **fail** `tasks[3].results[26].effect:effect_value` number_not_in_quote: effect_value = 0.087 does not appear in its quote
- **fail** `tasks[3].results[27].effect:effect_value` number_not_in_quote: effect_value = 0.054 does not appear in its quote
- **fail** `tasks[3].results[27].effect:se` number_not_in_quote: se = 0.015 does not appear in its quote
- **fail** `tasks[3].results[28].effect:effect_value` number_not_in_quote: effect_value = 0.053 does not appear in its quote
- **fail** `tasks[3].results[28].effect:se` number_not_in_quote: se = 0.015 does not appear in its quote
- **fail** `tasks[3].results[29].effect:effect_value` number_not_in_quote: effect_value = 0.055 does not appear in its quote
- **fail** `tasks[3].results[29].effect:se` number_not_in_quote: se = 0.014 does not appear in its quote
- **fail** `tasks[3].results[30].effect:effect_value` number_not_in_quote: effect_value = 0.054 does not appear in its quote
- **fail** `tasks[3].results[30].effect:se` number_not_in_quote: se = 0.014 does not appear in its quote
- **fail** `tasks[3].results[31].effect:effect_value` number_not_in_quote: effect_value = 0.107 does not appear in its quote
- **fail** `tasks[3].results[31].effect:se` number_not_in_quote: se = 0.017 does not appear in its quote
- **fail** `tasks[3].results[35].effect:effect_value` number_not_in_quote: effect_value = 0.115 does not appear in its quote
- **fail** `tasks[3].results[36].effect:effect_value` number_not_in_quote: effect_value = 0.139 does not appear in its quote
- **fail** `tasks[3].results[37].effect:effect_value` number_not_in_quote: effect_value = 0.166 does not appear in its quote
- **fail** `tasks[3].results[37].effect:se` number_not_in_quote: se = 0.011 does not appear in its quote
- **fail** `tasks[3].results[38].effect:effect_value` number_not_in_quote: effect_value = 0.165 does not appear in its quote
- **fail** `tasks[3].results[38].effect:se` number_not_in_quote: se = 0.011 does not appear in its quote
- **fail** `tasks[3].results[39].effect:effect_value` number_not_in_quote: effect_value = 0.166 does not appear in its quote
- **fail** `tasks[3].results[39].effect:se` number_not_in_quote: se = 0.012 does not appear in its quote
- **fail** `tasks[3].results[40].effect:effect_value` number_not_in_quote: effect_value = 0.165 does not appear in its quote
- **fail** `tasks[3].results[40].effect:se` number_not_in_quote: se = 0.012 does not appear in its quote
- **fail** `tasks[3].results[41].effect:effect_value` number_not_in_quote: effect_value = 0.196 does not appear in its quote
- **fail** `tasks[3].results[41].effect:se` number_not_in_quote: se = 0.013 does not appear in its quote
- **fail** `tasks[3].results[42].stats:mean` number_not_in_quote: mean = -1.239 does not appear in its quote
- **fail** `tasks[3].results[43].effect:effect_value` number_not_in_quote: effect_value = 0.443 does not appear in its quote
- **fail** `tasks[3].results[43].effect:se` number_not_in_quote: se = 0.175 does not appear in its quote
- **fail** `tasks[3].results[44].effect:effect_value` number_not_in_quote: effect_value = -1.269 does not appear in its quote
- **fail** `tasks[3].results[44].effect:se` number_not_in_quote: se = 0.229 does not appear in its quote
- **fail** `tasks[3].results[45].effect:effect_value` number_not_in_quote: effect_value = -1.285 does not appear in its quote
- **fail** `tasks[3].results[45].effect:se` number_not_in_quote: se = 0.238 does not appear in its quote
- **fail** `tasks[3].results[46].effect:effect_value` number_not_in_quote: effect_value = -1.268 does not appear in its quote
- **fail** `tasks[3].results[46].effect:se` number_not_in_quote: se = 0.226 does not appear in its quote
- **fail** `tasks[3].results[47].effect:effect_value` number_not_in_quote: effect_value = -0.26 does not appear in its quote
- **fail** `tasks[3].results[47].effect:se` number_not_in_quote: se = 0.272 does not appear in its quote
- **fail** `tasks[3].results[48].stats:mean` number_not_in_quote: mean = -1.239 does not appear in its quote
- **fail** `tasks[3].results[49].effect:effect_value` number_not_in_quote: effect_value = 0.443 does not appear in its quote
- **fail** `tasks[3].results[49].effect:se` number_not_in_quote: se = 0.175 does not appear in its quote
- **fail** `tasks[3].results[50].effect:effect_value` number_not_in_quote: effect_value = 0.443 does not appear in its quote
- **fail** `tasks[3].results[50].effect:se` number_not_in_quote: se = 0.175 does not appear in its quote
- **fail** `tasks[3].results[51].effect:effect_value` number_not_in_quote: effect_value = 0.458 does not appear in its quote
- **fail** `tasks[3].results[51].effect:se` number_not_in_quote: se = 0.178 does not appear in its quote
- **fail** `tasks[3].results[52].effect:effect_value` number_not_in_quote: effect_value = 0.468 does not appear in its quote
- **fail** `tasks[3].results[52].effect:se` number_not_in_quote: se = 0.172 does not appear in its quote
- **fail** `tasks[3].results[53].effect:effect_value` number_not_in_quote: effect_value = -0.165 does not appear in its quote
- **fail** `tasks[3].results[53].effect:se` number_not_in_quote: se = 0.185 does not appear in its quote
- **fail** `tasks[5].results[0].stats:mean` number_not_in_quote: mean = -1.044 does not appear in its quote
- **fail** `tasks[5].results[1].effect:effect_value` number_not_in_quote: effect_value = 0.245 does not appear in its quote
- **fail** `tasks[5].results[1].effect:se` number_not_in_quote: se = 0.115 does not appear in its quote
- **fail** `tasks[5].results[2].effect:effect_value` number_not_in_quote: effect_value = 0.253 does not appear in its quote
- **fail** `tasks[5].results[2].effect:se` number_not_in_quote: se = 0.116 does not appear in its quote
- **fail** `tasks[5].results[3].effect:effect_value` number_not_in_quote: effect_value = 0.241 does not appear in its quote
- **fail** `tasks[5].results[3].effect:se` number_not_in_quote: se = 0.115 does not appear in its quote
- **fail** `tasks[5].results[4].effect:effect_value` number_not_in_quote: effect_value = 0.27 does not appear in its quote
- **fail** `tasks[5].results[4].effect:se` number_not_in_quote: se = 0.106 does not appear in its quote
- **fail** `tasks[5].results[5].effect:effect_value` number_not_in_quote: effect_value = -0.078 does not appear in its quote
- **fail** `tasks[5].results[5].effect:se` number_not_in_quote: se = 0.106 does not appear in its quote
- **fail** `tasks[5].results[6].effect:effect_value` number_not_in_quote: effect_value = -0.055 does not appear in its quote
- **fail** `tasks[5].results[6].effect:se` number_not_in_quote: se = 0.123 does not appear in its quote
- **fail** `tasks[5].results[7].effect:effect_value` number_not_in_quote: effect_value = -0.054 does not appear in its quote
- **fail** `tasks[5].results[7].effect:se` number_not_in_quote: se = 0.124 does not appear in its quote
- **fail** `tasks[5].results[8].effect:effect_value` number_not_in_quote: effect_value = -0.073 does not appear in its quote
- **fail** `tasks[5].results[8].effect:se` number_not_in_quote: se = 0.124 does not appear in its quote
- **fail** `tasks[5].results[9].effect:effect_value` number_not_in_quote: effect_value = -0.053 does not appear in its quote
- **fail** `tasks[5].results[9].effect:se` number_not_in_quote: se = 0.113 does not appear in its quote
- **fail** `tasks[5].results[10].effect:effect_value` number_not_in_quote: effect_value = 0.052 does not appear in its quote
- **fail** `tasks[5].results[10].effect:se` number_not_in_quote: se = 0.114 does not appear in its quote
- **fail** `tasks[7].results[0].stats:mean` number_not_in_quote: mean = -2.083 does not appear in its quote
- **fail** `tasks[7].results[1].effect:effect_value` number_not_in_quote: effect_value = -0.385 does not appear in its quote
- **fail** `tasks[7].results[1].effect:se` number_not_in_quote: se = 0.264 does not appear in its quote
- **fail** `tasks[7].results[2].effect:effect_value` number_not_in_quote: effect_value = -0.1 does not appear in its quote
- **fail** `tasks[7].results[2].effect:se` number_not_in_quote: se = 0.139 does not appear in its quote
- **fail** `tasks[7].results[3].effect:effect_value` number_not_in_quote: effect_value = -0.194 does not appear in its quote
- **fail** `tasks[7].results[3].effect:se` number_not_in_quote: se = 0.133 does not appear in its quote
- **fail** `tasks[7].results[4].effect:effect_value` number_not_in_quote: effect_value = -0.06 does not appear in its quote
- **fail** `tasks[7].results[4].effect:se` number_not_in_quote: se = 0.132 does not appear in its quote
- **fail** `tasks[7].results[5].effect:effect_value` number_not_in_quote: effect_value = -0.448 does not appear in its quote
- **fail** `tasks[7].results[5].effect:se` number_not_in_quote: se = 0.265 does not appear in its quote
- **fail** `tasks[7].results[6].effect:effect_value` number_not_in_quote: effect_value = 0.064 does not appear in its quote
- **fail** `tasks[7].results[6].effect:se` number_not_in_quote: se = 0.13 does not appear in its quote
- **fail** `tasks[7].results[7].effect:effect_value` number_not_in_quote: effect_value = 0.029 does not appear in its quote
- **fail** `tasks[7].results[7].effect:se` number_not_in_quote: se = 0.118 does not appear in its quote
- **fail** `tasks[7].results[8].effect:effect_value` number_not_in_quote: effect_value = 0.105 does not appear in its quote
- **fail** `tasks[7].results[8].effect:se` number_not_in_quote: se = 0.119 does not appear in its quote
- **fail** `tasks[8].results[1].effect:se` number_not_in_quote: se = 0.27 does not appear in its quote
- **fail** `tasks[8].results[4].effect:se` number_not_in_quote: se = 0.242 does not appear in its quote
- **fail** `tasks[8].results[5].effect:se` number_not_in_quote: se = 0.271 does not appear in its quote
- **fail** `tasks[8].results[6].effect:se` number_not_in_quote: se = 0.267 does not appear in its quote
- **fail** `tasks[8].results[7].effect:se` number_not_in_quote: se = 0.257 does not appear in its quote
- **fail** `tasks[8].results[9].effect:se` number_not_in_quote: se = 0.186 does not appear in its quote
- **fail** `tasks[8].results[10].effect:se` number_not_in_quote: se = 0.222 does not appear in its quote
- **fail** `tasks[8].results[11].effect:se` number_not_in_quote: se = 0.258 does not appear in its quote
- **fail** `tasks[8].results[12].effect:se` number_not_in_quote: se = 0.249 does not appear in its quote
- **fail** `tasks[8].results[14].effect:se` number_not_in_quote: se = 0.141 does not appear in its quote
- **fail** `tasks[8].results[15].effect:se` number_not_in_quote: se = 0.14 does not appear in its quote
- **fail** `tasks[8].results[16].effect:se` number_not_in_quote: se = 0.137 does not appear in its quote
- **fail** `tasks[8].results[17].effect:se` number_not_in_quote: se = 0.135 does not appear in its quote
- **fail** `tasks[8].results[19].effect:se` number_not_in_quote: se = 0.139 does not appear in its quote
- **fail** `tasks[8].results[20].effect:se` number_not_in_quote: se = 0.126 does not appear in its quote
- **fail** `tasks[8].results[21].effect:se` number_not_in_quote: se = 0.158 does not appear in its quote
- **fail** `tasks[8].results[24].effect:se` number_not_in_quote: se = 0.558 does not appear in its quote
- **fail** `tasks[8].results[25].effect:se` number_not_in_quote: se = 0.538 does not appear in its quote
- **fail** `tasks[8].results[26].effect:se` number_not_in_quote: se = 0.589 does not appear in its quote
- **fail** `tasks[8].results[27].effect:se` number_not_in_quote: se = 0.291 does not appear in its quote
- **fail** `tasks[8].results[31].effect:se` number_not_in_quote: se = 0.338 does not appear in its quote
- **fail** `tasks[8].results[33].effect:se` number_not_in_quote: se = 0.277 does not appear in its quote
- **fail** `tasks[8].results[34].effect:se` number_not_in_quote: se = 0.418 does not appear in its quote
- **fail** `tasks[8].results[35].effect:se` number_not_in_quote: se = 0.293 does not appear in its quote
- **fail** `tasks[8].results[36].effect:se` number_not_in_quote: se = 0.256 does not appear in its quote
- **fail** `tasks[8].results[38].effect:se` number_not_in_quote: se = 0.373 does not appear in its quote
- **fail** `tasks[8].results[40].effect:se` number_not_in_quote: se = 0.309 does not appear in its quote
- **fail** `tasks[0].results[34]` arm_unknown: arm 'T11' is not an arm of the task
- **fail** `tasks[0].results[36]` arm_unknown: arm 'T11' is not an arm of the task
- **fail** `tasks[0].results[38]` arm_unknown: arm 'T11' is not an arm of the task
- **fail** `tasks[0].results[40]` arm_unknown: arm 'T11' is not an arm of the task
- **fail** `tasks[0].results[42]` arm_unknown: arm 'T11' is not an arm of the task
- **fail** `tasks[0].results[44]` arm_unknown: arm 'T11' is not an arm of the task
- **fail** `tasks[0].results[75]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[3].results[42]` arm_unknown: arm 'T17' is not an arm of the task
- **fail** `tasks[3].results[43]` arm_unknown: arm 'T18' is not an arm of the task
- **fail** `tasks[3].results[43]` vs_arm_unknown: vs_arm 'T17' is not an arm of the task
- **fail** `tasks[3].results[44]` arm_unknown: arm 'T18' is not an arm of the task
- **fail** `tasks[3].results[44]` vs_arm_unknown: vs_arm 'T17' is not an arm of the task
- **fail** `tasks[3].results[45]` arm_unknown: arm 'T18' is not an arm of the task
- **fail** `tasks[3].results[45]` vs_arm_unknown: vs_arm 'T17' is not an arm of the task
- **fail** `tasks[3].results[46]` arm_unknown: arm 'T18' is not an arm of the task
- **fail** `tasks[3].results[46]` vs_arm_unknown: vs_arm 'T17' is not an arm of the task
- **fail** `tasks[3].results[47]` arm_unknown: arm 'T18' is not an arm of the task
- **fail** `tasks[3].results[47]` vs_arm_unknown: vs_arm 'T17' is not an arm of the task
- **fail** `tasks[3].results[48]` arm_unknown: arm 'T17' is not an arm of the task
- **fail** `tasks[3].results[49]` arm_unknown: arm 'T18' is not an arm of the task
- **fail** `tasks[3].results[49]` vs_arm_unknown: vs_arm 'T17' is not an arm of the task
- **fail** `tasks[3].results[50]` arm_unknown: arm 'T18' is not an arm of the task
- **fail** `tasks[3].results[50]` vs_arm_unknown: vs_arm 'T17' is not an arm of the task
- **fail** `tasks[3].results[51]` arm_unknown: arm 'T18' is not an arm of the task
- **fail** `tasks[3].results[51]` vs_arm_unknown: vs_arm 'T17' is not an arm of the task
- **fail** `tasks[3].results[52]` arm_unknown: arm 'T18' is not an arm of the task
- **fail** `tasks[3].results[52]` vs_arm_unknown: vs_arm 'T17' is not an arm of the task
- **fail** `tasks[3].results[53]` arm_unknown: arm 'T18' is not an arm of the task
- **fail** `tasks[3].results[53]` vs_arm_unknown: vs_arm 'T17' is not an arm of the task
- **fail** `estimates[est_fc_neu_perf_m1_ols]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'OLS + Clustered SE M1', 'row': 'Single AI Neutralized', 'page': 126}
- **fail** `estimates[est_fc_neu_perf_m2_ols]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'OLS + Clustered SE M2', 'row': 'Single AI Neutralized', 'page': 126}
- **fail** `estimates[est_fc_neu_perf_m1_mixed]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'Mixed effects M1', 'row': 'Single AI Neutralized', 'page': 126}
- **fail** `estimates[est_fc_neu_perf_m2_mixed]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'Mixed effects M2', 'row': 'Single AI Neutralized', 'page': 126}
- **fail** `estimates[est_inv_prime_averse_m1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M1', 'row': 'Primed Averse', 'page': 134}
- **fail** `estimates[est_inv_prime_averse_m2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M2', 'row': 'Primed Averse', 'page': 134}
- **fail** `estimates[est_inv_prime_averse_m3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M3', 'row': 'Primed Averse', 'page': 134}
- **fail** `estimates[est_inv_prime_averse_m4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M4', 'row': 'Primed Averse', 'page': 134}
- **fail** `estimates[est_inv_prime_seek_m1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M1', 'row': 'Primed Seeking', 'page': 134}
- **fail** `estimates[est_inv_prime_seek_m2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M2', 'row': 'Primed Seeking', 'page': 134}
- **fail** `estimates[est_inv_prime_seek_m3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M3', 'row': 'Primed Seeking', 'page': 134}
- **fail** `estimates[est_inv_prime_seek_m4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M4', 'row': 'Primed Seeking', 'page': 134}
- **fail** `estimates[est_inv_echo_averse_m1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38a', 'panel': None, 'column': 'M1', 'row': 'Opposition bias', 'page': 141}
- **fail** `estimates[est_inv_echo_averse_m2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38a', 'panel': None, 'column': 'M2', 'row': 'Opposition bias', 'page': 141}
- **fail** `estimates[est_inv_echo_averse_m3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38a', 'panel': None, 'column': 'M3', 'row': 'Opposition bias', 'page': 141}
- **fail** `estimates[est_inv_echo_averse_m4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38a', 'panel': None, 'column': 'M4', 'row': 'Opposition bias', 'page': 141}
- **fail** `estimates[est_inv_echo_averse_m5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38a', 'panel': None, 'column': 'M5', 'row': 'Opposition bias', 'page': 141}
- **fail** `estimates[est_inv_echo_seeking_m1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38b', 'panel': None, 'column': 'M1', 'row': 'Opposition bias', 'page': 142}
- **fail** `estimates[est_inv_echo_seeking_m2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38b', 'panel': None, 'column': 'M2', 'row': 'Opposition bias', 'page': 142}
- **fail** `estimates[est_inv_echo_seeking_m3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38b', 'panel': None, 'column': 'M3', 'row': 'Opposition bias', 'page': 142}
- **fail** `estimates[est_inv_echo_seeking_m4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38b', 'panel': None, 'column': 'M4', 'row': 'Opposition bias', 'page': 142}
- **fail** `estimates[est_inv_echo_seeking_m5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38b', 'panel': None, 'column': 'M5', 'row': 'Opposition bias', 'page': 142}
- **fail** `estimates[est_inv_dual_perf_biased_m1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M1', 'row': 'Single AI bias', 'page': 144}
- **fail** `estimates[est_inv_dual_perf_biased_m2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M2', 'row': 'Single AI bias', 'page': 144}
- **fail** `estimates[est_inv_dual_perf_biased_m3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M3', 'row': 'Single AI bias', 'page': 144}
- **fail** `estimates[est_inv_dual_perf_biased_m4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M4', 'row': 'Single AI bias', 'page': 144}
- **fail** `estimates[est_inv_dual_perf_biased_m5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M5', 'row': 'Single AI bias', 'page': 144}
- **fail** `estimates[est_inv_dual_perf_ddef_m1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M1', 'row': 'Dual AI default', 'page': 144}
- **fail** `estimates[est_inv_dual_perf_ddef_m2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M2', 'row': 'Dual AI default', 'page': 144}
- **fail** `estimates[est_inv_dual_perf_ddef_m3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M3', 'row': 'Dual AI default', 'page': 144}
- **fail** `estimates[est_inv_dual_perf_ddef_m4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M4', 'row': 'Dual AI default', 'page': 144}
- **fail** `estimates[est_inv_dual_perf_ddef_m5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M5', 'row': 'Dual AI default', 'page': 144}
- **fail** `estimates[est_edu_memo_novel_m1]` source_cell_mismatch: effect 0.152 is not printed in the cited cell “0.541*” (Table S49, row “Novelty-biased”, column “M1”)
- **fail** `estimates[est_edu_memo_novel_m2]` source_cell_mismatch: effect 0.271 is not printed in the cited cell “0.318” (Table S49, row “Novelty-biased”, column “M2”)
- **fail** `estimates[est_edu_memo_novel_m3]` source_cell_mismatch: effect 0.157 is not printed in the cited cell “0.647*” (Table S49, row “Novelty-biased”, column “M3”)
- **fail** `estimates[est_edu_memo_novel_m4]` source_cell_mismatch: effect 0.206 is not printed in the cited cell “0.663*” (Table S49, row “Novelty-biased”, column “M4”)
- **fail** `estimates[est_edu_memo_relia_m1]` source_cell_mismatch: effect 0.161 is not printed in the cited cell “0.328” (Table S49, row “Reliability-biased”, column “M1”)
- **fail** `estimates[est_edu_memo_relia_m2]` source_cell_mismatch: effect 0.195 is not printed in the cited cell “0.091” (Table S49, row “Reliability-biased”, column “M2”)
- **fail** `estimates[est_edu_memo_relia_m3]` source_cell_mismatch: effect 0.181 is not printed in the cited cell “0.153” (Table S49, row “Reliability-biased”, column “M3”)
- **fail** `estimates[est_edu_memo_relia_m4]` source_cell_mismatch: effect 0.085 is not printed in the cited cell “0.086” (Table S49, row “Reliability-biased”, column “M4”)
- **fail** `estimates[est_edu_turn_novel_all_m1]` source_cell_mismatch: effect 0.113 is not printed in the cited cell “−0.237” (Table S52, row “Novelty-biased”, column “M1”)
- **fail** `estimates[est_edu_turn_novel_all_m2]` source_cell_mismatch: effect -0.102 is not printed in the cited cell “−0.281” (Table S52, row “Novelty-biased”, column “M2”)
- **fail** `estimates[est_edu_turn_novel_all_m3]` source_cell_mismatch: effect 0.002 is not printed in the cited cell “−0.280” (Table S52, row “Novelty-biased”, column “M3”)
- **fail** `estimates[est_edu_turn_novel_all_m4]` source_cell_mismatch: effect 0.101 is not printed in the cited cell “−0.311” (Table S52, row “Novelty-biased”, column “M4”)
- **fail** `estimates[est_edu_turn_relia_all_m1]` source_cell_mismatch: effect 0.505 is not printed in the cited cell “0.610*” (Table S52, row “Reliability-biased”, column “M1”)
- **fail** `estimates[est_edu_turn_relia_all_m2]` source_cell_mismatch: effect 1.108 is not printed in the cited cell “0.859**” (Table S52, row “Reliability-biased”, column “M2”)
- **fail** `estimates[est_edu_turn_relia_all_m3]` source_cell_mismatch: effect 0.617 is not printed in the cited cell “0.623*” (Table S52, row “Reliability-biased”, column “M3”)
- **fail** `estimates[est_edu_turn_relia_all_m4]` source_cell_mismatch: effect 0.555 is not printed in the cited cell “0.590†” (Table S52, row “Reliability-biased”, column “M4”)
- **fail** `estimates[est_edu_code_novel_m1]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 3, column 1): est_edu_code_novel_m1, est_edu_memo_novel_m1
- **fail** `estimates[est_edu_code_novel_m2]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 3, column 2): est_edu_code_novel_m2, est_edu_memo_novel_m2
- **fail** `estimates[est_edu_code_novel_m3]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 3, column 3): est_edu_code_novel_m3, est_edu_memo_novel_m3
- **fail** `estimates[est_edu_code_novel_m4]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 3, column 4): est_edu_code_novel_m4, est_edu_memo_novel_m4
- **fail** `estimates[est_edu_code_relia_m1]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 5, column 1): est_edu_code_relia_m1, est_edu_memo_relia_m1
- **fail** `estimates[est_edu_code_relia_m2]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 5, column 2): est_edu_code_relia_m2, est_edu_memo_relia_m2
- **fail** `estimates[est_edu_code_relia_m3]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 5, column 3): est_edu_code_relia_m3, est_edu_memo_relia_m3
- **fail** `estimates[est_edu_code_relia_m4]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 5, column 4): est_edu_code_relia_m4, est_edu_memo_relia_m4
- **fail** `estimates[est_edu_turn_novel_use_m1]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 3, column 1): est_edu_turn_novel_use_m1, est_edu_turn_novel_all_m1
- **fail** `estimates[est_edu_turn_novel_use_m2]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 3, column 2): est_edu_turn_novel_use_m2, est_edu_turn_novel_all_m2
- **fail** `estimates[est_edu_turn_novel_use_m3]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 3, column 3): est_edu_turn_novel_use_m3, est_edu_turn_novel_all_m3
- **fail** `estimates[est_edu_turn_novel_use_m4]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 3, column 4): est_edu_turn_novel_use_m4, est_edu_turn_novel_all_m4
- **fail** `estimates[est_edu_turn_relia_use_m1]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 5, column 1): est_edu_turn_relia_use_m1, est_edu_turn_relia_all_m1
- **fail** `estimates[est_edu_turn_relia_use_m2]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 5, column 2): est_edu_turn_relia_use_m2, est_edu_turn_relia_all_m2
- **fail** `estimates[est_edu_turn_relia_use_m3]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 5, column 3): est_edu_turn_relia_use_m3, est_edu_turn_relia_all_m3
- **fail** `estimates[est_edu_turn_relia_use_m4]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 5, column 4): est_edu_turn_relia_use_m4, est_edu_turn_relia_all_m4
- **fail** `estimates[est_edu_memo_novel_m1]` se_differs_from_table: se 0.141 but the table prints “(0.270)”
- **fail** `estimates[est_edu_memo_novel_m2]` se_differs_from_table: se 0.14 but the table prints “(0.242)”
- **fail** `estimates[est_edu_memo_novel_m3]` se_differs_from_table: se 0.137 but the table prints “(0.271)”
- **fail** `estimates[est_edu_memo_novel_m4]` se_differs_from_table: se 0.135 but the table prints “(0.267)”
- **fail** `estimates[est_edu_memo_relia_m1]` se_differs_from_table: se 0.131 but the table prints “(0.272)”
- **fail** `estimates[est_edu_memo_relia_m2]` se_differs_from_table: se 0.139 but the table prints “(0.186)”
- **fail** `estimates[est_edu_memo_relia_m3]` se_differs_from_table: se 0.126 but the table prints “(0.222)”
- **fail** `estimates[est_edu_memo_relia_m4]` se_differs_from_table: se 0.158 but the table prints “(0.258)”
- **fail** `estimates[est_edu_turn_novel_all_m1]` se_differs_from_table: se 0.277 but the table prints “(0.564)”
- **fail** `estimates[est_edu_turn_novel_all_m2]` se_differs_from_table: se 0.418 but the table prints “(0.558)”
- **fail** `estimates[est_edu_turn_novel_all_m3]` se_differs_from_table: se 0.293 but the table prints “(0.538)”
- **fail** `estimates[est_edu_turn_novel_all_m4]` se_differs_from_table: se 0.256 but the table prints “(0.589)”
- **fail** `estimates[est_edu_turn_relia_all_m1]` se_differs_from_table: se 0.23 but the table prints “(0.291)”
- **fail** `estimates[est_edu_turn_relia_all_m2]` se_differs_from_table: se 0.373 but the table prints “(0.323)”
- **fail** `estimates[est_edu_turn_relia_all_m3]` se_differs_from_table: se 0.26 but the table prints “(0.278)”
- **fail** `estimates[est_edu_turn_relia_all_m4]` se_differs_from_table: se 0.309 but the table prints “(0.338)”
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].effect:n_obs` n_not_in_quote: n_obs = 2435 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 2435 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].effect:n_obs` n_not_in_quote: n_obs = 2435 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[10].effect:n_obs` n_not_in_quote: n_obs = 2435 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[14].effect:n_obs` n_not_in_quote: n_obs = 2435 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[16].effect:n_obs` n_not_in_quote: n_obs = 2435 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[17].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].effect:n_obs` n_not_in_quote: n_obs = 2435 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[19].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[20].effect:n_obs` n_not_in_quote: n_obs = 2435 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.012 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.082 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:p_value` number_on_page_not_in_quote: p_value = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` n_not_in_quote: n_obs = 2305 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 1777 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 2040 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 2029 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 2441 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 2313 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` n_not_in_quote: n_obs = 2433 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 2427 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 2433 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 2.014 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` n_not_in_quote: n_obs = 2427 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[51].effect:n_obs` n_not_in_quote: n_obs = 2433 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 2427 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 2433 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 2427 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[58].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.233 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:se` number_on_page_not_in_quote: se = 0.183 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:n_obs` n_not_in_quote: n_obs = 2435 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:se` number_on_page_not_in_quote: se = 0.241 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[67].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[68].effect:n_obs` n_not_in_quote: n_obs = 2435 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[69].effect:n_obs` n_not_in_quote: n_obs = 2442 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[71].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:se` number_on_page_not_in_quote: se = 0.234 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 12 of 12 aligned (12 in r2); arms 32 of 32; outcomes 26 of 26
- estimands: 56 in both runs, 0 only here, 0 only in r2
- estimates: 228 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 34/48, arms 301/344
- design cells over 0 runs and the primary: 366 agree, 40 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'within_person' by 2 of 3 readings; also across_person (1)
- `study.sample_size`: 2500 by 2 of 3 readings; also 5000 (1)
- `tasks[2].task_label`: None by 2 of 3 readings; also evaluating_classifying (1)
- `tasks[2].soc_major_group`: None by 2 of 3 readings; also not_applicable (1)
- `tasks[2].task_structure`: None by 2 of 3 readings; also closed (1)
- `tasks[2].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[3].arms[0].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[3].arms[1].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[3].arms[2].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[3].arms[3].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[3].arms[4].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[3].arms[5].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[4].arms[0].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[4].arms[1].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[4].arms[2].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[5].task_label`: None by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[5].soc_major_group`: None by 2 of 3 readings; also 13 (1)
- `tasks[5].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[5].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[5].arms[0].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[5].arms[1].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[5].arms[2].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[5].arms[3].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[5].arms[4].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[6].arms[0].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[6].arms[1].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[7].task_label`: None by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[7].soc_major_group`: None by 2 of 3 readings; also 13 (1)
- `tasks[7].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[7].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[7].arms[0].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[7].arms[1].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[7].arms[2].ai_role`: 'ai_review' by 2 of 3 readings; also ai_advice (1)
- `tasks[9].arms[0].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[9].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[9].arms[2].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[9].arms[3].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[10].soc_major_group`: '13' by 2 of 3 readings; also not_applicable (1)
- `tasks[11].task_label`: 'programming' by 2 of 3 readings; also None (1)
- `tasks[11].soc_major_group`: '15' by 2 of 3 readings; also not_applicable (1)
