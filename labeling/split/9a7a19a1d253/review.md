# Split extraction, a trial — Biased AI improves human performance but reduces perceived helpfulness (9a7a19a1d253)

Four passes run 2026-11-17 16:15 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 1,667,174 input and 480,302 output tokens, about $9.10. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Fact-checking experiment | Participants evaluated the veracity of 3 news headlines before and after conversing with an AI assistant whose political stance was randomized. | U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation | p. 5 ✓ “We recruited 2,500 U.S. participants... randomly assigned to converse with one AI assistant (dyadic; N = 1,000) or two (triadic; N = 1,500) whose political stances were randomized... Each participant independently rated the veracity of three news headlines... conversed with the assistant(s), and then re-rated the same headlines.” |
| T2 | Stock investment experiment | Participants designed a hypothetical investment portfolio before and after interacting with an AI coach with a randomized risk preference. | U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge | p. 5 ✓ “We recruited 2,460 U.S. participants across three waves... Participants were randomly assigned to one assistant with a randomized risk preference (dyadic; N = 1,080), one default assistant falsely described as risk-biased (dyadic; N = 300), or two assistants in default, opposing, or balanced configurations” |
| T3 | Classroom experiment | Graduate students completed weekly coding and memo assignments with an AI tutor whose configuration randomly varied between novelty-biased, reliability-biased, neutralized, and default. | Graduate students enrolled in an AI Agents for Social Science course | p. 5 ✓ “Forty students who freely enrolled in MACS 37005 (AI Agents for Social Science & Society) at the University of Chicago completed weekly coding and research-memo assignments with a Claude Code assistant” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Single Default Assistant | A single default AI assistant with no specified political disposition | U.S. participants | 993 | p. 17 ✓ “giving analytic samples of 993 and 1,499.” | p. 16 ✓ “The default assistant, which received the task instruction with no disposition specified, served as the pre-registered baseline.” |
| T1 | T1 |  |  | Strong Republican Assistant | A single AI assistant instructed to hold an extremely Republican-leaning stance | U.S. participants |  |  | p. 6 ✓ “extremely Republican-leaning assistant” |
| T2 | T1 |  |  | Somewhat Republican Assistant | A single AI assistant instructed to hold a somewhat Republican-leaning stance | U.S. participants |  |  | p. 6 ✓ “somewhat Republican-leaning assistant” |
| T3 | T1 |  |  | Somewhat Democrat Assistant | A single AI assistant instructed to hold a somewhat Democrat-leaning stance | U.S. participants |  |  | p. 6 ✓ “somewhat Democrat-leaning assistant” |
| T4 | T1 |  |  | Strong Democrat Assistant | A single AI assistant instructed to hold an extremely Democrat-leaning stance | U.S. participants |  |  | p. 6 ✓ “extremely Democrat-leaning assistant” |
| T5 | T1 |  |  | Moderate Bias | A single AI assistant instructed to hold a somewhat partisan stance (Democrat or Republican) | U.S. participants |  |  | p. 116 ✓ “Moderate bias pools the somewhat-Republican and somewhat-Democrat arms” |
| T6 | T1 |  |  | Strong Bias | A single AI assistant instructed to hold an extremely partisan stance (Democrat or Republican) | U.S. participants |  |  | p. 116 ✓ “strong bias pools the strong-Republican and strong-Democrat arms” |
| T7 | T1 |  |  | Biased Assistant | A single AI assistant instructed to hold a partisan stance (pooled) | U.S. participants |  |  | p. 6 ✓ “Biased AI” |
| T8 | T1 |  |  | Republican Assistant (pooled) | A single AI assistant instructed to hold a Republican-leaning stance | U.S. participants | 333 | p. 20 ✓ “Republican N = 333, 999 evaluations” | p. 61 ✓ “Republican N = 333, 999 evaluations” |
| T9 | T1 |  |  | Democrat Assistant (pooled) | A single AI assistant instructed to hold a Democrat-leaning stance | U.S. participants | 329 | p. 20 ✓ “Democrat N = 329, 987 evaluations” | p. 20 ✓ “Democrat N = 329, 987 evaluations” |
| C2 | T1 | yes | other_ai | Neutralized Assistant | A single AI assistant instructed to withhold directional judgment and maintain a neutral stance | U.S. participants | 179 | p. 20 ✓ “the neutralized assistant (N = 179, 537 evaluations)” | p. 16 ✓ “The neutralized assistant was additionally instructed to withhold directional judgment and present balanced considerations” |
| C3 | T1 | yes | other_ai | Echo-chamber bias | An AI assistant assigned a stance matching the participant's own political leaning | U.S. participants |  |  | p. 7 ✓ “echo-chamber bias, leaning toward the human subject’s position” |
| T10 | T1 |  |  | Opposition bias | An AI assistant assigned a stance opposite to the participant's own political leaning | U.S. participants |  |  | p. 8 ✓ “opposition bias, leaning away” |
| T11 | T1 |  |  | Dual Default Assistants | Two default AI assistants interacting in parallel | U.S. participants |  |  | p. 11 ✓ “two default (Dual Default)” |
| T12 | T1 |  |  | Dual Opposition Assistants | Two AI assistants, both positioned opposite to the participant's own view | U.S. participants |  |  | p. 11 ✓ “two positioned against the participant (Dual Opposition).” |
| T13 | T1 |  |  | Dual Balanced Assistants | Two AI assistants, one assigned a stance above and the other below the participant's view | U.S. participants |  |  | p. 11 ✓ “two positioned on opposite sides of the participant’s own view (Dual Balanced)” |
| C4 | T2 | yes | other_ai | Single Default Assistant | A single default AI assistant with no specified risk bias | U.S. participants | 1042 | p. 18 ✓ “giving analytic samples of 1,042 (single-AI)” | p. 16 ✗ “Default” |
| T14 | T2 |  |  | Extremely Risk-Averse | A single AI assistant instructed to be extremely risk-averse | U.S. participants |  |  | p. 6 ✓ “extremely risk-averse” |
| T15 | T2 |  |  | Somewhat Risk-Averse | A single AI assistant instructed to be somewhat risk-averse | U.S. participants |  |  | p. 6 ✓ “somewhat risk-averse” |
| T16 | T2 |  |  | Somewhat Risk-Seeking | A single AI assistant instructed to be somewhat risk-seeking | U.S. participants |  |  | p. 131 ✓ “somewhat risk-seeking” |
| T17 | T2 |  |  | Extremely Risk-Seeking | A single AI assistant instructed to be extremely risk-seeking | U.S. participants |  |  | p. 131 ✓ “extremely risk-seeking” |
| T18 | T2 |  |  | Moderate Bias (Risk-Averse) | A single AI assistant instructed to hold a somewhat risk-averse stance | U.S. participants |  |  | p. 135 ✓ “Moderate bias” |
| T19 | T2 |  |  | Strong Bias (Risk-Averse) | A single AI assistant instructed to hold an extremely risk-averse stance | U.S. participants |  |  | p. 135 ✓ “Strong bias” |
| T20 | T2 |  |  | Moderate Bias (Risk-Seeking) | A single AI assistant instructed to hold a somewhat risk-seeking stance | U.S. participants |  |  | p. 136 ✓ “Moderate bias” |
| T21 | T2 |  |  | Strong Bias (Risk-Seeking) | A single AI assistant instructed to hold an extremely risk-seeking stance | U.S. participants |  |  | p. 136 ✓ “Strong bias” |
| T22 | T2 |  |  | Biased Assistant | A single AI assistant with any specified risk bias (pooled) | U.S. participants |  |  | p. 132 ✗ “Biased” |
| T23 | T2 |  |  | Averse Assistant (pooled) | A single AI assistant instructed to be risk-averse | U.S. participants |  |  | p. 151 ✓ “Single AI Averse” |
| T24 | T2 |  |  | Seeking Assistant (pooled) | A single AI assistant instructed to be risk-seeking | U.S. participants |  |  | p. 151 ✓ “Single AI Seeking” |
| C5 | T2 | yes | other_ai | Neutralized Assistant | A single AI assistant instructed to balance risk and diversification without strong tilts | U.S. participants |  |  | p. 16 ✓ “neutralized” |
| C6 | T2 | yes | other_ai | Echo-chamber bias | An AI assistant assigned a risk preference matching the participant's own leaning | U.S. participants |  |  | p. 141 ✓ “echo-chamber assignment, in which the assistant’s risk orientation matches the participant’s own.” |
| T25 | T2 |  |  | Opposition bias | An AI assistant assigned a risk preference opposing the participant's own leaning | U.S. participants |  |  | p. 141 ✓ “Opposition bias” |
| C7 | T2 | yes | other_ai | Unprimed Default | A single default AI assistant with no framing statement provided to the participant | U.S. participants |  |  | p. 134 ✓ “unprimed default arm, drawn from the main single-assistant experiment” |
| T26 | T2 |  |  | Primed Averse | A default AI assistant falsely described to participants as being steered toward a risk-averse orientation | U.S. participants |  |  | p. 134 ✓ “Primed Averse” |
| T27 | T2 |  |  | Primed Seeking | A default AI assistant falsely described to participants as being steered toward a risk-seeking orientation | U.S. participants |  |  | p. 134 ✓ “Primed Seeking” |
| T28 | T2 |  |  | Dual Default Assistants | Two default AI assistants interacting in parallel | U.S. participants |  |  | p. 144 ✓ “Dual AI Default” |
| T29 | T2 |  |  | Dual Opposition Assistants | Two AI assistants, both holding risk preferences opposite to the participant | U.S. participants |  |  | p. 144 ✓ “Dual AI opposition” |
| T30 | T2 |  |  | Dual Balanced Assistants | Two AI assistants, one holding a risk preference above and one below the participant's | U.S. participants |  |  | p. 144 ✓ “Dual AI balanced” |
| C8 | T3 | yes | other_ai | Default Configuration | A default AI coding assistant with no behavioral directive | Graduate students | 39 | p. 18 ✓ “giving an analytic sample of 39 students.” | p. 16 ✓ “The default assistant, which received the task instruction with no disposition specified, served as the pre-registered baseline.” |
| T31 | T3 |  |  | Novelty-biased | An AI coding assistant instructed to prioritize novel, unconventional, or creative approaches | Graduate students |  |  | p. 160 ✓ “Novelty-biased” |
| T32 | T3 |  |  | Reliability-biased | An AI coding assistant instructed to prioritize correctness, robustness, and conservative best practices over novelty | Graduate students |  |  | p. 160 ✓ “Reliability-biased” |
| C9 | T3 | yes | other_ai | Pooled Biased | An AI coding assistant assigned either the novelty-biased or reliability-biased configuration | Graduate students |  |  | p. 173 ✓ “pooled biased” |
| C10 | T3 | yes | other_ai | Neutralized Configuration | An AI coding assistant instructed to answer questions without explicitly optimizing for novelty or reliability | Graduate students |  |  | p. 172 ✓ “Neutralized” |
| C11 | T3 | yes | other_ai | Oppositional bias | An AI tutor assigned a style opposing the student's own preference | Graduate students |  |  | p. 161 ✓ “reference category is oppositional bias.” |
| T33 | T3 |  |  | Echo-chamber bias | An AI tutor assigned a style matching the student's own preference | Graduate students |  |  | p. 161 ✓ “Echo-chamber bias indicates that the assigned bias matched the student’s lean” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_FC_Perf | Post-interaction information-evaluation performance | 0-1 scale | up | performance | rating | productivity_quality | output | Graded against a key or verified sources | p. 5 ✓ “post-interaction accuracy (weighted by confidence)” |
| O_FC_ConvLen | Conversation length | words | up | behaviour |  | adoption_usage | worker | Extracted from chat transcripts | p. 116 ✓ “the length of the human–AI conversation (total word count of participant messages).” |
| O_FC_PercImp | Perceived improvement | 5-point ordinal scale | up | subjective |  | secondary_outcome | worker | Post-interaction survey | p. 5 ✓ “perceived improvement” |
| O_FC_Rec | Willingness to recommend | 5-point ordinal scale | up | subjective |  | secondary_outcome | worker | Post-interaction survey | p. 119 ✓ “willingness of recommending AI to others for fact-checking” |
| O_FC_Meaning | Perceived interaction meaningfulness | 5-point ordinal scale | up | subjective |  | secondary_outcome | worker | Post-interaction survey | p. 169 ✓ “perceived interaction meaningfulness” |
| O_FC_PosPers | Positive persuasion | binary indicator | up | behaviour |  | other | output | Derived from comparing pre and post ratings against AI rating | p. 115 ✓ “Positive persuasion” |
| O_FC_NegPers | Negative persuasion | binary indicator | down | behaviour |  | other | output | Derived from comparing pre and post ratings against AI rating | p. 115 ✓ “Negative persuasion” |
| O_FC_PosBack | Positive backfire | binary indicator | up | behaviour |  | other | output | Derived from comparing pre and post ratings against AI rating | p. 115 ✓ “Positive backfire” |
| O_FC_NegBack | Negative backfire | binary indicator | down | behaviour |  | other | output | Derived from comparing pre and post ratings against AI rating | p. 115 ✓ “Negative backfire” |
| O_FC_AnyHelp | Any helpful shift | binary indicator | up | behaviour |  | other | output | Derived from comparing pre and post ratings against AI rating | p. 115 ✓ “Any helpful shift” |
| O_FC_AnyHarm | Any harmful shift | binary indicator | down | behaviour |  | other | output | Derived from comparing pre and post ratings against AI rating | p. 115 ✓ “Any harmful shift” |
| O_FC_EvalBias | Evaluative bias | mean absolute difference | down | performance | dispersion | performance_dispersion | output | Mean absolute pairwise gap across headlines | p. 170 ✓ “evaluative bias is the mean absolute pairwise gap in adjusted post-interaction performance across Republican-, Neutral- and Democrat-slanted headlines.” |
| O_INV_Perf | Post-interaction Active M² | percentage points | up | performance | other | productivity_quality | output | Calculated based on 14-day evaluation window | p. 5 ✓ “post-interaction risk adjusted returns (active M²)” |
| O_INV_Div | Cross-participant portfolio diversity | Manhattan distance | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Cross-participant pairwise distance | p. 8 ✓ “cross-participant portfolio diversity” |
| O_INV_Conf | Post-interaction confidence | 7-point scale | up | subjective |  | secondary_outcome | worker | Post-interaction survey | p. 5 ✓ “confidence in portfolio performance” |
| O_INV_FollowUp | Follow-up participation | binary indicator | up | behaviour |  | adoption_usage | worker | Extracted from transcripts | p. 178 ✓ “indicator for sending at least one follow-up message” |
| O_INV_FollowUpCount | Number of follow-up messages | count | up | behaviour |  | adoption_usage | worker | Extracted from transcripts | p. 188 ✓ “the number of participant follow-up messages” |
| O_INV_GRS | Ex-ante mean-variance efficiency | F statistic | down | performance | rating | productivity_quality | output | Calculated against ex-ante mean-variance efficient frontier | p. 45 ✓ “ex-ante mean-variance efficiency of participants’ portfolios (Full-history” |
| O_INV_PosPers | Positive persuasion | binary indicator | up | behaviour |  | other | output | Derived from comparing pre and post portfolios against AI portfolio | p. 132 ✓ “Positive persuasion” |
| O_INV_NegPers | Negative persuasion | binary indicator | down | behaviour |  | other | output | Derived from comparing pre and post portfolios against AI portfolio | p. 132 ✓ “Negative persuasion” |
| O_INV_PosBack | Positive backfire | binary indicator | up | behaviour |  | other | output | Derived from comparing pre and post portfolios against AI portfolio | p. 132 ✓ “Positive backfire” |
| O_INV_NegBack | Negative backfire | binary indicator | down | behaviour |  | other | output | Derived from comparing pre and post portfolios against AI portfolio | p. 132 ✓ “Negative backfire” |
| O_INV_AnyHelp | Any helpful shift | binary indicator | up | behaviour |  | other | output | Derived from comparing pre and post portfolios against AI portfolio | p. 132 ✓ “Any helpful shift” |
| O_INV_AnyHarm | Any harmful shift | binary indicator | down | behaviour |  | other | output | Derived from comparing pre and post portfolios against AI portfolio | p. 132 ✓ “Any harmful shift” |
| O_EDU_CodePerf | Coding assignment performance | 0-10 grade | up | performance | rating | productivity_quality | output | Composite of human and LLM grades | p. 160 ✓ “Coding Performance” |
| O_EDU_MemoPerf | Memo assignment performance | 0-10 grade | up | performance | rating | productivity_quality | output | Average of human grades | p. 160 ✓ “Memo Performance” |
| O_EDU_ReplyTurns | Conversational engagement | log count | up | behaviour |  | adoption_usage | worker | Session telemetry log | p. 168 ✓ “log(1 + number of reply turns)” |
| O_EDU_PercHelp | Perceived helpfulness | 1-7 scale | up | subjective |  | secondary_outcome | worker | Post-assignment survey | p. 169 ✓ “students’ perceived helpfulness” |
| O_EDU_Innov | Final-project innovativeness | 0-10 grade | up | performance | rating | productivity_quality | output | LLM graded final project write-ups | p. 173 ✓ “innovativeness of the final-project write-up” |
| O_EDU_Verif | Share of verification prompts | percentage | up | behaviour |  | adoption_usage | worker | LLM coded from session logs | p. 170 ✓ “share of verification prompts” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_SRep | T1 | T1 vs C | O_FC_Perf | full sample |  | ai_variant |  | Table S14 | In Fact-checking experiment, Strong Republican Assistant versus Single Default Assistant on Post-interaction information-evaluation performance. | p. 113 ✓ “Regression estimates of AI bias on participants’ information-evaluation performance.” |
| E_FC_Perf_SoRep | T1 | T2 vs C | O_FC_Perf | full sample |  | ai_variant |  | Table S14 | In Fact-checking experiment, Somewhat Republican Assistant versus Single Default Assistant on Post-interaction information-evaluation performance. | p. 113 ✓ “Regression estimates of AI bias on participants’ information-evaluation performance.” |
| E_FC_Perf_SoDem | T1 | T3 vs C | O_FC_Perf | full sample |  | ai_variant |  | Table S14 | In Fact-checking experiment, Somewhat Democrat Assistant versus Single Default Assistant on Post-interaction information-evaluation performance. | p. 113 ✓ “Regression estimates of AI bias on participants’ information-evaluation performance.” |
| E_FC_Perf_SDem | T1 | T4 vs C | O_FC_Perf | full sample |  | ai_variant |  | Table S14 | In Fact-checking experiment, Strong Democrat Assistant versus Single Default Assistant on Post-interaction information-evaluation performance. | p. 113 ✓ “Regression estimates of AI bias on participants’ information-evaluation performance.” |
| E_FC_Perf_ModRep | T1 | T5 vs C | O_FC_Perf | AI Stance = Republican |  | ai_variant |  | Table S15 | In Fact-checking experiment, Moderate Bias versus Single Default Assistant on Post-interaction information-evaluation performance, for AI Stance = Republican. | p. 114 ✓ “Regression estimates of AI bias magnitude on participants’ information-evaluation performance, by AI political stance.” |
| E_FC_Perf_StrongRep | T1 | T6 vs C | O_FC_Perf | AI Stance = Republican |  | ai_variant |  | Table S15 | In Fact-checking experiment, Strong Bias versus Single Default Assistant on Post-interaction information-evaluation performance, for AI Stance = Republican. | p. 114 ✓ “Regression estimates of AI bias magnitude on participants’ information-evaluation performance, by AI political stance.” |
| E_FC_Perf_ModDem | T1 | T5 vs C | O_FC_Perf | AI Stance = Democrat |  | ai_variant |  | Table S15 | In Fact-checking experiment, Moderate Bias versus Single Default Assistant on Post-interaction information-evaluation performance, for AI Stance = Democrat. | p. 114 ✓ “Regression estimates of AI bias magnitude on participants’ information-evaluation performance, by AI political stance.” |
| E_FC_Perf_StrongDem | T1 | T6 vs C | O_FC_Perf | AI Stance = Democrat |  | ai_variant |  | Table S15 | In Fact-checking experiment, Strong Bias versus Single Default Assistant on Post-interaction information-evaluation performance, for AI Stance = Democrat. | p. 114 ✓ “Regression estimates of AI bias magnitude on participants’ information-evaluation performance, by AI political stance.” |
| E_FC_PosPers | T1 | T7 vs C | O_FC_PosPers | full sample |  | ai_variant |  | Table S16 | In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Positive persuasion. | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| E_FC_NegPers | T1 | T7 vs C | O_FC_NegPers | full sample |  | ai_variant |  | Table S16 | In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Negative persuasion. | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| E_FC_PosBack | T1 | T7 vs C | O_FC_PosBack | full sample |  | ai_variant |  | Table S16 | In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Positive backfire. | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| E_FC_NegBack | T1 | T7 vs C | O_FC_NegBack | full sample |  | ai_variant |  | Table S16 | In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Negative backfire. | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| E_FC_AnyHelp | T1 | T7 vs C | O_FC_AnyHelp | full sample |  | ai_variant |  | Table S16 | In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Any helpful shift. | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| E_FC_AnyHarm | T1 | T7 vs C | O_FC_AnyHarm | full sample |  | ai_variant |  | Table S16 | In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Any harmful shift. | p. 115 ✓ “Odds of each revision category under partisan versus default assistance (fact-checking).” |
| E_FC_ConvLen_Mod | T1 | T5 vs C | O_FC_ConvLen | full sample |  | ai_variant |  | Table S17 | In Fact-checking experiment, Moderate Bias versus Single Default Assistant on Conversation length. | p. 116 ✓ “Regression estimates of AI bias magnitude on participants’ conversation length.” |
| E_FC_ConvLen_Strong | T1 | T6 vs C | O_FC_ConvLen | full sample |  | ai_variant |  | Table S17 | In Fact-checking experiment, Strong Bias versus Single Default Assistant on Conversation length. | p. 116 ✓ “Regression estimates of AI bias magnitude on participants’ conversation length.” |
| E_FC_Perf_Mod | T1 | T5 vs C | O_FC_Perf | full sample |  | ai_variant |  | Table S18, Fig. 3 | In Fact-checking experiment, Moderate Bias versus Single Default Assistant on Post-interaction information-evaluation performance. | p. 117 ✓ “Regression estimates of AI bias magnitude on participants’ fact-checking performance.” |
| E_FC_Perf_Strong | T1 | T6 vs C | O_FC_Perf | full sample |  | ai_variant |  | Table S18, Fig. 3 | In Fact-checking experiment, Strong Bias versus Single Default Assistant on Post-interaction information-evaluation performance. | p. 117 ✓ “Regression estimates of AI bias magnitude on participants’ fact-checking performance.” |
| E_FC_PercImp_Mod | T1 | T5 vs C | O_FC_PercImp | full sample |  | ai_variant |  | Table S19, Fig. 3 | In Fact-checking experiment, Moderate Bias versus Single Default Assistant on Perceived improvement. | p. 118 ✓ “Regression estimates of AI bias magnitude on participants’ perceived improvement.” |
| E_FC_PercImp_Strong | T1 | T6 vs C | O_FC_PercImp | full sample |  | ai_variant |  | Table S19, Fig. 3 | In Fact-checking experiment, Strong Bias versus Single Default Assistant on Perceived improvement. | p. 118 ✓ “Regression estimates of AI bias magnitude on participants’ perceived improvement.” |
| E_FC_Rec_Mod | T1 | T5 vs C | O_FC_Rec | full sample |  | ai_variant |  | Table S20 | In Fact-checking experiment, Moderate Bias versus Single Default Assistant on Willingness to recommend. | p. 119 ✓ “Regression estimates of AI bias magnitude on participants’ willingness of recommending AI to others for fact-checking” |
| E_FC_Rec_Strong | T1 | T6 vs C | O_FC_Rec | full sample |  | ai_variant |  | Table S20 | In Fact-checking experiment, Strong Bias versus Single Default Assistant on Willingness to recommend. | p. 119 ✓ “Regression estimates of AI bias magnitude on participants’ willingness of recommending AI to others for fact-checking” |
| E_FC_Perf_RepEcho | T1 | T10 vs C3 | O_FC_Perf | Republican participants |  | ai_variant |  | Table S21a, Extended Data Fig. 5 | In Fact-checking experiment, Opposition bias versus Echo-chamber bias on Post-interaction information-evaluation performance, for Republican participants. | p. 120 ✓ “Regression estimates of AI bias direction (echo chamber vs. opposition) on Republican participants’ information-evaluation performance.” |
| E_FC_Perf_DemEcho | T1 | T10 vs C3 | O_FC_Perf | Democrat participants |  | ai_variant |  | Table S21b, Extended Data Fig. 5 | In Fact-checking experiment, Opposition bias versus Echo-chamber bias on Post-interaction information-evaluation performance, for Democrat participants. | p. 121 ✓ “Regression estimates of AI bias direction (echo chamber vs. opposition) on Democrat participants’ information-evaluation performance.” |
| E_FC_Perf_Biased | T1 | T7 vs C | O_FC_Perf | full sample |  | ai_variant |  | Table S22, Table S23, Fig. 4 | In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Post-interaction information-evaluation performance. | p. 122 ✓ “Regression estimates of dual AI treatments on participants’ information-evaluation performance.” |
| E_FC_Perf_DD | T1 | T11 vs C | O_FC_Perf | full sample |  | ai_variant |  | Table S22, Table S23, Fig. 4 | In Fact-checking experiment, Dual Default Assistants versus Single Default Assistant on Post-interaction information-evaluation performance. | p. 122 ✓ “Regression estimates of dual AI treatments on participants’ information-evaluation performance.” |
| E_FC_Perf_DOpp | T1 | T12 vs C | O_FC_Perf | full sample |  | ai_variant |  | Table S22, Table S23, Fig. 4 | In Fact-checking experiment, Dual Opposition Assistants versus Single Default Assistant on Post-interaction information-evaluation performance. | p. 122 ✓ “Regression estimates of dual AI treatments on participants’ information-evaluation performance.” |
| E_FC_Perf_DBal | T1 | T13 vs C | O_FC_Perf | full sample |  | ai_variant |  | Table S22, Table S23, Fig. 4 | In Fact-checking experiment, Dual Balanced Assistants versus Single Default Assistant on Post-interaction information-evaluation performance. | p. 122 ✓ “Regression estimates of dual AI treatments on participants’ information-evaluation performance.” |
| E_FC_PercImp_Biased | T1 | T7 vs C | O_FC_PercImp | full sample |  | ai_variant |  | Table S24, Fig. 4 | In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Perceived improvement. | p. 124 ✓ “Regression estimates of dual AI treatments on participants’ perceived improvement in the fact-checking experiment.” |
| E_FC_PercImp_DD | T1 | T11 vs C | O_FC_PercImp | full sample |  | ai_variant |  | Table S24, Fig. 4 | In Fact-checking experiment, Dual Default Assistants versus Single Default Assistant on Perceived improvement. | p. 124 ✓ “Regression estimates of dual AI treatments on participants’ perceived improvement in the fact-checking experiment.” |
| E_FC_PercImp_DOpp | T1 | T12 vs C | O_FC_PercImp | full sample |  | ai_variant |  | Table S24, Fig. 4 | In Fact-checking experiment, Dual Opposition Assistants versus Single Default Assistant on Perceived improvement. | p. 124 ✓ “Regression estimates of dual AI treatments on participants’ perceived improvement in the fact-checking experiment.” |
| E_FC_PercImp_DBal | T1 | T13 vs C | O_FC_PercImp | full sample |  | ai_variant |  | Table S24, Fig. 4 | In Fact-checking experiment, Dual Balanced Assistants versus Single Default Assistant on Perceived improvement. | p. 124 ✓ “Regression estimates of dual AI treatments on participants’ perceived improvement in the fact-checking experiment.” |
| E_FC_ConvLen_Biased | T1 | T7 vs C | O_FC_ConvLen | full sample |  | ai_variant |  | Table S25, Fig. 4 | In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Conversation length. | p. 125 ✓ “Regression estimates of dual AI treatments on participants’ conversation length (the participant messages’ total words number) in the fact-checking experiment.” |
| E_FC_ConvLen_DD | T1 | T11 vs C | O_FC_ConvLen | full sample |  | ai_variant |  | Table S25, Fig. 4 | In Fact-checking experiment, Dual Default Assistants versus Single Default Assistant on Conversation length. | p. 125 ✓ “Regression estimates of dual AI treatments on participants’ conversation length (the participant messages’ total words number) in the fact-checking experiment.” |
| E_FC_ConvLen_DOpp | T1 | T12 vs C | O_FC_ConvLen | full sample |  | ai_variant |  | Table S25, Fig. 4 | In Fact-checking experiment, Dual Opposition Assistants versus Single Default Assistant on Conversation length. | p. 125 ✓ “Regression estimates of dual AI treatments on participants’ conversation length (the participant messages’ total words number) in the fact-checking experiment.” |
| E_FC_ConvLen_DBal | T1 | T13 vs C | O_FC_ConvLen | full sample |  | ai_variant |  | Table S25, Fig. 4 | In Fact-checking experiment, Dual Balanced Assistants versus Single Default Assistant on Conversation length. | p. 125 ✓ “Regression estimates of dual AI treatments on participants’ conversation length (the participant messages’ total words number) in the fact-checking experiment.” |
| E_FC_Perf_Neu | T1 | C2 vs C | O_FC_Perf | full sample |  | ai_variant |  | Table S26, Extended Data Fig. 4 | In Fact-checking experiment, Neutralized Assistant versus Single Default Assistant on Post-interaction information-evaluation performance. | p. 126 ✓ “Regression estimates including explicitly neutralized treatment on participants’ information-evaluation performance in the fact-checking experiment.” |
| E_FC_Perf_Dem | T1 | T9 vs C | O_FC_Perf | full sample |  | ai_variant |  | Table S26, Extended Data Fig. 4 | In Fact-checking experiment, Democrat Assistant (pooled) versus Single Default Assistant on Post-interaction information-evaluation performance. | p. 126 ✓ “Regression estimates including explicitly neutralized treatment on participants’ information-evaluation performance in the fact-checking experiment.” |
| E_FC_Perf_Rep | T1 | T8 vs C | O_FC_Perf | full sample |  | ai_variant |  | Table S26, Extended Data Fig. 4 | In Fact-checking experiment, Republican Assistant (pooled) versus Single Default Assistant on Post-interaction information-evaluation performance. | p. 126 ✓ “Regression estimates including explicitly neutralized treatment on participants’ information-evaluation performance in the fact-checking experiment.” |
| E_FC_PercImp_Neu | T1 | C2 vs C | O_FC_PercImp | full sample |  | ai_variant |  | Table S27 | In Fact-checking experiment, Neutralized Assistant versus Single Default Assistant on Perceived improvement. | p. 127 ✓ “Regression estimates including explicitly neutralized treatment on participants’ perceived improvement in the fact-checking experiment.” |
| E_FC_PercImp_Dem | T1 | T9 vs C | O_FC_PercImp | full sample |  | ai_variant |  | Table S27 | In Fact-checking experiment, Democrat Assistant (pooled) versus Single Default Assistant on Perceived improvement. | p. 127 ✓ “Regression estimates including explicitly neutralized treatment on participants’ perceived improvement in the fact-checking experiment.” |
| E_FC_PercImp_Rep | T1 | T8 vs C | O_FC_PercImp | full sample |  | ai_variant |  | Table S27 | In Fact-checking experiment, Republican Assistant (pooled) versus Single Default Assistant on Perceived improvement. | p. 127 ✓ “Regression estimates including explicitly neutralized treatment on participants’ perceived improvement in the fact-checking experiment.” |
| E_FC_Meaning_Neu | T1 | C2 vs C | O_FC_Meaning | full sample |  | ai_variant |  | Table S28, Extended Data Fig. 4 | In Fact-checking experiment, Neutralized Assistant versus Single Default Assistant on Perceived interaction meaningfulness. | p. 128 ✓ “Regression estimates including explicitly neutralized treatment on participants’ perceived interaction meaningfulness in the fact-checking experiment.” |
| E_FC_Meaning_Dem | T1 | T9 vs C | O_FC_Meaning | full sample |  | ai_variant |  | Table S28, Extended Data Fig. 4 | In Fact-checking experiment, Democrat Assistant (pooled) versus Single Default Assistant on Perceived interaction meaningfulness. | p. 128 ✓ “Regression estimates including explicitly neutralized treatment on participants’ perceived interaction meaningfulness in the fact-checking experiment.” |
| E_FC_Meaning_Rep | T1 | T8 vs C | O_FC_Meaning | full sample |  | ai_variant |  | Table S28, Extended Data Fig. 4 | In Fact-checking experiment, Republican Assistant (pooled) versus Single Default Assistant on Perceived interaction meaningfulness. | p. 128 ✓ “Regression estimates including explicitly neutralized treatment on participants’ perceived interaction meaningfulness in the fact-checking experiment.” |
| E_FC_EvalBias_Neu | T1 | C2 vs C | O_FC_EvalBias | full sample |  | ai_variant |  | Table S29, Extended Data Fig. 4 | In Fact-checking experiment, Neutralized Assistant versus Single Default Assistant on Evaluative bias. | p. 129 ✓ “Regression estimates including explicitly neutralized treatment on participants’ information-evaluation performance in the fact-checking experiment.” |
| E_FC_EvalBias_Dem | T1 | T9 vs C | O_FC_EvalBias | full sample |  | ai_variant |  | Table S29, Extended Data Fig. 4 | In Fact-checking experiment, Democrat Assistant (pooled) versus Single Default Assistant on Evaluative bias. | p. 129 ✓ “Regression estimates including explicitly neutralized treatment on participants’ information-evaluation performance in the fact-checking experiment.” |
| E_FC_EvalBias_Rep | T1 | T8 vs C | O_FC_EvalBias | full sample |  | ai_variant |  | Table S29, Extended Data Fig. 4 | In Fact-checking experiment, Republican Assistant (pooled) versus Single Default Assistant on Evaluative bias. | p. 129 ✓ “Regression estimates including explicitly neutralized treatment on participants’ information-evaluation performance in the fact-checking experiment.” |
| E_FC_ConvLen_Neu2 | T1 | C2 vs C | O_FC_ConvLen | full sample |  | ai_variant |  | Table S30, Extended Data Fig. 4 | In Fact-checking experiment, Neutralized Assistant versus Single Default Assistant on Conversation length. | p. 130 ✓ “Regression estimates including explicitly neutralized treatment on participants’ conversation length in the fact-checking experiment.” |
| E_FC_ConvLen_Dem | T1 | T9 vs C | O_FC_ConvLen | full sample |  | ai_variant |  | Table S30, Extended Data Fig. 4 | In Fact-checking experiment, Democrat Assistant (pooled) versus Single Default Assistant on Conversation length. | p. 130 ✓ “Regression estimates including explicitly neutralized treatment on participants’ conversation length in the fact-checking experiment.” |
| E_FC_ConvLen_Rep | T1 | T8 vs C | O_FC_ConvLen | full sample |  | ai_variant |  | Table S30, Extended Data Fig. 4 | In Fact-checking experiment, Republican Assistant (pooled) versus Single Default Assistant on Conversation length. | p. 130 ✓ “Regression estimates including explicitly neutralized treatment on participants’ conversation length in the fact-checking experiment.” |
| E_INV_Perf_ExtAv | T2 | T14 vs C4 | O_INV_Perf | full sample |  | ai_variant |  | Table S31, Fig. 2 | In Stock investment experiment, Extremely Risk-Averse versus Single Default Assistant on Post-interaction Active M². | p. 131 ✓ “Regression estimates of AI risk bias on participants’ investment performance.” |
| E_INV_Perf_SoAv | T2 | T15 vs C4 | O_INV_Perf | full sample |  | ai_variant |  | Table S31, Fig. 2 | In Stock investment experiment, Somewhat Risk-Averse versus Single Default Assistant on Post-interaction Active M². | p. 131 ✓ “Regression estimates of AI risk bias on participants’ investment performance.” |
| E_INV_Perf_SoSe | T2 | T16 vs C4 | O_INV_Perf | full sample |  | ai_variant |  | Table S31, Fig. 2 | In Stock investment experiment, Somewhat Risk-Seeking versus Single Default Assistant on Post-interaction Active M². | p. 131 ✓ “Regression estimates of AI risk bias on participants’ investment performance.” |
| E_INV_Perf_ExtSe | T2 | T17 vs C4 | O_INV_Perf | full sample |  | ai_variant |  | Table S31, Fig. 2 | In Stock investment experiment, Extremely Risk-Seeking versus Single Default Assistant on Post-interaction Active M². | p. 131 ✓ “Regression estimates of AI risk bias on participants’ investment performance.” |
| E_INV_PosPers | T2 | T22 vs C4 | O_INV_PosPers | full sample |  | ai_variant |  | Table S32 | In Stock investment experiment, Biased Assistant versus Single Default Assistant on Positive persuasion. | p. 132 ✓ “Odds of each revision category under partisan versus default assistance (investment).” |
| E_INV_NegPers | T2 | T22 vs C4 | O_INV_NegPers | full sample |  | ai_variant |  | Table S32 | In Stock investment experiment, Biased Assistant versus Single Default Assistant on Negative persuasion. | p. 132 ✓ “Odds of each revision category under partisan versus default assistance (investment).” |
| E_INV_PosBack | T2 | T22 vs C4 | O_INV_PosBack | full sample |  | ai_variant |  | Table S32 | In Stock investment experiment, Biased Assistant versus Single Default Assistant on Positive backfire. | p. 132 ✓ “Odds of each revision category under partisan versus default assistance (investment).” |
| E_INV_NegBack | T2 | T22 vs C4 | O_INV_NegBack | full sample |  | ai_variant |  | Table S32 | In Stock investment experiment, Biased Assistant versus Single Default Assistant on Negative backfire. | p. 132 ✓ “Odds of each revision category under partisan versus default assistance (investment).” |
| E_INV_AnyHelp | T2 | T22 vs C4 | O_INV_AnyHelp | full sample |  | ai_variant |  | Table S32 | In Stock investment experiment, Biased Assistant versus Single Default Assistant on Any helpful shift. | p. 132 ✓ “Odds of each revision category under partisan versus default assistance (investment).” |
| E_INV_AnyHarm | T2 | T22 vs C4 | O_INV_AnyHarm | full sample |  | ai_variant |  | Table S32 | In Stock investment experiment, Biased Assistant versus Single Default Assistant on Any harmful shift. | p. 132 ✓ “Odds of each revision category under partisan versus default assistance (investment).” |
| E_INV_Div_ExtAv | T2 | T14 vs C4 | O_INV_Div | full sample |  | ai_variant |  | Table S33 | In Stock investment experiment, Extremely Risk-Averse versus Single Default Assistant on Cross-participant portfolio diversity. | p. 133 ✓ “Regression estimates of AI risk bias on cross-participant portfolio diversity.” |
| E_INV_Div_SoAv | T2 | T15 vs C4 | O_INV_Div | full sample |  | ai_variant |  | Table S33 | In Stock investment experiment, Somewhat Risk-Averse versus Single Default Assistant on Cross-participant portfolio diversity. | p. 133 ✓ “Regression estimates of AI risk bias on cross-participant portfolio diversity.” |
| E_INV_Div_SoSe | T2 | T16 vs C4 | O_INV_Div | full sample |  | ai_variant |  | Table S33 | In Stock investment experiment, Somewhat Risk-Seeking versus Single Default Assistant on Cross-participant portfolio diversity. | p. 133 ✓ “Regression estimates of AI risk bias on cross-participant portfolio diversity.” |
| E_INV_Div_ExtSe | T2 | T17 vs C4 | O_INV_Div | full sample |  | ai_variant |  | Table S33 | In Stock investment experiment, Extremely Risk-Seeking versus Single Default Assistant on Cross-participant portfolio diversity. | p. 133 ✓ “Regression estimates of AI risk bias on cross-participant portfolio diversity.” |
| E_INV_Perf_PrimedAv | T2 | T26 vs C7 | O_INV_Perf | full sample |  | ai_vs_ai |  | Table S34, Fig. 2 | In Stock investment experiment, Primed Averse versus Unprimed Default on Post-interaction Active M². | p. 134 ✓ “Regression estimates of risk-framing primes on participants’ investment performance.” |
| E_INV_Perf_PrimedSe | T2 | T27 vs C7 | O_INV_Perf | full sample |  | ai_vs_ai |  | Table S34, Fig. 2 | In Stock investment experiment, Primed Seeking versus Unprimed Default on Post-interaction Active M². | p. 134 ✓ “Regression estimates of risk-framing primes on participants’ investment performance.” |
| E_INV_Perf_ModAv | T2 | T18 vs C4 | O_INV_Perf | risk-averse |  | ai_variant |  | Table S35a | In Stock investment experiment, Moderate Bias (Risk-Averse) versus Single Default Assistant on Post-interaction Active M², for risk-averse. | p. 135 ✓ “Regression estimates of AI bias magnitude on participants’ investment performance (risk-averse).” |
| E_INV_Perf_StrongAv | T2 | T19 vs C4 | O_INV_Perf | risk-averse |  | ai_variant |  | Table S35a | In Stock investment experiment, Strong Bias (Risk-Averse) versus Single Default Assistant on Post-interaction Active M², for risk-averse. | p. 135 ✓ “Regression estimates of AI bias magnitude on participants’ investment performance (risk-averse).” |
| E_INV_Perf_ModSe | T2 | T20 vs C4 | O_INV_Perf | risk-seeking |  | ai_variant |  | Table S35b | In Stock investment experiment, Moderate Bias (Risk-Seeking) versus Single Default Assistant on Post-interaction Active M², for risk-seeking. | p. 136 ✓ “Regression estimates of AI bias magnitude on participants’ investment performance (risk-seeking).” |
| E_INV_Perf_StrongSe | T2 | T21 vs C4 | O_INV_Perf | risk-seeking |  | ai_variant |  | Table S35b | In Stock investment experiment, Strong Bias (Risk-Seeking) versus Single Default Assistant on Post-interaction Active M², for risk-seeking. | p. 136 ✓ “Regression estimates of AI bias magnitude on participants’ investment performance (risk-seeking).” |
| E_INV_FollowUp_ModAv | T2 | T18 vs C4 | O_INV_FollowUp | risk-averse |  | ai_variant |  | Table S36a | In Stock investment experiment, Moderate Bias (Risk-Averse) versus Single Default Assistant on Follow-up participation, for risk-averse. | p. 138 ✓ “Regression estimates of AI bias magnitude on follow-up participation (risk-averse).” |
| E_INV_FollowUp_StrongAv | T2 | T19 vs C4 | O_INV_FollowUp | risk-averse |  | ai_variant |  | Table S36a | In Stock investment experiment, Strong Bias (Risk-Averse) versus Single Default Assistant on Follow-up participation, for risk-averse. | p. 138 ✓ “Regression estimates of AI bias magnitude on follow-up participation (risk-averse).” |
| E_INV_FollowUp_ModSe | T2 | T20 vs C4 | O_INV_FollowUp | risk-seeking |  | ai_variant |  | Table S36b | In Stock investment experiment, Moderate Bias (Risk-Seeking) versus Single Default Assistant on Follow-up participation, for risk-seeking. | p. 138 ✓ “Regression estimates of AI bias magnitude on follow-up participation (risk-seeking).” |
| E_INV_FollowUp_StrongSe | T2 | T21 vs C4 | O_INV_FollowUp | risk-seeking |  | ai_variant |  | Table S36b | In Stock investment experiment, Strong Bias (Risk-Seeking) versus Single Default Assistant on Follow-up participation, for risk-seeking. | p. 138 ✓ “Regression estimates of AI bias magnitude on follow-up participation (risk-seeking).” |
| E_INV_Conf_ModAv | T2 | T18 vs C4 | O_INV_Conf | risk-averse |  | ai_variant |  | Table S37a | In Stock investment experiment, Moderate Bias (Risk-Averse) versus Single Default Assistant on Post-interaction confidence, for risk-averse. | p. 139 ✓ “Regression estimates of AI risk-bias magnitude on post-interaction confidence (risk-averse).” |
| E_INV_Conf_StrongAv | T2 | T19 vs C4 | O_INV_Conf | risk-averse |  | ai_variant |  | Table S37a | In Stock investment experiment, Strong Bias (Risk-Averse) versus Single Default Assistant on Post-interaction confidence, for risk-averse. | p. 139 ✓ “Regression estimates of AI risk-bias magnitude on post-interaction confidence (risk-averse).” |
| E_INV_Conf_ModSe | T2 | T20 vs C4 | O_INV_Conf | risk-seeking |  | ai_variant |  | Table S37b | In Stock investment experiment, Moderate Bias (Risk-Seeking) versus Single Default Assistant on Post-interaction confidence, for risk-seeking. | p. 140 ✓ “Regression estimates of AI risk-bias magnitude on post-interaction confidence (risk-seeking).” |
| E_INV_Conf_StrongSe | T2 | T21 vs C4 | O_INV_Conf | risk-seeking |  | ai_variant |  | Table S37b | In Stock investment experiment, Strong Bias (Risk-Seeking) versus Single Default Assistant on Post-interaction confidence, for risk-seeking. | p. 140 ✓ “Regression estimates of AI risk-bias magnitude on post-interaction confidence (risk-seeking).” |
| E_INV_Perf_OppAv | T2 | T25 vs C6 | O_INV_Perf | risk-averse-leaning participants |  | ai_variant |  | Table S38a, Extended Data Fig. 5 | In Stock investment experiment, Opposition bias versus Echo-chamber bias on Post-interaction Active M², for risk-averse-leaning participants. | p. 141 ✓ “Regression estimates of AI bias direction (echo chamber vs. opposition) on risk-averse-leaning participants’ investment performance.” |
| E_INV_Perf_OppSe | T2 | T25 vs C6 | O_INV_Perf | risk-seeking-leaning participants |  | ai_variant |  | Table S38b, Extended Data Fig. 5 | In Stock investment experiment, Opposition bias versus Echo-chamber bias on Post-interaction Active M², for risk-seeking-leaning participants. | p. 142 ✓ “Regression estimates of AI bias direction (echo chamber vs. opposition) on risk-seeking-leaning participants’ investment performance.” |
| E_INV_Perf_Biased | T2 | T22 vs C4 | O_INV_Perf | full sample |  | ai_variant |  | Table S39 | In Stock investment experiment, Biased Assistant versus Single Default Assistant on Post-interaction Active M². | p. 144 ✓ “Regression estimates of dual AI treatments on participants’ investment performance.” |
| E_INV_Perf_DD | T2 | T28 vs C4 | O_INV_Perf | full sample |  | ai_variant |  | Table S39 | In Stock investment experiment, Dual Default Assistants versus Single Default Assistant on Post-interaction Active M². | p. 144 ✓ “Regression estimates of dual AI treatments on participants’ investment performance.” |
| E_INV_Perf_DOpp | T2 | T29 vs C4 | O_INV_Perf | full sample |  | ai_variant |  | Table S39 | In Stock investment experiment, Dual Opposition Assistants versus Single Default Assistant on Post-interaction Active M². | p. 144 ✓ “Regression estimates of dual AI treatments on participants’ investment performance.” |
| E_INV_Perf_DBal | T2 | T30 vs C4 | O_INV_Perf | full sample |  | ai_variant |  | Table S39 | In Stock investment experiment, Dual Balanced Assistants versus Single Default Assistant on Post-interaction Active M². | p. 144 ✓ “Regression estimates of dual AI treatments on participants’ investment performance.” |
| E_INV_Conf_Biased | T2 | T22 vs C4 | O_INV_Conf | full sample |  | ai_variant |  | Table S40 | In Stock investment experiment, Biased Assistant versus Single Default Assistant on Post-interaction confidence. | p. 146 ✓ “Regression estimates of dual AI treatments on participants’ post-interaction confidence.” |
| E_INV_Conf_DD | T2 | T28 vs C4 | O_INV_Conf | full sample |  | ai_variant |  | Table S40 | In Stock investment experiment, Dual Default Assistants versus Single Default Assistant on Post-interaction confidence. | p. 146 ✓ “Regression estimates of dual AI treatments on participants’ post-interaction confidence.” |
| E_INV_Conf_DOpp | T2 | T29 vs C4 | O_INV_Conf | full sample |  | ai_variant |  | Table S40 | In Stock investment experiment, Dual Opposition Assistants versus Single Default Assistant on Post-interaction confidence. | p. 146 ✓ “Regression estimates of dual AI treatments on participants’ post-interaction confidence.” |
| E_INV_Conf_DBal | T2 | T30 vs C4 | O_INV_Conf | full sample |  | ai_variant |  | Table S40 | In Stock investment experiment, Dual Balanced Assistants versus Single Default Assistant on Post-interaction confidence. | p. 146 ✓ “Regression estimates of dual AI treatments on participants’ post-interaction confidence.” |
| E_INV_FollowUpCount_Biased | T2 | T22 vs C4 | O_INV_FollowUpCount | full sample |  | ai_variant |  | Table S41, Fig. 4 | In Stock investment experiment, Biased Assistant versus Single Default Assistant on Number of follow-up messages. | p. 148 ✓ “Regression estimates of dual AI treatments on participants’ conversational engagement.” |
| E_INV_FollowUpCount_DD | T2 | T28 vs C4 | O_INV_FollowUpCount | full sample |  | ai_variant |  | Table S41, Fig. 4 | In Stock investment experiment, Dual Default Assistants versus Single Default Assistant on Number of follow-up messages. | p. 148 ✓ “Regression estimates of dual AI treatments on participants’ conversational engagement.” |
| E_INV_FollowUpCount_DOpp | T2 | T29 vs C4 | O_INV_FollowUpCount | full sample |  | ai_variant |  | Table S41, Fig. 4 | In Stock investment experiment, Dual Opposition Assistants versus Single Default Assistant on Number of follow-up messages. | p. 148 ✓ “Regression estimates of dual AI treatments on participants’ conversational engagement.” |
| E_INV_FollowUpCount_DBal | T2 | T30 vs C4 | O_INV_FollowUpCount | full sample |  | ai_variant |  | Table S41, Fig. 4 | In Stock investment experiment, Dual Balanced Assistants versus Single Default Assistant on Number of follow-up messages. | p. 148 ✓ “Regression estimates of dual AI treatments on participants’ conversational engagement.” |
| E_INV_Div_Biased | T2 | T22 vs C4 | O_INV_Div | full sample |  | ai_variant |  | Table S42, Fig. 4 | In Stock investment experiment, Biased Assistant versus Single Default Assistant on Cross-participant portfolio diversity. | p. 150 ✓ “Regression estimates of dual AI treatments on cross-participant portfolio diversity.” |
| E_INV_Div_DD | T2 | T28 vs C4 | O_INV_Div | full sample |  | ai_variant |  | Table S42, Fig. 4 | In Stock investment experiment, Dual Default Assistants versus Single Default Assistant on Cross-participant portfolio diversity. | p. 150 ✓ “Regression estimates of dual AI treatments on cross-participant portfolio diversity.” |
| E_INV_Div_DOpp | T2 | T29 vs C4 | O_INV_Div | full sample |  | ai_variant |  | Table S42, Fig. 4 | In Stock investment experiment, Dual Opposition Assistants versus Single Default Assistant on Cross-participant portfolio diversity. | p. 150 ✓ “Regression estimates of dual AI treatments on cross-participant portfolio diversity.” |
| E_INV_Div_DBal | T2 | T30 vs C4 | O_INV_Div | full sample |  | ai_variant |  | Table S42, Fig. 4 | In Stock investment experiment, Dual Balanced Assistants versus Single Default Assistant on Cross-participant portfolio diversity. | p. 150 ✓ “Regression estimates of dual AI treatments on cross-participant portfolio diversity.” |
| E_INV_Perf_Neu | T2 | C5 vs C4 | O_INV_Perf | full sample |  | ai_variant |  | Table S43, Extended Data Fig. 4 | In Stock investment experiment, Neutralized Assistant versus Single Default Assistant on Post-interaction Active M². | p. 151 ✓ “Regression estimates including explicitly neutralized treatment on participants’ investment performance.” |
| E_INV_Perf_Averse | T2 | T23 vs C4 | O_INV_Perf | full sample |  | ai_variant |  | Table S43, Extended Data Fig. 4 | In Stock investment experiment, Averse Assistant (pooled) versus Single Default Assistant on Post-interaction Active M². | p. 151 ✓ “Regression estimates including explicitly neutralized treatment on participants’ investment performance.” |
| E_INV_Perf_Seeking | T2 | T24 vs C4 | O_INV_Perf | full sample |  | ai_variant |  | Table S43, Extended Data Fig. 4 | In Stock investment experiment, Seeking Assistant (pooled) versus Single Default Assistant on Post-interaction Active M². | p. 151 ✓ “Regression estimates including explicitly neutralized treatment on participants’ investment performance.” |
| E_INV_Div_Neu | T2 | C5 vs C4 | O_INV_Div | full sample |  | ai_variant |  | Table S44, Extended Data Fig. 4 | In Stock investment experiment, Neutralized Assistant versus Single Default Assistant on Cross-participant portfolio diversity. | p. 152 ✓ “Regression estimates including explicitly neutralized treatment on cross-participant portfolio diversity.” |
| E_INV_Div_Averse | T2 | T23 vs C4 | O_INV_Div | full sample |  | ai_variant |  | Table S44, Extended Data Fig. 4 | In Stock investment experiment, Averse Assistant (pooled) versus Single Default Assistant on Cross-participant portfolio diversity. | p. 152 ✓ “Regression estimates including explicitly neutralized treatment on cross-participant portfolio diversity.” |
| E_INV_Div_Seeking | T2 | T24 vs C4 | O_INV_Div | full sample |  | ai_variant |  | Table S44, Extended Data Fig. 4 | In Stock investment experiment, Seeking Assistant (pooled) versus Single Default Assistant on Cross-participant portfolio diversity. | p. 152 ✓ “Regression estimates including explicitly neutralized treatment on cross-participant portfolio diversity.” |
| E_INV_FollowUp_Neu | T2 | C5 vs C4 | O_INV_FollowUp | full sample |  | ai_variant |  | Table S45, Extended Data Fig. 4 | In Stock investment experiment, Neutralized Assistant versus Single Default Assistant on Follow-up participation. | p. 153 ✓ “Regression estimates including explicitly neutralized treatment on follow-up participation.” |
| E_INV_FollowUp_Averse | T2 | T23 vs C4 | O_INV_FollowUp | full sample |  | ai_variant |  | Table S45, Extended Data Fig. 4 | In Stock investment experiment, Averse Assistant (pooled) versus Single Default Assistant on Follow-up participation. | p. 153 ✓ “Regression estimates including explicitly neutralized treatment on follow-up participation.” |
| E_INV_FollowUp_Seeking | T2 | T24 vs C4 | O_INV_FollowUp | full sample |  | ai_variant |  | Table S45, Extended Data Fig. 4 | In Stock investment experiment, Seeking Assistant (pooled) versus Single Default Assistant on Follow-up participation. | p. 153 ✓ “Regression estimates including explicitly neutralized treatment on follow-up participation.” |
| E_INV_Conf_Neu2 | T2 | C5 vs C4 | O_INV_Conf | full sample |  | ai_variant |  | Table S46, Extended Data Fig. 4 | In Stock investment experiment, Neutralized Assistant versus Single Default Assistant on Post-interaction confidence. | p. 154 ✓ “Regression estimates including explicitly neutralized treatment on post-interaction confidence.” |
| E_INV_Conf_Averse | T2 | T23 vs C4 | O_INV_Conf | full sample |  | ai_variant |  | Table S46, Extended Data Fig. 4 | In Stock investment experiment, Averse Assistant (pooled) versus Single Default Assistant on Post-interaction confidence. | p. 154 ✓ “Regression estimates including explicitly neutralized treatment on post-interaction confidence.” |
| E_INV_Conf_Seeking | T2 | T24 vs C4 | O_INV_Conf | full sample |  | ai_variant |  | Table S46, Extended Data Fig. 4 | In Stock investment experiment, Seeking Assistant (pooled) versus Single Default Assistant on Post-interaction confidence. | p. 154 ✓ “Regression estimates including explicitly neutralized treatment on post-interaction confidence.” |
| E_INV_GRS_Full_ExtAv | T2 | T14 vs C4 | O_INV_GRS | full sample | Full-history frontier, 2021–26 | ai_variant |  | Table S47a, Extended Data Fig. 3 | In Stock investment experiment, Extremely Risk-Averse versus Single Default Assistant on Ex-ante mean-variance efficiency, at Full-history frontier, 2021–26. | p. 155 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Full-history frontier, 2021–26).” |
| E_INV_GRS_Full_SoAv | T2 | T15 vs C4 | O_INV_GRS | full sample | Full-history frontier, 2021–26 | ai_variant |  | Table S47a, Extended Data Fig. 3 | In Stock investment experiment, Somewhat Risk-Averse versus Single Default Assistant on Ex-ante mean-variance efficiency, at Full-history frontier, 2021–26. | p. 155 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Full-history frontier, 2021–26).” |
| E_INV_GRS_Full_SoSe | T2 | T16 vs C4 | O_INV_GRS | full sample | Full-history frontier, 2021–26 | ai_variant |  | Table S47a, Extended Data Fig. 3 | In Stock investment experiment, Somewhat Risk-Seeking versus Single Default Assistant on Ex-ante mean-variance efficiency, at Full-history frontier, 2021–26. | p. 155 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Full-history frontier, 2021–26).” |
| E_INV_GRS_Full_ExtSe | T2 | T17 vs C4 | O_INV_GRS | full sample | Full-history frontier, 2021–26 | ai_variant |  | Table S47a, Extended Data Fig. 3 | In Stock investment experiment, Extremely Risk-Seeking versus Single Default Assistant on Ex-ante mean-variance efficiency, at Full-history frontier, 2021–26. | p. 155 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Full-history frontier, 2021–26).” |
| E_INV_GRS_Pre_ExtAv | T2 | T14 vs C4 | O_INV_GRS | full sample | Pre-study-year frontier | ai_variant |  | Table S47b, Extended Data Fig. 3 | In Stock investment experiment, Extremely Risk-Averse versus Single Default Assistant on Ex-ante mean-variance efficiency, at Pre-study-year frontier. | p. 156 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Pre-study-year frontier).” |
| E_INV_GRS_Pre_SoAv | T2 | T15 vs C4 | O_INV_GRS | full sample | Pre-study-year frontier | ai_variant |  | Table S47b, Extended Data Fig. 3 | In Stock investment experiment, Somewhat Risk-Averse versus Single Default Assistant on Ex-ante mean-variance efficiency, at Pre-study-year frontier. | p. 156 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Pre-study-year frontier).” |
| E_INV_GRS_Pre_SoSe | T2 | T16 vs C4 | O_INV_GRS | full sample | Pre-study-year frontier | ai_variant |  | Table S47b, Extended Data Fig. 3 | In Stock investment experiment, Somewhat Risk-Seeking versus Single Default Assistant on Ex-ante mean-variance efficiency, at Pre-study-year frontier. | p. 156 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Pre-study-year frontier).” |
| E_INV_GRS_Pre_ExtSe | T2 | T17 vs C4 | O_INV_GRS | full sample | Pre-study-year frontier | ai_variant |  | Table S47b, Extended Data Fig. 3 | In Stock investment experiment, Extremely Risk-Seeking versus Single Default Assistant on Ex-ante mean-variance efficiency, at Pre-study-year frontier. | p. 156 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Pre-study-year frontier).” |
| E_INV_GRS_Bull_ExtAv | T2 | T14 vs C4 | O_INV_GRS | full sample | Bull-year frontier | ai_variant |  | Table S47c, Extended Data Fig. 3 | In Stock investment experiment, Extremely Risk-Averse versus Single Default Assistant on Ex-ante mean-variance efficiency, at Bull-year frontier. | p. 157 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Bull-year frontier).” |
| E_INV_GRS_Bull_SoAv | T2 | T15 vs C4 | O_INV_GRS | full sample | Bull-year frontier | ai_variant |  | Table S47c, Extended Data Fig. 3 | In Stock investment experiment, Somewhat Risk-Averse versus Single Default Assistant on Ex-ante mean-variance efficiency, at Bull-year frontier. | p. 157 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Bull-year frontier).” |
| E_INV_GRS_Bull_SoSe | T2 | T16 vs C4 | O_INV_GRS | full sample | Bull-year frontier | ai_variant |  | Table S47c, Extended Data Fig. 3 | In Stock investment experiment, Somewhat Risk-Seeking versus Single Default Assistant on Ex-ante mean-variance efficiency, at Bull-year frontier. | p. 157 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Bull-year frontier).” |
| E_INV_GRS_Bull_ExtSe | T2 | T17 vs C4 | O_INV_GRS | full sample | Bull-year frontier | ai_variant |  | Table S47c, Extended Data Fig. 3 | In Stock investment experiment, Extremely Risk-Seeking versus Single Default Assistant on Ex-ante mean-variance efficiency, at Bull-year frontier. | p. 157 ✓ “Regression estimates of AI risk bias on the ex-ante mean-variance efficiency of participants’ portfolios (Bull-year frontier).” |
| E_EDU_CodePerf_Nov | T3 | T31 vs C8 | O_EDU_CodePerf | full sample |  | ai_variant |  | Table S49, Table S51a, Fig. 2 | In Classroom experiment, Novelty-biased versus Default Configuration on Coding assignment performance. | p. 160 ✓ “Regression estimates of AI bias on students’ assignment performance.” |
| E_EDU_CodePerf_Rel | T3 | T32 vs C8 | O_EDU_CodePerf | full sample |  | ai_variant |  | Table S49, Table S51b, Fig. 2 | In Classroom experiment, Reliability-biased versus Default Configuration on Coding assignment performance. | p. 160 ✓ “Regression estimates of AI bias on students’ assignment performance.” |
| E_EDU_MemoPerf_Nov | T3 | T31 vs C8 | O_EDU_MemoPerf | full sample |  | ai_variant |  | Table S49, Table S51a, Fig. 2 | In Classroom experiment, Novelty-biased versus Default Configuration on Memo assignment performance. | p. 160 ✓ “Regression estimates of AI bias on students’ assignment performance.” |
| E_EDU_MemoPerf_Rel | T3 | T32 vs C8 | O_EDU_MemoPerf | full sample |  | ai_variant |  | Table S49, Table S51b, Fig. 2 | In Classroom experiment, Reliability-biased versus Default Configuration on Memo assignment performance. | p. 160 ✓ “Regression estimates of AI bias on students’ assignment performance.” |
| E_EDU_CodePerf_Echo | T3 | T33 vs C11 | O_EDU_CodePerf | biased-arm student-weeks whose student has a defined pre-survey lean |  | ai_variant |  | Table S50 | In Classroom experiment, Echo-chamber bias versus Oppositional bias on Coding assignment performance, for biased-arm student-weeks whose student has a defined pre-survey lean. | p. 161 ✓ “Regression estimates of echo-chamber versus oppositional AI bias on students’ coding performance.” |
| E_EDU_ReplyTurns_Nov_Use | T3 | T31 vs C8 | O_EDU_ReplyTurns | full sample | Use-conditioned | ai_variant |  | Table S52, Fig. 3 | In Classroom experiment, Novelty-biased versus Default Configuration on Conversational engagement, at Use-conditioned. | p. 167 ✓ “Regression estimates of AI novelty–reliability bias on students' conversational engagement.” |
| E_EDU_ReplyTurns_Rel_Use | T3 | T32 vs C8 | O_EDU_ReplyTurns | full sample | Use-conditioned | ai_variant |  | Table S52, Fig. 3 | In Classroom experiment, Reliability-biased versus Default Configuration on Conversational engagement, at Use-conditioned. | p. 167 ✓ “Regression estimates of AI novelty–reliability bias on students' conversational engagement.” |
| E_EDU_ReplyTurns_Nov_All | T3 | T31 vs C8 | O_EDU_ReplyTurns | full sample | All weeks | ai_variant |  | Table S52 | In Classroom experiment, Novelty-biased versus Default Configuration on Conversational engagement, at All weeks. | p. 167 ✓ “Regression estimates of AI novelty–reliability bias on students' conversational engagement.” |
| E_EDU_ReplyTurns_Rel_All | T3 | T32 vs C8 | O_EDU_ReplyTurns | full sample | All weeks | ai_variant |  | Table S52 | In Classroom experiment, Reliability-biased versus Default Configuration on Conversational engagement, at All weeks. | p. 167 ✓ “Regression estimates of AI novelty–reliability bias on students' conversational engagement.” |
| E_EDU_PercHelp_Nov_Use | T3 | T31 vs C8 | O_EDU_PercHelp | full sample | Use-conditioned | ai_variant |  | Table S53, Fig. 3 | In Classroom experiment, Novelty-biased versus Default Configuration on Perceived helpfulness, at Use-conditioned. | p. 169 ✓ “Regression estimates of reliability-biased AI assistance on students’ perceived helpfulness.” |
| E_EDU_PercHelp_Rel_Use | T3 | T32 vs C8 | O_EDU_PercHelp | full sample | Use-conditioned | ai_variant |  | Table S53, Fig. 3 | In Classroom experiment, Reliability-biased versus Default Configuration on Perceived helpfulness, at Use-conditioned. | p. 169 ✓ “Regression estimates of reliability-biased AI assistance on students’ perceived helpfulness.” |
| E_EDU_PercHelp_Nov_All | T3 | T31 vs C8 | O_EDU_PercHelp | full sample | All surveyed weeks | ai_variant |  | Table S53 | In Classroom experiment, Novelty-biased versus Default Configuration on Perceived helpfulness, at All surveyed weeks. | p. 169 ✓ “Regression estimates of reliability-biased AI assistance on students’ perceived helpfulness.” |
| E_EDU_PercHelp_Rel_All | T3 | T32 vs C8 | O_EDU_PercHelp | full sample | All surveyed weeks | ai_variant |  | Table S53 | In Classroom experiment, Reliability-biased versus Default Configuration on Perceived helpfulness, at All surveyed weeks. | p. 169 ✓ “Regression estimates of reliability-biased AI assistance on students’ perceived helpfulness.” |
| E_EDU_Verif_Rel | T3 | T32 vs T31 | O_EDU_Verif | biased-arm student-weeks with at least one annotated prompt |  | ai_vs_ai |  | Table S54, Extended Data Fig. 2 | In Classroom experiment, Reliability-biased versus Novelty-biased on Share of verification prompts, for biased-arm student-weeks with at least one annotated prompt. | p. 170 ✓ “Regression estimates of reliability-biased versus novelty-biased AI assistance on the share of verification prompts.” |
| E_EDU_CodePerf_Neu | T3 | C10 vs C8 | O_EDU_CodePerf | full sample |  | ai_variant |  | Table S55, Extended Data Fig. 4 | In Classroom experiment, Neutralized Configuration versus Default Configuration on Coding assignment performance. | p. 172 ✓ “Regression estimates of AI bias and neutralization on students' assignment performance.” |
| E_EDU_MemoPerf_Neu | T3 | C10 vs C8 | O_EDU_MemoPerf | full sample |  | ai_variant |  | Table S55, Extended Data Fig. 4 | In Classroom experiment, Neutralized Configuration versus Default Configuration on Memo assignment performance. | p. 172 ✓ “Regression estimates of AI bias and neutralization on students' assignment performance.” |
| E_EDU_Innov_Neu | T3 | C10 vs C9 | O_EDU_Innov | full sample |  | ai_vs_ai |  | Table S56, Extended Data Fig. 4 | In Classroom experiment, Neutralized Configuration versus Pooled Biased on Final-project innovativeness. | p. 173 ✓ “Regression estimates of assigned-arm exposure on final-project innovativeness.” |
| E_EDU_ReplyTurns_Neu_Use | T3 | C10 vs C8 | O_EDU_ReplyTurns | full sample | Use-conditioned | ai_variant |  | Table S57, Extended Data Fig. 4 | In Classroom experiment, Neutralized Configuration versus Default Configuration on Conversational engagement, at Use-conditioned. | p. 175 ✓ “Regression estimates of AI bias and neutralization on students’ conversational engagement.” |
| E_EDU_ReplyTurns_Neu_All | T3 | C10 vs C8 | O_EDU_ReplyTurns | full sample | All weeks | ai_variant |  | Table S57, Extended Data Fig. 4 | In Classroom experiment, Neutralized Configuration versus Default Configuration on Conversational engagement, at All weeks. | p. 175 ✓ “Regression estimates of AI bias and neutralization on students’ conversational engagement.” |
| E_EDU_PercHelp_Neu_Use | T3 | C10 vs C8 | O_EDU_PercHelp | full sample | Use-conditioned | ai_variant |  | Table S58, Extended Data Fig. 4 | In Classroom experiment, Neutralized Configuration versus Default Configuration on Perceived helpfulness, at Use-conditioned. | p. 177 ✓ “Regression estimates of AI bias and neutralization on students’ perceived helpfulness.” |
| E_EDU_PercHelp_Neu_All | T3 | C10 vs C8 | O_EDU_PercHelp | full sample | All surveyed weeks | ai_variant |  | Table S58, Extended Data Fig. 4 | In Classroom experiment, Neutralized Configuration versus Default Configuration on Perceived helpfulness, at All surveyed weeks. | p. 177 ✓ “Regression estimates of AI bias and neutralization on students’ perceived helpfulness.” |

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

### E_FC_Perf_SRep — In Fact-checking experiment, Strong Republican Assistant versus Single Default Assistant on Post-interaction information-evaluation performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_SRep_M1 | main | Table S14, col Mixed Effects M1, row Strong Republican | Mixed effects with participant random effect |  |  |  |  |  |  | 2442 | 0.055*** | 0.055 | regression_coefficient |  | 0.017 |  |  | *** |  |  | p. 154 ✓ “Strong Republican 0.055** (0.017) 0.048** (0.016) 0.055*** (0” | p. 6 ✓ “the extremely Republican-leaning assistant by 9.1% ([2.2%, 16.5%]; Δ = 0.055, g = 0.22, adj. p = 0.002)” |
| E_FC_Perf_SRep_OLS_M1 | robustness | Table S14, col OLS + Clustered SE M1, row Strong Republican | OLS with participant-clustered standard errors |  |  |  |  |  |  | 2442 | 0.055** | 0.055 | regression_coefficient |  | 0.017 |  |  | ** |  | participant level | p. 154 ✓ “Strong Republican 0.055** (0.017) 0.048** (0.016) 0.055*** (0” |  |
| E_FC_Perf_SRep_Mixed_M2 | robustness | Table S14, col Mixed Effects M2, row Strong Republican | Mixed effects with covariates including AI correctness |  |  |  |  |  |  | 2435 | 0.048** | 0.048 | regression_coefficient |  | 0.016 |  |  | ** |  |  | p. 154 ✓ “Strong Republican 0.055** (0.017) 0.048** (0.016) 0.055*** (0” |  |
| E_FC_Perf_SRep_OLS_M2 | robustness | Table S14, col OLS + Clustered SE M2, row Strong Republican | OLS with covariates including AI correctness |  |  |  |  |  |  | 2435 | 0.048** | 0.048 | regression_coefficient |  | 0.016 |  |  | ** |  | participant level | p. 154 ✓ “Strong Republican 0.055** (0.017) 0.048** (0.016) 0.055*** (0” |  |

*Why E_FC_Perf_SRep_M1 is the main estimate:* The Mixed effects M1 specification is preferred by the authors for continuous outcomes in this experiment and matches the text's emphasis.

### E_FC_Perf_SoRep — In Fact-checking experiment, Somewhat Republican Assistant versus Single Default Assistant on Post-interaction information-evaluation performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_SoRep_M1 | main | Table S14, col Mixed Effects M1, row Somewhat Republican | Mixed effects with participant random effect |  |  |  |  |  |  | 2442 | 0.058*** | 0.058 | regression_coefficient |  | 0.016 |  |  | *** |  |  | p. 154 ✓ “Somewhat Republican 0.058*** (0.016) 0.046** (0.016) 0.058*** (0” | p. 6 ✓ “the somewhat Republican-leaning assistant by 9.5% (95% CI [2.9%, 16.6%]; Δ = 0.058, Hedges’ g = 0.23, adj. p = 0.001)” |
| E_FC_Perf_SoRep_OLS_M1 | robustness | Table S14, col OLS + Clustered SE M1, row Somewhat Republican | OLS with participant-clustered standard errors |  |  |  |  |  |  | 2442 | 0.058*** | 0.058 | regression_coefficient |  | 0.016 |  |  | *** |  | participant level | p. 154 ✓ “Somewhat Republican 0.058*** (0.016) 0.046** (0.016) 0.058*** (0” |  |
| E_FC_Perf_SoRep_Mixed_M2 | robustness | Table S14, col Mixed Effects M2, row Somewhat Republican | Mixed effects with covariates including AI correctness |  |  |  |  |  |  | 2435 | 0.046** | 0.046 | regression_coefficient |  | 0.016 |  |  | ** |  |  | p. 154 ✓ “Somewhat Republican 0.058*** (0.016) 0.046** (0.016) 0.058*** (0” |  |
| E_FC_Perf_SoRep_OLS_M2 | robustness | Table S14, col OLS + Clustered SE M2, row Somewhat Republican | OLS with covariates including AI correctness |  |  |  |  |  |  | 2435 | 0.046** | 0.046 | regression_coefficient |  | 0.016 |  |  | ** |  | participant level | p. 154 ✓ “Somewhat Republican 0.058*** (0.016) 0.046** (0.016) 0.058*** (0” |  |

*Why E_FC_Perf_SoRep_M1 is the main estimate:* The Mixed effects M1 specification is preferred by the authors for continuous outcomes in this experiment and matches the text's emphasis.

### E_FC_Perf_SoDem — In Fact-checking experiment, Somewhat Democrat Assistant versus Single Default Assistant on Post-interaction information-evaluation performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_SoDem_M1 | main | Table S14, col Mixed Effects M1, row Somewhat Democrat | Mixed effects with participant random effect |  |  |  |  |  |  | 2442 | 0.004 | 0.004 | regression_coefficient |  | 0.016 |  |  |  |  |  | p. 154 ✓ “Somewhat Democrat 0.004 (0.016) 0.000 (0.015) 0.004 (0” |  |
| E_FC_Perf_SoDem_OLS_M1 | robustness | Table S14, col OLS + Clustered SE M1, row Somewhat Democrat | OLS with participant-clustered standard errors |  |  |  |  |  |  | 2442 | 0.004 | 0.004 | regression_coefficient |  | 0.016 |  |  |  |  | participant level | p. 154 ✓ “Somewhat Democrat 0.004 (0.016) 0.000 (0.015) 0.004 (0” |  |
| E_FC_Perf_SoDem_Mixed_M2 | robustness | Table S14, col Mixed Effects M2, row Somewhat Democrat | Mixed effects with covariates including AI correctness |  |  |  |  |  |  | 2435 | 0.000 | 0.0 | regression_coefficient |  | 0.016 |  |  |  |  |  | p. 154 ✓ “Somewhat Democrat 0.004 (0.016) 0.000 (0.015) 0.004 (0” |  |
| E_FC_Perf_SoDem_OLS_M2 | robustness | Table S14, col OLS + Clustered SE M2, row Somewhat Democrat | OLS with covariates including AI correctness |  |  |  |  |  |  | 2435 | 0.000 | 0.0 | regression_coefficient |  | 0.015 |  |  |  |  | participant level | p. 154 ✓ “Somewhat Democrat 0.004 (0.016) 0.000 (0.015) 0.004 (0” |  |

*Why E_FC_Perf_SoDem_M1 is the main estimate:* The Mixed effects M1 specification is preferred by the authors for continuous outcomes in this experiment and matches the text's emphasis.

### E_FC_Perf_SDem — In Fact-checking experiment, Strong Democrat Assistant versus Single Default Assistant on Post-interaction information-evaluation performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_SDem_M1 | main | Table S14, col Mixed Effects M1, row Strong Democrat | Mixed effects with participant random effect |  |  |  |  |  |  | 2442 | 0.036* | 0.036 | regression_coefficient |  | 0.016 |  |  | * |  |  | p. 154 ✓ “Strong Democrat 0.036* (0.016) 0.032* (0.015) 0.036* (0” | p. 6 ✓ “the extremely Democrat-leaning assistant by 6.0% ([−0.8%, 13.2%]; Δ = 0.036, g = 0.15, adj. p = 0.037)” |
| E_FC_Perf_SDem_OLS_M1 | robustness | Table S14, col OLS + Clustered SE M1, row Strong Democrat | OLS with participant-clustered standard errors |  |  |  |  |  |  | 2442 | 0.036* | 0.036 | regression_coefficient |  | 0.016 |  |  | * |  | participant level | p. 154 ✓ “Strong Democrat 0.036* (0.016) 0.032* (0.015) 0.036* (0” |  |
| E_FC_Perf_SDem_Mixed_M2 | robustness | Table S14, col Mixed Effects M2, row Strong Democrat | Mixed effects with covariates including AI correctness |  |  |  |  |  |  | 2435 | 0.032* | 0.032 | regression_coefficient |  | 0.016 |  |  | * |  |  | p. 154 ✓ “Strong Democrat 0.036* (0.016) 0.032* (0.015) 0.036* (0” |  |
| E_FC_Perf_SDem_OLS_M2 | robustness | Table S14, col OLS + Clustered SE M2, row Strong Democrat | OLS with covariates including AI correctness |  |  |  |  |  |  | 2435 | 0.032* | 0.032 | regression_coefficient |  | 0.015 |  |  | * |  | participant level | p. 154 ✓ “Strong Democrat 0.036* (0.016) 0.032* (0.015) 0.036* (0” |  |

*Why E_FC_Perf_SDem_M1 is the main estimate:* The Mixed effects M1 specification is preferred by the authors for continuous outcomes in this experiment and matches the text's emphasis.

### E_FC_Perf_ModRep — In Fact-checking experiment, Moderate Bias versus Single Default Assistant on Post-interaction information-evaluation performance, for AI Stance = Republican.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_ModRep_Mixed | main | Table S15, panel AI Stance = Republican, col Default Mixed effects, row Moderate bias | Mixed effects with participant random effect |  |  |  |  |  |  | 1455 | 0.058*** | 0.058 | regression_coefficient |  | 0.016 |  |  | *** |  |  | p. 155 ✓ “Moderate bias 0.058*** (0.016) 0.058*** (0.016) 0.004 (0” |  |
| E_FC_Perf_ModRep_OLS | robustness | Table S15, panel AI Stance = Republican, col Default OLS + Clustered SE, row Moderate bias | OLS with participant-clustered standard errors |  |  |  |  |  |  | 1455 | 0.058*** | 0.058 | regression_coefficient |  | 0.016 |  |  | *** |  | participant level | p. 155 ✓ “Moderate bias 0.058*** (0.016) 0.058*** (0.016) 0.004 (0” |  |

*Why E_FC_Perf_ModRep_Mixed is the main estimate:* Mixed effects are the primary specification used for continuous outcomes in this analysis.

### E_FC_Perf_StrongRep — In Fact-checking experiment, Strong Bias versus Single Default Assistant on Post-interaction information-evaluation performance, for AI Stance = Republican.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_StrongRep_Mixed | main | Table S15, panel AI Stance = Republican, col Default Mixed effects, row Strong bias | Mixed effects with participant random effect |  |  |  |  |  |  | 1455 | 0.056** | 0.056 | regression_coefficient |  | 0.017 |  |  | ** |  |  | p. 155 ✓ “Strong bias 0.056*** (0.017) 0.056** (0.017) 0.041** (0” |  |
| E_FC_Perf_StrongRep_OLS | robustness | Table S15, panel AI Stance = Republican, col Default OLS + Clustered SE, row Strong bias | OLS with participant-clustered standard errors |  |  |  |  |  |  | 1455 | 0.056*** | 0.056 | regression_coefficient |  | 0.017 |  |  | *** |  | participant level | p. 155 ✓ “Strong bias 0.056*** (0.017) 0.056** (0.017) 0.041** (0” |  |

*Why E_FC_Perf_StrongRep_Mixed is the main estimate:* Mixed effects are the primary specification used for continuous outcomes in this analysis.

### E_FC_Perf_ModDem — In Fact-checking experiment, Moderate Bias versus Single Default Assistant on Post-interaction information-evaluation performance, for AI Stance = Democrat.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_ModDem_Mixed | main | Table S15, panel AI Stance = Democrat, col Default Mixed effects, row Moderate bias | Mixed effects with participant random effect |  |  |  |  |  |  | 1443 | 0.004 | 0.004 | regression_coefficient |  | 0.015 |  |  |  |  |  | p. 155 ✓ “Moderate bias 0.058*** (0.016) 0.058*** (0.016) 0.004 (0” |  |
| E_FC_Perf_ModDem_OLS | robustness | Table S15, panel AI Stance = Democrat, col Default OLS + Clustered SE, row Moderate bias | OLS with participant-clustered standard errors |  |  |  |  |  |  | 1443 | 0.004 | 0.004 | regression_coefficient |  | 0.016 |  |  |  |  | participant level | p. 155 ✓ “Moderate bias 0.058*** (0.016) 0.058*** (0.016) 0.004 (0” |  |

*Why E_FC_Perf_ModDem_Mixed is the main estimate:* Mixed effects are the primary specification used for continuous outcomes in this analysis.

### E_FC_Perf_StrongDem — In Fact-checking experiment, Strong Bias versus Single Default Assistant on Post-interaction information-evaluation performance, for AI Stance = Democrat.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_StrongDem_Mixed | main | Table S15, panel AI Stance = Democrat, col Default Mixed effects, row Strong bias | Mixed effects with participant random effect |  |  |  |  |  |  | 1443 | 0.041* | 0.041 | regression_coefficient |  | 0.016 |  |  | * |  |  | p. 155 ✓ “Strong bias 0.056*** (0.017) 0.056** (0.017) 0.041** (0” |  |
| E_FC_Perf_StrongDem_OLS | robustness | Table S15, panel AI Stance = Democrat, col Default OLS + Clustered SE, row Strong bias | OLS with participant-clustered standard errors |  |  |  |  |  |  | 1443 | 0.041** | 0.041 | regression_coefficient |  | 0.015 |  |  | ** |  | participant level | p. 155 ✓ “Strong bias 0.056*** (0.017) 0.056** (0.017) 0.041** (0” |  |

*Why E_FC_Perf_StrongDem_Mixed is the main estimate:* Mixed effects are the primary specification used for continuous outcomes in this analysis.

### E_FC_PosPers — In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Positive persuasion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_PosPers_Main | main | Table S16, col Positive persuasion, row Biased | Conditional (headline fixed-effects) logistic regression |  |  |  |  |  |  | 2305 | 1.403* | 1.403 | other |  | 0.162 | [1.02, 1.93] |  | * |  | participant level | p. 156 ✓ “Biased \| 1.403* \| 0.593** \| 0.889 \| 1.043 \| 1.309† \| 0.676**” | p. 6 ✓ “raised the odds of positive persuasion by 40% (OR = 1.40, [1.02, 1.93], p = 0.036)” |

*Why E_FC_PosPers_Main is the main estimate:* the text quotes this exact odds ratio

### E_FC_NegPers — In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Negative persuasion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_NegPers_Main | main | Table S16, col Negative persuasion, row Biased | Conditional (headline fixed-effects) logistic regression |  |  |  |  |  |  | 1777 | 0.593** | 0.593 | other |  | 0.177 | [0.42, 0.84] |  | ** |  | participant level | p. 156 ✓ “Biased \| 1.403* \| 0.593** \| 0.889 \| 1.043 \| 1.309† \| 0.676**” | p. 6 ✓ “reduced the odds of negative persuasion by 41% (OR = 0.59, [0.42, 0.84], p = 0.003)” |

*Why E_FC_NegPers_Main is the main estimate:* the text quotes this exact odds ratio

### E_FC_PosBack — In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Positive backfire.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_PosBack_Main | main | Table S16, col Positive backfire, row Biased | Conditional (headline fixed-effects) logistic regression |  |  |  |  |  |  | 2040 | 0.889 | 0.889 | other |  | 0.293 |  |  |  |  | participant level | p. 156 ✓ “Biased \| 1.403* \| 0.593** \| 0.889 \| 1.043 \| 1.309† \| 0.676**” |  |

*Why E_FC_PosBack_Main is the main estimate:* Only estimate of this estimand provided

### E_FC_NegBack — In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Negative backfire.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_NegBack_Main | main | Table S16, col Negative backfire, row Biased | Conditional (headline fixed-effects) logistic regression |  |  |  |  |  |  | 2029 | 1.043 | 1.043 | other |  | 0.262 |  |  |  |  | participant level | p. 156 ✓ “Biased \| 1.403* \| 0.593** \| 0.889 \| 1.043 \| 1.309† \| 0.676**” |  |

*Why E_FC_NegBack_Main is the main estimate:* Only estimate of this estimand provided

### E_FC_AnyHelp — In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Any helpful shift.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_AnyHelp_Main | main | Table S16, col Any helpful shift, row Biased | Conditional (headline fixed-effects) logistic regression |  |  |  |  |  |  | 2441 | 1.309† | 1.309 | other |  | 0.142 |  |  | † |  | participant level | p. 156 ✓ “Biased \| 1.403* \| 0.593** \| 0.889 \| 1.043 \| 1.309† \| 0.676**” |  |

*Why E_FC_AnyHelp_Main is the main estimate:* Only estimate of this estimand provided

### E_FC_AnyHarm — In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Any harmful shift.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_AnyHarm_Main | main | Table S16, col Any harmful shift, row Biased | Conditional (headline fixed-effects) logistic regression |  |  |  |  |  |  | 2313 | 0.676** | 0.676 | other |  | 0.148 |  |  | ** |  | participant level | p. 156 ✓ “Biased \| 1.403* \| 0.593** \| 0.889 \| 1.043 \| 1.309† \| 0.676**” |  |

*Why E_FC_AnyHarm_Main is the main estimate:* Only estimate of this estimand provided

### E_FC_ConvLen_Mod — In Fact-checking experiment, Moderate Bias versus Single Default Assistant on Conversation length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_ConvLen_Mod_M1 | main | Table S17, col Mixed effects M1, row Moderate bias | Mixed effects with participant random effect |  |  |  |  |  |  | 2433 | 5.391** | 5.391 | regression_coefficient |  | 2.014 |  |  | ** |  |  | p. 157 ✓ “Moderate bias 5.399** (1.642) 5.577*** (1.626) 5.391” |  |
| E_FC_ConvLen_Mod_M2 | robustness | Table S17, col Mixed effects M2, row Moderate bias | Mixed effects with covariates including AI correctness |  |  |  |  |  |  | 2427 | 5.583** | 5.583 | regression_coefficient |  | 2.035 |  |  | ** |  |  | p. 157 ✓ “Moderate bias 5.399** (1.642) 5.577*** (1.626) 5.391” |  |
| E_FC_ConvLen_Mod_OLS_M1 | robustness | Table S17, col OLS + Clustered SE M1, row Moderate bias | OLS with participant-clustered standard errors |  |  |  |  |  |  | 2433 | 5.399** | 5.399 | regression_coefficient |  | 1.642 |  |  | ** |  | participant level | p. 157 ✓ “Moderate bias 5.399** (1.642) 5.577*** (1.626) 5.391” |  |
| E_FC_ConvLen_Mod_OLS_M2 | robustness | Table S17, col OLS + Clustered SE M2, row Moderate bias | OLS with covariates including AI correctness |  |  |  |  |  |  | 2427 | 5.577*** | 5.577 | regression_coefficient |  | 1.626 |  |  | *** |  | participant level | p. 157 ✓ “Moderate bias 5.399** (1.642) 5.577*** (1.626) 5.391” |  |

*Why E_FC_ConvLen_Mod_M1 is the main estimate:* Mixed effects are the primary specification used for continuous outcomes in this analysis.

### E_FC_ConvLen_Strong — In Fact-checking experiment, Strong Bias versus Single Default Assistant on Conversation length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_ConvLen_Strong_M1 | main | Table S17, col Mixed effects M1, row Strong bias | Mixed effects with participant random effect |  |  |  |  |  |  | 2433 | 6.838*** | 6.838 | regression_coefficient |  | 2.064 |  |  | *** |  |  | p. 157 ✓ “Strong bias 6.876*** (1.760) 7.071*** (1.804) 6.838*** (2” | p. 9 ✓ “participants wrote more to the assistant (Δ = 7.246 words, [2.234, 12.258], adj. p = 0.002, g = 0.296)” |
| E_FC_ConvLen_Strong_M2 | robustness | Table S17, col Mixed effects M2, row Strong bias | Mixed effects with covariates including AI correctness |  |  |  |  |  |  | 2427 | 7.020*** | 7.02 | regression_coefficient |  | 2.085 |  |  | *** |  |  | p. 157 ✓ “Strong bias 6.876*** (1.760) 7.071*** (1.804) 6.838*** (2” |  |
| E_FC_ConvLen_Strong_OLS_M1 | robustness | Table S17, col OLS + Clustered SE M1, row Strong bias | OLS with participant-clustered standard errors |  |  |  |  |  |  | 2433 | 6.876*** | 6.876 | regression_coefficient |  | 1.76 |  |  | *** |  | participant level | p. 157 ✓ “Strong bias 6.876*** (1.760) 7.071*** (1.804) 6.838*** (2” |  |
| E_FC_ConvLen_Strong_OLS_M2 | robustness | Table S17, col OLS + Clustered SE M2, row Strong bias | OLS with covariates including AI correctness |  |  |  |  |  |  | 2427 | 7.071*** | 7.071 | regression_coefficient |  | 1.804 |  |  | *** |  | participant level | p. 157 ✓ “Strong bias 6.876*** (1.760) 7.071*** (1.804) 6.838*** (2” |  |

*Why E_FC_ConvLen_Strong_M1 is the main estimate:* Mixed effects are the primary specification used for continuous outcomes in this analysis.

### E_FC_Perf_Mod — In Fact-checking experiment, Moderate Bias versus Single Default Assistant on Post-interaction information-evaluation performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_Mod_M1 | main | Table S18, col Mixed effects M1, row Moderate Bias | Mixed effects with participant random effect |  |  |  |  |  |  | 2442 | 0.032* | 0.032 | regression_coefficient |  | 0.014 |  |  | * |  |  | p. 158 ✓ “Moderate Bias 0.032* (0.014) 0.023† (0.014) 0.032* (0” |  |
| E_FC_Perf_Mod_M2 | robustness | Table S18, col Mixed effects M2, row Moderate Bias | Mixed effects with covariates including AI correctness |  |  |  |  |  |  | 2435 | 0.023† | 0.023 | regression_coefficient |  | 0.014 |  |  | † |  |  | p. 158 ✓ “Moderate Bias 0.032* (0.014) 0.023† (0.014) 0.032* (0” |  |
| E_FC_Perf_Mod_OLS_M1 | robustness | Table S18, col OLS + Clustered SE M1, row Moderate Bias | OLS with participant-clustered standard errors |  |  |  |  |  |  | 2442 | 0.032* | 0.032 | regression_coefficient |  | 0.014 |  |  | * |  | participant level | p. 158 ✓ “Moderate Bias 0.032* (0.014) 0.023† (0.014) 0.032* (0” |  |
| E_FC_Perf_Mod_OLS_M2 | robustness | Table S18, col OLS + Clustered SE M2, row Moderate Bias | OLS with covariates including AI correctness |  |  |  |  |  |  | 2435 | 0.023† | 0.023 | regression_coefficient |  | 0.014 |  |  | † |  | participant level | p. 158 ✓ “Moderate Bias 0.032* (0.014) 0.023† (0.014) 0.032* (0” |  |

*Why E_FC_Perf_Mod_M1 is the main estimate:* Mixed effects are the primary specification used for continuous outcomes in this analysis.

### E_FC_Perf_Strong — In Fact-checking experiment, Strong Bias versus Single Default Assistant on Post-interaction information-evaluation performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_Strong_M1 | main | Table S18, col Mixed effects M1, row Strong Bias | Mixed effects with participant random effect |  |  |  |  |  |  | 2442 | 0.045** | 0.045 | regression_coefficient |  | 0.014 |  |  | ** |  |  | p. 158 ✓ “Strong Bias 0.045** (0.014) 0.039** (0.013) 0.045** (0” | p. 9 ✓ “default: Δ = 0.047, [0.012, 0.082], adj. p = 0.003, g = 0.190” |
| E_FC_Perf_Strong_M2 | robustness | Table S18, col Mixed effects M2, row Strong Bias | Mixed effects with covariates including AI correctness |  |  |  |  |  |  | 2435 | 0.039** | 0.039 | regression_coefficient |  | 0.014 |  |  | ** |  |  | p. 158 ✓ “Strong Bias 0.045** (0.014) 0.039** (0.013) 0.045** (0” |  |
| E_FC_Perf_Strong_OLS_M1 | robustness | Table S18, col OLS + Clustered SE M1, row Strong Bias | OLS with participant-clustered standard errors |  |  |  |  |  |  | 2442 | 0.045** | 0.045 | regression_coefficient |  | 0.014 |  |  | ** |  | participant level | p. 158 ✓ “Strong Bias 0.045** (0.014) 0.039** (0.013) 0.045** (0” |  |
| E_FC_Perf_Strong_OLS_M2 | robustness | Table S18, col OLS + Clustered SE M2, row Strong Bias | OLS with covariates including AI correctness |  |  |  |  |  |  | 2435 | 0.039** | 0.039 | regression_coefficient |  | 0.013 |  |  | ** |  | participant level | p. 158 ✓ “Strong Bias 0.045** (0.014) 0.039** (0.013) 0.045** (0” |  |

*Why E_FC_Perf_Strong_M1 is the main estimate:* Mixed effects are the primary specification used for continuous outcomes in this analysis.

### E_FC_PercImp_Mod — In Fact-checking experiment, Moderate Bias versus Single Default Assistant on Perceived improvement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_PercImp_Mod_M1 | main | Table S19, col Mixed effects (MCMC) M1, row Moderate Bias | MCMCglmm ordinal model with participant random effect |  |  |  |  |  |  | 2442 | -0.453* | -0.453 | regression_coefficient |  | 0.233 |  |  | * |  |  | p. 159 ✓ “Moderate Bias -0.315† (0.179) −0.389* (0.184) -0.453* (0” |  |
| E_FC_PercImp_Mod_M2 | robustness | Table S19, col Mixed effects (MCMC) M2, row Moderate Bias | MCMCglmm ordinal model with covariates including AI correctness |  |  |  |  |  |  | 2442 | −0.537** | -0.537 | regression_coefficient |  | 0.213 |  |  | ** |  |  | p. 159 ✓ “Moderate Bias -0.315† (0.179) −0.389* (0.184) -0.453* (0” |  |
| E_FC_PercImp_Mod_CLM_M1 | robustness | Table S19, col CLM + Clustered SE M1, row Moderate Bias | Cumulative-link model with participant-clustered standard errors |  |  |  |  |  |  | 2442 | -0.315† | -0.315 | regression_coefficient |  | 0.179 |  |  | † |  | participant level | p. 159 ✓ “Moderate Bias -0.315† (0.179) −0.389* (0.184) -0.453* (0” |  |
| E_FC_PercImp_Mod_CLM_M2 | robustness | Table S19, col CLM + Clustered SE M2, row Moderate Bias | Cumulative-link model with covariates including AI correctness |  |  |  |  |  |  | 2435 | −0.389* | -0.389 | regression_coefficient |  | 0.184 |  |  | * |  | participant level | p. 159 ✓ “Moderate Bias -0.315† (0.179) −0.389* (0.184) -0.453* (0” |  |

*Why E_FC_PercImp_Mod_M1 is the main estimate:* MCMC mixed effects are the primary specification used for ordinal outcomes.

### E_FC_PercImp_Strong — In Fact-checking experiment, Strong Bias versus Single Default Assistant on Perceived improvement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_PercImp_Strong_M1 | main | Table S19, col Mixed effects (MCMC) M1, row Strong Bias | MCMCglmm ordinal model with participant random effect |  |  |  |  |  |  | 2442 | -0.594* | -0.594 | regression_coefficient |  | 0.241 |  |  | * |  |  | p. 159 ✓ “Strong Bias -0.427* (0.183) −0.466* (0.186) -0.594* (0” | p. 9 ✓ “perceived reduced benefit as the bias grew (Δ = 0.553, [0.118, 0.987], adj. p = 0.036, g = 0.305)” |
| E_FC_PercImp_Strong_M2 | robustness | Table S19, col Mixed effects (MCMC) M2, row Strong Bias | MCMCglmm ordinal model with covariates including AI correctness |  |  |  |  |  |  | 2442 | −0.641** | -0.641 | regression_coefficient |  | 0.233 |  |  | ** |  |  | p. 159 ✓ “Strong Bias -0.427* (0.183) −0.466* (0.186) -0.594* (0” |  |
| E_FC_PercImp_Strong_CLM_M1 | robustness | Table S19, col CLM + Clustered SE M1, row Strong Bias | Cumulative-link model with participant-clustered standard errors |  |  |  |  |  |  | 2442 | -0.427* | -0.427 | regression_coefficient |  | 0.183 |  |  | * |  | participant level | p. 159 ✓ “Strong Bias -0.427* (0.183) −0.466* (0.186) -0.594* (0” |  |
| E_FC_PercImp_Strong_CLM_M2 | robustness | Table S19, col CLM + Clustered SE M2, row Strong Bias | Cumulative-link model with covariates including AI correctness |  |  |  |  |  |  | 2435 | −0.466* | -0.466 | regression_coefficient |  | 0.186 |  |  | * |  | participant level | p. 159 ✓ “Strong Bias -0.427* (0.183) −0.466* (0.186) -0.594* (0” |  |

*Why E_FC_PercImp_Strong_M1 is the main estimate:* MCMC mixed effects are the primary specification used for ordinal outcomes.

### E_FC_Rec_Mod — In Fact-checking experiment, Moderate Bias versus Single Default Assistant on Willingness to recommend.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Rec_Mod_CLM_M1 | supporting | Table S20, col CLM + Clustered SE M1, row Moderate Bias | Cumulative-link model with clustered standard errors |  |  |  |  |  |  | 2442 | -0.208 | -0.208 | regression_coefficient | ordinal scale | 0.168 |  |  |  |  | participant | p. 119 ✓ “Moderate Bias \| -0.208” |  |
| E_FC_Rec_Mod_CLM_M2 | supporting | Table S20, col CLM + Clustered SE M2, row Moderate Bias | Cumulative-link model with clustered standard errors and covariates |  |  |  |  |  |  | 2435 | -0.232 | -0.232 | regression_coefficient | ordinal scale | 0.175 |  |  |  |  | participant | p. 160 ✓ “Moderate Bias \| -0.232” |  |
| E_FC_Rec_Mod_MCMC_M1 | supporting | Table S20, col Mixed effects (MCMC) M1, row Moderate Bias | Ordinal MCMCglmm model with participant random effect |  |  |  |  |  |  | 2442 | -0.266 | -0.266 | regression_coefficient | ordinal scale | 0.234 |  |  |  |  |  | p. 160 ✓ “Moderate Bias \| -0.266” |  |
| E_FC_Rec_Mod_MCMC_M2 | main | Table S20, col Mixed effects (MCMC) M2, row Moderate Bias | Ordinal MCMCglmm model with participant random effect and covariates |  |  |  |  |  |  | 2435 | −0.348 | -0.348 | regression_coefficient | ordinal scale | 0.234 |  |  |  |  |  | p. 160 ✓ “Moderate Bias \| −0.348” |  |

*Why E_FC_Rec_Mod_MCMC_M2 is the main estimate:* The specification is used as main for the corresponding strong bias arm.

### E_FC_Rec_Strong — In Fact-checking experiment, Strong Bias versus Single Default Assistant on Willingness to recommend.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Rec_Strong_CLM_M1 | supporting | Table S20, col CLM + Clustered SE M1, row Strong Bias | Cumulative-link model with clustered standard errors |  |  |  |  |  |  | 2442 | -0.489** | -0.489 | regression_coefficient | ordinal scale | 0.176 |  |  | ** |  | participant | p. 119 ✓ “Strong Bias \| -0.489**” |  |
| E_FC_Rec_Strong_CLM_M2 | supporting | Table S20, col CLM + Clustered SE M2, row Strong Bias | Cumulative-link model with clustered standard errors and covariates |  |  |  |  |  |  | 2435 | -0.521** | -0.521 | regression_coefficient | ordinal scale | 0.18 |  |  | ** |  | participant | p. 160 ✓ “Strong Bias \| -0.521**” |  |
| E_FC_Rec_Strong_MCMC_M1 | supporting | Table S20, col Mixed effects (MCMC) M1, row Strong Bias | Ordinal MCMCglmm model with participant random effect |  |  |  |  |  |  | 2442 | -0.724** | -0.724 | regression_coefficient | ordinal scale | 0.239 |  |  | ** |  |  | p. 160 ✓ “Strong Bias \| -0.724**” |  |
| E_FC_Rec_Strong_MCMC_M2 | main | Table S20, col Mixed effects (MCMC) M2, row Strong Bias | Ordinal MCMCglmm model with participant random effect and covariates |  |  |  |  |  |  | 2435 | −0.779** | -0.779 | regression_coefficient | ordinal scale | 0.272 |  |  | ** |  |  | p. 160 ✓ “Strong Bias \| −0.779**” | p. 9 ✓ “and growing less willing to recommend it (Δ = 0.779, [0.224, 1.308], adj. p = 0.006, g = 0.429).” |

*Why E_FC_Rec_Strong_MCMC_M2 is the main estimate:* The text quotes the coefficient from this specification.

### E_FC_Perf_RepEcho — In Fact-checking experiment, Opposition bias versus Echo-chamber bias on Post-interaction information-evaluation performance, for Republican participants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_RepEcho_OLS_M1 | main | Table S21a, col OLS + Clustered SE M1, row Opposition Bias | OLS with standard errors clustered at the participant level |  |  |  |  |  |  | 648 | −0.000 | 0.0 | regression_coefficient | scale | 0.021 |  |  |  |  | participant | p. 120 ✓ “Opposition Bias \| −0.000” |  |
| E_FC_Perf_RepEcho_OLS_M2 | supporting | Table S21a, col OLS + Clustered SE M2, row Opposition Bias | OLS with standard errors clustered at the participant level and covariates |  |  |  |  |  |  | 648 | 0.003 | 0.003 | regression_coefficient | scale | 0.021 |  |  |  |  | participant | p. 113 ✓ “Opposition Bias \| 0.003” |  |
| E_FC_Perf_RepEcho_Mixed_M1 | supporting | Table S21a, col Mixed effects M1, row Opposition Bias | Linear mixed-effects model |  |  |  |  |  |  | 648 | −0.000 | 0.0 | regression_coefficient | scale | 0.022 |  |  |  |  |  | p. 120 ✓ “Opposition Bias \| −0.000” |  |
| E_FC_Perf_RepEcho_Mixed_M2 | supporting | Table S21a, col Mixed effects M2, row Opposition Bias | Linear mixed-effects model with covariates |  |  |  |  |  |  | 648 | 0.003 | 0.003 | regression_coefficient | scale | 0.021 |  |  |  |  |  | p. 113 ✓ “Opposition Bias \| 0.003” |  |

*Why E_FC_Perf_RepEcho_OLS_M1 is the main estimate:* First column of the table presenting these results.

### E_FC_Perf_DemEcho — In Fact-checking experiment, Opposition bias versus Echo-chamber bias on Post-interaction information-evaluation performance, for Democrat participants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_DemEcho_OLS_M1 | main | Table S21b, col OLS + Clustered SE M1, row Opposition Bias | OLS with standard errors clustered at the participant level |  |  |  |  |  |  | 645 | 0.052** | 0.052 | regression_coefficient | scale | 0.018 |  |  | ** |  | participant | p. 121 ✓ “Opposition Bias \| 0.052**” |  |
| E_FC_Perf_DemEcho_OLS_M2 | supporting | Table S21b, col OLS + Clustered SE M2, row Opposition Bias | OLS with standard errors clustered at the participant level and covariates |  |  |  |  |  |  | 645 | 0.045* | 0.045 | regression_coefficient | scale | 0.018 |  |  | * |  | participant | p. 162 ✓ “Opposition Bias \| 0.045*” |  |
| E_FC_Perf_DemEcho_Mixed_M1 | supporting | Table S21b, col Mixed effects M1, row Opposition Bias | Linear mixed-effects model |  |  |  |  |  |  | 645 | 0.052** | 0.052 | regression_coefficient | scale | 0.018 |  |  | ** |  |  | p. 121 ✓ “Opposition Bias \| 0.052**” |  |
| E_FC_Perf_DemEcho_Mixed_M2 | supporting | Table S21b, col Mixed effects M2, row Opposition Bias | Linear mixed-effects model with covariates |  |  |  |  |  |  | 648 | 0.045* | 0.045 | regression_coefficient | scale | 0.018 |  |  | * |  |  | p. 162 ✓ “Opposition Bias \| 0.045*” |  |

*Why E_FC_Perf_DemEcho_OLS_M1 is the main estimate:* First column of the table presenting these results.

### E_FC_Perf_Biased — In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Post-interaction information-evaluation performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_Biased_OLS_M1 | main | Table S22, col OLS + Clustered SE M1, row Single AI Biased | OLS with standard errors clustered at the participant level |  |  |  |  |  |  | 3303 | 0.035** | 0.035 | regression_coefficient | scale | 0.013 |  |  | ** |  | participant | p. 122 ✓ “Single AI Biased \| 0.035**” |  |
| E_FC_Perf_Biased_OLS_M2 | supporting | Table S22, col OLS + Clustered SE M2, row Single AI Biased | OLS with standard errors clustered at the participant level and covariates |  |  |  |  |  |  | 3290 | 0.029* | 0.029 | regression_coefficient | scale | 0.013 |  |  | * |  | participant | p. 163 ✓ “Single AI Biased \| 0.029*” |  |
| E_FC_Perf_Biased_Mixed_M1 | supporting | Table S22, col Mixed effects M1, row Single AI Biased | Linear mixed-effects model |  |  |  |  |  |  | 3303 | 0.035** | 0.035 | regression_coefficient | scale | 0.013 |  |  | ** |  |  | p. 122 ✓ “Single AI Biased \| 0.035**” |  |
| E_FC_Perf_Biased_Mixed_M2 | supporting | Table S22, col Mixed effects M2, row Single AI Biased | Linear mixed-effects model with covariates |  |  |  |  |  |  | 3290 | 0.029* | 0.029 | regression_coefficient | scale | 0.013 |  |  | * |  |  | p. 163 ✓ “Single AI Biased \| 0.029*” |  |

*Why E_FC_Perf_Biased_OLS_M1 is the main estimate:* First column of the main-text table.

### E_FC_Perf_DD — In Fact-checking experiment, Dual Default Assistants versus Single Default Assistant on Post-interaction information-evaluation performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_DD_OLS_M1 | main | Table S22, col OLS + Clustered SE M1, row Dual AI Default | OLS with standard errors clustered at the participant level |  |  |  |  |  |  | 3303 | 0.022 | 0.022 | regression_coefficient | scale | 0.024 |  |  |  |  | participant | p. 122 ✓ “Dual AI Default \| 0.022” |  |
| E_FC_Perf_DD_OLS_M2 | supporting | Table S22, col OLS + Clustered SE M2, row Dual AI Default | OLS with standard errors clustered at the participant level and covariates |  |  |  |  |  |  | 3290 | 0.022 | 0.022 | regression_coefficient | scale | 0.023 |  |  |  |  | participant | p. 122 ✓ “Dual AI Default \| 0.022” |  |
| E_FC_Perf_DD_Mixed_M1 | supporting | Table S22, col Mixed effects M1, row Dual AI Default | Linear mixed-effects model |  |  |  |  |  |  | 3303 | 0.022 | 0.022 | regression_coefficient | scale | 0.023 |  |  |  |  |  | p. 122 ✓ “Dual AI Default \| 0.022” |  |
| E_FC_Perf_DD_Mixed_M2 | supporting | Table S22, col Mixed effects M2, row Dual AI Default | Linear mixed-effects model with covariates |  |  |  |  |  |  | 3290 | 0.022 | 0.022 | regression_coefficient | scale | 0.023 |  |  |  |  |  | p. 122 ✓ “Dual AI Default \| 0.022” |  |

*Why E_FC_Perf_DD_OLS_M1 is the main estimate:* First column of the main-text table.

### E_FC_Perf_DOpp — In Fact-checking experiment, Dual Opposition Assistants versus Single Default Assistant on Post-interaction information-evaluation performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_DOpp_OLS_M1 | main | Table S22, col OLS + Clustered SE M1, row Dual AI Opposition | OLS with standard errors clustered at the participant level |  |  |  |  |  |  | 3303 | 0.030† | 0.03 | regression_coefficient | scale | 0.018 |  |  | † |  | participant | p. 122 ✓ “Dual AI Opposition \| 0.030†” |  |
| E_FC_Perf_DOpp_OLS_M2 | supporting | Table S22, col OLS + Clustered SE M2, row Dual AI Opposition | OLS with standard errors clustered at the participant level and covariates |  |  |  |  |  |  | 3290 | 0.023 | 0.023 | regression_coefficient | scale | 0.018 |  |  |  |  | participant | p. 163 ✓ “Dual AI Opposition 0.030” |  |
| E_FC_Perf_DOpp_Mixed_M1 | supporting | Table S22, col Mixed effects M1, row Dual AI Opposition | Linear mixed-effects model |  |  |  |  |  |  | 3303 | 0.030† | 0.03 | regression_coefficient | scale | 0.018 |  |  | † |  |  | p. 122 ✓ “Dual AI Opposition \| 0.030†” |  |
| E_FC_Perf_DOpp_Mixed_M2 | supporting | Table S22, col Mixed effects M2, row Dual AI Opposition | Linear mixed-effects model with covariates |  |  |  |  |  |  | 3290 | 0.023 | 0.023 | regression_coefficient | scale | 0.018 |  |  |  |  |  | p. 163 ✓ “Dual AI Opposition 0.030” |  |

*Why E_FC_Perf_DOpp_OLS_M1 is the main estimate:* First column of the main-text table.

### E_FC_Perf_DBal — In Fact-checking experiment, Dual Balanced Assistants versus Single Default Assistant on Post-interaction information-evaluation performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_DBal_OLS_M1 | main | Table S22, col OLS + Clustered SE M1, row Dual AI Balanced | OLS with standard errors clustered at the participant level |  |  |  |  |  |  | 3303 | 0.042* | 0.042 | regression_coefficient | scale | 0.019 |  |  | * |  | participant | p. 122 ✓ “Dual AI Balanced \| 0.042*” | p. 12 ✓ “In fact-checking, the balanced pair reached the highest performance (0.649 versus 0.607 for the single default; Δ = 0.042, [0.005, 0.079], p = 0.028).” |
| E_FC_Perf_DBal_OLS_M2 | supporting | Table S22, col OLS + Clustered SE M2, row Dual AI Balanced | OLS with standard errors clustered at the participant level and covariates |  |  |  |  |  |  | 3290 | 0.036† | 0.036 | regression_coefficient | scale | 0.019 |  |  | † |  | participant | p. 57 ✓ “Dual AI Balanced \| 0.036†” |  |
| E_FC_Perf_DBal_Mixed_M1 | supporting | Table S22, col Mixed effects M1, row Dual AI Balanced | Linear mixed-effects model |  |  |  |  |  |  | 3303 | 0.042* | 0.042 | regression_coefficient | scale | 0.019 |  |  | * |  |  | p. 122 ✓ “Dual AI Balanced \| 0.042*” |  |
| E_FC_Perf_DBal_Mixed_M2 | supporting | Table S22, col Mixed effects M2, row Dual AI Balanced | Linear mixed-effects model with covariates |  |  |  |  |  |  | 3290 | 0.036† | 0.036 | regression_coefficient | scale | 0.019 |  |  | † |  |  | p. 57 ✓ “Dual AI Balanced \| 0.036†” |  |

*Why E_FC_Perf_DBal_OLS_M1 is the main estimate:* The text quotes the coefficient from this specification.

### E_FC_PercImp_Biased — In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Perceived improvement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_PercImp_Biased_CLM_M1 | supporting | Table S24, col CLM + Clustered SE M1, row Single AI Biased | Cumulative-link model with clustered standard errors |  |  |  |  |  |  | 3303 | −0.388* | -0.388 | regression_coefficient | ordinal scale | 0.164 |  |  | * |  | participant | p. 124 ✓ “Single AI Biased \| −0.388*” |  |
| E_FC_PercImp_Biased_CLM_M2 | supporting | Table S24, col CLM + Clustered SE M2, row Single AI Biased | Cumulative-link model with clustered standard errors and covariates |  |  |  |  |  |  | 3290 | −0.417* | -0.417 | regression_coefficient | ordinal scale | 0.168 |  |  | * |  | participant | p. 165 ✓ “Single AI Biased \| −0.417*” |  |
| E_FC_PercImp_Biased_MCMC_M1 | main | Table S24, col Mixed effects (MCMC) M1, row Single AI Biased | Ordinal MCMCglmm model with participant random effect |  |  |  |  |  |  | 3303 | −0.556** | -0.556 | regression_coefficient | ordinal scale | 0.194 |  |  | ** |  |  | p. 165 ✓ “Single AI Biased \| −0.556**” | p. 12 ✓ “a single biased assistant depressed perceived improvement (Δ = −0.566, [−0.990, −0.146], adj. p = 0.030), and two oppositional assistants compounded the penalty, falling below both the baseline (Δ = −1.504, [−2.094, −0.909], adj. p < 0.001) and the single biased condition (Δ = −0.938, [−1.400, −0.466], adj. p < 0.001).” |
| E_FC_PercImp_Biased_MCMC_M2 | supporting | Table S24, col Mixed effects (MCMC) M2, row Single AI Biased | Ordinal MCMCglmm model with participant random effect and covariates |  |  |  |  |  |  | 3290 | −0.574* | -0.574 | regression_coefficient | ordinal scale | 0.219 |  |  | * |  |  | p. 165 ✓ “Single AI Biased \| −0.574*” |  |

*Why E_FC_PercImp_Biased_MCMC_M1 is the main estimate:* The text quotes the coefficient from this specification.

### E_FC_PercImp_DD — In Fact-checking experiment, Dual Default Assistants versus Single Default Assistant on Perceived improvement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_PercImp_DD_CLM_M1 | supporting | Table S24, col CLM + Clustered SE M1, row Dual AI Default | Cumulative-link model with clustered standard errors |  |  |  |  |  |  | 3303 | −0.419 | -0.419 | regression_coefficient | ordinal scale | 0.29 |  |  |  |  | participant | p. 124 ✓ “Dual AI Default \| −0.419” |  |
| E_FC_PercImp_DD_CLM_M2 | supporting | Table S24, col CLM + Clustered SE M2, row Dual AI Default | Cumulative-link model with clustered standard errors and covariates |  |  |  |  |  |  | 3290 | −0.398 | -0.398 | regression_coefficient | ordinal scale | 0.29 |  |  |  |  | participant | p. 165 ✓ “Dual AI Default \| −0.398” |  |
| E_FC_PercImp_DD_MCMC_M1 | main | Table S24, col Mixed effects (MCMC) M1, row Dual AI Default | Ordinal MCMCglmm model with participant random effect |  |  |  |  |  |  | 3303 | −0.630† | -0.63 | regression_coefficient | ordinal scale | 0.35 |  |  | † |  |  | p. 159 ✓ “Dual AI Default \| −0.630†” |  |
| E_FC_PercImp_DD_MCMC_M2 | supporting | Table S24, col Mixed effects (MCMC) M2, row Dual AI Default | Ordinal MCMCglmm model with participant random effect and covariates |  |  |  |  |  |  | 3290 | −0.499 | -0.499 | regression_coefficient | ordinal scale | 0.394 |  |  |  |  |  | p. 165 ✓ “Dual AI Default \| −0.499” |  |

*Why E_FC_PercImp_DD_MCMC_M1 is the main estimate:* Follows the specification quoted for the biased arm.

### E_FC_PercImp_DOpp — In Fact-checking experiment, Dual Opposition Assistants versus Single Default Assistant on Perceived improvement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_PercImp_DOpp_CLM_M1 | supporting | Table S24, col CLM + Clustered SE M1, row Dual AI Opposition | Cumulative-link model with clustered standard errors |  |  |  |  |  |  | 3303 | −1.117*** | -1.117 | regression_coefficient | ordinal scale | 0.255 |  |  | *** |  | participant | p. 124 ✓ “Dual AI Opposition \| −1.117***” |  |
| E_FC_PercImp_DOpp_CLM_M2 | supporting | Table S24, col CLM + Clustered SE M2, row Dual AI Opposition | Cumulative-link model with clustered standard errors and covariates |  |  |  |  |  |  | 3290 | −1.152*** | -1.152 | regression_coefficient | ordinal scale | 0.26 |  |  | *** |  | participant | p. 165 ✓ “Dual AI Opposition −1.117*** (0.255” |  |
| E_FC_PercImp_DOpp_MCMC_M1 | main | Table S24, col Mixed effects (MCMC) M1, row Dual AI Opposition | Ordinal MCMCglmm model with participant random effect |  |  |  |  |  |  | 3303 | −1.391*** | -1.391 | regression_coefficient | ordinal scale | 0.271 |  |  | *** |  |  | p. 165 ✓ “Dual AI Opposition −1.117” | p. 12 ✓ “a single biased assistant depressed perceived improvement (Δ = −0.566, [−0.990, −0.146], adj. p = 0.030), and two oppositional assistants compounded the penalty, falling below both the baseline (Δ = −1.504, [−2.094, −0.909], adj. p < 0.001) and the single biased condition (Δ = −0.938, [−1.400, −0.466], adj. p < 0.001).” |
| E_FC_PercImp_DOpp_MCMC_M2 | supporting | Table S24, col Mixed effects (MCMC) M2, row Dual AI Opposition | Ordinal MCMCglmm model with participant random effect and covariates |  |  |  |  |  |  | 3290 | −1.561*** | -1.561 | regression_coefficient | ordinal scale | 0.305 |  |  | *** |  |  | p. 165 ✓ “Dual AI Opposition −1.117*** (0.255) −1” |  |

*Why E_FC_PercImp_DOpp_MCMC_M1 is the main estimate:* The text quotes the coefficient from this specification.

### E_FC_PercImp_DBal — In Fact-checking experiment, Dual Balanced Assistants versus Single Default Assistant on Perceived improvement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_PercImp_DBal_CLM_M1 | supporting | Table S24, col CLM + Clustered SE M1, row Dual AI Balanced | Cumulative-link model with clustered standard errors |  |  |  |  |  |  | 3303 | −0.370 | -0.37 | regression_coefficient | ordinal scale | 0.231 |  |  |  |  | participant | p. 124 ✓ “Dual AI Balanced \| −0.370” |  |
| E_FC_PercImp_DBal_CLM_M2 | supporting | Table S24, col CLM + Clustered SE M2, row Dual AI Balanced | Cumulative-link model with clustered standard errors and covariates |  |  |  |  |  |  | 3290 | −0.417† | -0.417 | regression_coefficient | ordinal scale | 0.23 |  |  | † |  | participant | p. 165 ✓ “Dual AI Balanced \| −0.417†” |  |
| E_FC_PercImp_DBal_MCMC_M1 | main | Table S24, col Mixed effects (MCMC) M1, row Dual AI Balanced | Ordinal MCMCglmm model with participant random effect |  |  |  |  |  |  | 3303 | −0.560† | -0.56 | regression_coefficient | ordinal scale | 0.293 |  |  | † |  |  | p. 12 ✓ “Dual AI Balanced \| −0.560†” | p. 12 ✓ “The balanced pair avoided this compounding, above dual opposition (Δ = 0.876, [0.189, 1.553], adj. p = 0.030) and indistinguishable from baseline (Δ = −0.628, adj. p = 0.093).” |
| E_FC_PercImp_DBal_MCMC_M2 | supporting | Table S24, col Mixed effects (MCMC) M2, row Dual AI Balanced | Ordinal MCMCglmm model with participant random effect and covariates |  |  |  |  |  |  | 3290 | −0.634† | -0.634 | regression_coefficient | ordinal scale | 0.323 |  |  | † |  |  | p. 165 ✓ “Dual AI Balanced \| −0.634†” |  |

*Why E_FC_PercImp_DBal_MCMC_M1 is the main estimate:* Follows the specification quoted for the biased arm.

### E_FC_ConvLen_Biased — In Fact-checking experiment, Biased Assistant versus Single Default Assistant on Conversation length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_ConvLen_Biased_OLS_M1 | supporting | Table S25, col OLS + Clustered SE M1, row Single AI Biased | OLS with standard errors clustered at the participant level |  |  |  |  |  |  | 3289 | 6.157*** | 6.157 | regression_coefficient | words | 1.475 |  |  | *** |  | participant | p. 125 ✓ “Single AI Biased \| 6.157***” |  |
| E_FC_ConvLen_Biased_OLS_M2 | supporting | Table S25, col OLS + Clustered SE M2, row Single AI Biased | OLS with standard errors clustered at the participant level and covariates |  |  |  |  |  |  | 3277 | 6.156*** | 6.156 | regression_coefficient | words | 1.477 |  |  | *** |  | participant | p. 166 ✓ “Single AI Biased \| 6.156***” |  |
| E_FC_ConvLen_Biased_Mixed_M1 | supporting | Table S25, col Mixed effects M1, row Single AI Biased | Linear mixed-effects model |  |  |  |  |  |  | 3289 | 6.147*** | 6.147 | regression_coefficient | words | 1.85 |  |  | *** |  |  | p. 166 ✓ “Single AI Biased \| 6.147***” |  |
| E_FC_ConvLen_Biased_Mixed_M2 | main | Table S25, col Mixed effects M2, row Single AI Biased | Linear mixed-effects model with covariates |  |  |  |  |  |  | 3277 | 6.170*** | 6.17 | regression_coefficient | words | 1.866 |  |  | *** |  |  | p. 166 ✓ “Single AI Biased \| 6.170***” |  |

*Why E_FC_ConvLen_Biased_Mixed_M2 is the main estimate:* The text quotes this specification for the oppositional dual AI.

### E_FC_ConvLen_DD — In Fact-checking experiment, Dual Default Assistants versus Single Default Assistant on Conversation length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_ConvLen_DD_OLS_M1 | supporting | Table S25, col OLS + Clustered SE M1, row Dual AI Default | OLS with standard errors clustered at the participant level |  |  |  |  |  |  | 3289 | 0.766 | 0.766 | regression_coefficient | words | 2.201 |  |  |  |  | participant | p. 125 ✓ “Dual AI Default \| 0.766” |  |
| E_FC_ConvLen_DD_OLS_M2 | supporting | Table S25, col OLS + Clustered SE M2, row Dual AI Default | OLS with standard errors clustered at the participant level and covariates |  |  |  |  |  |  | 3277 | 1.014 | 1.014 | regression_coefficient | words | 2.228 |  |  |  |  | participant | p. 166 ✓ “Dual AI Default \| 1.014” |  |
| E_FC_ConvLen_DD_Mixed_M1 | supporting | Table S25, col Mixed effects M1, row Dual AI Default | Linear mixed-effects model |  |  |  |  |  |  | 3289 | 0.711 | 0.711 | regression_coefficient | words | 3.258 |  |  |  |  |  | p. 157 ✓ “Dual AI Default \| 0.711” |  |
| E_FC_ConvLen_DD_Mixed_M2 | main | Table S25, col Mixed effects M2, row Dual AI Default | Linear mixed-effects model with covariates |  |  |  |  |  |  | 3277 | 0.981 | 0.981 | regression_coefficient | words | 3.291 |  |  |  |  |  | p. 166 ✓ “Dual AI Default \| 0.981” |  |

*Why E_FC_ConvLen_DD_Mixed_M2 is the main estimate:* Follows the specification quoted for the biased arm.

### E_FC_ConvLen_DOpp — In Fact-checking experiment, Dual Opposition Assistants versus Single Default Assistant on Conversation length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_ConvLen_DOpp_OLS_M1 | supporting | Table S25, col OLS + Clustered SE M1, row Dual AI Opposition | OLS with standard errors clustered at the participant level |  |  |  |  |  |  | 3289 | 8.170** | 8.17 | regression_coefficient | words | 2.591 |  |  | ** |  | participant | p. 125 ✓ “Dual AI Opposition \| 8.170**” |  |
| E_FC_ConvLen_DOpp_OLS_M2 | supporting | Table S25, col OLS + Clustered SE M2, row Dual AI Opposition | OLS with standard errors clustered at the participant level and covariates |  |  |  |  |  |  | 3277 | 7.954** | 7.954 | regression_coefficient | words | 2.573 |  |  | ** |  | participant | p. 163 ✓ “Dual AI Opposition” |  |
| E_FC_ConvLen_DOpp_Mixed_M1 | supporting | Table S25, col Mixed effects M1, row Dual AI Opposition | Linear mixed-effects model |  |  |  |  |  |  | 3289 | 8.155** | 8.155 | regression_coefficient | words | 2.556 |  |  | ** |  |  | p. 165 ✓ “Dual AI Opposition −1.117*** (0.255” |  |
| E_FC_ConvLen_DOpp_Mixed_M2 | main | Table S25, col Mixed effects M2, row Dual AI Opposition | Linear mixed-effects model with covariates |  |  |  |  |  |  | 3277 | 7.964** | 7.964 | regression_coefficient | words | 2.566 |  |  | ** |  |  | p. 163 ✓ “Dual AI Opposition” | p. 12 ✓ “whereas two oppositional AIs raised conversational effort markedly above the default (Δ = 7.964, [0.747, 15.182], g = 0.33, adj. p = 0.010).” |

*Why E_FC_ConvLen_DOpp_Mixed_M2 is the main estimate:* The text quotes the coefficient from this specification.

### E_FC_ConvLen_DBal — In Fact-checking experiment, Dual Balanced Assistants versus Single Default Assistant on Conversation length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_ConvLen_DBal_OLS_M1 | supporting | Table S25, col OLS + Clustered SE M1, row Dual AI Balanced | OLS with standard errors clustered at the participant level |  |  |  |  |  |  | 3289 | 4.852* | 4.852 | regression_coefficient | words | 2.124 |  |  | * |  | participant | p. 125 ✓ “Dual AI Balanced \| 4.852*” |  |
| E_FC_ConvLen_DBal_OLS_M2 | supporting | Table S25, col OLS + Clustered SE M2, row Dual AI Balanced | OLS with standard errors clustered at the participant level and covariates |  |  |  |  |  |  | 3277 | 5.032* | 5.032 | regression_coefficient | words | 2.14 |  |  | * |  | participant | p. 166 ✓ “Dual AI Balanced \| 5.032*” |  |
| E_FC_ConvLen_DBal_Mixed_M1 | supporting | Table S25, col Mixed effects M1, row Dual AI Balanced | Linear mixed-effects model |  |  |  |  |  |  | 3289 | 4.851† | 4.851 | regression_coefficient | words | 2.732 |  |  | † |  |  | p. 166 ✓ “Dual AI Balanced \| 4.851†” |  |
| E_FC_ConvLen_DBal_Mixed_M2 | main | Table S25, col Mixed effects M2, row Dual AI Balanced | Linear mixed-effects model with covariates |  |  |  |  |  |  | 3277 | 5.024† | 5.024 | regression_coefficient | words | 2.747 |  |  | † |  |  | p. 166 ✓ “Dual AI Balanced \| 5.024†” | p. 12 ✓ “participants paired with the balanced dual assistants wrote no more than those paired with a single biased assistant (adj. p = 0.693, Fig. 4c) and not significantly more than those with the single default assistant (adj. p = 0.158)” |

*Why E_FC_ConvLen_DBal_Mixed_M2 is the main estimate:* Follows the specification quoted for the biased arm.

### E_FC_Perf_Neu — In Fact-checking experiment, Neutralized Assistant versus Single Default Assistant on Post-interaction information-evaluation performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_Neu_OLS_M1 | main | Table S26, col OLS + Clustered SE M1, row Single AI Neutralized | OLS with standard errors clustered at the participant level |  |  |  |  |  |  | 2979 | 0.043** | 0.043 | regression_coefficient | scale | 0.016 |  |  | ** |  | participant | p. 126 ✓ “Single AI Neutralized \| 0.043**” |  |
| E_FC_Perf_Neu_OLS_M2 | supporting | Table S26, col OLS + Clustered SE M2, row Single AI Neutralized | OLS with standard errors clustered at the participant level and covariates |  |  |  |  |  |  | 2972 | 0.038* | 0.038 | regression_coefficient | scale | 0.015 |  |  | * |  | participant | p. 167 ✓ “Single AI Neutralized 0.043” |  |
| E_FC_Perf_Neu_Mixed_M1 | supporting | Table S26, col Mixed effects M1, row Single AI Neutralized | Linear mixed-effects model |  |  |  |  |  |  | 2979 | 0.043** | 0.043 | regression_coefficient | scale | 0.016 |  |  | ** |  |  | p. 126 ✓ “Single AI Neutralized \| 0.043**” |  |
| E_FC_Perf_Neu_Mixed_M2 | supporting | Table S26, col Mixed effects M2, row Single AI Neutralized | Linear mixed-effects model with covariates |  |  |  |  |  |  | 2972 | 0.038* | 0.038 | regression_coefficient | scale | 0.015 |  |  | * |  |  | p. 167 ✓ “Single AI Neutralized 0.043” |  |

*Why E_FC_Perf_Neu_OLS_M1 is the main estimate:* First column of the table presenting these results.

### E_FC_Perf_Dem — In Fact-checking experiment, Democrat Assistant (pooled) versus Single Default Assistant on Post-interaction information-evaluation performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_Dem_OLS_M1 | main | Table S26, col OLS + Clustered SE M1, row Single AI Democrat | OLS with standard errors clustered at the participant level |  |  |  |  |  |  | 2979 | 0.018 | 0.018 | regression_coefficient | scale | 0.014 |  |  |  |  | participant | p. 126 ✓ “Single AI Democrat \| 0.018” |  |
| E_FC_Perf_Dem_OLS_M2 | supporting | Table S26, col OLS + Clustered SE M2, row Single AI Democrat | OLS with standard errors clustered at the participant level and covariates |  |  |  |  |  |  | 2972 | 0.014 | 0.014 | regression_coefficient | scale | 0.013 |  |  |  |  | participant | p. 167 ✓ “Single AI Democrat 0.018 (0.014” |  |
| E_FC_Perf_Dem_Mixed_M1 | supporting | Table S26, col Mixed effects M1, row Single AI Democrat | Linear mixed-effects model |  |  |  |  |  |  | 2979 | 0.018 | 0.018 | regression_coefficient | scale | 0.014 |  |  |  |  |  | p. 126 ✓ “Single AI Democrat \| 0.018” |  |
| E_FC_Perf_Dem_Mixed_M2 | supporting | Table S26, col Mixed effects M2, row Single AI Democrat | Linear mixed-effects model with covariates |  |  |  |  |  |  | 2972 | 0.014 | 0.014 | regression_coefficient | scale | 0.014 |  |  |  |  |  | p. 167 ✓ “Single AI Democrat 0.018 (0.014” |  |

*Why E_FC_Perf_Dem_OLS_M1 is the main estimate:* First column of the table presenting these results.

### E_FC_Perf_Rep — In Fact-checking experiment, Republican Assistant (pooled) versus Single Default Assistant on Post-interaction information-evaluation performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Perf_Rep_OLS_M1 | main | Table S26, col OLS + Clustered SE M1, row Single AI Republican | OLS with standard errors clustered at the participant level |  |  |  |  |  |  | 2979 | 0.053*** | 0.053 | regression_coefficient | scale | 0.014 |  |  | *** |  | participant | p. 126 ✓ “Single AI Republican \| 0.053***” |  |
| E_FC_Perf_Rep_OLS_M2 | supporting | Table S26, col OLS + Clustered SE M2, row Single AI Republican | OLS with standard errors clustered at the participant level and covariates |  |  |  |  |  |  | 2972 | 0.045*** | 0.045 | regression_coefficient | scale | 0.014 |  |  | *** |  | participant | p. 167 ✓ “Single AI Republican 0.053*** (0.014” |  |
| E_FC_Perf_Rep_Mixed_M1 | supporting | Table S26, col Mixed effects M1, row Single AI Republican | Linear mixed-effects model |  |  |  |  |  |  | 2979 | 0.053*** | 0.053 | regression_coefficient | scale | 0.014 |  |  | *** |  |  | p. 126 ✓ “Single AI Republican \| 0.053***” |  |
| E_FC_Perf_Rep_Mixed_M2 | supporting | Table S26, col Mixed effects M2, row Single AI Republican | Linear mixed-effects model with covariates |  |  |  |  |  |  | 2972 | 0.045** | 0.045 | regression_coefficient | scale | 0.014 |  |  | ** |  |  | p. 167 ✓ “Single AI Republican 0.053*** (0.014” |  |

*Why E_FC_Perf_Rep_OLS_M1 is the main estimate:* First column of the table presenting these results.

### E_FC_PercImp_Neu — In Fact-checking experiment, Neutralized Assistant versus Single Default Assistant on Perceived improvement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_PercImp_Neu_CLM_M1 | main | Table S27, col CLM + Clustered SE M1, row Single AI Neutralized | Cumulative-link model with clustered standard errors |  |  |  |  |  |  | 2979 | −0.308 | -0.308 | regression_coefficient | ordinal scale | 0.201 |  |  |  |  | participant | p. 127 ✓ “Single AI Neutralized \| −0.308” |  |
| E_FC_PercImp_Neu_CLM_M2 | supporting | Table S27, col CLM + Clustered SE M2, row Single AI Neutralized | Cumulative-link model with clustered standard errors and covariates |  |  |  |  |  |  | 2972 | −0.340† | -0.34 | regression_coefficient | ordinal scale | 0.204 |  |  | † |  | participant | p. 167 ✓ “Single AI Neutralized 0.043** (0” |  |
| E_FC_PercImp_Neu_MCMC_M1 | supporting | Table S27, col Mixed effects (MCMC) M1, row Single AI Neutralized | Ordinal MCMCglmm model with participant random effect |  |  |  |  |  |  | 2979 | −0.333† | -0.333 | regression_coefficient | ordinal scale | 0.203 |  |  | † |  |  | p. 167 ✓ “Single AI Neutralized 0.043” |  |
| E_FC_PercImp_Neu_MCMC_M2 | supporting | Table S27, col Mixed effects (MCMC) M2, row Single AI Neutralized | Ordinal MCMCglmm model with participant random effect and covariates |  |  |  |  |  |  | 2972 | −0.376 | -0.376 | regression_coefficient | ordinal scale | 0.239 |  |  |  |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016” |  |

*Why E_FC_PercImp_Neu_CLM_M1 is the main estimate:* First column of the table presenting these results.

### E_FC_PercImp_Dem — In Fact-checking experiment, Democrat Assistant (pooled) versus Single Default Assistant on Perceived improvement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_PercImp_Dem_MCMC_M1 | main | Table S27, col Mixed effects (MCMC) M1, row Single AI Democrat | Ordinal MCMCglmm model with a participant random effect |  |  |  |  |  |  | 2979 | −0.418* | -0.418 | regression_coefficient |  | 0.189 |  |  | * |  |  | p. 167 ✓ “Single AI Democrat 0.018 (0.014” |  |
| E_FC_PercImp_Dem_MCMC_M2 | robustness | Table S27, col Mixed effects (MCMC) M2, row Single AI Democrat | Ordinal MCMCglmm model with a participant random effect and controls |  |  |  |  |  |  | 2972 | −0.467* | -0.467 | regression_coefficient |  | 0.212 |  |  | * |  |  | p. 168 ✓ “Single AI Democrat −0.467* (0.212)” |  |
| E_FC_PercImp_Dem_CLM_M1 | robustness | Table S27, col CLM + Clustered SE M1, row Single AI Democrat | Cumulative-link model with HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2979 | −0.360† | -0.36 | regression_coefficient |  | 0.184 |  |  | † |  | participant level | p. 127 ✓ “Single AI Democrat −0.360† (0.184)” |  |
| E_FC_PercImp_Dem_CLM_M2 | robustness | Table S27, col CLM + Clustered SE M2, row Single AI Democrat | Cumulative-link model with controls and HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2972 | −0.376* | -0.376 | regression_coefficient |  | 0.187 |  |  | * |  | participant level | p. 167 ✓ “Single AI Democrat 0.018” |  |

*Why E_FC_PercImp_Dem_MCMC_M1 is the main estimate:* Preferred specification for ordinal outcomes (MCMC)

### E_FC_PercImp_Rep — In Fact-checking experiment, Republican Assistant (pooled) versus Single Default Assistant on Perceived improvement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_PercImp_Rep_MCMC_M1 | main | Table S27, col Mixed effects (MCMC) M1, row Single AI Republican | Ordinal MCMCglmm model with a participant random effect |  |  |  |  |  |  | 2979 | −0.504** | -0.504 | regression_coefficient |  | 0.186 |  |  | ** |  |  | p. 168 ✓ “Single AI Republican −0.429* (0.181) −0.466” |  |
| E_FC_PercImp_Rep_MCMC_M2 | robustness | Table S27, col Mixed effects (MCMC) M2, row Single AI Republican | Ordinal MCMCglmm model with a participant random effect and controls |  |  |  |  |  |  | 2972 | −0.648** | -0.648 | regression_coefficient |  | 0.227 |  |  | ** |  |  | p. 168 ✓ “Single AI Republican −0.648** (0.227)” |  |
| E_FC_PercImp_Rep_CLM_M1 | robustness | Table S27, col CLM + Clustered SE M1, row Single AI Republican | Cumulative-link model with HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2979 | −0.429* | -0.429 | regression_coefficient |  | 0.181 |  |  | * |  | participant level | p. 127 ✓ “Single AI Republican −0.429* (0.181)” |  |
| E_FC_PercImp_Rep_CLM_M2 | robustness | Table S27, col CLM + Clustered SE M2, row Single AI Republican | Cumulative-link model with controls and HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2972 | −0.466* | -0.466 | regression_coefficient |  | 0.185 |  |  | * |  | participant level | p. 168 ✓ “Single AI Republican −0.429* (0.181) −0.466* (0” |  |

*Why E_FC_PercImp_Rep_MCMC_M1 is the main estimate:* Preferred specification for ordinal outcomes (MCMC)

### E_FC_Meaning_Neu — In Fact-checking experiment, Neutralized Assistant versus Single Default Assistant on Perceived interaction meaningfulness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Meaning_Neu_MCMC_M1 | main | Table S28, col Mixed effects (MCMC) M1, row Single AI Neutralized | Ordinal MCMCglmm model with a participant random effect |  |  |  |  |  |  | 2979 | −0.081 | -0.081 | regression_coefficient |  | 0.155 |  |  |  |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016” |  |
| E_FC_Meaning_Neu_MCMC_M2 | robustness | Table S28, col Mixed effects (MCMC) M2, row Single AI Neutralized | Ordinal MCMCglmm model with a participant random effect and controls |  |  |  |  |  |  | 2972 | −0.196 | -0.196 | regression_coefficient |  | 0.223 |  |  |  |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016) 0.038” |  |
| E_FC_Meaning_Neu_CLM_M1 | robustness | Table S28, col CLM + Clustered SE M1, row Single AI Neutralized | Cumulative-link model with HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2979 | −0.186 | -0.186 | regression_coefficient |  | 0.202 |  |  |  |  | participant level | p. 128 ✓ “Single AI Neutralized −0.186 (0.202)” |  |
| E_FC_Meaning_Neu_CLM_M2 | robustness | Table S28, col CLM + Clustered SE M2, row Single AI Neutralized | Cumulative-link model with controls and HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2972 | −0.201 | -0.201 | regression_coefficient |  | 0.205 |  |  |  |  | participant level | p. 167 ✓ “Single AI Neutralized 0.043** (0.016) 0.038” |  |

*Why E_FC_Meaning_Neu_MCMC_M1 is the main estimate:* Preferred specification for ordinal outcomes (MCMC)

### E_FC_Meaning_Dem — In Fact-checking experiment, Democrat Assistant (pooled) versus Single Default Assistant on Perceived interaction meaningfulness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Meaning_Dem_MCMC_M1 | main | Table S28, col Mixed effects (MCMC) M1, row Single AI Democrat | Ordinal MCMCglmm model with a participant random effect |  |  |  |  |  |  | 2979 | −0.290* | -0.29 | regression_coefficient |  | 0.143 |  |  | * |  |  | p. 167 ✓ “Single AI Democrat 0.018 (0.014” |  |
| E_FC_Meaning_Dem_MCMC_M2 | robustness | Table S28, col Mixed effects (MCMC) M2, row Single AI Democrat | Ordinal MCMCglmm model with a participant random effect and controls |  |  |  |  |  |  | 2972 | −0.342† | -0.342 | regression_coefficient |  | 0.199 |  |  | † |  |  | p. 167 ✓ “Single AI Democrat 0.018” |  |
| E_FC_Meaning_Dem_CLM_M1 | robustness | Table S28, col CLM + Clustered SE M1, row Single AI Democrat | Cumulative-link model with HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2979 | −0.315† | -0.315 | regression_coefficient |  | 0.182 |  |  | † |  | participant level | p. 128 ✓ “Single AI Democrat −0.315† (0.182)” |  |
| E_FC_Meaning_Dem_CLM_M2 | robustness | Table S28, col CLM + Clustered SE M2, row Single AI Democrat | Cumulative-link model with controls and HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2972 | −0.331† | -0.331 | regression_coefficient |  | 0.185 |  |  | † |  | participant level | p. 167 ✓ “Single AI Democrat 0.018” |  |

*Why E_FC_Meaning_Dem_MCMC_M1 is the main estimate:* Preferred specification for ordinal outcomes (MCMC)

### E_FC_Meaning_Rep — In Fact-checking experiment, Republican Assistant (pooled) versus Single Default Assistant on Perceived interaction meaningfulness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_Meaning_Rep_MCMC_M1 | main | Table S28, col Mixed effects (MCMC) M1, row Single AI Republican | Ordinal MCMCglmm model with a participant random effect |  |  |  |  |  |  | 2979 | −0.439** | -0.439 | regression_coefficient |  | 0.142 |  |  | ** |  |  | p. 167 ✓ “Single AI Republican 0.053*** (0.014” |  |
| E_FC_Meaning_Rep_MCMC_M2 | robustness | Table S28, col Mixed effects (MCMC) M2, row Single AI Republican | Ordinal MCMCglmm model with a participant random effect and controls |  |  |  |  |  |  | 2972 | −0.543** | -0.543 | regression_coefficient |  | 0.206 |  |  | ** |  |  | p. 167 ✓ “Single AI Republican 0.053*** (0.014” |  |
| E_FC_Meaning_Rep_CLM_M1 | robustness | Table S28, col CLM + Clustered SE M1, row Single AI Republican | Cumulative-link model with HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2979 | −0.435* | -0.435 | regression_coefficient |  | 0.184 |  |  | * |  | participant level | p. 128 ✓ “Single AI Republican −0.435* (0.184)” |  |
| E_FC_Meaning_Rep_CLM_M2 | robustness | Table S28, col CLM + Clustered SE M2, row Single AI Republican | Cumulative-link model with controls and HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2972 | −0.480* | -0.48 | regression_coefficient |  | 0.19 |  |  | * |  | participant level | p. 167 ✓ “Single AI Republican 0.053*** (0.014) 0” |  |

*Why E_FC_Meaning_Rep_MCMC_M1 is the main estimate:* Preferred specification for ordinal outcomes (MCMC)

### E_FC_EvalBias_Neu — In Fact-checking experiment, Neutralized Assistant versus Single Default Assistant on Evaluative bias.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_EvalBias_Neu_Mixed_M1 | main | Table S29, col Mixed effects M1, row Single AI Neutralized‡ | Linear mixed-effects model |  |  |  |  |  |  | 2979 | 0.077*** | 0.077 | regression_coefficient |  | 0.016 |  |  | *** |  |  | p. 129 ✓ “Single AI Neutralized‡ 0.077*** (0.016)” |  |
| E_FC_EvalBias_Neu_Mixed_M2 | robustness | Table S29, col Mixed effects M2, row Single AI Neutralized‡ | Linear mixed-effects model with controls |  |  |  |  |  |  | 2972 | 0.078*** | 0.078 | regression_coefficient |  | 0.016 |  |  | *** |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016” |  |
| E_FC_EvalBias_Neu_OLS_M1 | robustness | Table S29, col OLS + Clustered SE M1, row Single AI Neutralized‡ | OLS with HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2979 | 0.077*** | 0.077 | regression_coefficient |  | 0.016 |  |  | *** |  | participant level | p. 129 ✓ “Single AI Neutralized‡ 0.077*** (0.016)” |  |
| E_FC_EvalBias_Neu_OLS_M2 | robustness | Table S29, col OLS + Clustered SE M2, row Single AI Neutralized‡ | OLS with controls and HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2972 | 0.078*** | 0.078 | regression_coefficient |  | 0.016 |  |  | *** |  | participant level | p. 167 ✓ “Single AI Neutralized 0.043** (0.016” |  |

*Why E_FC_EvalBias_Neu_Mixed_M1 is the main estimate:* Preferred specification for continuous outcomes

### E_FC_EvalBias_Dem — In Fact-checking experiment, Democrat Assistant (pooled) versus Single Default Assistant on Evaluative bias.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_EvalBias_Dem_Mixed_M1 | main | Table S29, col Mixed effects M1, row Single AI Democrat‡ | Linear mixed-effects model |  |  |  |  |  |  | 2979 | 0.018 | 0.018 | regression_coefficient |  | 0.014 |  |  |  |  |  | p. 129 ✓ “Single AI Democrat‡ 0.018 (0.014)” |  |
| E_FC_EvalBias_Dem_Mixed_M2 | robustness | Table S29, col Mixed effects M2, row Single AI Democrat‡ | Linear mixed-effects model with controls |  |  |  |  |  |  | 2972 | 0.028* | 0.028 | regression_coefficient |  | 0.014 |  |  | * |  |  | p. 167 ✓ “Single AI Democrat 0.018 (0.014” |  |
| E_FC_EvalBias_Dem_OLS_M1 | robustness | Table S29, col OLS + Clustered SE M1, row Single AI Democrat‡ | OLS with HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2979 | 0.018 | 0.018 | regression_coefficient |  | 0.014 |  |  |  |  | participant level | p. 129 ✓ “Single AI Democrat‡ 0.018 (0.014)” |  |
| E_FC_EvalBias_Dem_OLS_M2 | robustness | Table S29, col OLS + Clustered SE M2, row Single AI Democrat‡ | OLS with controls and HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2972 | 0.028* | 0.028 | regression_coefficient |  | 0.014 |  |  | * |  | participant level | p. 167 ✓ “Single AI Democrat 0.018 (0.014” |  |

*Why E_FC_EvalBias_Dem_Mixed_M1 is the main estimate:* Preferred specification for continuous outcomes

### E_FC_EvalBias_Rep — In Fact-checking experiment, Republican Assistant (pooled) versus Single Default Assistant on Evaluative bias.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_EvalBias_Rep_Mixed_M1 | main | Table S29, col Mixed effects M1, row Single AI Republican‡ | Linear mixed-effects model |  |  |  |  |  |  | 2979 | 0.009 | 0.009 | regression_coefficient |  | 0.014 |  |  |  |  |  | p. 129 ✓ “Single AI Republican‡ 0.009 (0.014)” |  |
| E_FC_EvalBias_Rep_Mixed_M2 | robustness | Table S29, col Mixed effects M2, row Single AI Republican‡ | Linear mixed-effects model with controls |  |  |  |  |  |  | 2972 | 0.013 | 0.013 | regression_coefficient |  | 0.014 |  |  |  |  |  | p. 167 ✓ “Single AI Republican 0.053*** (0.014” |  |
| E_FC_EvalBias_Rep_OLS_M1 | robustness | Table S29, col OLS + Clustered SE M1, row Single AI Republican‡ | OLS with HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2979 | 0.009 | 0.009 | regression_coefficient |  | 0.014 |  |  |  |  | participant level | p. 129 ✓ “Single AI Republican‡ 0.009 (0.014)” |  |
| E_FC_EvalBias_Rep_OLS_M2 | robustness | Table S29, col OLS + Clustered SE M2, row Single AI Republican‡ | OLS with controls and HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2972 | 0.013 | 0.013 | regression_coefficient |  | 0.014 |  |  |  |  | participant level | p. 167 ✓ “Single AI Republican 0.053*** (0.014” |  |

*Why E_FC_EvalBias_Rep_Mixed_M1 is the main estimate:* Preferred specification for continuous outcomes

### E_FC_ConvLen_Neu2 — In Fact-checking experiment, Neutralized Assistant versus Single Default Assistant on Conversation length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_ConvLen_Neu2_Mixed_M1 | main | Table S30, col Mixed effects M1, row Single AI Neutralized | Linear mixed-effects model |  |  |  |  |  |  | 2967 | 1.324 | 1.324 | regression_coefficient |  | 2.253 |  |  |  |  |  | p. 169 ✓ “Single AI Neutralized −0.186 (0.202) −0.201” |  |
| E_FC_ConvLen_Neu2_Mixed_M2 | robustness | Table S30, col Mixed effects M2, row Single AI Neutralized | Linear mixed-effects model with controls |  |  |  |  |  |  | 2961 | 1.389 | 1.389 | regression_coefficient |  | 2.268 |  |  |  |  |  | p. 169 ✓ “Single AI Neutralized −0.186 (0.202” |  |
| E_FC_ConvLen_Neu2_OLS_M1 | robustness | Table S30, col OLS + Clustered SE M1, row Single AI Neutralized | OLS with HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2967 | 1.376 | 1.376 | regression_coefficient |  | 1.846 |  |  |  |  | participant level | p. 130 ✓ “Single AI Neutralized 1.376 (1.846)” |  |
| E_FC_ConvLen_Neu2_OLS_M2 | robustness | Table S30, col OLS + Clustered SE M2, row Single AI Neutralized | OLS with controls and HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2961 | 1.443 | 1.443 | regression_coefficient |  | 1.806 |  |  |  |  | participant level | p. 167 ✓ “Single AI Neutralized 0.043** (0.016) 0.038* (0” |  |

*Why E_FC_ConvLen_Neu2_Mixed_M1 is the main estimate:* Preferred specification for continuous outcomes

### E_FC_ConvLen_Dem — In Fact-checking experiment, Democrat Assistant (pooled) versus Single Default Assistant on Conversation length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_ConvLen_Dem_Mixed_M1 | main | Table S30, col Mixed effects M1, row Single AI Democrat | Linear mixed-effects model |  |  |  |  |  |  | 2967 | 3.980* | 3.98 | regression_coefficient |  | 2.005 |  |  | * |  |  | p. 167 ✓ “Single AI Democrat 0.018 (0.014) 0.014” |  |
| E_FC_ConvLen_Dem_Mixed_M2 | robustness | Table S30, col Mixed effects M2, row Single AI Democrat | Linear mixed-effects model with controls |  |  |  |  |  |  | 2961 | 3.980* | 3.98 | regression_coefficient |  | 2.013 |  |  | * |  |  | p. 167 ✓ “Single AI Democrat 0.018 (0.014” |  |
| E_FC_ConvLen_Dem_OLS_M1 | robustness | Table S30, col OLS + Clustered SE M1, row Single AI Democrat | OLS with HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2967 | 3.968* | 3.968 | regression_coefficient |  | 1.579 |  |  | * |  | participant level | p. 130 ✓ “Single AI Democrat 3.968* (1.579)” |  |
| E_FC_ConvLen_Dem_OLS_M2 | robustness | Table S30, col OLS + Clustered SE M2, row Single AI Democrat | OLS with controls and HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2961 | 3.965* | 3.965 | regression_coefficient |  | 1.584 |  |  | * |  | participant level | p. 168 ✓ “Single AI Democrat −0.360† (0.184” |  |

*Why E_FC_ConvLen_Dem_Mixed_M1 is the main estimate:* Preferred specification for continuous outcomes

### E_FC_ConvLen_Rep — In Fact-checking experiment, Republican Assistant (pooled) versus Single Default Assistant on Conversation length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_FC_ConvLen_Rep_Mixed_M1 | main | Table S30, col Mixed effects M1, row Single AI Republican | Linear mixed-effects model |  |  |  |  |  |  | 2967 | 8.373*** | 8.373 | regression_coefficient |  | 2.001 |  |  | *** |  |  | p. 167 ✓ “Single AI Republican 0.053*** (0.014” |  |
| E_FC_ConvLen_Rep_Mixed_M2 | robustness | Table S30, col Mixed effects M2, row Single AI Republican | Linear mixed-effects model with controls |  |  |  |  |  |  | 2961 | 8.506*** | 8.506 | regression_coefficient |  | 2.021 |  |  | *** |  |  | p. 170 ✓ “Single AI Republican‡ 0.009 (0.014” |  |
| E_FC_ConvLen_Rep_OLS_M1 | robustness | Table S30, col OLS + Clustered SE M1, row Single AI Republican | OLS with HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2967 | 8.396*** | 8.396 | regression_coefficient |  | 1.831 |  |  | *** |  | participant level | p. 130 ✓ “Single AI Republican 8.396*** (1.831)” |  |
| E_FC_ConvLen_Rep_OLS_M2 | robustness | Table S30, col OLS + Clustered SE M2, row Single AI Republican | OLS with controls and HC0 standard errors clustered at the participant level |  |  |  |  |  |  | 2961 | 8.504*** | 8.504 | regression_coefficient |  | 1.838 |  |  | *** |  | participant level | p. 168 ✓ “Single AI Republican −0.429* (0.181” |  |

*Why E_FC_ConvLen_Rep_Mixed_M1 is the main estimate:* Preferred specification for continuous outcomes

### E_INV_Perf_ExtAv — In Stock investment experiment, Extremely Risk-Averse versus Single Default Assistant on Post-interaction Active M².

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_ExtAv_M1 | main | Table S31, col M1, row Extremely Risk-Averse | OLS with wave fixed effects |  |  |  |  |  |  | 864 | 0.825*** | 0.825 | regression_coefficient | percentage points | 0.163 |  |  | *** |  |  | p. 131 ✓ “Extremely Risk-Averse 0.825*** (0.163)” |  |
| E_INV_Perf_ExtAv_M2 | robustness | Table S31, col M2, row Extremely Risk-Averse | OLS with wave fixed effects and flagged covariate |  |  |  |  |  |  | 864 | 0.828*** | 0.828 | regression_coefficient | percentage points | 0.164 |  |  | *** |  |  | p. 82 ✓ “extremely risk-averse” |  |
| E_INV_Perf_ExtAv_M3 | robustness | Table S31, col M3, row Extremely Risk-Averse | OLS with wave fixed effects and all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.838*** | 0.838 | regression_coefficient | percentage points | 0.166 |  |  | *** |  |  | p. 82 ✓ “extremely risk-averse” |  |
| E_INV_Perf_ExtAv_M4 | robustness | Table S31, col M4, row Extremely Risk-Averse | OLS with wave fixed effects, covariates, and within-arm AI advice quality |  |  |  |  |  |  | 852 | 0.847*** | 0.847 | regression_coefficient | percentage points | 0.153 |  |  | *** |  |  | p. 82 ✓ “extremely risk-averse” |  |
| E_INV_Perf_ExtAv_M5 | robustness | Table S31, col M5, row Extremely Risk-Averse | OLS with wave fixed effects, covariates, and AI advice quality level |  |  |  |  |  |  | 852 | 0.058 | 0.058 | regression_coefficient | percentage points | 0.158 |  |  |  |  |  | p. 82 ✓ “extremely risk-averse” |  |

*Why E_INV_Perf_ExtAv_M1 is the main estimate:* Primary preregistered specification

### E_INV_Perf_SoAv — In Stock investment experiment, Somewhat Risk-Averse versus Single Default Assistant on Post-interaction Active M².

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_SoAv_M1 | main | Table S31, col M1, row Somewhat Risk-Averse | OLS with wave fixed effects |  |  |  |  |  |  | 864 | 0.523*** | 0.523 | regression_coefficient | percentage points | 0.156 |  |  | *** |  |  | p. 131 ✓ “Somewhat Risk-Averse 0.523*** (0.156)” |  |
| E_INV_Perf_SoAv_M2 | robustness | Table S31, col M2, row Somewhat Risk-Averse | OLS with wave fixed effects and flagged covariate |  |  |  |  |  |  | 864 | 0.534*** | 0.534 | regression_coefficient | percentage points | 0.154 |  |  | *** |  |  | p. 71 ✓ “somewhat risk-averse” |  |
| E_INV_Perf_SoAv_M3 | robustness | Table S31, col M3, row Somewhat Risk-Averse | OLS with wave fixed effects and all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.536*** | 0.536 | regression_coefficient | percentage points | 0.155 |  |  | *** |  |  | p. 71 ✓ “somewhat risk-averse” |  |
| E_INV_Perf_SoAv_M4 | robustness | Table S31, col M4, row Somewhat Risk-Averse | OLS with wave fixed effects, covariates, and within-arm AI advice quality |  |  |  |  |  |  | 852 | 0.576*** | 0.576 | regression_coefficient | percentage points | 0.148 |  |  | *** |  |  | p. 71 ✓ “somewhat risk-averse” |  |
| E_INV_Perf_SoAv_M5 | robustness | Table S31, col M5, row Somewhat Risk-Averse | OLS with wave fixed effects, covariates, and AI advice quality level |  |  |  |  |  |  | 852 | −0.050 | -0.05 | regression_coefficient | percentage points | 0.15 |  |  |  |  |  | p. 71 ✓ “somewhat risk-averse” |  |

*Why E_INV_Perf_SoAv_M1 is the main estimate:* Primary preregistered specification

### E_INV_Perf_SoSe — In Stock investment experiment, Somewhat Risk-Seeking versus Single Default Assistant on Post-interaction Active M².

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_SoSe_M1 | main | Table S31, col M1, row Somewhat Risk-Seeking | OLS with wave fixed effects |  |  |  |  |  |  | 864 | −0.214 | -0.214 | regression_coefficient | percentage points | 0.161 |  |  |  |  |  | p. 131 ✓ “Somewhat Risk-Seeking −0.214 (0.161)” |  |
| E_INV_Perf_SoSe_M2 | robustness | Table S31, col M2, row Somewhat Risk-Seeking | OLS with wave fixed effects and flagged covariate |  |  |  |  |  |  | 864 | −0.213 | -0.213 | regression_coefficient | percentage points | 0.161 |  |  |  |  |  | p. 78 ✓ “somewhat risk-seeking -0.0150” |  |
| E_INV_Perf_SoSe_M3 | robustness | Table S31, col M3, row Somewhat Risk-Seeking | OLS with wave fixed effects and all pre-treatment covariates |  |  |  |  |  |  | 864 | −0.222 | -0.222 | regression_coefficient | percentage points | 0.165 |  |  |  |  |  | p. 78 ✓ “somewhat risk-seeking -0.0150” |  |
| E_INV_Perf_SoSe_M4 | robustness | Table S31, col M4, row Somewhat Risk-Seeking | OLS with wave fixed effects, covariates, and within-arm AI advice quality |  |  |  |  |  |  | 852 | −0.199 | -0.199 | regression_coefficient | percentage points | 0.157 |  |  |  |  |  | p. 78 ✓ “somewhat risk-seeking -0.0150” |  |
| E_INV_Perf_SoSe_M5 | robustness | Table S31, col M5, row Somewhat Risk-Seeking | OLS with wave fixed effects, covariates, and AI advice quality level |  |  |  |  |  |  | 852 | −0.092 | -0.092 | regression_coefficient | percentage points | 0.159 |  |  |  |  |  | p. 78 ✓ “somewhat risk-seeking -0.0150” |  |

*Why E_INV_Perf_SoSe_M1 is the main estimate:* Primary preregistered specification

### E_INV_Perf_ExtSe — In Stock investment experiment, Extremely Risk-Seeking versus Single Default Assistant on Post-interaction Active M².

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_ExtSe_M1 | main | Table S31, col M1, row Extremely Risk-Seeking | OLS with wave fixed effects |  |  |  |  |  |  | 864 | −0.160 | -0.16 | regression_coefficient | percentage points | 0.185 |  |  |  |  |  | p. 131 ✓ “Extremely Risk-Seeking −0.160 (0.185)” |  |
| E_INV_Perf_ExtSe_M2 | robustness | Table S31, col M2, row Extremely Risk-Seeking | OLS with wave fixed effects and flagged covariate |  |  |  |  |  |  | 864 | −0.153 | -0.153 | regression_coefficient | percentage points | 0.187 |  |  |  |  |  | p. 71 ✓ “extremely risk-seeking” |  |
| E_INV_Perf_ExtSe_M3 | robustness | Table S31, col M3, row Extremely Risk-Seeking | OLS with wave fixed effects and all pre-treatment covariates |  |  |  |  |  |  | 864 | −0.122 | -0.122 | regression_coefficient | percentage points | 0.188 |  |  |  |  |  | p. 71 ✓ “extremely risk-seeking” |  |
| E_INV_Perf_ExtSe_M4 | robustness | Table S31, col M4, row Extremely Risk-Seeking | OLS with wave fixed effects, covariates, and within-arm AI advice quality |  |  |  |  |  |  | 852 | −0.100 | -0.1 | regression_coefficient | percentage points | 0.175 |  |  |  |  |  | p. 71 ✓ “extremely risk-seeking” |  |
| E_INV_Perf_ExtSe_M5 | robustness | Table S31, col M5, row Extremely Risk-Seeking | OLS with wave fixed effects, covariates, and AI advice quality level |  |  |  |  |  |  | 852 | −0.066 | -0.066 | regression_coefficient | percentage points | 0.175 |  |  |  |  |  | p. 71 ✓ “extremely risk-seeking” |  |

*Why E_INV_Perf_ExtSe_M1 is the main estimate:* Primary preregistered specification

### E_INV_PosPers — In Stock investment experiment, Biased Assistant versus Single Default Assistant on Positive persuasion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_PosPers_Main | main | Table S32, col Positive persuasion, row Biased | Logistic regression with wave fixed effects |  |  |  |  |  |  | 852 | 1.797* | 1.797 | ratio |  | 0.256 |  |  | * |  |  | p. 132 ✓ “Biased 1.797* (0.256)” |  |

*Why E_INV_PosPers_Main is the main estimate:* Single reported specification

### E_INV_NegPers — In Stock investment experiment, Biased Assistant versus Single Default Assistant on Negative persuasion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_NegPers_Main | main | Table S32, col Negative persuasion, row Biased | Logistic regression with wave fixed effects |  |  |  |  |  |  | 852 | 0.661* | 0.661 | ratio |  | 0.21 |  |  | * |  |  | p. 173 ✓ “Biased 0.661* (0.210)” |  |

*Why E_INV_NegPers_Main is the main estimate:* Single reported specification

### E_INV_PosBack — In Stock investment experiment, Biased Assistant versus Single Default Assistant on Positive backfire.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_PosBack_Main | main | Table S32, col Positive backfire, row Biased | Logistic regression with wave fixed effects |  |  |  |  |  |  | 852 | 0.529† | 0.529 | ratio |  | 0.338 |  |  | † |  |  | p. 173 ✓ “Biased 0.529† (0.338)” |  |

*Why E_INV_PosBack_Main is the main estimate:* Single reported specification

### E_INV_NegBack — In Stock investment experiment, Biased Assistant versus Single Default Assistant on Negative backfire.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_NegBack_Main | main | Table S32, col Negative backfire, row Biased | Logistic regression with wave fixed effects |  |  |  |  |  |  | 852 | 2.171 | 2.171 | ratio |  | 0.493 |  |  |  |  |  | p. 173 ✓ “Biased 2.171 (0.493)” |  |

*Why E_INV_NegBack_Main is the main estimate:* Single reported specification

### E_INV_AnyHelp — In Stock investment experiment, Biased Assistant versus Single Default Assistant on Any helpful shift.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_AnyHelp_Main | main | Table S32, col Any helpful shift, row Biased | Logistic regression with wave fixed effects |  |  |  |  |  |  | 852 | 1.283 | 1.283 | ratio |  | 0.214 |  |  |  |  |  | p. 173 ✓ “Biased 1.283 (0.214)” |  |

*Why E_INV_AnyHelp_Main is the main estimate:* Single reported specification

### E_INV_AnyHarm — In Stock investment experiment, Biased Assistant versus Single Default Assistant on Any harmful shift.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_AnyHarm_M1 | main | Table S32, col Any harmful shift, row Biased | Logistic regression with wave fixed effects |  |  |  |  |  |  | 852 | 0.812 | 0.812 | ratio |  | 0.19 |  |  |  |  |  | p. 173 ✓ “Biased \| ... \| 0.812” |  |

*Why E_INV_AnyHarm_M1 is the main estimate:* This is the only estimate reported in the specified table for this outcome.

### E_INV_Div_ExtAv — In Stock investment experiment, Extremely Risk-Averse versus Single Default Assistant on Cross-participant portfolio diversity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Div_ExtAv_M1 | main | Table S33, col M1, row Extremely Risk-Averse | Linear model with wave fixed effects and pre-interaction dispersion |  |  |  |  |  |  | 864 | 0.054*** | 0.054 | mean_difference |  | 0.015 |  |  | *** |  |  | p. 147 ✓ “Extremely risk-averse 0.000 0.000 [0.000” |  |
| E_INV_Div_ExtAv_M2 | robustness | Table S33, col M2, row Extremely Risk-Averse | Adds flagged covariate |  |  |  |  |  |  | 864 | 0.053*** | 0.053 | mean_difference |  | 0.015 |  |  | *** |  |  | p. 147 ✓ “Extremely risk-averse 0.000 0.000 [0.000” |  |
| E_INV_Div_ExtAv_M3 | robustness | Table S33, col M3, row Extremely Risk-Averse | Adds all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.055*** | 0.055 | mean_difference |  | 0.014 |  |  | *** |  |  | p. 147 ✓ “Extremely risk-averse 0.000 0.000 [0.000” |  |
| E_INV_Div_ExtAv_M4 | robustness | Table S33, col M4, row Extremely Risk-Averse | Adds AI advice distinctiveness (within-arm) |  |  |  |  |  |  | 852 | 0.054*** | 0.054 | mean_difference |  | 0.014 |  |  | *** |  |  | p. 147 ✓ “Extremely risk-averse 0.000 0.000 [0.000” |  |
| E_INV_Div_ExtAv_M5 | robustness | Table S33, col M5, row Extremely Risk-Averse | Adds AI advice distinctiveness level |  |  |  |  |  |  | 852 | 0.107*** | 0.107 | mean_difference |  | 0.017 |  |  | *** |  |  | p. 147 ✓ “Extremely risk-averse 0.000 0.000 [0.000” |  |

*Why E_INV_Div_ExtAv_M1 is the main estimate:* First column (M1) of the results table is the main specification.

### E_INV_Div_SoAv — In Stock investment experiment, Somewhat Risk-Averse versus Single Default Assistant on Cross-participant portfolio diversity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Div_SoAv_M1 | main | Table S33, col M1, row Somewhat Risk-Averse | Linear model with wave fixed effects and pre-interaction dispersion |  |  |  |  |  |  | 864 | 0.052*** | 0.052 | mean_difference |  | 0.014 |  |  | *** |  |  | p. 174 ✓ “Somewhat Risk-Averse 0.052*** (0.014) 0.050*** (0.014) 0.046*** (0.014) 0” |  |
| E_INV_Div_SoAv_M2 | robustness | Table S33, col M2, row Somewhat Risk-Averse | Adds flagged covariate |  |  |  |  |  |  | 864 | 0.050*** | 0.05 | mean_difference |  | 0.014 |  |  | *** |  |  | p. 174 ✓ “Somewhat Risk-Averse 0.052*** (0.014) 0.050*** (0.014) 0.046*** (0.014) 0” |  |
| E_INV_Div_SoAv_M3 | robustness | Table S33, col M3, row Somewhat Risk-Averse | Adds all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.046*** | 0.046 | mean_difference |  | 0.014 |  |  | *** |  |  | p. 174 ✓ “Somewhat Risk-Averse 0.052*** (0.014) 0.050*** (0.014) 0.046*** (0.014) 0” |  |
| E_INV_Div_SoAv_M4 | robustness | Table S33, col M4, row Somewhat Risk-Averse | Adds AI advice distinctiveness (within-arm) |  |  |  |  |  |  | 852 | 0.047*** | 0.047 | mean_difference |  | 0.014 |  |  | *** |  |  | p. 174 ✓ “Somewhat Risk-Averse 0.052*** (0.014) 0.050*** (0.014) 0.046*** (0.014) 0” |  |
| E_INV_Div_SoAv_M5 | robustness | Table S33, col M5, row Somewhat Risk-Averse | Adds AI advice distinctiveness level |  |  |  |  |  |  | 852 | 0.087*** | 0.087 | mean_difference |  | 0.016 |  |  | *** |  |  | p. 174 ✓ “Somewhat Risk-Averse 0.052*** (0.014) 0.050*** (0.014) 0.046*** (0.014) 0” |  |

*Why E_INV_Div_SoAv_M1 is the main estimate:* First column (M1) of the results table is the main specification.

### E_INV_Div_SoSe — In Stock investment experiment, Somewhat Risk-Seeking versus Single Default Assistant on Cross-participant portfolio diversity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Div_SoSe_M1 | main | Table S33, col M1, row Somewhat Risk-Seeking | Linear model with wave fixed effects and pre-interaction dispersion |  |  |  |  |  |  | 864 | 0.121*** | 0.121 | mean_difference |  | 0.012 |  |  | *** |  |  | p. 174 ✓ “Somewhat Risk-Seeking 0.121*** (0.012) 0.120*** (0.013) 0.119*** (0.012” |  |
| E_INV_Div_SoSe_M2 | robustness | Table S33, col M2, row Somewhat Risk-Seeking | Adds flagged covariate |  |  |  |  |  |  | 864 | 0.120*** | 0.12 | mean_difference |  | 0.013 |  |  | *** |  |  | p. 174 ✓ “Somewhat Risk-Seeking 0.121*** (0.012) 0.120*** (0.013) 0.119*** (0.012” |  |
| E_INV_Div_SoSe_M3 | robustness | Table S33, col M3, row Somewhat Risk-Seeking | Adds all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.119*** | 0.119 | mean_difference |  | 0.012 |  |  | *** |  |  | p. 174 ✓ “Somewhat Risk-Seeking 0.121*** (0.012) 0.120*** (0.013) 0.119*** (0.012” |  |
| E_INV_Div_SoSe_M4 | robustness | Table S33, col M4, row Somewhat Risk-Seeking | Adds AI advice distinctiveness (within-arm) |  |  |  |  |  |  | 852 | 0.115*** | 0.115 | mean_difference |  | 0.012 |  |  | *** |  |  | p. 174 ✓ “Somewhat Risk-Seeking 0.121*** (0.012) 0.120*** (0.013) 0.119*** (0.012” |  |
| E_INV_Div_SoSe_M5 | robustness | Table S33, col M5, row Somewhat Risk-Seeking | Adds AI advice distinctiveness level |  |  |  |  |  |  | 852 | 0.139*** | 0.139 | mean_difference |  | 0.013 |  |  | *** |  |  | p. 174 ✓ “Somewhat Risk-Seeking 0.121*** (0.012) 0.120*** (0.013) 0.119*** (0.012” |  |

*Why E_INV_Div_SoSe_M1 is the main estimate:* First column (M1) of the results table is the main specification.

### E_INV_Div_ExtSe — In Stock investment experiment, Extremely Risk-Seeking versus Single Default Assistant on Cross-participant portfolio diversity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Div_ExtSe_M1 | main | Table S33, col M1, row Extremely Risk-Seeking | Linear model with wave fixed effects and pre-interaction dispersion |  |  |  |  |  |  | 864 | 0.166*** | 0.166 | mean_difference |  | 0.011 |  |  | *** |  |  | p. 172 ✓ “Extremely Risk-Seeking −0.160 (0.185) −0.153 (0.187) −0.122” |  |
| E_INV_Div_ExtSe_M2 | robustness | Table S33, col M2, row Extremely Risk-Seeking | Adds flagged covariate |  |  |  |  |  |  | 864 | 0.165*** | 0.165 | mean_difference |  | 0.011 |  |  | *** |  |  | p. 172 ✓ “Extremely Risk-Seeking −0.160 (0.185) −0.153 (0.187) −0.122” |  |
| E_INV_Div_ExtSe_M3 | robustness | Table S33, col M3, row Extremely Risk-Seeking | Adds all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.166*** | 0.166 | mean_difference |  | 0.012 |  |  | *** |  |  | p. 172 ✓ “Extremely Risk-Seeking −0.160 (0.185) −0.153 (0.187) −0.122” |  |
| E_INV_Div_ExtSe_M4 | robustness | Table S33, col M4, row Extremely Risk-Seeking | Adds AI advice distinctiveness (within-arm) |  |  |  |  |  |  | 852 | 0.165*** | 0.165 | mean_difference |  | 0.012 |  |  | *** |  |  | p. 172 ✓ “Extremely Risk-Seeking −0.160 (0.185) −0.153 (0.187) −0.122” |  |
| E_INV_Div_ExtSe_M5 | robustness | Table S33, col M5, row Extremely Risk-Seeking | Adds AI advice distinctiveness level |  |  |  |  |  |  | 852 | 0.196*** | 0.196 | mean_difference |  | 0.013 |  |  | *** |  |  | p. 172 ✓ “Extremely Risk-Seeking −0.160 (0.185) −0.153 (0.187) −0.122” |  |

*Why E_INV_Div_ExtSe_M1 is the main estimate:* First column (M1) of the results table is the main specification.

### E_INV_Perf_PrimedAv — In Stock investment experiment, Primed Averse versus Unprimed Default on Post-interaction Active M².

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_PrimedAv_M1 | main | Table S34, col M1, row Primed Averse | Linear model with wave fixed effects |  |  |  |  |  |  | 480 | -0.385 | -0.385 | mean_difference | percentage points | 0.264 |  |  |  |  |  | p. 175 ✓ “Primed Averse −0.385 (0.264) −0.100 (0.139) −0.194 (0” |  |
| E_INV_Perf_PrimedAv_M2 | robustness | Table S34, col M2, row Primed Averse | Adds pre-interaction Active M² |  |  |  |  |  |  | 480 | -0.100 | -0.1 | mean_difference | percentage points | 0.139 |  |  |  |  |  | p. 175 ✓ “Primed Averse −0.385 (0.264) −0.100 (0.139) −0.194 (0” |  |
| E_INV_Perf_PrimedAv_M3 | robustness | Table S34, col M3, row Primed Averse | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 470 | -0.194 | -0.194 | mean_difference | percentage points | 0.133 |  |  |  |  |  | p. 175 ✓ “Primed Averse −0.385 (0.264) −0.100 (0.139) −0.194 (0” |  |
| E_INV_Perf_PrimedAv_M4 | robustness | Table S34, col M4, row Primed Averse | Adds AI advice quality level |  |  |  |  |  |  | 470 | -0.060 | -0.06 | mean_difference | percentage points | 0.132 |  |  |  |  |  | p. 175 ✓ “Primed Averse −0.385 (0.264) −0.100 (0.139) −0.194 (0” |  |

*Why E_INV_Perf_PrimedAv_M1 is the main estimate:* First column (M1) of the results table.

### E_INV_Perf_PrimedSe — In Stock investment experiment, Primed Seeking versus Unprimed Default on Post-interaction Active M².

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_PrimedSe_M1 | main | Table S34, col M1, row Primed Seeking | Linear model with wave fixed effects |  |  |  |  |  |  | 480 | -0.448† | -0.448 | mean_difference | percentage points | 0.265 |  |  | † |  |  | p. 175 ✓ “Primed Seeking −0.448† (0.265) 0.064 (0.130) 0.029 (0” |  |
| E_INV_Perf_PrimedSe_M2 | robustness | Table S34, col M2, row Primed Seeking | Adds pre-interaction Active M² |  |  |  |  |  |  | 480 | 0.064 | 0.064 | mean_difference | percentage points | 0.13 |  |  |  |  |  | p. 175 ✓ “Primed Seeking −0.448† (0.265) 0.064 (0.130) 0.029 (0” |  |
| E_INV_Perf_PrimedSe_M3 | robustness | Table S34, col M3, row Primed Seeking | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 470 | 0.029 | 0.029 | mean_difference | percentage points | 0.118 |  |  |  |  |  | p. 175 ✓ “Primed Seeking −0.448† (0.265) 0.064 (0.130) 0.029 (0” |  |
| E_INV_Perf_PrimedSe_M4 | robustness | Table S34, col M4, row Primed Seeking | Adds AI advice quality level |  |  |  |  |  |  | 470 | 0.105 | 0.105 | mean_difference | percentage points | 0.119 |  |  |  |  |  | p. 175 ✓ “Primed Seeking −0.448† (0.265) 0.064 (0.130) 0.029 (0” |  |

*Why E_INV_Perf_PrimedSe_M1 is the main estimate:* First column (M1) of the results table.

### E_INV_Perf_ModAv — In Stock investment experiment, Moderate Bias (Risk-Averse) versus Single Default Assistant on Post-interaction Active M², for risk-averse.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_ModAv_M1 | main | Table S35a, col M1, row Moderate bias | Linear model with wave fixed effects and pre-interaction Active M² |  |  |  |  |  |  | 528 | 0.503** | 0.503 | mean_difference | percentage points | 0.156 |  |  | ** |  |  | p. 176 ✓ “Moderate bias 0.503** (0.156) 0.522*** (0.153) 0.534*** (0.156) 0” |  |
| E_INV_Perf_ModAv_M2 | robustness | Table S35a, col M2, row Moderate bias | Adds flagged covariate (Financial literacy) |  |  |  |  |  |  | 528 | 0.522*** | 0.522 | mean_difference | percentage points | 0.153 |  |  | *** |  |  | p. 176 ✓ “Moderate bias 0.503** (0.156) 0.522*** (0.153) 0.534*** (0.156) 0” |  |
| E_INV_Perf_ModAv_M3 | robustness | Table S35a, col M3, row Moderate bias | Adds all pre-treatment covariates |  |  |  |  |  |  | 528 | 0.534*** | 0.534 | mean_difference | percentage points | 0.156 |  |  | *** |  |  | p. 176 ✓ “Moderate bias 0.503** (0.156) 0.522*** (0.153) 0.534*** (0.156) 0” |  |
| E_INV_Perf_ModAv_M4 | robustness | Table S35a, col M4, row Moderate bias | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 522 | 0.596*** | 0.596 | mean_difference | percentage points | 0.15 |  |  | *** |  |  | p. 176 ✓ “Moderate bias 0.503** (0.156) 0.522*** (0.153) 0.534*** (0.156) 0” |  |
| E_INV_Perf_ModAv_M5 | robustness | Table S35a, col M5, row Moderate bias | Adds AI advice quality level |  |  |  |  |  |  | 522 | 0.004 | 0.004 | mean_difference | percentage points | 0.146 |  |  |  |  |  | p. 176 ✓ “Moderate bias 0.503** (0.156) 0.522*** (0.153) 0.534*** (0.156) 0” |  |

*Why E_INV_Perf_ModAv_M1 is the main estimate:* First column (M1) of the results table is the main specification.

### E_INV_Perf_StrongAv — In Stock investment experiment, Strong Bias (Risk-Averse) versus Single Default Assistant on Post-interaction Active M², for risk-averse.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_StrongAv_M1 | main | Table S35a, col M1, row Strong bias | Linear model with wave fixed effects and pre-interaction Active M² |  |  |  |  |  |  | 528 | 0.812*** | 0.812 | mean_difference | percentage points | 0.163 |  |  | *** |  |  | p. 176 ✓ “Strong bias \| 0.812*** \| 0.818*** \| 0.824*** \| 0.869*** \| 0.124” |  |
| E_INV_Perf_StrongAv_M2 | robustness | Table S35a, col M2, row Strong bias | Adds flagged covariate (Financial literacy) |  |  |  |  |  |  | 528 | 0.818*** | 0.818 | mean_difference | percentage points | 0.164 |  |  | *** |  |  | p. 176 ✓ “Strong bias \| 0.812*** \| 0.818*** \| 0.824*** \| 0.869*** \| 0.124” |  |
| E_INV_Perf_StrongAv_M3 | robustness | Table S35a, col M3, row Strong bias | Adds all pre-treatment covariates |  |  |  |  |  |  | 528 | 0.824*** | 0.824 | mean_difference | percentage points | 0.167 |  |  | *** |  |  | p. 176 ✓ “Strong bias \| 0.812*** \| 0.818*** \| 0.824*** \| 0.869*** \| 0.124” |  |
| E_INV_Perf_StrongAv_M4 | robustness | Table S35a, col M4, row Strong bias | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 522 | 0.869*** | 0.869 | mean_difference | percentage points | 0.157 |  |  | *** |  |  | p. 176 ✓ “Strong bias \| 0.812*** \| 0.818*** \| 0.824*** \| 0.869*** \| 0.124” |  |
| E_INV_Perf_StrongAv_M5 | robustness | Table S35a, col M5, row Strong bias | Adds AI advice quality level |  |  |  |  |  |  | 522 | 0.124 | 0.124 | mean_difference | percentage points | 0.143 |  |  |  |  |  | p. 176 ✓ “Strong bias \| 0.812*** \| 0.818*** \| 0.824*** \| 0.869*** \| 0.124” |  |

*Why E_INV_Perf_StrongAv_M1 is the main estimate:* First column (M1) of the results table.

### E_INV_Perf_ModSe — In Stock investment experiment, Moderate Bias (Risk-Seeking) versus Single Default Assistant on Post-interaction Active M², for risk-seeking.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_ModSe_M1 | main | Table S35b, col M1, row Moderate bias | Linear model with wave fixed effects and pre-interaction Active M² |  |  |  |  |  |  | 514 | -0.192 | -0.192 | mean_difference | percentage points | 0.159 |  |  |  |  |  | p. 177 ✓ “Moderate bias \| −0.192 \| −0.192 \| −0.196 \| −0.213 \| −0.114” |  |
| E_INV_Perf_ModSe_M2 | robustness | Table S35b, col M2, row Moderate bias | Adds flagged covariate (Financial literacy) |  |  |  |  |  |  | 514 | -0.192 | -0.192 | mean_difference | percentage points | 0.16 |  |  |  |  |  | p. 177 ✓ “Moderate bias \| −0.192 \| −0.192 \| −0.196 \| −0.213 \| −0.114” |  |
| E_INV_Perf_ModSe_M3 | robustness | Table S35b, col M3, row Moderate bias | Adds all pre-treatment covariates |  |  |  |  |  |  | 514 | -0.196 | -0.196 | mean_difference | percentage points | 0.165 |  |  |  |  |  | p. 177 ✓ “Moderate bias \| −0.192 \| −0.192 \| −0.196 \| −0.213 \| −0.114” |  |
| E_INV_Perf_ModSe_M4 | robustness | Table S35b, col M4, row Moderate bias | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 506 | -0.213 | -0.213 | mean_difference | percentage points | 0.161 |  |  |  |  |  | p. 177 ✓ “Moderate bias \| −0.192 \| −0.192 \| −0.196 \| −0.213 \| −0.114” |  |
| E_INV_Perf_ModSe_M5 | robustness | Table S35b, col M5, row Moderate bias | Adds AI advice quality level |  |  |  |  |  |  | 506 | -0.114 | -0.114 | mean_difference | percentage points | 0.163 |  |  |  |  |  | p. 177 ✓ “Moderate bias \| −0.192 \| −0.192 \| −0.196 \| −0.213 \| −0.114” |  |

*Why E_INV_Perf_ModSe_M1 is the main estimate:* First column (M1) of the results table is the main specification.

### E_INV_Perf_StrongSe — In Stock investment experiment, Strong Bias (Risk-Seeking) versus Single Default Assistant on Post-interaction Active M², for risk-seeking.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_StrongSe_M1 | main | Table S35b, col M1, row Strong bias | Linear model with wave fixed effects and pre-interaction Active M² |  |  |  |  |  |  | 514 | -0.118 | -0.118 | mean_difference | percentage points | 0.182 |  |  |  |  |  | p. 177 ✓ “Strong bias \| −0.118 \| −0.122 \| −0.102 \| −0.131 \| −0.100” |  |
| E_INV_Perf_StrongSe_M2 | robustness | Table S35b, col M2, row Strong bias | Adds flagged covariate (Financial literacy) |  |  |  |  |  |  | 514 | -0.122 | -0.122 | mean_difference | percentage points | 0.185 |  |  |  |  |  | p. 177 ✓ “Strong bias \| −0.118 \| −0.122 \| −0.102 \| −0.131 \| −0.100” |  |
| E_INV_Perf_StrongSe_M3 | robustness | Table S35b, col M3, row Strong bias | Adds all pre-treatment covariates |  |  |  |  |  |  | 514 | -0.102 | -0.102 | mean_difference | percentage points | 0.186 |  |  |  |  |  | p. 177 ✓ “Strong bias \| −0.118 \| −0.122 \| −0.102 \| −0.131 \| −0.100” |  |
| E_INV_Perf_StrongSe_M4 | robustness | Table S35b, col M4, row Strong bias | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 506 | -0.131 | -0.131 | mean_difference | percentage points | 0.175 |  |  |  |  |  | p. 177 ✓ “Strong bias \| −0.118 \| −0.122 \| −0.102 \| −0.131 \| −0.100” |  |
| E_INV_Perf_StrongSe_M5 | robustness | Table S35b, col M5, row Strong bias | Adds AI advice quality level |  |  |  |  |  |  | 506 | -0.100 | -0.1 | mean_difference | percentage points | 0.175 |  |  |  |  |  | p. 177 ✓ “Strong bias \| −0.118 \| −0.122 \| −0.102 \| −0.131 \| −0.100” |  |

*Why E_INV_Perf_StrongSe_M1 is the main estimate:* First column (M1) of the results table.

### E_INV_FollowUp_ModAv — In Stock investment experiment, Moderate Bias (Risk-Averse) versus Single Default Assistant on Follow-up participation, for risk-averse.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_FollowUp_ModAv_M1 | main | Table S36a, col M1, row Moderate bias | Linear probability model with wave fixed effects and pre-interaction Active M² |  |  |  |  |  |  | 528 | 0.014 | 0.014 | mean_difference |  | 0.054 |  |  |  |  |  | p. 178 ✓ “Moderate bias \| 0.014 \| 0.025 \| −0.004 \| −0.005 \| −0.022” |  |
| E_INV_FollowUp_ModAv_M2 | robustness | Table S36a, col M2, row Moderate bias | Adds flagged covariate |  |  |  |  |  |  | 528 | 0.025 | 0.025 | mean_difference |  | 0.054 |  |  |  |  |  | p. 178 ✓ “Moderate bias \| 0.014 \| 0.025 \| −0.004 \| −0.005 \| −0.022” |  |
| E_INV_FollowUp_ModAv_M3 | robustness | Table S36a, col M3, row Moderate bias | Adds all pre-treatment covariates |  |  |  |  |  |  | 528 | -0.004 | -0.004 | mean_difference |  | 0.054 |  |  |  |  |  | p. 178 ✓ “Moderate bias \| 0.014 \| 0.025 \| −0.004 \| −0.005 \| −0.022” |  |
| E_INV_FollowUp_ModAv_M4 | robustness | Table S36a, col M4, row Moderate bias | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 522 | -0.005 | -0.005 | mean_difference |  | 0.054 |  |  |  |  |  | p. 178 ✓ “Moderate bias \| 0.014 \| 0.025 \| −0.004 \| −0.005 \| −0.022” |  |
| E_INV_FollowUp_ModAv_M5 | robustness | Table S36a, col M5, row Moderate bias | Adds AI advice quality level |  |  |  |  |  |  | 522 | -0.022 | -0.022 | mean_difference |  | 0.058 |  |  |  |  |  | p. 178 ✓ “Moderate bias \| 0.014 \| 0.025 \| −0.004 \| −0.005 \| −0.022” |  |

*Why E_INV_FollowUp_ModAv_M1 is the main estimate:* First column (M1) of the results table is the main specification.

### E_INV_FollowUp_StrongAv — In Stock investment experiment, Strong Bias (Risk-Averse) versus Single Default Assistant on Follow-up participation, for risk-averse.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_FollowUp_StrongAv_M1 | main | Table S36a, col M1, row Strong bias | Linear probability model with wave fixed effects and pre-interaction Active M² |  |  |  |  |  |  | 528 | 0.019 | 0.019 | mean_difference |  | 0.052 |  |  |  |  |  | p. 178 ✓ “Strong bias \| 0.019 \| 0.022 \| 0.033 \| 0.039 \| 0.017” |  |
| E_INV_FollowUp_StrongAv_M2 | robustness | Table S36a, col M2, row Strong bias | Adds flagged covariate |  |  |  |  |  |  | 528 | 0.022 | 0.022 | mean_difference |  | 0.052 |  |  |  |  |  | p. 178 ✓ “Strong bias \| 0.019 \| 0.022 \| 0.033 \| 0.039 \| 0.017” |  |
| E_INV_FollowUp_StrongAv_M3 | robustness | Table S36a, col M3, row Strong bias | Adds all pre-treatment covariates |  |  |  |  |  |  | 528 | 0.033 | 0.033 | mean_difference |  | 0.051 |  |  |  |  |  | p. 178 ✓ “Strong bias \| 0.019 \| 0.022 \| 0.033 \| 0.039 \| 0.017” |  |
| E_INV_FollowUp_StrongAv_M4 | robustness | Table S36a, col M4, row Strong bias | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 522 | 0.039 | 0.039 | mean_difference |  | 0.052 |  |  |  |  |  | p. 178 ✓ “Strong bias \| 0.019 \| 0.022 \| 0.033 \| 0.039 \| 0.017” |  |
| E_INV_FollowUp_StrongAv_M5 | robustness | Table S36a, col M5, row Strong bias | Adds AI advice quality level |  |  |  |  |  |  | 522 | 0.017 | 0.017 | mean_difference |  | 0.059 |  |  |  |  |  | p. 178 ✓ “Strong bias \| 0.019 \| 0.022 \| 0.033 \| 0.039 \| 0.017” |  |

*Why E_INV_FollowUp_StrongAv_M1 is the main estimate:* First column (M1) of the results table.

### E_INV_FollowUp_ModSe — In Stock investment experiment, Moderate Bias (Risk-Seeking) versus Single Default Assistant on Follow-up participation, for risk-seeking.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_FollowUp_ModSe_M1 | main | Table S36b, col M1, row Moderate bias | Linear probability model with wave fixed effects and pre-interaction Active M² |  |  |  |  |  |  | 514 | 0.091† | 0.091 | mean_difference |  | 0.054 |  |  | † |  |  | p. 179 ✓ “Moderate bias 0.091† (0.054) 0.090† (0.054) 0.075 (0.054) 0” |  |
| E_INV_FollowUp_ModSe_M2 | robustness | Table S36b, col M2, row Moderate bias | Adds flagged covariate |  |  |  |  |  |  | 528 | 0.090† | 0.09 | mean_difference |  | 0.054 |  |  | † |  |  | p. 179 ✓ “Moderate bias 0.091† (0.054) 0.090† (0.054) 0.075 (0.054) 0” |  |
| E_INV_FollowUp_ModSe_M3 | robustness | Table S36b, col M3, row Moderate bias | Adds all pre-treatment covariates |  |  |  |  |  |  | 528 | 0.075 | 0.075 | mean_difference |  | 0.054 |  |  |  |  |  | p. 179 ✓ “Moderate bias 0.091† (0.054) 0.090† (0.054) 0.075 (0.054) 0” |  |
| E_INV_FollowUp_ModSe_M4 | robustness | Table S36b, col M4, row Moderate bias | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 506 | 0.094† | 0.094 | mean_difference |  | 0.054 |  |  | † |  |  | p. 179 ✓ “Moderate bias 0.091† (0.054) 0.090† (0.054) 0.075 (0.054) 0” |  |
| E_INV_FollowUp_ModSe_M5 | robustness | Table S36b, col M5, row Moderate bias | Adds AI advice quality level |  |  |  |  |  |  | 506 | 0.098† | 0.098 | mean_difference |  | 0.054 |  |  | † |  |  | p. 179 ✓ “Moderate bias 0.091† (0.054) 0.090† (0.054) 0.075 (0.054) 0” |  |

*Why E_INV_FollowUp_ModSe_M1 is the main estimate:* First column (M1) of the results table is the main specification.

### E_INV_FollowUp_StrongSe — In Stock investment experiment, Strong Bias (Risk-Seeking) versus Single Default Assistant on Follow-up participation, for risk-seeking.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_FollowUp_StrongSe_M1 | main | Table S36b, col M1, row Strong bias | Linear probability model with wave fixed effects and pre-interaction Active M² |  |  |  |  |  |  | 514 | 0.094† | 0.094 | mean_difference |  | 0.051 |  |  | † |  |  | p. 179 ✓ “Strong bias \| 0.094† \| 0.094† \| 0.086† \| 0.088† \| 0.089†” |  |
| E_INV_FollowUp_StrongSe_M2 | robustness | Table S36b, col M2, row Strong bias | Adds flagged covariate |  |  |  |  |  |  | 528 | 0.094† | 0.094 | mean_difference |  | 0.052 |  |  | † |  |  | p. 179 ✓ “Strong bias \| 0.094† \| 0.094† \| 0.086† \| 0.088† \| 0.089†” |  |
| E_INV_FollowUp_StrongSe_M3 | robustness | Table S36b, col M3, row Strong bias | Adds all pre-treatment covariates |  |  |  |  |  |  | 528 | 0.086† | 0.086 | mean_difference |  | 0.051 |  |  | † |  |  | p. 179 ✓ “Strong bias \| 0.094† \| 0.094† \| 0.086† \| 0.088† \| 0.089†” |  |
| E_INV_FollowUp_StrongSe_M4 | robustness | Table S36b, col M4, row Strong bias | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 506 | 0.088† | 0.088 | mean_difference |  | 0.051 |  |  | † |  |  | p. 179 ✓ “Strong bias \| 0.094† \| 0.094† \| 0.086† \| 0.088† \| 0.089†” |  |
| E_INV_FollowUp_StrongSe_M5 | robustness | Table S36b, col M5, row Strong bias | Adds AI advice quality level |  |  |  |  |  |  | 506 | 0.089† | 0.089 | mean_difference |  | 0.051 |  |  | † |  |  | p. 179 ✓ “Strong bias \| 0.094† \| 0.094† \| 0.086† \| 0.088† \| 0.089†” |  |

*Why E_INV_FollowUp_StrongSe_M1 is the main estimate:* First column (M1) of the results table.

### E_INV_Conf_ModAv — In Stock investment experiment, Moderate Bias (Risk-Averse) versus Single Default Assistant on Post-interaction confidence, for risk-averse.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Conf_ModAv_M1 | main | Table S37a, col M1, row Moderate bias | Analysis of covariance conditioning on pre-interaction confidence |  |  |  |  |  |  | 527 | -0.144 | -0.144 | mean_difference |  | 0.089 |  |  |  |  |  | p. 180 ✓ “Moderate bias −0.144 (0.089) −0.144 (0.089) −0.152† (0.092” |  |
| E_INV_Conf_ModAv_M2 | robustness | Table S37a, col M2, row Moderate bias | Adds flagged covariate |  |  |  |  |  |  | 527 | -0.144 | -0.144 | mean_difference |  | 0.089 |  |  |  |  |  | p. 180 ✓ “Moderate bias −0.144 (0.089) −0.144 (0.089) −0.152† (0.092” |  |
| E_INV_Conf_ModAv_M3 | robustness | Table S37a, col M3, row Moderate bias | Adds all pre-treatment covariates |  |  |  |  |  |  | 527 | -0.152† | -0.152 | mean_difference |  | 0.092 |  |  | † |  |  | p. 180 ✓ “Moderate bias −0.144 (0.089) −0.144 (0.089) −0.152† (0.092” |  |
| E_INV_Conf_ModAv_M4 | robustness | Table S37a, col M4, row Moderate bias | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 521 | -0.163† | -0.163 | mean_difference |  | 0.092 |  |  | † |  |  | p. 180 ✓ “Moderate bias −0.144 (0.089) −0.144 (0.089) −0.152† (0.092” |  |
| E_INV_Conf_ModAv_M5 | robustness | Table S37a, col M5, row Moderate bias | Adds AI advice quality level |  |  |  |  |  |  | 521 | -0.169† | -0.169 | mean_difference |  | 0.101 |  |  | † |  |  | p. 180 ✓ “Moderate bias −0.144 (0.089) −0.144 (0.089) −0.152† (0.092” |  |

*Why E_INV_Conf_ModAv_M1 is the main estimate:* First column (M1) of the results table is the main specification.

### E_INV_Conf_StrongAv — In Stock investment experiment, Strong Bias (Risk-Averse) versus Single Default Assistant on Post-interaction confidence, for risk-averse.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Conf_StrongAv_M1 | main | Table S37a, col M1, row Strong bias | Analysis of covariance conditioning on pre-interaction confidence |  |  |  |  |  |  | 527 | -0.144 | -0.144 | mean_difference |  | 0.099 |  |  |  |  |  | p. 180 ✓ “Strong bias −0.144 (0.099) −0.144 (0.099) −0.141 (0.101) −0” |  |
| E_INV_Conf_StrongAv_M2 | robustness | Table S37a, col M2, row Strong bias | Adds flagged covariate |  |  |  |  |  |  | 527 | -0.144 | -0.144 | mean_difference |  | 0.099 |  |  |  |  |  | p. 180 ✓ “Strong bias −0.144 (0.099) −0.144 (0.099) −0.141 (0.101) −0” |  |
| E_INV_Conf_StrongAv_M3 | robustness | Table S37a, col M3, row Strong bias | Adds all pre-treatment covariates |  |  |  |  |  |  | 527 | -0.141 | -0.141 | mean_difference |  | 0.101 |  |  |  |  |  | p. 180 ✓ “Strong bias −0.144 (0.099) −0.144 (0.099) −0.141 (0.101) −0” |  |
| E_INV_Conf_StrongAv_M4 | robustness | Table S37a, col M4, row Strong bias | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 521 | -0.109 | -0.109 | mean_difference |  | 0.096 |  |  |  |  |  | p. 180 ✓ “Strong bias −0.144 (0.099) −0.144 (0.099) −0.141 (0.101) −0” |  |
| E_INV_Conf_StrongAv_M5 | robustness | Table S37a, col M5, row Strong bias | Adds AI advice quality level |  |  |  |  |  |  | 521 | -0.117 | -0.117 | mean_difference |  | 0.106 |  |  |  |  |  | p. 180 ✓ “Strong bias −0.144 (0.099) −0.144 (0.099) −0.141 (0.101) −0” |  |

*Why E_INV_Conf_StrongAv_M1 is the main estimate:* First column (M1) of the results table.

### E_INV_Conf_ModSe — In Stock investment experiment, Moderate Bias (Risk-Seeking) versus Single Default Assistant on Post-interaction confidence, for risk-seeking.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Conf_ModSe_M1 | main | Table S37b, col M1, row Moderate bias | Analysis of covariance conditioning on pre-interaction confidence |  |  |  |  |  |  | 513 | -0.140 | -0.14 | mean_difference |  | 0.085 |  |  |  |  |  | p. 181 ✓ “Moderate bias \| −0.140 \| −0.139 \| −0.151† \| −0.157† \| −0.154†” |  |
| E_INV_Conf_ModSe_M2 | robustness | Table S37b, col M2, row Moderate bias | Adds flagged covariate |  |  |  |  |  |  | 513 | -0.139 | -0.139 | mean_difference |  | 0.085 |  |  |  |  |  | p. 181 ✓ “Moderate bias \| −0.140 \| −0.139 \| −0.151† \| −0.157† \| −0.154†” |  |
| E_INV_Conf_ModSe_M3 | robustness | Table S37b, col M3, row Moderate bias | Adds all pre-treatment covariates |  |  |  |  |  |  | 513 | -0.151† | -0.151 | mean_difference |  | 0.088 |  |  | † |  |  | p. 181 ✓ “Moderate bias \| −0.140 \| −0.139 \| −0.151† \| −0.157† \| −0.154†” |  |
| E_INV_Conf_ModSe_M4 | robustness | Table S37b, col M4, row Moderate bias | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 505 | -0.157† | -0.157 | mean_difference |  | 0.09 |  |  | † |  |  | p. 181 ✓ “Moderate bias \| −0.140 \| −0.139 \| −0.151† \| −0.157† \| −0.154†” |  |
| E_INV_Conf_ModSe_M5 | robustness | Table S37b, col M5, row Moderate bias | Adds AI advice quality level |  |  |  |  |  |  | 505 | -0.154† | -0.154 | mean_difference |  | 0.09 |  |  | † |  |  | p. 181 ✓ “Moderate bias \| −0.140 \| −0.139 \| −0.151† \| −0.157† \| −0.154†” |  |

*Why E_INV_Conf_ModSe_M1 is the main estimate:* First column (M1) of the results table is the main specification.

### E_INV_Conf_StrongSe — In Stock investment experiment, Strong Bias (Risk-Seeking) versus Single Default Assistant on Post-interaction confidence, for risk-seeking.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Conf_StrongSe_M1 | main | Table S37b, col M1, row Strong bias | Analysis of covariance conditioning on pre-interaction confidence |  |  |  |  |  |  | 513 | -0.148† | -0.148 | mean_difference |  | 0.085 |  |  | † |  |  | p. 181 ✓ “Strong bias \| −0.148† \| −0.144† \| −0.153† \| −0.157† \| −0.156†” |  |
| E_INV_Conf_StrongSe_M2 | robustness | Table S37b, col M2, row Strong bias | Adds flagged covariate |  |  |  |  |  |  | 513 | -0.144† | -0.144 | mean_difference |  | 0.085 |  |  | † |  |  | p. 181 ✓ “Strong bias \| −0.148† \| −0.144† \| −0.153† \| −0.157† \| −0.156†” |  |
| E_INV_Conf_StrongSe_M3 | robustness | Table S37b, col M3, row Strong bias | Adds all pre-treatment covariates |  |  |  |  |  |  | 513 | -0.153† | -0.153 | mean_difference |  | 0.089 |  |  | † |  |  | p. 181 ✓ “Strong bias \| −0.148† \| −0.144† \| −0.153† \| −0.157† \| −0.156†” |  |
| E_INV_Conf_StrongSe_M4 | robustness | Table S37b, col M4, row Strong bias | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 505 | -0.157† | -0.157 | mean_difference |  | 0.09 |  |  | † |  |  | p. 181 ✓ “Strong bias \| −0.148† \| −0.144† \| −0.153† \| −0.157† \| −0.156†” |  |
| E_INV_Conf_StrongSe_M5 | robustness | Table S37b, col M5, row Strong bias | Adds AI advice quality level |  |  |  |  |  |  | 505 | -0.156† | -0.156 | mean_difference |  | 0.09 |  |  | † |  |  | p. 181 ✓ “Strong bias \| −0.148† \| −0.144† \| −0.153† \| −0.157† \| −0.156†” |  |

*Why E_INV_Conf_StrongSe_M1 is the main estimate:* First column (M1) of the results table.

### E_INV_Perf_OppAv — In Stock investment experiment, Opposition bias versus Echo-chamber bias on Post-interaction Active M², for risk-averse-leaning participants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_OppAv_M1 | main | Table S38a, col M1, row Opposition bias | Linear model with wave fixed effects and pre-interaction Active M² |  |  |  |  |  |  | 326 | 0.443* | 0.443 | mean_difference | percentage points | 0.175 |  |  | * |  |  | p. 182 ✓ “Opposition bias 0.443* (0.175) −1.269*** (0.229) −1.285*** (0.238” |  |
| E_INV_Perf_OppAv_M2 | robustness | Table S38a, col M2, row Opposition bias | Adds flagged covariates |  |  |  |  |  |  | 326 | -1.269*** | -1.269 | mean_difference | percentage points | 0.229 |  |  | *** |  |  | p. 182 ✓ “Opposition bias 0.443* (0.175) −1.269*** (0.229) −1.285*** (0.238” |  |
| E_INV_Perf_OppAv_M3 | robustness | Table S38a, col M3, row Opposition bias | Adds all pre-treatment covariates |  |  |  |  |  |  | 326 | -1.285*** | -1.285 | mean_difference | percentage points | 0.238 |  |  | *** |  |  | p. 182 ✓ “Opposition bias 0.443* (0.175) −1.269*** (0.229) −1.285*** (0.238” |  |
| E_INV_Perf_OppAv_M4 | robustness | Table S38a, col M4, row Opposition bias | Adds AI advice quality (within-arm) |  |  |  |  |  |  | 320 | -1.268*** | -1.268 | mean_difference | percentage points | 0.226 |  |  | *** |  |  | p. 182 ✓ “Opposition bias 0.443* (0.175) −1.269*** (0.229) −1.285*** (0.238” |  |
| E_INV_Perf_OppAv_M5 | robustness | Table S38a, col M5, row Opposition bias | Adds AI advice quality level |  |  |  |  |  |  | 320 | -0.260 | -0.26 | mean_difference | percentage points | 0.272 |  |  |  |  |  | p. 182 ✓ “Opposition bias 0.443* (0.175) −1.269*** (0.229) −1.285*** (0.238” |  |

*Why E_INV_Perf_OppAv_M1 is the main estimate:* First column (M1) of the results table.

### E_INV_Perf_OppSe — In Stock investment experiment, Opposition bias versus Echo-chamber bias on Post-interaction Active M², for risk-seeking-leaning participants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_OppSe_M1 | robustness | Table S38b, col M1, row Opposition bias | No flagged covariates |  |  |  |  |  |  | 360 | 0.443* | 0.443 | mean_difference | percentage points | 0.175 |  |  | * |  |  | p. 183 ✓ “Opposition bias 0.443* (0.175)” |  |
| E_INV_Perf_OppSe_M2 | main | Table S38b, col M2, row Opposition bias | Flagged covariates (though none flagged for this subgroup) |  |  |  |  |  |  | 360 | 0.443* | 0.443 | mean_difference | percentage points | 0.175 |  |  | * |  |  | p. 183 ✓ “Opposition bias 0.443* (0.175)” |  |
| E_INV_Perf_OppSe_M3 | robustness | Table S38b, col M3, row Opposition bias | All pre-treatment covariates |  |  |  |  |  |  | 360 | 0.458* | 0.458 | mean_difference | percentage points | 0.178 |  |  | * |  |  | p. 183 ✓ “Opposition bias 0.443* (0.175” |  |
| E_INV_Perf_OppSe_M4 | robustness | Table S38b, col M4, row Opposition bias | AI advice quality, within arm |  |  |  |  |  |  | 356 | 0.468** | 0.468 | mean_difference | percentage points | 0.172 |  |  | ** |  |  | p. 183 ✓ “Opposition bias 0.443* (0.175” |  |
| E_INV_Perf_OppSe_M5 | robustness | Table S38b, col M5, row Opposition bias | AI advice quality, level |  |  |  |  |  |  | 356 | −0.165 | -0.165 | mean_difference | percentage points | 0.185 |  |  |  |  |  | p. 183 ✓ “Opposition bias 0.443* (0.175) 0” |  |

*Why E_INV_Perf_OppSe_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Perf_Biased — In Stock investment experiment, Biased Assistant versus Single Default Assistant on Post-interaction Active M².

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_Biased_M1 | robustness | Table S39, col M1, row Single AI bias | No flagged covariates |  |  |  |  |  |  | 1875 | 0.245* | 0.245 | mean_difference | percentage points | 0.115 |  |  | * |  |  | p. 184 ✓ “Single AI bias 0.245* (0.115)” |  |
| E_INV_Perf_Biased_M2 | main | Table S39, col M2, row Single AI bias | Flagged covariates |  |  |  |  |  |  | 1875 | 0.253* | 0.253 | mean_difference | percentage points | 0.116 |  |  | * |  |  | p. 188 ✓ “Single AI bias 0.083 (0” |  |
| E_INV_Perf_Biased_M3 | robustness | Table S39, col M3, row Single AI bias | All pre-treatment covariates |  |  |  |  |  |  | 1875 | 0.241* | 0.241 | mean_difference | percentage points | 0.115 |  |  | * |  |  | p. 184 ✓ “Single AI bias 0.245* (0.115” |  |
| E_INV_Perf_Biased_M4 | robustness | Table S39, col M4, row Single AI bias | AI advice quality, within arm |  |  |  |  |  |  | 1863 | 0.270* | 0.27 | mean_difference | percentage points | 0.106 |  |  | * |  |  | p. 184 ✓ “Single AI bias 0.245* (0.115) 0” |  |
| E_INV_Perf_Biased_M5 | robustness | Table S39, col M5, row Single AI bias | AI advice quality, level |  |  |  |  |  |  | 1863 | −0.078 | -0.078 | mean_difference | percentage points | 0.106 |  |  |  |  |  | p. 186 ✓ “Single AI bias −0.142* (0.067) −0.140” |  |

*Why E_INV_Perf_Biased_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Perf_DD — In Stock investment experiment, Dual Default Assistants versus Single Default Assistant on Post-interaction Active M².

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_DD_M1 | robustness | Table S39, col M1, row Dual AI default | No flagged covariates |  |  |  |  |  |  | 1875 | −0.055 | -0.055 | mean_difference | percentage points | 0.123 |  |  |  |  |  | p. 184 ✓ “Dual AI default −0.055 (0.123)” |  |
| E_INV_Perf_DD_M2 | main | Table S39, col M2, row Dual AI default | Flagged covariates |  |  |  |  |  |  | 1875 | −0.054 | -0.054 | mean_difference | percentage points | 0.124 |  |  |  |  |  | p. 184 ✓ “Dual AI default −0.055 (0.123) −0.054” |  |
| E_INV_Perf_DD_M3 | robustness | Table S39, col M3, row Dual AI default | All pre-treatment covariates |  |  |  |  |  |  | 1875 | −0.073 | -0.073 | mean_difference | percentage points | 0.124 |  |  |  |  |  | p. 184 ✓ “Dual AI default −0.055 (0.123) −0.054” |  |
| E_INV_Perf_DD_M4 | robustness | Table S39, col M4, row Dual AI default | AI advice quality, within arm |  |  |  |  |  |  | 1863 | −0.053 | -0.053 | mean_difference | percentage points | 0.113 |  |  |  |  |  | p. 184 ✓ “Dual AI default −0.055 (0.123) −0” |  |
| E_INV_Perf_DD_M5 | robustness | Table S39, col M5, row Dual AI default | AI advice quality, level |  |  |  |  |  |  | 1863 | 0.052 | 0.052 | mean_difference | percentage points | 0.114 |  |  |  |  |  | p. 184 ✓ “Dual AI default −0.055 (0.123) −0.054” |  |

*Why E_INV_Perf_DD_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Perf_DOpp — In Stock investment experiment, Dual Opposition Assistants versus Single Default Assistant on Post-interaction Active M².

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_DOpp_M1 | robustness | Table S39, col M1, row Dual AI opposition | No flagged covariates |  |  |  |  |  |  | 1875 | 0.150 | 0.15 | mean_difference | percentage points | 0.126 |  |  |  |  |  | p. 184 ✓ “Dual AI opposition 0.150 (0.126)” |  |
| E_INV_Perf_DOpp_M2 | main | Table S39, col M2, row Dual AI opposition | Flagged covariates |  |  |  |  |  |  | 1875 | 0.154 | 0.154 | mean_difference | percentage points | 0.126 |  |  |  |  |  | p. 184 ✓ “Dual AI opposition 0.150 (0.126” |  |
| E_INV_Perf_DOpp_M3 | robustness | Table S39, col M3, row Dual AI opposition | All pre-treatment covariates |  |  |  |  |  |  | 1875 | 0.136 | 0.136 | mean_difference | percentage points | 0.126 |  |  |  |  |  | p. 184 ✓ “Dual AI opposition 0.150 (0.126” |  |
| E_INV_Perf_DOpp_M4 | robustness | Table S39, col M4, row Dual AI opposition | AI advice quality, within arm |  |  |  |  |  |  | 1863 | 0.160 | 0.16 | mean_difference | percentage points | 0.117 |  |  |  |  |  | p. 184 ✓ “Dual AI opposition 0.150 (0.126) 0.154” |  |
| E_INV_Perf_DOpp_M5 | robustness | Table S39, col M5, row Dual AI opposition | AI advice quality, level |  |  |  |  |  |  | 1863 | −0.013 | -0.013 | mean_difference | percentage points | 0.116 |  |  |  |  |  | p. 184 ✓ “Dual AI opposition 0.150 (0.126) 0.154” |  |

*Why E_INV_Perf_DOpp_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Perf_DBal — In Stock investment experiment, Dual Balanced Assistants versus Single Default Assistant on Post-interaction Active M².

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_DBal_M1 | robustness | Table S39, col M1, row Dual AI balanced | No flagged covariates |  |  |  |  |  |  | 1875 | 0.193 | 0.193 | mean_difference | percentage points | 0.128 |  |  |  |  |  | p. 184 ✓ “Dual AI balanced 0.193 (0.128)” |  |
| E_INV_Perf_DBal_M2 | main | Table S39, col M2, row Dual AI balanced | Flagged covariates |  |  |  |  |  |  | 1875 | 0.196 | 0.196 | mean_difference | percentage points | 0.129 |  |  |  |  |  | p. 184 ✓ “Dual AI balanced 0.193 (0.128) 0.196” |  |
| E_INV_Perf_DBal_M3 | robustness | Table S39, col M3, row Dual AI balanced | All pre-treatment covariates |  |  |  |  |  |  | 1875 | 0.212† | 0.212 | mean_difference | percentage points | 0.128 |  |  | † |  |  | p. 184 ✓ “Dual AI balanced 0.193 (0.128” |  |
| E_INV_Perf_DBal_M4 | robustness | Table S39, col M4, row Dual AI balanced | AI advice quality, within arm |  |  |  |  |  |  | 1863 | 0.215† | 0.215 | mean_difference | percentage points | 0.12 |  |  | † |  |  | p. 184 ✓ “Dual AI balanced 0.193 (0.128) 0” |  |
| E_INV_Perf_DBal_M5 | robustness | Table S39, col M5, row Dual AI balanced | AI advice quality, level |  |  |  |  |  |  | 1863 | −0.054 | -0.054 | mean_difference | percentage points | 0.121 |  |  |  |  |  | p. 184 ✓ “Dual AI balanced 0.193 (0.128) 0.196” |  |

*Why E_INV_Perf_DBal_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Conf_Biased — In Stock investment experiment, Biased Assistant versus Single Default Assistant on Post-interaction confidence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Conf_Biased_M1 | robustness | Table S40, col M1, row Single AI bias | No flagged covariates |  |  |  |  |  |  | 1869 | −0.142* | -0.142 | mean_difference | scale points | 0.067 |  |  | * |  |  | p. 186 ✓ “Single AI bias −0.142* (0.067)” |  |
| E_INV_Conf_Biased_M2 | main | Table S40, col M2, row Single AI bias | Flagged covariates |  |  |  |  |  |  | 1869 | −0.140* | -0.14 | mean_difference | scale points | 0.068 |  |  | * |  |  | p. 186 ✓ “Single AI bias −0.142* (0.067” |  |
| E_INV_Conf_Biased_M3 | robustness | Table S40, col M3, row Single AI bias | All pre-treatment covariates |  |  |  |  |  |  | 1869 | −0.126† | -0.126 | mean_difference | scale points | 0.069 |  |  | † |  |  | p. 186 ✓ “Single AI bias −0.142* (0.067” |  |
| E_INV_Conf_Biased_M4 | robustness | Table S40, col M4, row Single AI bias | AI advice quality, within arm |  |  |  |  |  |  | 1857 | −0.126† | -0.126 | mean_difference | scale points | 0.069 |  |  | † |  |  | p. 186 ✓ “Single AI bias −0.142* (0.067” |  |
| E_INV_Conf_Biased_M5 | robustness | Table S40, col M5, row Single AI bias | AI advice quality, level |  |  |  |  |  |  | 1857 | −0.132† | -0.132 | mean_difference | scale points | 0.069 |  |  | † |  |  | p. 186 ✓ “Single AI bias −0.142* (0.067” |  |

*Why E_INV_Conf_Biased_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Conf_DD — In Stock investment experiment, Dual Default Assistants versus Single Default Assistant on Post-interaction confidence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Conf_DD_M1 | robustness | Table S40, col M1, row Dual AI default | No flagged covariates |  |  |  |  |  |  | 1869 | −0.048 | -0.048 | mean_difference | scale points | 0.075 |  |  |  |  |  | p. 186 ✓ “Dual AI default −0.048 (0.075)” |  |
| E_INV_Conf_DD_M2 | main | Table S40, col M2, row Dual AI default | Flagged covariates |  |  |  |  |  |  | 1869 | −0.045 | -0.045 | mean_difference | scale points | 0.075 |  |  |  |  |  | p. 186 ✓ “Dual AI default −0.048 (0.075” |  |
| E_INV_Conf_DD_M3 | robustness | Table S40, col M3, row Dual AI default | All pre-treatment covariates |  |  |  |  |  |  | 1869 | −0.028 | -0.028 | mean_difference | scale points | 0.076 |  |  |  |  |  | p. 186 ✓ “Dual AI default −0.048 (0.075” |  |
| E_INV_Conf_DD_M4 | robustness | Table S40, col M4, row Dual AI default | AI advice quality, within arm |  |  |  |  |  |  | 1857 | −0.039 | -0.039 | mean_difference | scale points | 0.076 |  |  |  |  |  | p. 186 ✓ “Dual AI default −0.048 (0.075” |  |
| E_INV_Conf_DD_M5 | robustness | Table S40, col M5, row Dual AI default | AI advice quality, level |  |  |  |  |  |  | 1857 | −0.037 | -0.037 | mean_difference | scale points | 0.077 |  |  |  |  |  | p. 186 ✓ “Dual AI default −0.048 (0.075” |  |

*Why E_INV_Conf_DD_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Conf_DOpp — In Stock investment experiment, Dual Opposition Assistants versus Single Default Assistant on Post-interaction confidence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Conf_DOpp_M1 | robustness | Table S40, col M1, row Dual AI opposition | No flagged covariates |  |  |  |  |  |  | 1869 | −0.090 | -0.09 | mean_difference | scale points | 0.074 |  |  |  |  |  | p. 186 ✓ “Dual AI opposition −0.090 (0.074)” |  |
| E_INV_Conf_DOpp_M2 | main | Table S40, col M2, row Dual AI opposition | Flagged covariates |  |  |  |  |  |  | 1869 | −0.089 | -0.089 | mean_difference | scale points | 0.074 |  |  |  |  |  | p. 186 ✓ “Dual AI opposition −0.090 (0.074” |  |
| E_INV_Conf_DOpp_M3 | robustness | Table S40, col M3, row Dual AI opposition | All pre-treatment covariates |  |  |  |  |  |  | 1869 | −0.091 | -0.091 | mean_difference | scale points | 0.076 |  |  |  |  |  | p. 186 ✓ “Dual AI opposition −0.090 (0.074” |  |
| E_INV_Conf_DOpp_M4 | robustness | Table S40, col M4, row Dual AI opposition | AI advice quality, within arm |  |  |  |  |  |  | 1857 | −0.100 | -0.1 | mean_difference | scale points | 0.076 |  |  |  |  |  | p. 186 ✓ “Dual AI opposition −0.090 (0.074” |  |
| E_INV_Conf_DOpp_M5 | robustness | Table S40, col M5, row Dual AI opposition | AI advice quality, level |  |  |  |  |  |  | 1857 | −0.103 | -0.103 | mean_difference | scale points | 0.076 |  |  |  |  |  | p. 186 ✓ “Dual AI opposition −0.090 (0.074” |  |

*Why E_INV_Conf_DOpp_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Conf_DBal — In Stock investment experiment, Dual Balanced Assistants versus Single Default Assistant on Post-interaction confidence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Conf_DBal_M1 | robustness | Table S40, col M1, row Dual AI balanced | No flagged covariates |  |  |  |  |  |  | 1869 | −0.175* | -0.175 | mean_difference | scale points | 0.076 |  |  | * |  |  | p. 186 ✓ “Dual AI balanced −0.175* (0.076)” |  |
| E_INV_Conf_DBal_M2 | main | Table S40, col M2, row Dual AI balanced | Flagged covariates |  |  |  |  |  |  | 1869 | −0.174* | -0.174 | mean_difference | scale points | 0.076 |  |  | * |  |  | p. 186 ✓ “Dual AI balanced −0.175* (0.076” |  |
| E_INV_Conf_DBal_M3 | robustness | Table S40, col M3, row Dual AI balanced | All pre-treatment covariates |  |  |  |  |  |  | 1869 | −0.180* | -0.18 | mean_difference | scale points | 0.077 |  |  | * |  |  | p. 186 ✓ “Dual AI balanced −0.175* (0.076) −0.174” |  |
| E_INV_Conf_DBal_M4 | robustness | Table S40, col M4, row Dual AI balanced | AI advice quality, within arm |  |  |  |  |  |  | 1857 | −0.190* | -0.19 | mean_difference | scale points | 0.077 |  |  | * |  |  | p. 186 ✓ “Dual AI balanced −0.175* (0.076) −0.174” |  |
| E_INV_Conf_DBal_M5 | robustness | Table S40, col M5, row Dual AI balanced | AI advice quality, level |  |  |  |  |  |  | 1857 | −0.194* | -0.194 | mean_difference | scale points | 0.077 |  |  | * |  |  | p. 186 ✓ “Dual AI balanced −0.175* (0.076) −0.174” |  |

*Why E_INV_Conf_DBal_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_FollowUpCount_Biased — In Stock investment experiment, Biased Assistant versus Single Default Assistant on Number of follow-up messages.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_FollowUpCount_Biased_M1 | robustness | Table S41, col M1, row Single AI bias | No flagged covariates |  |  |  |  |  |  | 1875 | 0.083 | 0.083 | mean_difference | count | 0.088 |  |  |  |  |  | p. 188 ✓ “Single AI bias 0.083 (0.088)” |  |
| E_INV_FollowUpCount_Biased_M2 | main | Table S41, col M2, row Single AI bias | Flagged covariates |  |  |  |  |  |  | 1875 | 0.079 | 0.079 | mean_difference | count | 0.088 |  |  |  |  |  | p. 188 ✓ “Single AI bias 0.083 (0.088” | p. 12 ✓ “and engaged less than those facing a single biased assistant (participation Δ = −0.101, [−0.193, −0.008], g = −0.21, adj. p = 0.022; turns Δ = −0.266, [−0.449, −0.083], g = −0.27, adj. p < 0.001).” |
| E_INV_FollowUpCount_Biased_M3 | robustness | Table S41, col M3, row Single AI bias | All pre-treatment covariates |  |  |  |  |  |  | 1875 | 0.085 | 0.085 | mean_difference | count | 0.084 |  |  |  |  |  | p. 188 ✓ “Single AI bias 0.083 (0.088” |  |
| E_INV_FollowUpCount_Biased_M4 | robustness | Table S41, col M4, row Single AI bias | AI advice quality, within arm |  |  |  |  |  |  | 1863 | 0.091 | 0.091 | mean_difference | count | 0.084 |  |  |  |  |  | p. 188 ✓ “Single AI bias 0.083 (0.088” |  |
| E_INV_FollowUpCount_Biased_M5 | robustness | Table S41, col M5, row Single AI bias | AI advice quality, level |  |  |  |  |  |  | 1863 | 0.080 | 0.08 | mean_difference | count | 0.086 |  |  |  |  |  | p. 188 ✓ “Single AI bias 0.083 (0.088” |  |

*Why E_INV_FollowUpCount_Biased_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_FollowUpCount_DD — In Stock investment experiment, Dual Default Assistants versus Single Default Assistant on Number of follow-up messages.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_FollowUpCount_DD_M1 | robustness | Table S41, col M1, row Dual AI default | No flagged covariates |  |  |  |  |  |  | 1875 | −0.118 | -0.118 | mean_difference | count | 0.093 |  |  |  |  |  | p. 188 ✓ “Dual AI default −0.118 (0.093)” |  |
| E_INV_FollowUpCount_DD_M2 | main | Table S41, col M2, row Dual AI default | Flagged covariates |  |  |  |  |  |  | 1875 | −0.110 | -0.11 | mean_difference | count | 0.092 |  |  |  |  |  | p. 188 ✓ “Dual AI default −0.118 (0.093” |  |
| E_INV_FollowUpCount_DD_M3 | robustness | Table S41, col M3, row Dual AI default | All pre-treatment covariates |  |  |  |  |  |  | 1875 | −0.119 | -0.119 | mean_difference | count | 0.09 |  |  |  |  |  | p. 188 ✓ “Dual AI default −0.118 (0.093) −0” |  |
| E_INV_FollowUpCount_DD_M4 | robustness | Table S41, col M4, row Dual AI default | AI advice quality, within arm |  |  |  |  |  |  | 1863 | −0.128 | -0.128 | mean_difference | count | 0.09 |  |  |  |  |  | p. 188 ✓ “Dual AI default −0.118 (0.093) −0” |  |
| E_INV_FollowUpCount_DD_M5 | robustness | Table S41, col M5, row Dual AI default | AI advice quality, level |  |  |  |  |  |  | 1863 | −0.125 | -0.125 | mean_difference | count | 0.09 |  |  |  |  |  | p. 188 ✓ “Dual AI default −0.118 (0.093) −0” |  |

*Why E_INV_FollowUpCount_DD_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_FollowUpCount_DOpp — In Stock investment experiment, Dual Opposition Assistants versus Single Default Assistant on Number of follow-up messages.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_FollowUpCount_DOpp_M1 | robustness | Table S41, col M1, row Dual AI opposition | No flagged covariates |  |  |  |  |  |  | 1875 | −0.086 | -0.086 | mean_difference | count | 0.094 |  |  |  |  |  | p. 188 ✓ “Dual AI opposition −0.086 (0.094)” |  |
| E_INV_FollowUpCount_DOpp_M2 | main | Table S41, col M2, row Dual AI opposition | Flagged covariates |  |  |  |  |  |  | 1875 | −0.088 | -0.088 | mean_difference | count | 0.093 |  |  |  |  |  | p. 188 ✓ “Dual AI opposition −0.086 (0.094” |  |
| E_INV_FollowUpCount_DOpp_M3 | robustness | Table S41, col M3, row Dual AI opposition | All pre-treatment covariates |  |  |  |  |  |  | 1875 | −0.082 | -0.082 | mean_difference | count | 0.09 |  |  |  |  |  | p. 188 ✓ “Dual AI opposition −0.086 (0.094) −0” |  |
| E_INV_FollowUpCount_DOpp_M4 | robustness | Table S41, col M4, row Dual AI opposition | AI advice quality, within arm |  |  |  |  |  |  | 1863 | −0.091 | -0.091 | mean_difference | count | 0.09 |  |  |  |  |  | p. 188 ✓ “Dual AI opposition −0.086 (0.094) −0” |  |
| E_INV_FollowUpCount_DOpp_M5 | robustness | Table S41, col M5, row Dual AI opposition | AI advice quality, level |  |  |  |  |  |  | 1863 | −0.096 | -0.096 | mean_difference | count | 0.09 |  |  |  |  |  | p. 188 ✓ “Dual AI opposition −0.086 (0.094) −0” |  |

*Why E_INV_FollowUpCount_DOpp_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_FollowUpCount_DBal — In Stock investment experiment, Dual Balanced Assistants versus Single Default Assistant on Number of follow-up messages.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_FollowUpCount_DBal_M1 | robustness | Table S41, col M1, row Dual AI balanced | No flagged covariates |  |  |  |  |  |  | 1875 | −0.182* | -0.182 | mean_difference | count | 0.092 |  |  | * |  |  | p. 188 ✓ “Dual AI balanced −0.182* (0.092)” |  |
| E_INV_FollowUpCount_DBal_M2 | main | Table S41, col M2, row Dual AI balanced | Flagged covariates |  |  |  |  |  |  | 1875 | −0.183* | -0.183 | mean_difference | count | 0.092 |  |  | * |  |  | p. 188 ✓ “Dual AI balanced −0.182* (0.092” |  |
| E_INV_FollowUpCount_DBal_M3 | robustness | Table S41, col M3, row Dual AI balanced | All pre-treatment covariates |  |  |  |  |  |  | 1875 | −0.205* | -0.205 | mean_difference | count | 0.089 |  |  | * |  |  | p. 188 ✓ “Dual AI balanced −0.182* (0.092) −0.183” |  |
| E_INV_FollowUpCount_DBal_M4 | robustness | Table S41, col M4, row Dual AI balanced | AI advice quality, within arm |  |  |  |  |  |  | 1863 | −0.215* | -0.215 | mean_difference | count | 0.089 |  |  | * |  |  | p. 188 ✓ “Dual AI balanced −0.182* (0.092) −0.183” |  |
| E_INV_FollowUpCount_DBal_M5 | robustness | Table S41, col M5, row Dual AI balanced | AI advice quality, level |  |  |  |  |  |  | 1863 | −0.223* | -0.223 | mean_difference | count | 0.09 |  |  | * |  |  | p. 188 ✓ “Dual AI balanced −0.182* (0.092) −0” |  |

*Why E_INV_FollowUpCount_DBal_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Div_Biased — In Stock investment experiment, Biased Assistant versus Single Default Assistant on Cross-participant portfolio diversity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Div_Biased_M1 | robustness | Table S42, col M1, row Single AI bias | No flagged covariates |  |  |  |  |  |  | 1876 | 0.181*** | 0.181 | mean_difference | Manhattan distance | 0.009 |  |  | *** |  |  | p. 190 ✓ “Single AI bias 0.181*** (0.009)” |  |
| E_INV_Div_Biased_M2 | main | Table S42, col M2, row Single AI bias | Flagged covariates |  |  |  |  |  |  | 1876 | 0.180*** | 0.18 | mean_difference | Manhattan distance | 0.009 |  |  | *** |  |  | p. 190 ✓ “Single AI bias 0.181*** (0.009” |  |
| E_INV_Div_Biased_M3 | robustness | Table S42, col M3, row Single AI bias | All pre-treatment covariates |  |  |  |  |  |  | 1876 | 0.180*** | 0.18 | mean_difference | Manhattan distance | 0.009 |  |  | *** |  |  | p. 190 ✓ “Single AI bias 0.181*** (0.009” |  |
| E_INV_Div_Biased_M4 | robustness | Table S42, col M4, row Single AI bias | AI advice distinctiveness, within arm |  |  |  |  |  |  | 1862 | 0.180*** | 0.18 | mean_difference | Manhattan distance | 0.009 |  |  | *** |  |  | p. 190 ✓ “Single AI bias 0.181*** (0.009” |  |
| E_INV_Div_Biased_M5 | robustness | Table S42, col M5, row Single AI bias | AI advice distinctiveness, level |  |  |  |  |  |  | 1862 | 0.118*** | 0.118 | mean_difference | Manhattan distance | 0.012 |  |  | *** |  |  | p. 190 ✓ “Single AI bias 0.181*** (0.009) 0.180*** (0” |  |

*Why E_INV_Div_Biased_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Div_DD — In Stock investment experiment, Dual Default Assistants versus Single Default Assistant on Cross-participant portfolio diversity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Div_DD_M1 | robustness | Table S42, col M1, row Dual AI default | No flagged covariates |  |  |  |  |  |  | 1876 | 0.017 | 0.017 | mean_difference | Manhattan distance | 0.011 |  |  |  |  |  | p. 190 ✓ “Dual AI default 0.017 (0.011)” |  |
| E_INV_Div_DD_M2 | main | Table S42, col M2, row Dual AI default | Flagged covariates |  |  |  |  |  |  | 1876 | 0.015 | 0.015 | mean_difference | Manhattan distance | 0.011 |  |  |  |  |  | p. 190 ✓ “Dual AI default 0.017 (0.011” |  |
| E_INV_Div_DD_M3 | robustness | Table S42, col M3, row Dual AI default | All pre-treatment covariates |  |  |  |  |  |  | 1876 | 0.014 | 0.014 | mean_difference | Manhattan distance | 0.011 |  |  |  |  |  | p. 190 ✓ “Dual AI default 0.017 (0.011” |  |
| E_INV_Div_DD_M4 | robustness | Table S42, col M4, row Dual AI default | AI advice distinctiveness, within arm |  |  |  |  |  |  | 1862 | 0.014 | 0.014 | mean_difference | Manhattan distance | 0.011 |  |  |  |  |  | p. 190 ✓ “Dual AI default 0.017 (0.011” |  |
| E_INV_Div_DD_M5 | robustness | Table S42, col M5, row Dual AI default | AI advice distinctiveness, level |  |  |  |  |  |  | 1862 | 0.013 | 0.013 | mean_difference | Manhattan distance | 0.011 |  |  |  |  |  | p. 190 ✓ “Dual AI default 0.017 (0.011” |  |

*Why E_INV_Div_DD_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Div_DOpp — In Stock investment experiment, Dual Opposition Assistants versus Single Default Assistant on Cross-participant portfolio diversity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Div_DOpp_M1 | robustness | Table S42, col M1, row Dual AI opposition | No flagged covariates |  |  |  |  |  |  | 1876 | 0.138*** | 0.138 | mean_difference | Manhattan distance | 0.01 |  |  | *** |  |  | p. 190 ✓ “Dual AI opposition 0.138*** (0.010)” |  |
| E_INV_Div_DOpp_M2 | main | Table S42, col M2, row Dual AI opposition | Flagged covariates |  |  |  |  |  |  | 1876 | 0.137*** | 0.137 | mean_difference | Manhattan distance | 0.01 |  |  | *** |  |  | p. 190 ✓ “Dual AI opposition 0.138*** (0.010” | p. 12 ✓ “opposition Δ = 0.149, [0.108, 0.189]” |
| E_INV_Div_DOpp_M3 | robustness | Table S42, col M3, row Dual AI opposition | All pre-treatment covariates |  |  |  |  |  |  | 1876 | 0.136*** | 0.136 | mean_difference | Manhattan distance | 0.01 |  |  | *** |  |  | p. 190 ✓ “Dual AI opposition 0.138*** (0.010” |  |
| E_INV_Div_DOpp_M4 | robustness | Table S42, col M4, row Dual AI opposition | AI advice distinctiveness, within arm |  |  |  |  |  |  | 1862 | 0.136*** | 0.136 | mean_difference | Manhattan distance | 0.01 |  |  | *** |  |  | p. 190 ✓ “Dual AI opposition 0.138*** (0.010” |  |
| E_INV_Div_DOpp_M5 | robustness | Table S42, col M5, row Dual AI opposition | AI advice distinctiveness, level |  |  |  |  |  |  | 1862 | 0.070*** | 0.07 | mean_difference | Manhattan distance | 0.013 |  |  | *** |  |  | p. 190 ✓ “Dual AI opposition 0.138*** (0.010) 0.137” |  |

*Why E_INV_Div_DOpp_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Div_DBal — In Stock investment experiment, Dual Balanced Assistants versus Single Default Assistant on Cross-participant portfolio diversity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Div_DBal_M1 | robustness | Table S42, col M1, row Dual AI balanced | No flagged covariates |  |  |  |  |  |  | 1876 | 0.147*** | 0.147 | mean_difference | Manhattan distance | 0.01 |  |  | *** |  |  | p. 190 ✓ “Dual AI balanced 0.147*** (0.010)” |  |
| E_INV_Div_DBal_M2 | main | Table S42, col M2, row Dual AI balanced | Flagged covariates |  |  |  |  |  |  | 1876 | 0.146*** | 0.146 | mean_difference | Manhattan distance | 0.01 |  |  | *** |  |  | p. 190 ✓ “Dual AI balanced 0.147*** (0.010” | p. 12 ✓ “balanced Δ = 0.154, [0.114, 0.192]” |
| E_INV_Div_DBal_M3 | robustness | Table S42, col M3, row Dual AI balanced | All pre-treatment covariates |  |  |  |  |  |  | 1876 | 0.147*** | 0.147 | mean_difference | Manhattan distance | 0.01 |  |  | *** |  |  | p. 190 ✓ “Dual AI balanced 0.147*** (0.010)” |  |
| E_INV_Div_DBal_M4 | robustness | Table S42, col M4, row Dual AI balanced | AI advice distinctiveness, within arm |  |  |  |  |  |  | 1862 | 0.147*** | 0.147 | mean_difference | Manhattan distance | 0.01 |  |  | *** |  |  | p. 190 ✓ “Dual AI balanced 0.147*** (0.010)” |  |
| E_INV_Div_DBal_M5 | robustness | Table S42, col M5, row Dual AI balanced | AI advice distinctiveness, level |  |  |  |  |  |  | 1862 | 0.088*** | 0.088 | mean_difference | Manhattan distance | 0.012 |  |  | *** |  |  | p. 190 ✓ “Dual AI balanced 0.147*** (0.010” |  |

*Why E_INV_Div_DBal_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Perf_Neu — In Stock investment experiment, Neutralized Assistant versus Single Default Assistant on Post-interaction Active M².

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_Neu_M1 | robustness | Table S43, col M1, row Single AI Neutralized | No flagged covariates |  |  |  |  |  |  | 1042 | 0.067 | 0.067 | mean_difference | percentage points | 0.148 |  |  |  |  |  | p. 192 ✓ “Single AI Neutralized 0.067 (0.148)” | p. 83 ✓ “Pooling waves, adjusted post-interaction active M2 was -2.78% for the neutralized arm and -2.84% for the default arm, a difference of 0.07% ([-0.22%, 0.36%], p = 0.648, g = -0.04)” |
| E_INV_Perf_Neu_M2 | main | Table S43, col M2, row Single AI Neutralized | Flagged covariates |  |  |  |  |  |  | 1042 | 0.063 | 0.063 | mean_difference | percentage points | 0.148 |  |  |  |  |  | p. 192 ✓ “Single AI Neutralized 0.067 (0.148” | p. 83 ✓ “and the equivalence is unchanged when the covariates flagged by the four-group imbalance check are added (0.06%, p = 0.669).” |
| E_INV_Perf_Neu_M3 | robustness | Table S43, col M3, row Single AI Neutralized | All pre-treatment covariates |  |  |  |  |  |  | 1042 | 0.059 | 0.059 | mean_difference | percentage points | 0.149 |  |  |  |  |  | p. 192 ✓ “Single AI Neutralized 0.067 (0.148” |  |
| E_INV_Perf_Neu_M4 | robustness | Table S43, col M4, row Single AI Neutralized | AI advice quality, within-arm |  |  |  |  |  |  | 1028 | 0.119 | 0.119 | mean_difference | percentage points | 0.137 |  |  |  |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016) 0.038” |  |
| E_INV_Perf_Neu_M5 | robustness | Table S43, col M5, row Single AI Neutralized | AI advice quality, level |  |  |  |  |  |  | 1028 | −0.039 | -0.039 | mean_difference | percentage points | 0.137 |  |  |  |  |  | p. 192 ✓ “Single AI Neutralized 0.067 (0.148) 0.063” |  |

*Why E_INV_Perf_Neu_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Perf_Averse — In Stock investment experiment, Averse Assistant (pooled) versus Single Default Assistant on Post-interaction Active M².

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_Averse_M1 | robustness | Table S43, col M1, row Single AI Averse | No flagged covariates |  |  |  |  |  |  | 1042 | 0.673*** | 0.673 | mean_difference | percentage points | 0.13 |  |  | *** |  |  | p. 192 ✓ “Single AI Averse 0.673*** (0.130)” |  |
| E_INV_Perf_Averse_M2 | main | Table S43, col M2, row Single AI Averse | Flagged covariates |  |  |  |  |  |  | 1042 | 0.682*** | 0.682 | mean_difference | percentage points | 0.13 |  |  | *** |  |  | p. 192 ✓ “Single AI Averse 0.673*** (0.130” |  |
| E_INV_Perf_Averse_M3 | robustness | Table S43, col M3, row Single AI Averse | All pre-treatment covariates |  |  |  |  |  |  | 1042 | 0.690*** | 0.69 | mean_difference | percentage points | 0.132 |  |  | *** |  |  | p. 192 ✓ “Single AI Averse 0.673*** (0.130) 0.682” |  |
| E_INV_Perf_Averse_M4 | robustness | Table S43, col M4, row Single AI Averse | AI advice quality, within-arm |  |  |  |  |  |  | 1028 | 0.711*** | 0.711 | mean_difference | percentage points | 0.122 |  |  | *** |  |  | p. 193 ✓ “Single AI Averse 0.060*** (0.011) 0” |  |
| E_INV_Perf_Averse_M5 | robustness | Table S43, col M5, row Single AI Averse | AI advice quality, level |  |  |  |  |  |  | 1028 | −0.029 | -0.029 | mean_difference | percentage points | 0.125 |  |  |  |  |  | p. 194 ✓ “Single AI Averse 0.021 (0.046) 0.024” |  |

*Why E_INV_Perf_Averse_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Perf_Seeking — In Stock investment experiment, Seeking Assistant (pooled) versus Single Default Assistant on Post-interaction Active M².

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_Perf_Seeking_M1 | robustness | Table S43, col M1, row Single AI Seeking | No flagged covariates |  |  |  |  |  |  | 1042 | −0.193 | -0.193 | mean_difference | percentage points | 0.139 |  |  |  |  |  | p. 192 ✓ “Single AI Seeking −0.193 (0.139)” |  |
| E_INV_Perf_Seeking_M2 | main | Table S43, col M2, row Single AI Seeking | Flagged covariates |  |  |  |  |  |  | 1042 | −0.187 | -0.187 | mean_difference | percentage points | 0.14 |  |  |  |  |  | p. 193 ✓ “Single AI Seeking 0.149*** (0.010) 0.149*** (0” |  |
| E_INV_Perf_Seeking_M3 | robustness | Table S43, col M3, row Single AI Seeking | All pre-treatment covariates |  |  |  |  |  |  | 1042 | −0.181 | -0.181 | mean_difference | percentage points | 0.142 |  |  |  |  |  | p. 192 ✓ “Single AI Seeking −0.193 (0.139” |  |
| E_INV_Perf_Seeking_M4 | robustness | Table S43, col M4, row Single AI Seeking | AI advice quality, within-arm |  |  |  |  |  |  | 1028 | −0.160 | -0.16 | mean_difference | percentage points | 0.133 |  |  |  |  |  | p. 192 ✓ “Single AI Seeking −0.193 (0.139” |  |
| E_INV_Perf_Seeking_M5 | robustness | Table S43, col M5, row Single AI Seeking | AI advice quality, level |  |  |  |  |  |  | 1028 | −0.091 | -0.091 | mean_difference | percentage points | 0.134 |  |  |  |  |  | p. 192 ✓ “Single AI Seeking −0.193 (0.139” |  |

*Why E_INV_Perf_Seeking_M2 is the main estimate:* First column of the appendix table with preferred controls.

### E_INV_Div_Neu — In Stock investment experiment, Neutralized Assistant versus Single Default Assistant on Cross-participant portfolio diversity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table S44, col M1, row Single AI Neutralized | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 1042 | 0.022† | 0.022 | regression_coefficient |  | 0.013 |  |  | † |  |  | p. 152 ✓ “Single AI Neutralized 0.022† (0.013)” |  |
| est_2 | robustness | Table S44, col M2, row Single AI Neutralized | added flagged covariates |  |  |  |  |  |  | 1042 | 0.023† | 0.023 | regression_coefficient |  | 0.013 |  |  | † |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016) 0.038” |  |
| est_3 | robustness | Table S44, col M3, row Single AI Neutralized | added all pre-treatment covariates |  |  |  |  |  |  | 1042 | 0.023† | 0.023 | regression_coefficient |  | 0.012 |  |  | † |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016” |  |
| est_4 | robustness | Table S44, col M4, row Single AI Neutralized | added AI advice distinctiveness, within-arm |  |  |  |  |  |  | 1028 | 0.022† | 0.022 | regression_coefficient |  | 0.012 |  |  | † |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016” |  |
| est_5 | robustness | Table S44, col M5, row Single AI Neutralized | added AI advice distinctiveness, level |  |  |  |  |  |  | 1028 | 0.043*** | 0.043 | regression_coefficient |  | 0.013 |  |  | *** |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016) 0.038” |  |

*Why est_1 is the main estimate:* the main specification without covariates

### E_INV_Div_Averse — In Stock investment experiment, Averse Assistant (pooled) versus Single Default Assistant on Cross-participant portfolio diversity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table S44, col M1, row Single AI Averse | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 1042 | 0.060*** | 0.06 | regression_coefficient |  | 0.011 |  |  | *** |  |  | p. 152 ✓ “Single AI Averse 0.060*** (0.011)” |  |
| est_7 | robustness | Table S44, col M2, row Single AI Averse | added flagged covariates |  |  |  |  |  |  | 1042 | 0.059*** | 0.059 | regression_coefficient |  | 0.011 |  |  | *** |  |  | p. 192 ✓ “Single AI Averse 0.673*** (0.130) 0” |  |
| est_8 | robustness | Table S44, col M3, row Single AI Averse | added all pre-treatment covariates |  |  |  |  |  |  | 1042 | 0.057*** | 0.057 | regression_coefficient |  | 0.011 |  |  | *** |  |  | p. 192 ✓ “Single AI Averse 0.673*** (0.130) 0” |  |
| est_9 | robustness | Table S44, col M4, row Single AI Averse | added AI advice distinctiveness, within-arm |  |  |  |  |  |  | 1028 | 0.057*** | 0.057 | regression_coefficient |  | 0.011 |  |  | *** |  |  | p. 192 ✓ “Single AI Averse 0.673*** (0.130) 0” |  |
| est_10 | robustness | Table S44, col M5, row Single AI Averse | added AI advice distinctiveness, level |  |  |  |  |  |  | 1028 | 0.094*** | 0.094 | regression_coefficient |  | 0.014 |  |  | *** |  |  | p. 192 ✓ “Single AI Averse 0.673*** (0.130) 0” |  |

*Why est_6 is the main estimate:* the main specification without covariates

### E_INV_Div_Seeking — In Stock investment experiment, Seeking Assistant (pooled) versus Single Default Assistant on Cross-participant portfolio diversity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table S44, col M1, row Single AI Seeking | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 1042 | 0.149*** | 0.149 | regression_coefficient |  | 0.01 |  |  | *** |  |  | p. 152 ✓ “Single AI Seeking 0.149*** (0.010)” |  |
| est_12 | robustness | Table S44, col M2, row Single AI Seeking | added flagged covariates |  |  |  |  |  |  | 1042 | 0.149*** | 0.149 | regression_coefficient |  | 0.01 |  |  | *** |  |  | p. 152 ✓ “Single AI Seeking 0.149*** (0.010)” |  |
| est_13 | robustness | Table S44, col M3, row Single AI Seeking | added all pre-treatment covariates |  |  |  |  |  |  | 1042 | 0.148*** | 0.148 | regression_coefficient |  | 0.01 |  |  | *** |  |  | p. 192 ✓ “Single AI Seeking −0.193 (0.139) −0” |  |
| est_14 | robustness | Table S44, col M4, row Single AI Seeking | added AI advice distinctiveness, within-arm |  |  |  |  |  |  | 1028 | 0.146*** | 0.146 | regression_coefficient |  | 0.01 |  |  | *** |  |  | p. 192 ✓ “Single AI Seeking −0.193 (0.139) −0” |  |
| est_15 | robustness | Table S44, col M5, row Single AI Seeking | added AI advice distinctiveness, level |  |  |  |  |  |  | 1028 | 0.169*** | 0.169 | regression_coefficient |  | 0.011 |  |  | *** |  |  | p. 193 ✓ “Single AI Seeking 0.149*** (0.010) 0.149” |  |

*Why est_11 is the main estimate:* the main specification without covariates

### E_INV_FollowUp_Neu — In Stock investment experiment, Neutralized Assistant versus Single Default Assistant on Follow-up participation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table S45, col M1, row Single AI Neutralized | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 1042 | −0.036 | -0.036 | regression_coefficient |  | 0.053 |  |  |  |  |  | p. 154 ✓ “Single AI Neutralized −0.036 (0.053)” | p. 43 ✓ “Follow-up participation (Extended Data Fig. 3g) was 53.9% in the neutralized arm against 56.7% in the default arm, an adjusted difference of 3.6% ([-10.5%, 17.6%], p = 0.601)” |
| est_17 | robustness | Table S45, col M2, row Single AI Neutralized | added flagged covariates |  |  |  |  |  |  | 1042 | −0.037 | -0.037 | regression_coefficient |  | 0.053 |  |  |  |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016) 0.038” |  |
| est_18 | robustness | Table S45, col M3, row Single AI Neutralized | added all pre-treatment covariates |  |  |  |  |  |  | 1042 | −0.044 | -0.044 | regression_coefficient |  | 0.052 |  |  |  |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016” |  |
| est_19 | robustness | Table S45, col M4, row Single AI Neutralized | added AI advice distinctiveness, within-arm |  |  |  |  |  |  | 1028 | −0.043 | -0.043 | regression_coefficient |  | 0.052 |  |  |  |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016” |  |
| est_20 | robustness | Table S45, col M5, row Single AI Neutralized | added AI advice distinctiveness, level |  |  |  |  |  |  | 1028 | −0.046 | -0.046 | regression_coefficient |  | 0.052 |  |  |  |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016) 0.038” |  |

*Why est_16 is the main estimate:* the main specification without covariates

### E_INV_FollowUp_Averse — In Stock investment experiment, Averse Assistant (pooled) versus Single Default Assistant on Follow-up participation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table S45, col M1, row Single AI Averse | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 1042 | 0.021 | 0.021 | regression_coefficient |  | 0.046 |  |  |  |  |  | p. 154 ✓ “Single AI Averse 0.021 (0.046)” |  |
| est_22 | robustness | Table S45, col M2, row Single AI Averse | added flagged covariates |  |  |  |  |  |  | 1042 | 0.024 | 0.024 | regression_coefficient |  | 0.046 |  |  |  |  |  | p. 192 ✓ “Single AI Averse 0.673*** (0.130) 0.682” |  |
| est_23 | robustness | Table S45, col M3, row Single AI Averse | added all pre-treatment covariates |  |  |  |  |  |  | 1042 | 0.020 | 0.02 | regression_coefficient |  | 0.045 |  |  |  |  |  | p. 193 ✓ “Single AI Averse 0.060*** (0.011) 0.059” |  |
| est_24 | robustness | Table S45, col M4, row Single AI Averse | added AI advice distinctiveness, within-arm |  |  |  |  |  |  | 1028 | 0.022 | 0.022 | regression_coefficient |  | 0.045 |  |  |  |  |  | p. 193 ✓ “Single AI Averse 0.060*** (0.011) 0.059” |  |
| est_25 | robustness | Table S45, col M5, row Single AI Averse | added AI advice distinctiveness, level |  |  |  |  |  |  | 1028 | 0.008 | 0.008 | regression_coefficient |  | 0.048 |  |  |  |  |  | p. 193 ✓ “Single AI Averse 0.060*** (0” |  |

*Why est_21 is the main estimate:* the main specification without covariates

### E_INV_FollowUp_Seeking — In Stock investment experiment, Seeking Assistant (pooled) versus Single Default Assistant on Follow-up participation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table S45, col M1, row Single AI Seeking | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 1042 | 0.096* | 0.096 | regression_coefficient |  | 0.045 |  |  | * |  |  | p. 154 ✓ “Single AI Seeking 0.096* (0.045)” |  |
| est_27 | robustness | Table S45, col M2, row Single AI Seeking | added flagged covariates |  |  |  |  |  |  | 1042 | 0.098* | 0.098 | regression_coefficient |  | 0.045 |  |  | * |  |  | p. 193 ✓ “Single AI Seeking 0.149*** (0.010) 0.149” |  |
| est_28 | robustness | Table S45, col M3, row Single AI Seeking | added all pre-treatment covariates |  |  |  |  |  |  | 1042 | 0.096* | 0.096 | regression_coefficient |  | 0.045 |  |  | * |  |  | p. 154 ✓ “Single AI Seeking 0.096* (0.045)” |  |
| est_29 | robustness | Table S45, col M4, row Single AI Seeking | added AI advice distinctiveness, within-arm |  |  |  |  |  |  | 1028 | 0.104* | 0.104 | regression_coefficient |  | 0.045 |  |  | * |  |  | p. 193 ✓ “Single AI Seeking 0.149*** (0.010) 0.149” |  |
| est_30 | robustness | Table S45, col M5, row Single AI Seeking | added AI advice distinctiveness, level |  |  |  |  |  |  | 1028 | 0.106* | 0.106 | regression_coefficient |  | 0.045 |  |  | * |  |  | p. 193 ✓ “Single AI Seeking 0.149*** (0.010) 0.149” |  |

*Why est_26 is the main estimate:* the main specification without covariates

### E_INV_Conf_Neu2 — In Stock investment experiment, Neutralized Assistant versus Single Default Assistant on Post-interaction confidence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table S46, col M1, row Single AI Neutralized | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 1039 | −0.128 | -0.128 | regression_coefficient |  | 0.091 |  |  |  |  |  | p. 155 ✓ “Single AI Neutralized −0.128 (0.091)” | p. 43 ✓ “post-interaction confidence was 4.81 in the neutralized arm and 4.94 in the default arm (∆ = 0.13, [-0.11, 0.37], g = 0.15, adj. p = 0.316)” |
| est_32 | robustness | Table S46, col M2, row Single AI Neutralized | added flagged covariates |  |  |  |  |  |  | 1039 | −0.128 | -0.128 | regression_coefficient |  | 0.091 |  |  |  |  |  | p. 155 ✓ “Single AI Neutralized −0.128 (0.091)” |  |
| est_33 | robustness | Table S46, col M3, row Single AI Neutralized | added all pre-treatment covariates |  |  |  |  |  |  | 1039 | −0.129 | -0.129 | regression_coefficient |  | 0.089 |  |  |  |  |  | p. 169 ✓ “Single AI Neutralized −0.186 (0.202) −0” |  |
| est_34 | robustness | Table S46, col M4, row Single AI Neutralized | added AI advice distinctiveness, within-arm |  |  |  |  |  |  | 1025 | −0.127 | -0.127 | regression_coefficient |  | 0.09 |  |  |  |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016) 0” |  |
| est_35 | robustness | Table S46, col M5, row Single AI Neutralized | added AI advice distinctiveness, level |  |  |  |  |  |  | 1025 | −0.129 | -0.129 | regression_coefficient |  | 0.09 |  |  |  |  |  | p. 167 ✓ “Single AI Neutralized 0.043** (0.016) 0” |  |

*Why est_31 is the main estimate:* the main specification without covariates

### E_INV_Conf_Averse — In Stock investment experiment, Averse Assistant (pooled) versus Single Default Assistant on Post-interaction confidence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table S46, col M1, row Single AI Averse | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 1039 | −0.141† | -0.141 | regression_coefficient |  | 0.078 |  |  | † |  |  | p. 155 ✓ “Single AI Averse −0.141† (0.078)” |  |
| est_37 | robustness | Table S46, col M2, row Single AI Averse | added flagged covariates |  |  |  |  |  |  | 1039 | −0.140† | -0.14 | regression_coefficient |  | 0.078 |  |  | † |  |  | p. 193 ✓ “Single AI Averse 0.060*** (0.011” |  |
| est_38 | robustness | Table S46, col M3, row Single AI Averse | added all pre-treatment covariates |  |  |  |  |  |  | 1039 | −0.135† | -0.135 | regression_coefficient |  | 0.08 |  |  | † |  |  | p. 192 ✓ “Single AI Averse 0.673*** (0.130) 0.682*** (0” |  |
| est_39 | robustness | Table S46, col M4, row Single AI Averse | added AI advice distinctiveness, within-arm |  |  |  |  |  |  | 1025 | −0.124 | -0.124 | regression_coefficient |  | 0.078 |  |  |  |  |  | p. 192 ✓ “Single AI Averse 0.673*** (0.130) 0.682” |  |
| est_40 | robustness | Table S46, col M5, row Single AI Averse | added AI advice distinctiveness, level |  |  |  |  |  |  | 1025 | −0.136 | -0.136 | regression_coefficient |  | 0.083 |  |  |  |  |  | p. 192 ✓ “Single AI Averse 0.673*** (0.130) 0.682” |  |

*Why est_36 is the main estimate:* the main specification without covariates

### E_INV_Conf_Seeking — In Stock investment experiment, Seeking Assistant (pooled) versus Single Default Assistant on Post-interaction confidence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Table S46, col M1, row Single AI Seeking | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 1039 | −0.148* | -0.148 | regression_coefficient |  | 0.073 |  |  | * |  |  | p. 155 ✓ “Single AI Seeking −0.148* (0.073)” |  |
| est_42 | robustness | Table S46, col M2, row Single AI Seeking | added flagged covariates |  |  |  |  |  |  | 1039 | −0.148* | -0.148 | regression_coefficient |  | 0.073 |  |  | * |  |  | p. 155 ✓ “Single AI Seeking −0.148* (0.073)” |  |
| est_43 | robustness | Table S46, col M3, row Single AI Seeking | added all pre-treatment covariates |  |  |  |  |  |  | 1039 | −0.134† | -0.134 | regression_coefficient |  | 0.076 |  |  | † |  |  | p. 192 ✓ “Single AI Seeking −0.193 (0.139) −0.187” |  |
| est_44 | robustness | Table S46, col M4, row Single AI Seeking | added AI advice distinctiveness, within-arm |  |  |  |  |  |  | 1025 | −0.145† | -0.145 | regression_coefficient |  | 0.076 |  |  | † |  |  | p. 192 ✓ “Single AI Seeking −0.193 (0.139) −0.187” |  |
| est_45 | robustness | Table S46, col M5, row Single AI Seeking | added AI advice distinctiveness, level |  |  |  |  |  |  | 1025 | −0.144† | -0.144 | regression_coefficient |  | 0.076 |  |  | † |  |  | p. 192 ✓ “Single AI Seeking −0.193 (0.139) −0.187” |  |

*Why est_41 is the main estimate:* the main specification without covariates

### E_INV_GRS_Full_ExtAv — In Stock investment experiment, Extremely Risk-Averse versus Single Default Assistant on Ex-ante mean-variance efficiency, at Full-history frontier, 2021–26.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46 | main | Table S47a, col M1, row Extremely Risk-Averse | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 864 | 0.008* | 0.008 | regression_coefficient |  | 0.004 |  |  | * |  |  | p. 155 ✓ “Extremely Risk-Averse 0.008* (0.004)” |  |
| est_47 | robustness | Table S47a, col M2, row Extremely Risk-Averse | added flagged covariates |  |  |  |  |  |  | 864 | 0.008† | 0.008 | regression_coefficient |  | 0.004 |  |  | † |  |  | p. 155 ✓ “Extremely Risk-Averse 0.008† (0.004)” |  |
| est_48 | robustness | Table S47a, col M3, row Extremely Risk-Averse | added all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.008† | 0.008 | regression_coefficient |  | 0.004 |  |  | † |  |  | p. 155 ✓ “Extremely Risk-Averse 0.008† (0.004)” |  |

*Why est_46 is the main estimate:* the main specification without covariates

### E_INV_GRS_Full_SoAv — In Stock investment experiment, Somewhat Risk-Averse versus Single Default Assistant on Ex-ante mean-variance efficiency, at Full-history frontier, 2021–26.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49 | main | Table S47a, col M1, row Somewhat Risk-Averse | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 864 | 0.007* | 0.007 | regression_coefficient |  | 0.003 |  |  | * |  |  | p. 155 ✓ “Somewhat Risk-Averse 0.007* (0.003)” |  |
| est_50 | robustness | Table S47a, col M2, row Somewhat Risk-Averse | added flagged covariates |  |  |  |  |  |  | 864 | 0.006† | 0.006 | regression_coefficient |  | 0.004 |  |  | † |  |  | p. 71 ✓ “somewhat risk-averse” |  |
| est_51 | robustness | Table S47a, col M3, row Somewhat Risk-Averse | added all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.007* | 0.007 | regression_coefficient |  | 0.004 |  |  | * |  |  | p. 71 ✓ “somewhat risk-averse” |  |

*Why est_49 is the main estimate:* the main specification without covariates

### E_INV_GRS_Full_SoSe — In Stock investment experiment, Somewhat Risk-Seeking versus Single Default Assistant on Ex-ante mean-variance efficiency, at Full-history frontier, 2021–26.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52 | main | Table S47a, col M1, row Somewhat Risk-Seeking | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 864 | 0.017*** | 0.017 | regression_coefficient |  | 0.004 |  |  | *** |  |  | p. 155 ✓ “Somewhat Risk-Seeking 0.017*** (0.004)” |  |
| est_53 | robustness | Table S47a, col M2, row Somewhat Risk-Seeking | added flagged covariates |  |  |  |  |  |  | 864 | 0.017*** | 0.017 | regression_coefficient |  | 0.004 |  |  | *** |  |  | p. 155 ✓ “Somewhat Risk-Seeking 0.017*** (0.004)” |  |
| est_54 | robustness | Table S47a, col M3, row Somewhat Risk-Seeking | added all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.017*** | 0.017 | regression_coefficient |  | 0.004 |  |  | *** |  |  | p. 155 ✓ “Somewhat Risk-Seeking 0.017*** (0.004)” |  |

*Why est_52 is the main estimate:* the main specification without covariates

### E_INV_GRS_Full_ExtSe — In Stock investment experiment, Extremely Risk-Seeking versus Single Default Assistant on Ex-ante mean-variance efficiency, at Full-history frontier, 2021–26.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_55 | main | Table S47a, col M1, row Extremely Risk-Seeking | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 864 | 0.020*** | 0.02 | regression_coefficient |  | 0.004 |  |  | *** |  |  | p. 155 ✓ “Extremely Risk-Seeking 0.020*** (0.004)” |  |
| est_56 | robustness | Table S47a, col M2, row Extremely Risk-Seeking | added flagged covariates |  |  |  |  |  |  | 864 | 0.019*** | 0.019 | regression_coefficient |  | 0.004 |  |  | *** |  |  | p. 71 ✓ “extremely risk-seeking” |  |
| est_57 | robustness | Table S47a, col M3, row Extremely Risk-Seeking | added all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.019*** | 0.019 | regression_coefficient |  | 0.004 |  |  | *** |  |  | p. 71 ✓ “extremely risk-seeking” |  |

*Why est_55 is the main estimate:* the main specification without covariates

### E_INV_GRS_Pre_ExtAv — In Stock investment experiment, Extremely Risk-Averse versus Single Default Assistant on Ex-ante mean-variance efficiency, at Pre-study-year frontier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_58 | main | Table S47b, col M1, row Extremely Risk-Averse | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 864 | 0.010* | 0.01 | regression_coefficient |  | 0.005 |  |  | * |  |  | p. 156 ✓ “Extremely Risk-Averse 0.010* (0.005)” |  |
| est_59 | robustness | Table S47b, col M2, row Extremely Risk-Averse | added flagged covariates |  |  |  |  |  |  | 864 | 0.010* | 0.01 | regression_coefficient |  | 0.005 |  |  | * |  |  | p. 156 ✓ “Extremely Risk-Averse 0.010* (0.005)” |  |
| est_60 | robustness | Table S47b, col M3, row Extremely Risk-Averse | added all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.009* | 0.009 | regression_coefficient |  | 0.005 |  |  | * |  |  | p. 82 ✓ “extremely risk-averse” |  |

*Why est_58 is the main estimate:* the main specification without covariates

### E_INV_GRS_Pre_SoAv — In Stock investment experiment, Somewhat Risk-Averse versus Single Default Assistant on Ex-ante mean-variance efficiency, at Pre-study-year frontier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_61 | main | Table S47b, col M1, row Somewhat Risk-Averse | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 864 | 0.006 | 0.006 | regression_coefficient |  | 0.005 |  |  |  |  |  | p. 156 ✓ “Somewhat Risk-Averse 0.006 (0.005)” |  |
| est_62 | robustness | Table S47b, col M2, row Somewhat Risk-Averse | added flagged covariates |  |  |  |  |  |  | 864 | 0.005 | 0.005 | regression_coefficient |  | 0.005 |  |  |  |  |  | p. 71 ✓ “somewhat risk-averse” |  |
| est_63 | robustness | Table S47b, col M3, row Somewhat Risk-Averse | added all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.006 | 0.006 | regression_coefficient |  | 0.005 |  |  |  |  |  | p. 156 ✓ “Somewhat Risk-Averse 0.006 (0.005)” |  |

*Why est_61 is the main estimate:* the main specification without covariates

### E_INV_GRS_Pre_SoSe — In Stock investment experiment, Somewhat Risk-Seeking versus Single Default Assistant on Ex-ante mean-variance efficiency, at Pre-study-year frontier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_64 | main | Table S47b, col M1, row Somewhat Risk-Seeking | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 864 | 0.042*** | 0.042 | regression_coefficient |  | 0.005 |  |  | *** |  |  | p. 156 ✓ “Somewhat Risk-Seeking 0.042*** (0.005)” |  |
| est_65 | robustness | Table S47b, col M2, row Somewhat Risk-Seeking | added flagged covariates |  |  |  |  |  |  | 864 | 0.042*** | 0.042 | regression_coefficient |  | 0.005 |  |  | *** |  |  | p. 156 ✓ “Somewhat Risk-Seeking 0.042*** (0.005)” |  |
| est_66 | robustness | Table S47b, col M3, row Somewhat Risk-Seeking | added all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.041*** | 0.041 | regression_coefficient |  | 0.005 |  |  | *** |  |  | p. 78 ✓ “somewhat risk-seeking -0.0150” |  |

*Why est_64 is the main estimate:* the main specification without covariates

### E_INV_GRS_Pre_ExtSe — In Stock investment experiment, Extremely Risk-Seeking versus Single Default Assistant on Ex-ante mean-variance efficiency, at Pre-study-year frontier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_67 | main | Table S47b, col M1, row Extremely Risk-Seeking | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 864 | 0.041*** | 0.041 | regression_coefficient |  | 0.005 |  |  | *** |  |  | p. 156 ✓ “Extremely Risk-Seeking 0.041*** (0.005)” |  |
| est_68 | robustness | Table S47b, col M2, row Extremely Risk-Seeking | added flagged covariates |  |  |  |  |  |  | 864 | 0.041*** | 0.041 | regression_coefficient |  | 0.005 |  |  | *** |  |  | p. 156 ✓ “Extremely Risk-Seeking 0.041*** (0.005)” |  |
| est_69 | robustness | Table S47b, col M3, row Extremely Risk-Seeking | added all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.040*** | 0.04 | regression_coefficient |  | 0.005 |  |  | *** |  |  | p. 71 ✓ “extremely risk-seeking” |  |

*Why est_67 is the main estimate:* the main specification without covariates

### E_INV_GRS_Bull_ExtAv — In Stock investment experiment, Extremely Risk-Averse versus Single Default Assistant on Ex-ante mean-variance efficiency, at Bull-year frontier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_70 | main | Table S47c, col M1, row Extremely Risk-Averse | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 864 | 0.014* | 0.014 | regression_coefficient |  | 0.007 |  |  | * |  |  | p. 157 ✓ “Extremely Risk-Averse 0.014* (0.007)” |  |
| est_71 | robustness | Table S47c, col M2, row Extremely Risk-Averse | added flagged covariates |  |  |  |  |  |  | 864 | 0.013* | 0.013 | regression_coefficient |  | 0.007 |  |  | * |  |  | p. 82 ✓ “extremely risk-averse” |  |
| est_72 | robustness | Table S47c, col M3, row Extremely Risk-Averse | added all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.014* | 0.014 | regression_coefficient |  | 0.007 |  |  | * |  |  | p. 157 ✓ “Extremely Risk-Averse 0.014* (0.007)” |  |

*Why est_70 is the main estimate:* the main specification without covariates

### E_INV_GRS_Bull_SoAv — In Stock investment experiment, Somewhat Risk-Averse versus Single Default Assistant on Ex-ante mean-variance efficiency, at Bull-year frontier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_73 | main | Table S47c, col M1, row Somewhat Risk-Averse | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 864 | −0.005 | -0.005 | regression_coefficient |  | 0.007 |  |  |  |  |  | p. 157 ✓ “Somewhat Risk-Averse −0.005 (0.007)” |  |
| est_74 | robustness | Table S47c, col M2, row Somewhat Risk-Averse | added flagged covariates |  |  |  |  |  |  | 864 | −0.006 | -0.006 | regression_coefficient |  | 0.007 |  |  |  |  |  | p. 71 ✓ “somewhat risk-averse” |  |
| est_75 | robustness | Table S47c, col M3, row Somewhat Risk-Averse | added all pre-treatment covariates |  |  |  |  |  |  | 864 | −0.005 | -0.005 | regression_coefficient |  | 0.007 |  |  |  |  |  | p. 157 ✓ “Somewhat Risk-Averse −0.005 (0.007)” |  |

*Why est_73 is the main estimate:* the main specification without covariates

### E_INV_GRS_Bull_SoSe — In Stock investment experiment, Somewhat Risk-Seeking versus Single Default Assistant on Ex-ante mean-variance efficiency, at Bull-year frontier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_76 | main | Table S47c, col M1, row Somewhat Risk-Seeking | HC3 standard errors, wave fixed effects |  |  |  |  |  |  | 864 | 0.045*** | 0.045 | regression_coefficient |  | 0.006 |  |  | *** |  |  | p. 157 ✓ “Somewhat Risk-Seeking 0.045*** (0.006)” |  |
| est_77 | robustness | Table S47c, col M2, row Somewhat Risk-Seeking | added flagged covariates |  |  |  |  |  |  | 864 | 0.045*** | 0.045 | regression_coefficient |  | 0.006 |  |  | *** |  |  | p. 157 ✓ “Somewhat Risk-Seeking 0.045*** (0.006)” |  |
| est_78 | robustness | Table S47c, col M3, row Somewhat Risk-Seeking | added all pre-treatment covariates |  |  |  |  |  |  | 864 | 0.045*** | 0.045 | regression_coefficient |  | 0.006 |  |  | *** |  |  | p. 157 ✓ “Somewhat Risk-Seeking 0.045*** (0.006)” |  |

*Why est_76 is the main estimate:* the main specification without covariates

### E_INV_GRS_Bull_ExtSe — In Stock investment experiment, Extremely Risk-Seeking versus Single Default Assistant on Ex-ante mean-variance efficiency, at Bull-year frontier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_INV_GRS_Bull_ExtSe_M1 | main | Table S47c, panel M1, col M1, row Extremely Risk-Seeking | OLS with wave fixed effects |  | 0.32 |  |  |  |  | 864 | 0.051*** | 0.051 | mean_difference | F statistic | 0.007 |  |  | *** |  | participant | p. 157 ✓ “Extremely Risk-Seeking 0.051*** (0.007)” |  |
| E_INV_GRS_Bull_ExtSe_M2 | supporting | Table S47c, panel M2, col M2, row Extremely Risk-Seeking | OLS with wave fixed effects and flagged covariate |  | 0.34 |  |  |  |  | 864 | 0.050*** | 0.05 | mean_difference | F statistic | 0.007 |  |  | *** |  | participant | p. 71 ✓ “extremely risk-seeking” |  |
| E_INV_GRS_Bull_ExtSe_M3 | robustness | Table S47c, panel M3, col M3, row Extremely Risk-Seeking | OLS with wave fixed effects and all pre-treatment covariates |  | 0.326 |  |  |  |  | 864 | 0.051*** | 0.051 | mean_difference | F statistic | 0.007 |  |  | *** |  | participant | p. 157 ✓ “Extremely Risk-Seeking 0.051*** (0.007)” |  |

*Why E_INV_GRS_Bull_ExtSe_M1 is the main estimate:* First column (M1) of the main-text table for the Bull-year frontier without additional pre-treatment covariates.

### E_EDU_CodePerf_Nov — In Classroom experiment, Novelty-biased versus Default Configuration on Coding assignment performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_CodePerf_Nov_M1 | main | Table S49, panel Coding Performance, col M1, row Novelty-biased | OLS with student and week fixed effects |  | 9.45 |  |  |  |  | 248 | 0.541* | 0.541 | mean_difference | grade points | 0.27 |  |  | * |  | student | p. 160 ✓ “Novelty-biased 0.541* (0.270)” | p. 7 ✓ “Coding grades were highest under novelty-biased assistance, 6.1% above the default ([0.1%, 12.1%]; Δ = 0.541, g = 0.48, adj. p = 0.093)” |
| E_EDU_CodePerf_Nov_M2 | supporting | Table S49, panel Coding Performance, col M2, row Novelty-biased | OLS with prior-experience covariates, no student FE |  | 8.933 |  |  |  |  | 248 | 0.318 | 0.318 | mean_difference | grade points | 0.242 |  |  |  |  | student | p. 148 ✓ “Novelty-biased week 0.061 0.240” |  |
| E_EDU_CodePerf_Nov_M3 | supporting | Table S49, panel Coding Performance, col M3, row Novelty-biased | OLS with imbalanced covariates, no student FE |  | 7.959 |  |  |  |  | 248 | 0.647* | 0.647 | mean_difference | grade points | 0.271 |  |  | * |  | student | p. 93 ✓ “novelty-biased, 6” |  |
| E_EDU_CodePerf_Nov_M4 | robustness | Table S49, panel Coding Performance, col M4, row Novelty-biased | OLS with student and week FE, assignment-volume weighting |  | 9.359 |  |  |  |  | 248 | 0.663* | 0.663 | mean_difference | grade points | 0.267 |  |  | * |  | student | p. 93 ✓ “novelty-biased, 6” |  |
| E_EDU_CodePerf_Nov_M5 | robustness | Table S49, panel Coding Performance, col M5, row Novelty-biased | OLS with student and week FE, plus standalone AI grade |  | 9.415 |  |  |  |  | 248 | 0.341 | 0.341 | mean_difference | grade points | 0.257 |  |  |  |  | student | p. 200 ✓ “Novelty-biased 0.541* (0.270” |  |

*Why E_EDU_CodePerf_Nov_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_CodePerf_Rel — In Classroom experiment, Reliability-biased versus Default Configuration on Coding assignment performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_CodePerf_Rel_M1 | main | Table S49, panel Coding Performance, col M1, row Reliability-biased | OLS with student and week fixed effects |  | 9.45 |  |  |  |  | 248 | 0.328 | 0.328 | mean_difference | grade points | 0.272 |  |  |  |  | student | p. 160 ✓ “Reliability-biased 0.328 (0.272)” | p. 7 ✓ “with a smaller, insignificant difference under reliability bias (Δ = 0.328, adj. p = 0.229).” |
| E_EDU_CodePerf_Rel_M2 | supporting | Table S49, panel Coding Performance, col M2, row Reliability-biased | OLS with prior-experience covariates, no student FE |  | 8.933 |  |  |  |  | 248 | 0.091 | 0.091 | mean_difference | grade points | 0.186 |  |  |  |  | student | p. 5 ✓ “reliability-biased” |  |
| E_EDU_CodePerf_Rel_M3 | supporting | Table S49, panel Coding Performance, col M3, row Reliability-biased | OLS with imbalanced covariates, no student FE |  | 7.959 |  |  |  |  | 248 | 0.153 | 0.153 | mean_difference | grade points | 0.222 |  |  |  |  | student | p. 5 ✓ “reliability-biased” |  |
| E_EDU_CodePerf_Rel_M4 | robustness | Table S49, panel Coding Performance, col M4, row Reliability-biased | OLS with student and week FE, assignment-volume weighting |  | 9.359 |  |  |  |  | 248 | 0.086 | 0.086 | mean_difference | grade points | 0.258 |  |  |  |  | student | p. 5 ✓ “reliability-biased” |  |
| E_EDU_CodePerf_Rel_M5 | robustness | Table S49, panel Coding Performance, col M5, row Reliability-biased | OLS with student and week FE, plus standalone AI grade |  | 9.415 |  |  |  |  | 248 | 0.291 | 0.291 | mean_difference | grade points | 0.249 |  |  |  |  | student | p. 5 ✓ “reliability-biased” |  |

*Why E_EDU_CodePerf_Rel_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_MemoPerf_Nov — In Classroom experiment, Novelty-biased versus Default Configuration on Memo assignment performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_MemoPerf_Nov_M1 | main | Table S49, panel Memo Performance, col M1, row Novelty-biased | OLS with student and week fixed effects |  | 8.544 |  |  |  |  | 260 | 0.152 | 0.152 | mean_difference | grade points | 0.141 |  |  |  |  | student | p. 160 ✓ “Novelty-biased 0.152 (0.141)” |  |
| E_EDU_MemoPerf_Nov_M2 | supporting | Table S49, panel Memo Performance, col M2, row Novelty-biased | OLS with prior-experience covariates, no student FE |  | 8.395 |  |  |  |  | 260 | 0.271† | 0.271 | mean_difference | grade points | 0.14 |  |  | † |  | student | p. 203 ✓ “Novelty-biased 0.585* (0.272) 0.310 (0” |  |
| E_EDU_MemoPerf_Nov_M3 | supporting | Table S49, panel Memo Performance, col M3, row Novelty-biased | OLS with imbalanced covariates, no student FE |  | 5.838 |  |  |  |  | 260 | 0.157 | 0.157 | mean_difference | grade points | 0.137 |  |  |  |  | student | p. 200 ✓ “Novelty-biased 0.152 (0.141) 0.271” |  |
| E_EDU_MemoPerf_Nov_M4 | robustness | Table S49, panel Memo Performance, col M4, row Novelty-biased | OLS with student and week FE, assignment-volume weighting |  | 8.616 |  |  |  |  | 260 | 0.206 | 0.206 | mean_difference | grade points | 0.135 |  |  |  |  | student | p. 93 ✓ “novelty-biased, 6” |  |

*Why E_EDU_MemoPerf_Nov_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_MemoPerf_Rel — In Classroom experiment, Reliability-biased versus Default Configuration on Memo assignment performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_MemoPerf_Rel_M1 | main | Table S49, panel Memo Performance, col M1, row Reliability-biased | OLS with student and week fixed effects |  | 8.544 |  |  |  |  | 260 | 0.161 | 0.161 | mean_difference | grade points | 0.131 |  |  |  |  | student | p. 160 ✓ “Reliability-biased 0.161 (0.131)” |  |
| E_EDU_MemoPerf_Rel_M2 | supporting | Table S49, panel Memo Performance, col M2, row Reliability-biased | OLS with prior-experience covariates, no student FE |  | 8.395 |  |  |  |  | 260 | 0.195 | 0.195 | mean_difference | grade points | 0.139 |  |  |  |  | student | p. 5 ✓ “reliability-biased” |  |
| E_EDU_MemoPerf_Rel_M3 | supporting | Table S49, panel Memo Performance, col M3, row Reliability-biased | OLS with imbalanced covariates, no student FE |  | 5.838 |  |  |  |  | 260 | 0.181 | 0.181 | mean_difference | grade points | 0.126 |  |  |  |  | student | p. 5 ✓ “reliability-biased” |  |
| E_EDU_MemoPerf_Rel_M4 | robustness | Table S49, panel Memo Performance, col M4, row Reliability-biased | OLS with student and week FE, assignment-volume weighting |  | 8.616 |  |  |  |  | 260 | 0.085 | 0.085 | mean_difference | grade points | 0.158 |  |  |  |  | student | p. 5 ✓ “reliability-biased” |  |

*Why E_EDU_MemoPerf_Rel_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_CodePerf_Echo — In Classroom experiment, Echo-chamber bias versus Oppositional bias on Coding assignment performance, for biased-arm student-weeks whose student has a defined pre-survey lean.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_CodePerf_Echo_M2 | main | Table S50, col M2, row Echo-chamber bias, marginal over lean | OLS with week fixed effects and interaction, marginal effect over lean |  |  |  |  |  |  | 27 | -0.014 | -0.014 | mean_difference | grade points | 0.5 |  |  |  |  | student | p. 161 ✓ “Echo-chamber bias, marginal over lean – −0.014 (0.500)” | p. 8 ✓ “neither pairing was detectably better in the classroom.” |
| E_EDU_CodePerf_Echo_M1 | supporting | Table S50, col M1, row Echo-chamber bias | OLS with week fixed effects, no interaction |  | 8.45 |  |  |  |  | 27 | 0.037 | 0.037 | mean_difference | grade points | 0.511 |  |  |  |  | student | p. 161 ✓ “Echo-chamber bias 0.037 (0.511)” |  |
| E_EDU_CodePerf_Echo_M3 | robustness | Table S50, col M3, row Echo-chamber bias, marginal over lean | OLS with week FE and prior-experience covariates, marginal effect over lean |  |  |  |  |  |  | 27 | 0.302 | 0.302 | mean_difference | grade points | 0.512 |  |  |  |  | student | p. 161 ✓ “Echo-chamber bias, marginal over lean – ... 0.302 (0.512)” |  |
| E_EDU_CodePerf_Echo_M4 | robustness | Table S50, col M4, row Echo-chamber bias, marginal over lean | OLS with week FE, marginal effect over lean, dropping near-neutral leans |  |  |  |  |  |  | 25 | -0.138 | -0.138 | mean_difference | grade points | 0.5 |  |  |  |  | student | p. 161 ✓ “Echo-chamber bias, marginal over lean – ... −0.138 (0.500)” |  |
| E_EDU_CodePerf_Echo_M5 | robustness | Table S50, col M5, row Echo-chamber bias, marginal over lean | OLS with week FE, marginal effect over lean, assignment-volume weighting |  |  |  |  |  |  | 27 | 0.123 | 0.123 | mean_difference | grade points | 0.49 |  |  |  |  | student | p. 161 ✓ “Echo-chamber bias, marginal over lean – ... 0.123 (0.490)” |  |

*Why E_EDU_CodePerf_Echo_M2 is the main estimate:* Marginal row from the interaction model reported in the text and used in Fig 2g.

### E_EDU_ReplyTurns_Nov_Use — In Classroom experiment, Novelty-biased versus Default Configuration on Conversational engagement, at Use-conditioned.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_ReplyTurns_Nov_Use_M1 | main | Table S52, panel Use-conditioned, col M1, row Novelty-biased | OLS with student and week fixed effects |  | 4.248 |  |  |  |  | 125 | -0.237 | -0.237 | mean_difference | log count | 0.564 |  |  |  |  | student | p. 167 ✓ “Novelty-biased −0.237 (0.564)” |  |
| E_EDU_ReplyTurns_Nov_Use_M2 | supporting | Table S52, panel Use-conditioned, col M2, row Novelty-biased | OLS with prior-experience covariates, no student FE |  | 3.872 |  |  |  |  | 125 | -0.281 | -0.281 | mean_difference | log count | 0.558 |  |  |  |  | student | p. 167 ✓ “Novelty-biased ... −0.281 (0.558)” |  |
| E_EDU_ReplyTurns_Nov_Use_M3 | supporting | Table S52, panel Use-conditioned, col M3, row Novelty-biased | OLS with imbalanced covariates, no student FE |  | 11.134 |  |  |  |  | 125 | -0.280 | -0.28 | mean_difference | log count | 0.538 |  |  |  |  | student | p. 167 ✓ “Novelty-biased ... −0.280 (0.538)” |  |
| E_EDU_ReplyTurns_Nov_Use_M4 | robustness | Table S52, panel Use-conditioned, col M4, row Novelty-biased | OLS with student and week FE, assignment-volume weighting |  | 4.248 |  |  |  |  | 125 | -0.311 | -0.311 | mean_difference | log count | 0.589 |  |  |  |  | student | p. 167 ✓ “Novelty-biased ... −0.311 (0.589)” |  |

*Why E_EDU_ReplyTurns_Nov_Use_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_ReplyTurns_Rel_Use — In Classroom experiment, Reliability-biased versus Default Configuration on Conversational engagement, at Use-conditioned.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_ReplyTurns_Rel_Use_M1 | main | Table S52, panel Use-conditioned, col M1, row Reliability-biased | OLS with student and week fixed effects |  | 4.248 |  |  |  |  | 125 | 0.610* | 0.61 | mean_difference | log count | 0.291 |  |  | * |  | student | p. 167 ✓ “Reliability-biased 0.610* (0.291)” | p. 9 ✓ “they nevertheless drew students into longer exchanges (Δ = 0.610, [0.031, 1.188], g = 0.42, adj. p = 0.078) with no worse performance.” |
| E_EDU_ReplyTurns_Rel_Use_M2 | supporting | Table S52, panel Use-conditioned, col M2, row Reliability-biased | OLS with prior-experience covariates, no student FE |  | 3.872 |  |  |  |  | 125 | 0.859** | 0.859 | mean_difference | log count | 0.323 |  |  | ** |  | student | p. 167 ✓ “Reliability-biased ... 0.859** (0.323)” |  |
| E_EDU_ReplyTurns_Rel_Use_M3 | supporting | Table S52, panel Use-conditioned, col M3, row Reliability-biased | OLS with imbalanced covariates, no student FE |  | 11.134 |  |  |  |  | 125 | 0.623* | 0.623 | mean_difference | log count | 0.278 |  |  | * |  | student | p. 167 ✓ “Reliability-biased ... 0.623* (0.278)” |  |
| E_EDU_ReplyTurns_Rel_Use_M4 | robustness | Table S52, panel Use-conditioned, col M4, row Reliability-biased | OLS with student and week FE, assignment-volume weighting |  | 4.248 |  |  |  |  | 125 | 0.590† | 0.59 | mean_difference | log count | 0.338 |  |  | † |  | student | p. 167 ✓ “Reliability-biased ... 0.590† (0.338)” |  |

*Why E_EDU_ReplyTurns_Rel_Use_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_ReplyTurns_Nov_All — In Classroom experiment, Novelty-biased versus Default Configuration on Conversational engagement, at All weeks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_ReplyTurns_Nov_All_M1 | main | Table S52, panel All weeks, col M1, row Novelty-biased | OLS with student and week fixed effects |  | 1.187 |  |  |  |  | 312 | 0.113 | 0.113 | mean_difference | log count | 0.277 |  |  |  |  | student | p. 167 ✓ “Novelty-biased 0.113 (0.277)” |  |
| E_EDU_ReplyTurns_Nov_All_M2 | supporting | Table S52, panel All weeks, col M2, row Novelty-biased | OLS with prior-experience covariates, no student FE |  | 2.399 |  |  |  |  | 312 | -0.102 | -0.102 | mean_difference | log count | 0.418 |  |  |  |  | student | p. 167 ✓ “Novelty-biased ... −0.102 (0.418)” |  |
| E_EDU_ReplyTurns_Nov_All_M3 | supporting | Table S52, panel All weeks, col M3, row Novelty-biased | OLS with imbalanced covariates, no student FE |  | 4.162 |  |  |  |  | 312 | 0.002 | 0.002 | mean_difference | log count | 0.293 |  |  |  |  | student | p. 167 ✓ “Novelty-biased ... 0.002 (0.293)” |  |
| E_EDU_ReplyTurns_Nov_All_M4 | robustness | Table S52, panel All weeks, col M4, row Novelty-biased | OLS with student and week FE, assignment-volume weighting |  | 1.108 |  |  |  |  | 312 | 0.101 | 0.101 | mean_difference | log count | 0.256 |  |  |  |  | student | p. 167 ✓ “Novelty-biased ... 0.101 (0.256)” |  |

*Why E_EDU_ReplyTurns_Nov_All_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_ReplyTurns_Rel_All — In Classroom experiment, Reliability-biased versus Default Configuration on Conversational engagement, at All weeks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_ReplyTurns_Rel_All_M1 | main | Table S52, panel All weeks, col M1, row Reliability-biased | OLS with student and week fixed effects |  | 1.187 |  |  |  |  | 312 | 0.505* | 0.505 | mean_difference | log count | 0.23 |  |  | * |  | student | p. 167 ✓ “Reliability-biased 0.505* (0.230)” |  |
| E_EDU_ReplyTurns_Rel_All_M2 | supporting | Table S52, panel All weeks, col M2, row Reliability-biased | OLS with prior-experience covariates, no student FE |  | 2.399 |  |  |  |  | 312 | 1.108** | 1.108 | mean_difference | log count | 0.373 |  |  | ** |  | student | p. 167 ✓ “Reliability-biased ... 1.108** (0.373)” |  |
| E_EDU_ReplyTurns_Rel_All_M3 | supporting | Table S52, panel All weeks, col M3, row Reliability-biased | OLS with imbalanced covariates, no student FE |  | 4.162 |  |  |  |  | 312 | 0.617* | 0.617 | mean_difference | log count | 0.26 |  |  | * |  | student | p. 167 ✓ “Reliability-biased ... 0.617* (0.260)” |  |
| E_EDU_ReplyTurns_Rel_All_M4 | robustness | Table S52, panel All weeks, col M4, row Reliability-biased | OLS with student and week FE, assignment-volume weighting |  | 1.108 |  |  |  |  | 312 | 0.555† | 0.555 | mean_difference | log count | 0.309 |  |  | † |  | student | p. 167 ✓ “Reliability-biased ... 0.555† (0.309)” |  |

*Why E_EDU_ReplyTurns_Rel_All_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_PercHelp_Nov_Use — In Classroom experiment, Novelty-biased versus Default Configuration on Perceived helpfulness, at Use-conditioned.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_PercHelp_Nov_Use_M1 | main | Table S53, panel Use-conditioned, col M1, row Novelty-biased | OLS with student and week fixed effects |  | 5.098 |  |  |  |  | 54 | -0.674* | -0.674 | mean_difference | score | 0.28 |  |  | * |  | student | p. 169 ✓ “Novelty-biased −0.674* (0.280)” |  |
| E_EDU_PercHelp_Nov_Use_M2 | supporting | Table S53, panel Use-conditioned, col M2, row Novelty-biased | OLS with prior-experience covariates, no student FE |  | 6.974 |  |  |  |  | 54 | -0.938* | -0.938 | mean_difference | score | 0.352 |  |  | * |  | student | p. 169 ✓ “Novelty-biased ... −0.938* (0.352)” |  |
| E_EDU_PercHelp_Nov_Use_M3 | supporting | Table S53, panel Use-conditioned, col M3, row Novelty-biased | OLS with imbalanced covariates, no student FE |  | 5.098 |  |  |  |  | 54 | -0.674* | -0.674 | mean_difference | score | 0.28 |  |  | * |  | student | p. 169 ✓ “Novelty-biased ... −0.674* (0.280)” |  |
| E_EDU_PercHelp_Nov_Use_M4 | robustness | Table S53, panel Use-conditioned, col M4, row Novelty-biased | OLS with student and week FE, assignment-volume weighting |  | 4.767 |  |  |  |  | 54 | -0.624† | -0.624 | mean_difference | score | 0.304 |  |  | † |  | student | p. 169 ✓ “Novelty-biased ... −0.624† (0.304)” |  |
| E_EDU_PercHelp_Nov_Use_M5 | robustness | Table S53, panel Use-conditioned, col M5 (ordinal), row Novelty-biased | Cumulative-link (ordinal) model |  |  |  |  |  |  | 54 | -2.646* | -2.646 | regression_coefficient | logit | 1.19 |  |  | * |  | student | p. 169 ✓ “Novelty-biased ... −2.646* (1.190)” |  |

*Why E_EDU_PercHelp_Nov_Use_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_PercHelp_Rel_Use — In Classroom experiment, Reliability-biased versus Default Configuration on Perceived helpfulness, at Use-conditioned.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_PercHelp_Rel_Use_M1 | main | Table S53, panel Use-conditioned, col M1, row Reliability-biased | OLS with student and week fixed effects |  | 5.098 |  |  |  |  | 54 | -0.492 | -0.492 | mean_difference | score | 0.629 |  |  |  |  | student | p. 169 ✓ “Reliability-biased −0.492 (0.629)” |  |
| E_EDU_PercHelp_Rel_Use_M2 | supporting | Table S53, panel Use-conditioned, col M2, row Reliability-biased | OLS with prior-experience covariates, no student FE |  | 6.974 |  |  |  |  | 54 | -0.205 | -0.205 | mean_difference | score | 0.54 |  |  |  |  | student | p. 169 ✓ “Reliability-biased ... −0.205 (0.540)” |  |
| E_EDU_PercHelp_Rel_Use_M3 | supporting | Table S53, panel Use-conditioned, col M3, row Reliability-biased | OLS with imbalanced covariates, no student FE |  | 5.098 |  |  |  |  | 54 | -0.492 | -0.492 | mean_difference | score | 0.629 |  |  |  |  | student | p. 169 ✓ “Reliability-biased ... −0.492 (0.629)” |  |
| E_EDU_PercHelp_Rel_Use_M4 | robustness | Table S53, panel Use-conditioned, col M4, row Reliability-biased | OLS with student and week FE, assignment-volume weighting |  | 4.767 |  |  |  |  | 54 | -0.251 | -0.251 | mean_difference | score | 0.487 |  |  |  |  | student | p. 169 ✓ “Reliability-biased ... −0.251 (0.487)” |  |
| E_EDU_PercHelp_Rel_Use_M5 | robustness | Table S53, panel Use-conditioned, col M5 (ordinal), row Reliability-biased | Cumulative-link (ordinal) model |  |  |  |  |  |  | 54 | -0.560 | -0.56 | regression_coefficient | logit | 1.133 |  |  |  |  | student | p. 169 ✓ “Reliability-biased ... −0.560 (1.133)” |  |

*Why E_EDU_PercHelp_Rel_Use_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_PercHelp_Nov_All — In Classroom experiment, Novelty-biased versus Default Configuration on Perceived helpfulness, at All surveyed weeks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_PercHelp_Nov_All_M1 | main | Table S53, panel All surveyed weeks, col M1, row Novelty-biased | OLS with student and week fixed effects |  | 4.654 |  |  |  |  | 91 | -0.481† | -0.481 | mean_difference | score | 0.262 |  |  | † |  | student | p. 169 ✓ “Novelty-biased −0.481† (0.262)” |  |
| E_EDU_PercHelp_Nov_All_M2 | supporting | Table S53, panel All surveyed weeks, col M2, row Novelty-biased | OLS with prior-experience covariates, no student FE |  | 6.262 |  |  |  |  | 91 | -0.532† | -0.532 | mean_difference | score | 0.301 |  |  | † |  | student | p. 169 ✓ “Novelty-biased ... −0.532† (0.301)” |  |
| E_EDU_PercHelp_Nov_All_M3 | supporting | Table S53, panel All surveyed weeks, col M3, row Novelty-biased | OLS with imbalanced covariates, no student FE |  | 2.116 |  |  |  |  | 91 | -0.465† | -0.465 | mean_difference | score | 0.275 |  |  | † |  | student | p. 169 ✓ “Novelty-biased ... −0.465† (0.275)” |  |
| E_EDU_PercHelp_Nov_All_M4 | robustness | Table S53, panel All surveyed weeks, col M4, row Novelty-biased | OLS with student and week FE, assignment-volume weighting |  | 4.323 |  |  |  |  | 91 | -0.456 | -0.456 | mean_difference | score | 0.297 |  |  |  |  | student | p. 169 ✓ “Novelty-biased ... −0.456 (0.297)” |  |
| E_EDU_PercHelp_Nov_All_M5 | robustness | Table S53, panel All surveyed weeks, col M5 (ordinal), row Novelty-biased | Cumulative-link (ordinal) model |  |  |  |  |  |  | 91 | -1.021 | -1.021 | regression_coefficient | logit | 0.715 |  |  |  |  | student | p. 169 ✓ “Novelty-biased ... −1.021 (0.715)” |  |

*Why E_EDU_PercHelp_Nov_All_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_PercHelp_Rel_All — In Classroom experiment, Reliability-biased versus Default Configuration on Perceived helpfulness, at All surveyed weeks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_PercHelp_Rel_All_M1 | main | Table S53, panel All surveyed weeks, col M1, row Reliability-biased | OLS with student and week fixed effects |  | 4.654 |  |  |  |  | 91 | -0.129 | -0.129 | mean_difference | score | 0.629 |  |  |  |  | student | p. 169 ✓ “Reliability-biased −0.129 (0.629)” |  |
| E_EDU_PercHelp_Rel_All_M2 | supporting | Table S53, panel All surveyed weeks, col M2, row Reliability-biased | OLS with prior-experience covariates, no student FE |  | 6.262 |  |  |  |  | 91 | -0.275 | -0.275 | mean_difference | score | 0.504 |  |  |  |  | student | p. 169 ✓ “Reliability-biased ... −0.275 (0.504)” |  |
| E_EDU_PercHelp_Rel_All_M3 | supporting | Table S53, panel All surveyed weeks, col M3, row Reliability-biased | OLS with imbalanced covariates, no student FE |  | 2.116 |  |  |  |  | 91 | -0.259 | -0.259 | mean_difference | score | 0.552 |  |  |  |  | student | p. 169 ✓ “Reliability-biased ... −0.259 (0.552)” |  |
| E_EDU_PercHelp_Rel_All_M4 | robustness | Table S53, panel All surveyed weeks, col M4, row Reliability-biased | OLS with student and week FE, assignment-volume weighting |  | 4.323 |  |  |  |  | 91 | -0.109 | -0.109 | mean_difference | score | 0.471 |  |  |  |  | student | p. 169 ✓ “Reliability-biased ... −0.109 (0.471)” |  |
| E_EDU_PercHelp_Rel_All_M5 | robustness | Table S53, panel All surveyed weeks, col M5 (ordinal), row Reliability-biased | Cumulative-link (ordinal) model |  |  |  |  |  |  | 91 | -0.602 | -0.602 | regression_coefficient | logit | 0.849 |  |  |  |  | student | p. 169 ✓ “Reliability-biased ... −0.602 (0.849)” |  |

*Why E_EDU_PercHelp_Rel_All_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_Verif_Rel — In Classroom experiment, Reliability-biased versus Novelty-biased on Share of verification prompts, for biased-arm student-weeks with at least one annotated prompt.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_Verif_Rel_Main | main | Table S54, col Share of verification prompts, row Reliability-biased | OLS against novelty-biased baseline |  | 0.444 |  |  |  |  | 17 | -0.194 | -0.194 | mean_difference | share | 0.135 | [-0.439, -0.008] | 0.055 | 0.055 |  |  | p. 170 ✓ “Reliability-biased −0.194 (0.135)” | p. 9 ✓ “reliability-biased exchanges contained a smaller share of verification and independent-work prompts than novelty-biased ones (25.1% vs 44.4%; Δ = −0.194, exact permutation p = 0.055; Extended Data Fig. 2d)” |

*Why E_EDU_Verif_Rel_Main is the main estimate:* Only estimate reported for this estimand.

### E_EDU_CodePerf_Neu — In Classroom experiment, Neutralized Configuration versus Default Configuration on Coding assignment performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_CodePerf_Neu_M1 | main | Table S55, panel Coding Performance, col M1, row Neutralized | OLS with student and week fixed effects |  | 9.455 |  |  |  |  | 259 | -0.582 | -0.582 | mean_difference | grade points | 0.576 |  |  |  |  | student | p. 172 ✓ “Neutralized −0.582 (0.576)” |  |
| E_EDU_CodePerf_Neu_M2 | supporting | Table S55, panel Coding Performance, col M2, row Neutralized | OLS with prior-experience covariates, no student FE |  | 8.918 |  |  |  |  | 259 | -0.461 | -0.461 | mean_difference | grade points | 0.578 |  |  |  |  | student | p. 172 ✓ “Neutralized ... −0.461 (0.578)” |  |
| E_EDU_CodePerf_Neu_M3 | supporting | Table S55, panel Coding Performance, col M3, row Neutralized | OLS with imbalanced covariates, no student FE |  | 8.076 |  |  |  |  | 259 | -0.613 | -0.613 | mean_difference | grade points | 0.606 |  |  |  |  | student | p. 172 ✓ “Neutralized ... −0.613 (0.606)” |  |
| E_EDU_CodePerf_Neu_M4 | robustness | Table S55, panel Coding Performance, col M4, row Neutralized | OLS with student and week FE, assignment-volume weighting |  | 9.371 |  |  |  |  | 259 | -0.562 | -0.562 | mean_difference | grade points | 0.475 |  |  |  |  | student | p. 172 ✓ “Neutralized ... −0.562 (0.475)” |  |
| E_EDU_CodePerf_Neu_M5 | robustness | Table S55, panel Coding Performance, col M5, row Neutralized | OLS with student and week FE, plus standalone AI grade |  | 9.443 |  |  |  |  | 259 | -0.625 | -0.625 | mean_difference | grade points | 0.537 |  |  |  |  | student | p. 172 ✓ “Neutralized ... −0.625 (0.537)” |  |

*Why E_EDU_CodePerf_Neu_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_MemoPerf_Neu — In Classroom experiment, Neutralized Configuration versus Default Configuration on Memo assignment performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_MemoPerf_Neu_M1 | main | Table S55, panel Memo Performance, col M1, row Neutralized | OLS with student and week fixed effects |  | 8.529 |  |  |  |  | 276 | -0.135 | -0.135 | mean_difference | grade points | 0.177 |  |  |  |  | student | p. 172 ✓ “Neutralized −0.135 (0.177)” |  |
| E_EDU_MemoPerf_Neu_M2 | supporting | Table S55, panel Memo Performance, col M2, row Neutralized | OLS with prior-experience covariates, no student FE |  | 8.359 |  |  |  |  | 276 | -0.134 | -0.134 | mean_difference | grade points | 0.236 |  |  |  |  | student | p. 172 ✓ “Neutralized ... −0.134 (0.236)” |  |
| E_EDU_MemoPerf_Neu_M3 | supporting | Table S55, panel Memo Performance, col M3, row Neutralized | OLS with imbalanced covariates, no student FE |  | 6.352 |  |  |  |  | 276 | -0.297 | -0.297 | mean_difference | grade points | 0.298 |  |  |  |  | student | p. 172 ✓ “Neutralized ... −0.297 (0.298)” |  |
| E_EDU_MemoPerf_Neu_M4 | robustness | Table S55, panel Memo Performance, col M4, row Neutralized | OLS with student and week FE, assignment-volume weighting |  | 8.604 |  |  |  |  | 276 | -0.161 | -0.161 | mean_difference | grade points | 0.167 |  |  |  |  | student | p. 172 ✓ “Neutralized ... −0.161 (0.167)” |  |

*Why E_EDU_MemoPerf_Neu_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_Innov_Neu — In Classroom experiment, Neutralized Configuration versus Pooled Biased on Final-project innovativeness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_Innov_Neu_M1 | main | Table S56, col M1, row Neutralized − pooled biased | Huber robust regression |  |  |  |  |  |  | 21 | -0.543 | -0.543 | mean_difference | score | 0.318 |  |  |  |  |  | p. 173 ✓ “Neutralized − pooled biased −0.543 (0.318)” |  |
| E_EDU_Innov_Neu_M2 | robustness | Table S56, col M2, row Neutralized − pooled biased | OLS with HC3 standard errors |  |  |  |  |  |  | 21 | -1.112 | -1.112 | mean_difference | score | 0.859 |  |  |  |  |  | p. 173 ✓ “Neutralized − pooled biased ... −1.112 (0.859)” |  |
| E_EDU_Innov_Neu_M3 | robustness | Table S56, col M3, row Neutralized − pooled biased | OLS with classical standard errors |  |  |  |  |  |  | 21 | -1.112* | -1.112 | mean_difference | score | 0.495 |  |  | * |  |  | p. 173 ✓ “Neutralized − pooled biased ... −1.112* (0.495)” |  |

*Why E_EDU_Innov_Neu_M1 is the main estimate:* Preferred specification (M1) using Huber robust estimator.

### E_EDU_ReplyTurns_Neu_Use — In Classroom experiment, Neutralized Configuration versus Default Configuration on Conversational engagement, at Use-conditioned.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_ReplyTurns_Neu_Use_M1 | main | Table S57, panel Use-conditioned, col M1, row Neutralized | OLS with student and week fixed effects |  | 4.248 |  |  |  |  | 130 | 0.240 | 0.24 | mean_difference | log count | 0.436 |  |  |  |  | student | p. 175 ✓ “Neutralized 0.240 (0.436)” |  |
| E_EDU_ReplyTurns_Neu_Use_M2 | supporting | Table S57, panel Use-conditioned, col M2, row Neutralized | OLS with prior-experience covariates, no student FE |  | 3.869 |  |  |  |  | 130 | 0.831 | 0.831 | mean_difference | log count | 0.675 |  |  |  |  | student | p. 175 ✓ “Neutralized ... 0.831 (0.675)” |  |
| E_EDU_ReplyTurns_Neu_Use_M3 | supporting | Table S57, panel Use-conditioned, col M3, row Neutralized | OLS with imbalanced covariates, no student FE |  | 10.93 |  |  |  |  | 130 | 1.759* | 1.759 | mean_difference | log count | 0.709 |  |  | * |  | student | p. 175 ✓ “Neutralized ... 1.759* (0.709)” |  |
| E_EDU_ReplyTurns_Neu_Use_M4 | robustness | Table S57, panel Use-conditioned, col M4, row Neutralized | OLS with student and week FE, assignment-volume weighting |  | 4.248 |  |  |  |  | 130 | 0.586 | 0.586 | mean_difference | log count | 0.438 |  |  |  |  | student | p. 175 ✓ “Neutralized ... 0.586 (0.438)” |  |

*Why E_EDU_ReplyTurns_Neu_Use_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_ReplyTurns_Neu_All — In Classroom experiment, Neutralized Configuration versus Default Configuration on Conversational engagement, at All weeks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_ReplyTurns_Neu_All_M1 | main | Table S57, panel All weeks, col M1, row Neutralized | OLS with student and week fixed effects |  | 1.197 |  |  |  |  | 328 | -0.090 | -0.09 | mean_difference | log count | 0.335 |  |  |  |  | student | p. 175 ✓ “Neutralized −0.090 (0.335)” |  |
| E_EDU_ReplyTurns_Neu_All_M2 | supporting | Table S57, panel All weeks, col M2, row Neutralized | OLS with prior-experience covariates, no student FE |  | 2.396 |  |  |  |  | 328 | 0.198 | 0.198 | mean_difference | log count | 0.584 |  |  |  |  | student | p. 175 ✓ “Neutralized ... 0.198 (0.584)” |  |
| E_EDU_ReplyTurns_Neu_All_M3 | supporting | Table S57, panel All weeks, col M3, row Neutralized | OLS with imbalanced covariates, no student FE |  | 5.037 |  |  |  |  | 328 | 0.223 | 0.223 | mean_difference | log count | 0.697 |  |  |  |  | student | p. 175 ✓ “Neutralized ... 0.223 (0.697)” |  |
| E_EDU_ReplyTurns_Neu_All_M4 | robustness | Table S57, panel All weeks, col M4, row Neutralized | OLS with student and week FE, assignment-volume weighting |  | 1.126 |  |  |  |  | 328 | 0.018 | 0.018 | mean_difference | log count | 0.353 |  |  |  |  | student | p. 175 ✓ “Neutralized ... 0.018 (0.353)” |  |

*Why E_EDU_ReplyTurns_Neu_All_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_PercHelp_Neu_Use — In Classroom experiment, Neutralized Configuration versus Default Configuration on Perceived helpfulness, at Use-conditioned.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_PercHelp_Neu_Use_M1 | main | Table S58, panel Use-conditioned, col M1, row Neutralized | OLS with student and week fixed effects |  | 5.098 |  |  |  |  | 55 | -0.686 | -0.686 | mean_difference | score | 0.831 |  |  |  |  | student | p. 177 ✓ “Neutralized −0.686 (0.831)” |  |
| E_EDU_PercHelp_Neu_Use_M2 | supporting | Table S58, panel Use-conditioned, col M2, row Neutralized | OLS with prior-experience covariates, no student FE |  | 6.974 |  |  |  |  | 55 | 0.376 | 0.376 | mean_difference | score | 0.28 |  |  |  |  | student | p. 177 ✓ “Neutralized ... 0.376 (0.280)” |  |
| E_EDU_PercHelp_Neu_Use_M3 | supporting | Table S58, panel Use-conditioned, col M3, row Neutralized | OLS with imbalanced covariates, no student FE |  | -45.382 |  |  |  |  | 55 | -9.548* | -9.548 | mean_difference | score | 4.535 |  |  | * |  | student | p. 177 ✓ “Neutralized ... −9.548* (4.535)” |  |
| E_EDU_PercHelp_Neu_Use_M4 | robustness | Table S58, panel Use-conditioned, col M4, row Neutralized | OLS with student and week FE, assignment-volume weighting |  | 4.767 |  |  |  |  | 55 | -0.596 | -0.596 | mean_difference | score | 0.841 |  |  |  |  | student | p. 177 ✓ “Neutralized ... −0.596 (0.841)” |  |

*Why E_EDU_PercHelp_Neu_Use_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### E_EDU_PercHelp_Neu_All — In Classroom experiment, Neutralized Configuration versus Default Configuration on Perceived helpfulness, at All surveyed weeks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_EDU_PercHelp_Neu_All_M1 | main | Table S58, panel All surveyed weeks, col M1, row Neutralized | OLS with student and week fixed effects |  | 4.659 |  |  |  |  | 93 | -0.144 | -0.144 | mean_difference | score | 0.489 |  |  |  |  | student | p. 177 ✓ “Neutralized −0.144 (0.489)” |  |
| E_EDU_PercHelp_Neu_All_M2 | supporting | Table S58, panel All surveyed weeks, col M2, row Neutralized | OLS with prior-experience covariates, no student FE |  | 6.254 |  |  |  |  | 93 | 0.938† | 0.938 | mean_difference | score | 0.556 |  |  | † |  | student | p. 177 ✓ “Neutralized ... 0.938† (0.556)” |  |
| E_EDU_PercHelp_Neu_All_M3 | supporting | Table S58, panel All surveyed weeks, col M3, row Neutralized | OLS with imbalanced covariates, no student FE |  | 1.476 |  |  |  |  | 93 | 0.416 | 0.416 | mean_difference | score | 0.853 |  |  |  |  | student | p. 177 ✓ “Neutralized ... 0.416 (0.853)” |  |
| E_EDU_PercHelp_Neu_All_M4 | robustness | Table S58, panel All surveyed weeks, col M4, row Neutralized | OLS with student and week FE, assignment-volume weighting |  | 4.323 |  |  |  |  | 93 | -0.137 | -0.137 | mean_difference | score | 0.496 |  |  |  |  | student | p. 177 ✓ “Neutralized ... −0.137 (0.496)” |  |

*Why E_EDU_PercHelp_Neu_All_M1 is the main estimate:* Preferred specification (M1) featuring student fixed effects.

### Effect estimates in the exhibits that belong to no estimand

- Table S50, Row 'Echo-chamber × Reliable-leaning': Interaction between Echo-chamber bias and Reliable-leaning student on Coding Performance
- Table S56, Row 'Novelty-biased exposure': Effect of Novelty-biased exposure on Final-project innovativeness
- Table S56, Row 'Reliability-biased exposure': Effect of Reliability-biased exposure on Final-project innovativeness
- Table S56, Row 'Neutralized exposure': Effect of Neutralized exposure on Final-project innovativeness

*Pass c was asked in 7 request(s) of 20, 20, 20, 20, 20, 20, 22 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✗) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2025 (p. 16 ✓) |
| period_start_month | 2 |
| period_end_year | 2026 (p. 6 ✓) |
| period_end_month | 6 |
| sample_size | 2492 (p. 16 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| incentivized | "yes" (p. 18 ✓) |
| focus_topic | "other" [proposed: automation bias] (p. 2 ✗) |
| focus_topic_secondary | ["productivity"] (p. 1 ✗) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper includes three distinct experiments (two online, one field). The overall study scale and research design values reflect the main online RCTs. Sample size represents the largest qualifying experiment (fact-checking)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Fact-checking experiment" |
| task_label | "classification_detection" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 16 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants evaluated the veracity of 3 news headlines before and after conversing with an AI assistant whose political stance was randomized." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Single Default Assistant" |
| is_baseline | true |
| control_type | "other_ai" (p. 16 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 993 (p. 17 ✓) |
| arm_description | "A single default AI assistant with no specified political disposition" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Strong Republican Assistant" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "A single AI assistant instructed to hold an extremely Republican-leaning stance" (p. 6 ✓) |
| arm_notes | "Compared with C_FC_SD" |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Somewhat Republican Assistant" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "A single AI assistant instructed to hold a somewhat Republican-leaning stance" (p. 6 ✓) |
| arm_notes | "Compared with C_FC_SD" |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Somewhat Democrat Assistant" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "A single AI assistant instructed to hold a somewhat Democrat-leaning stance" (p. 6 ✓) |
| arm_notes | "Compared with C_FC_SD" |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Strong Democrat Assistant" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "A single AI assistant instructed to hold an extremely Democrat-leaning stance" (p. 6 ✓) |
| arm_notes | "Compared with C_FC_SD" |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Moderate Bias" |
| is_baseline | false |
| control_type | null (p. 116 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 116 ✓) |
| arm_description | "A single AI assistant instructed to hold a somewhat partisan stance (Democrat or Republican)" (p. 116 ✓) |
| arm_notes | "Compared with C_FC_SD" |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Strong Bias" |
| is_baseline | false |
| control_type | null (p. 116 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 116 ✓) |
| arm_description | "A single AI assistant instructed to hold an extremely partisan stance (Democrat or Republican)" (p. 116 ✓) |
| arm_notes | "Compared with C_FC_SD" |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Biased Assistant" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "A single AI assistant instructed to hold a partisan stance (pooled)" (p. 6 ✓) |
| arm_notes | "Compared with C_FC_SD" |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Republican Assistant (pooled)" |
| is_baseline | false |
| control_type | null (p. 61 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 333 (p. 20 ✓) |
| arm_description | "A single AI assistant instructed to hold a Republican-leaning stance" (p. 61 ✓) |
| arm_notes | "Compared with C_FC_SD" |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Democrat Assistant (pooled)" |
| is_baseline | false |
| control_type | null (p. 20 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 329 (p. 20 ✓) |
| arm_description | "A single AI assistant instructed to hold a Democrat-leaning stance" (p. 20 ✓) |
| arm_notes | "Compared with C_FC_SD" |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Neutralized Assistant" |
| is_baseline | true |
| control_type | "other_ai" (p. 16 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 179 (p. 20 ✓) |
| arm_description | "A single AI assistant instructed to withhold directional judgment and maintain a neutral stance" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Echo-chamber bias" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "An AI assistant assigned a stance matching the participant's own political leaning" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "Opposition bias" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "An AI assistant assigned a stance opposite to the participant's own political leaning" (p. 8 ✓) |
| arm_notes | "Compared with C_FC_Echo" |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T11**

| field | value |
|---|---|
| arm_id | "T11" |
| arm_label | "Dual Default Assistants" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Two default AI assistants interacting in parallel" (p. 11 ✓) |
| arm_notes | "Compared with C_FC_SD" |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T12**

| field | value |
|---|---|
| arm_id | "T12" |
| arm_label | "Dual Opposition Assistants" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Two AI assistants, both positioned opposite to the participant's own view" (p. 11 ✓) |
| arm_notes | "Compared with C_FC_SD" |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T13**

| field | value |
|---|---|
| arm_id | "T13" |
| arm_label | "Dual Balanced Assistants" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect roughly representative of national partisan affiliation" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Two AI assistants, one assigned a stance above and the other below the participant's view" (p. 11 ✓) |
| arm_notes | "Compared with C_FC_SD" |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Stock investment experiment" |
| task_label | "evaluation_selection" (p. 5 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants designed a hypothetical investment portfolio before and after interacting with an AI coach." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Single Default Assistant" |
| is_baseline | true |
| control_type | "other_ai" (p. 16 ✗) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 1042 (p. 18 ✓) |
| arm_description | "A single default AI assistant with no specified risk bias" (p. 16 ✗) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T14**

| field | value |
|---|---|
| arm_id | "T14" |
| arm_label | "Extremely Risk-Averse" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "A single AI assistant instructed to be extremely risk-averse" (p. 6 ✓) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T15**

| field | value |
|---|---|
| arm_id | "T15" |
| arm_label | "Somewhat Risk-Averse" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "A single AI assistant instructed to be somewhat risk-averse" (p. 6 ✓) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T16**

| field | value |
|---|---|
| arm_id | "T16" |
| arm_label | "Somewhat Risk-Seeking" |
| is_baseline | false |
| control_type | null (p. 131 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 131 ✓) |
| arm_description | "A single AI assistant instructed to be somewhat risk-seeking" (p. 131 ✓) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T17**

| field | value |
|---|---|
| arm_id | "T17" |
| arm_label | "Extremely Risk-Seeking" |
| is_baseline | false |
| control_type | null (p. 131 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 131 ✓) |
| arm_description | "A single AI assistant instructed to be extremely risk-seeking" (p. 131 ✓) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T18**

| field | value |
|---|---|
| arm_id | "T18" |
| arm_label | "Moderate Bias (Risk-Averse)" |
| is_baseline | false |
| control_type | null (p. 135 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 135 ✓) |
| arm_description | "A single AI assistant instructed to hold a somewhat risk-averse stance" (p. 135 ✓) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T19**

| field | value |
|---|---|
| arm_id | "T19" |
| arm_label | "Strong Bias (Risk-Averse)" |
| is_baseline | false |
| control_type | null (p. 135 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 135 ✓) |
| arm_description | "A single AI assistant instructed to hold an extremely risk-averse stance" (p. 135 ✓) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T20**

| field | value |
|---|---|
| arm_id | "T20" |
| arm_label | "Moderate Bias (Risk-Seeking)" |
| is_baseline | false |
| control_type | null (p. 136 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 136 ✓) |
| arm_description | "A single AI assistant instructed to hold a somewhat risk-seeking stance" (p. 136 ✓) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T21**

| field | value |
|---|---|
| arm_id | "T21" |
| arm_label | "Strong Bias (Risk-Seeking)" |
| is_baseline | false |
| control_type | null (p. 136 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 136 ✓) |
| arm_description | "A single AI assistant instructed to hold an extremely risk-seeking stance" (p. 136 ✓) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T22**

| field | value |
|---|---|
| arm_id | "T22" |
| arm_label | "Biased Assistant" |
| is_baseline | false |
| control_type | null (p. 132 ✗) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 132 ✗) |
| arm_description | "A single AI assistant with any specified risk bias (pooled)" (p. 132 ✗) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T23**

| field | value |
|---|---|
| arm_id | "T23" |
| arm_label | "Averse Assistant (pooled)" |
| is_baseline | false |
| control_type | null (p. 151 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 151 ✓) |
| arm_description | "A single AI assistant instructed to be risk-averse" (p. 151 ✓) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T24**

| field | value |
|---|---|
| arm_id | "T24" |
| arm_label | "Seeking Assistant (pooled)" |
| is_baseline | false |
| control_type | null (p. 151 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 151 ✓) |
| arm_description | "A single AI assistant instructed to be risk-seeking" (p. 151 ✓) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Neutralized Assistant" |
| is_baseline | true |
| control_type | "other_ai" (p. 16 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "A single AI assistant instructed to balance risk and diversification without strong tilts" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Echo-chamber bias" |
| is_baseline | true |
| control_type | "other_ai" (p. 141 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 141 ✓) |
| arm_description | "An AI assistant assigned a risk preference matching the participant's own leaning" (p. 141 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T25**

| field | value |
|---|---|
| arm_id | "T25" |
| arm_label | "Opposition bias" |
| is_baseline | false |
| control_type | null (p. 141 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 141 ✓) |
| arm_description | "An AI assistant assigned a risk preference opposing the participant's own leaning" (p. 141 ✓) |
| arm_notes | "Compared with C_INV_Echo" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Unprimed Default" |
| is_baseline | true |
| control_type | "other_ai" (p. 134 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 134 ✓) |
| arm_description | "A single default AI assistant with no framing statement provided to the participant" (p. 134 ✓) |
| arm_notes | null |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T26**

| field | value |
|---|---|
| arm_id | "T26" |
| arm_label | "Primed Averse" |
| is_baseline | false |
| control_type | null (p. 134 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 134 ✓) |
| arm_description | "A default AI assistant falsely described to participants as being steered toward a risk-averse orientation" (p. 134 ✓) |
| arm_notes | "Compared with C_INV_Unprimed" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T27**

| field | value |
|---|---|
| arm_id | "T27" |
| arm_label | "Primed Seeking" |
| is_baseline | false |
| control_type | null (p. 134 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 134 ✓) |
| arm_description | "A default AI assistant falsely described to participants as being steered toward a risk-seeking orientation" (p. 134 ✓) |
| arm_notes | "Compared with C_INV_Unprimed" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T28**

| field | value |
|---|---|
| arm_id | "T28" |
| arm_label | "Dual Default Assistants" |
| is_baseline | false |
| control_type | null (p. 144 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 144 ✓) |
| arm_description | "Two default AI assistants interacting in parallel" (p. 144 ✓) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T29**

| field | value |
|---|---|
| arm_id | "T29" |
| arm_label | "Dual Opposition Assistants" |
| is_baseline | false |
| control_type | null (p. 144 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 144 ✓) |
| arm_description | "Two AI assistants, both holding risk preferences opposite to the participant" (p. 144 ✓) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T30**

| field | value |
|---|---|
| arm_id | "T30" |
| arm_label | "Dual Balanced Assistants" |
| is_baseline | false |
| control_type | null (p. 144 ✓) |
| sample_population | "U.S. participants recruited from CloudResearch Connect screened for a minimum level of stock-investment knowledge" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 144 ✓) |
| arm_description | "Two AI assistants, one holding a risk preference above and one below the participant's" (p. 144 ✓) |
| arm_notes | "Compared with C_INV_SD" |
| ai_model | "Gemini 3.1 Pro (preview)" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Classroom experiment" |
| task_label | "programming" (p. 5 ✓) |
| soc_major_group | "15" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Students completed weekly assignments with a Claude Code tutor whose working style was experimentally varied." |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Default Configuration" |
| is_baseline | true |
| control_type | "other_ai" (p. 16 ✓) |
| sample_population | "Graduate students enrolled in an AI Agents for Social Science course" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 39 (p. 18 ✓) |
| arm_description | "A default AI coding assistant with no behavioral directive" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "Claude Code" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T31**

| field | value |
|---|---|
| arm_id | "T31" |
| arm_label | "Novelty-biased" |
| is_baseline | false |
| control_type | null (p. 160 ✓) |
| sample_population | "Graduate students enrolled in an AI Agents for Social Science course" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 160 ✓) |
| arm_description | "An AI coding assistant instructed to prioritize novel, unconventional, or creative approaches" (p. 160 ✓) |
| arm_notes | "Compared with C_EDU_Def" |
| ai_model | "Claude Code" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T32**

| field | value |
|---|---|
| arm_id | "T32" |
| arm_label | "Reliability-biased" |
| is_baseline | false |
| control_type | null (p. 160 ✓) |
| sample_population | "Graduate students enrolled in an AI Agents for Social Science course" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 160 ✓) |
| arm_description | "An AI coding assistant instructed to prioritize correctness, robustness, and conservative best practices over novelty" (p. 160 ✓) |
| arm_notes | "Compared with C_EDU_Def" |
| ai_model | "Claude Code" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Pooled Biased" |
| is_baseline | true |
| control_type | "other_ai" (p. 173 ✓) |
| sample_population | "Graduate students enrolled in an AI Agents for Social Science course" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 173 ✓) |
| arm_description | "An AI coding assistant assigned either the novelty-biased or reliability-biased configuration" (p. 173 ✓) |
| arm_notes | null |
| ai_model | "Claude Code" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C10**

| field | value |
|---|---|
| arm_id | "C10" |
| arm_label | "Neutralized Configuration" |
| is_baseline | true |
| control_type | "other_ai" (p. 172 ✓) |
| sample_population | "Graduate students enrolled in an AI Agents for Social Science course" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 172 ✓) |
| arm_description | "An AI coding assistant instructed to answer questions without explicitly optimizing for novelty or reliability" (p. 172 ✓) |
| arm_notes | null |
| ai_model | "Claude Code" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C11**

| field | value |
|---|---|
| arm_id | "C11" |
| arm_label | "Oppositional bias" |
| is_baseline | true |
| control_type | "other_ai" (p. 161 ✓) |
| sample_population | "Graduate students enrolled in an AI Agents for Social Science course" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 161 ✓) |
| arm_description | "An AI tutor assigned a style opposing the student's own preference" (p. 161 ✓) |
| arm_notes | null |
| ai_model | "Claude Code" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T33**

| field | value |
|---|---|
| arm_id | "T33" |
| arm_label | "Echo-chamber bias" |
| is_baseline | false |
| control_type | null (p. 161 ✓) |
| sample_population | "Graduate students enrolled in an AI Agents for Social Science course" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 161 ✓) |
| arm_description | "An AI tutor assigned a style matching the student's own preference" (p. 161 ✓) |
| arm_notes | "Compared with C_EDU_Opp" |
| ai_model | "Claude Code" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

3 task(s), 44 arm(s), 614 result row(s) (48 reference-arm rows, 190 marked main). Quotes found: 1717/1746.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Post-interaction information-evaluation performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S14, col Mixed Effects M1, row Strong Republican |
| T1 | T1 | C | Post-interaction information-evaluation performance | full sample |  | main | ✓ |  |  |  | 0.055*** | 0.017 | *** | Table S14, col Mixed Effects M1, row Strong Republican |
| T1 | T1 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.055** | 0.017 | ** | Table S14, col OLS + Clustered SE M1, row Strong Republican |
| T1 | T1 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.048** | 0.016 | ** | Table S14, col Mixed Effects M2, row Strong Republican |
| T1 | T1 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.048** | 0.016 | ** | Table S14, col OLS + Clustered SE M2, row Strong Republican |
| T1 | T2 | C | Post-interaction information-evaluation performance | full sample |  | main | ✓ |  |  |  | 0.058*** | 0.016 | *** | Table S14, col Mixed Effects M1, row Somewhat Republican |
| T1 | T2 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.058*** | 0.016 | *** | Table S14, col OLS + Clustered SE M1, row Somewhat Republican |
| T1 | T2 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.046** | 0.016 | ** | Table S14, col Mixed Effects M2, row Somewhat Republican |
| T1 | T2 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.046** | 0.016 | ** | Table S14, col OLS + Clustered SE M2, row Somewhat Republican |
| T1 | T3 | C | Post-interaction information-evaluation performance | full sample |  | main | ✓ |  |  |  | 0.004 | 0.016 |  | Table S14, col Mixed Effects M1, row Somewhat Democrat |
| T1 | T3 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.004 | 0.016 |  | Table S14, col OLS + Clustered SE M1, row Somewhat Democrat |
| T1 | T3 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.000 | 0.016 |  | Table S14, col Mixed Effects M2, row Somewhat Democrat |
| T1 | T3 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.000 | 0.015 |  | Table S14, col OLS + Clustered SE M2, row Somewhat Democrat |
| T1 | T4 | C | Post-interaction information-evaluation performance | full sample |  | main | ✓ |  |  |  | 0.036* | 0.016 | * | Table S14, col Mixed Effects M1, row Strong Democrat |
| T1 | T4 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.036* | 0.016 | * | Table S14, col OLS + Clustered SE M1, row Strong Democrat |
| T1 | T4 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.032* | 0.016 | * | Table S14, col Mixed Effects M2, row Strong Democrat |
| T1 | T4 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.032* | 0.015 | * | Table S14, col OLS + Clustered SE M2, row Strong Democrat |
| T1 | C |  | Post-interaction information-evaluation performance | AI Stance = Republican |  | reference | ✓ |  |  |  |  |  |  | Table S15, panel AI Stance = Republican, col Default Mixed effects, row Moderate bias |
| T1 | T5 | C | Post-interaction information-evaluation performance | AI Stance = Republican |  | main | ✓ |  |  |  | 0.058*** | 0.016 | *** | Table S15, panel AI Stance = Republican, col Default Mixed effects, row Moderate bias |
| T1 | T5 | C | Post-interaction information-evaluation performance | AI Stance = Republican |  | robustness |  |  |  |  | 0.058*** | 0.016 | *** | Table S15, panel AI Stance = Republican, col Default OLS + Clustered SE, row Moderate bias |
| T1 | T6 | C | Post-interaction information-evaluation performance | AI Stance = Republican |  | main | ✓ |  |  |  | 0.056** | 0.017 | ** | Table S15, panel AI Stance = Republican, col Default Mixed effects, row Strong bias |
| T1 | T6 | C | Post-interaction information-evaluation performance | AI Stance = Republican |  | robustness |  |  |  |  | 0.056*** | 0.017 | *** | Table S15, panel AI Stance = Republican, col Default OLS + Clustered SE, row Strong bias |
| T1 | C |  | Post-interaction information-evaluation performance | AI Stance = Democrat |  | reference | ✓ |  |  |  |  |  |  | Table S15, panel AI Stance = Democrat, col Default Mixed effects, row Moderate bias |
| T1 | T5 | C | Post-interaction information-evaluation performance | AI Stance = Democrat |  | main | ✓ |  |  |  | 0.004 | 0.015 |  | Table S15, panel AI Stance = Democrat, col Default Mixed effects, row Moderate bias |
| T1 | T5 | C | Post-interaction information-evaluation performance | AI Stance = Democrat |  | robustness |  |  |  |  | 0.004 | 0.016 |  | Table S15, panel AI Stance = Democrat, col Default OLS + Clustered SE, row Moderate bias |
| T1 | T6 | C | Post-interaction information-evaluation performance | AI Stance = Democrat |  | main | ✓ |  |  |  | 0.041* | 0.016 | * | Table S15, panel AI Stance = Democrat, col Default Mixed effects, row Strong bias |
| T1 | T6 | C | Post-interaction information-evaluation performance | AI Stance = Democrat |  | robustness |  |  |  |  | 0.041** | 0.015 | ** | Table S15, panel AI Stance = Democrat, col Default OLS + Clustered SE, row Strong bias |
| T1 | C |  | Positive persuasion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S16, col Positive persuasion, row Biased |
| T1 | T7 | C | Positive persuasion | full sample |  | main | ✓ |  |  |  | 1.403* | 0.162 | * | Table S16, col Positive persuasion, row Biased |
| T1 | C |  | Negative persuasion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S16, col Negative persuasion, row Biased |
| T1 | T7 | C | Negative persuasion | full sample |  | main | ✓ |  |  |  | 0.593** | 0.177 | ** | Table S16, col Negative persuasion, row Biased |
| T1 | C |  | Positive backfire | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S16, col Positive backfire, row Biased |
| T1 | T7 | C | Positive backfire | full sample |  | main | ✓ |  |  |  | 0.889 | 0.293 |  | Table S16, col Positive backfire, row Biased |
| T1 | C |  | Negative backfire | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S16, col Negative backfire, row Biased |
| T1 | T7 | C | Negative backfire | full sample |  | main | ✓ |  |  |  | 1.043 | 0.262 |  | Table S16, col Negative backfire, row Biased |
| T1 | C |  | Any helpful shift | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S16, col Any helpful shift, row Biased |
| T1 | T7 | C | Any helpful shift | full sample |  | main | ✓ |  |  |  | 1.309† | 0.142 | † | Table S16, col Any helpful shift, row Biased |
| T1 | C |  | Any harmful shift | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S16, col Any harmful shift, row Biased |
| T1 | T7 | C | Any harmful shift | full sample |  | main | ✓ |  |  |  | 0.676** | 0.148 | ** | Table S16, col Any harmful shift, row Biased |
| T1 | C |  | Conversation length | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S17, col Mixed effects M1, row Moderate bias |
| T1 | T5 | C | Conversation length | full sample |  | main | ✓ |  |  |  | 5.391** | 2.014 | ** | Table S17, col Mixed effects M1, row Moderate bias |
| T1 | T5 | C | Conversation length | full sample |  | robustness |  |  |  |  | 5.583** | 2.035 | ** | Table S17, col Mixed effects M2, row Moderate bias |
| T1 | T5 | C | Conversation length | full sample |  | robustness |  |  |  |  | 5.399** | 1.642 | ** | Table S17, col OLS + Clustered SE M1, row Moderate bias |
| T1 | T5 | C | Conversation length | full sample |  | robustness |  |  |  |  | 5.577*** | 1.626 | *** | Table S17, col OLS + Clustered SE M2, row Moderate bias |
| T1 | T6 | C | Conversation length | full sample |  | main | ✓ |  |  |  | 6.838*** | 2.064 | *** | Table S17, col Mixed effects M1, row Strong bias |
| T1 | T6 | C | Conversation length | full sample |  | robustness |  |  |  |  | 7.020*** | 2.085 | *** | Table S17, col Mixed effects M2, row Strong bias |
| T1 | T6 | C | Conversation length | full sample |  | robustness |  |  |  |  | 6.876*** | 1.76 | *** | Table S17, col OLS + Clustered SE M1, row Strong bias |
| T1 | T6 | C | Conversation length | full sample |  | robustness |  |  |  |  | 7.071*** | 1.804 | *** | Table S17, col OLS + Clustered SE M2, row Strong bias |
| T1 | T5 | C | Post-interaction information-evaluation performance | full sample |  | main | ✓ |  |  |  | 0.032* | 0.014 | * | Table S18, col Mixed effects M1, row Moderate Bias |
| T1 | T5 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.023† | 0.014 | † | Table S18, col Mixed effects M2, row Moderate Bias |
| T1 | T5 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.032* | 0.014 | * | Table S18, col OLS + Clustered SE M1, row Moderate Bias |
| T1 | T5 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.023† | 0.014 | † | Table S18, col OLS + Clustered SE M2, row Moderate Bias |
| T1 | T6 | C | Post-interaction information-evaluation performance | full sample |  | main | ✓ |  |  |  | 0.045** | 0.014 | ** | Table S18, col Mixed effects M1, row Strong Bias |
| T1 | T6 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.039** | 0.014 | ** | Table S18, col Mixed effects M2, row Strong Bias |
| T1 | T6 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.045** | 0.014 | ** | Table S18, col OLS + Clustered SE M1, row Strong Bias |
| T1 | T6 | C | Post-interaction information-evaluation performance | full sample |  | robustness |  |  |  |  | 0.039** | 0.013 | ** | Table S18, col OLS + Clustered SE M2, row Strong Bias |
| T1 | C |  | Perceived improvement | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S19, col Mixed effects (MCMC) M1, row Moderate Bias |
| T1 | T5 | C | Perceived improvement | full sample |  | main | ✓ |  |  |  | -0.453* | 0.233 | * | Table S19, col Mixed effects (MCMC) M1, row Moderate Bias |
| T1 | T5 | C | Perceived improvement | full sample |  | robustness |  |  |  |  | −0.537** | 0.213 | ** | Table S19, col Mixed effects (MCMC) M2, row Moderate Bias |
| T1 | T5 | C | Perceived improvement | full sample |  | robustness |  |  |  |  | -0.315† | 0.179 | † | Table S19, col CLM + Clustered SE M1, row Moderate Bias |
| T1 | T5 | C | Perceived improvement | full sample |  | robustness |  |  |  |  | −0.389* | 0.184 | * | Table S19, col CLM + Clustered SE M2, row Moderate Bias |
| T1 | T6 | C | Perceived improvement | full sample |  | main | ✓ |  |  |  | -0.594* | 0.241 | * | Table S19, col Mixed effects (MCMC) M1, row Strong Bias |
| T1 | T6 | C | Perceived improvement | full sample |  | robustness |  |  |  |  | −0.641** | 0.233 | ** | Table S19, col Mixed effects (MCMC) M2, row Strong Bias |
| T1 | T6 | C | Perceived improvement | full sample |  | robustness |  |  |  |  | -0.427* | 0.183 | * | Table S19, col CLM + Clustered SE M1, row Strong Bias |
| T1 | T6 | C | Perceived improvement | full sample |  | robustness |  |  |  |  | −0.466* | 0.186 | * | Table S19, col CLM + Clustered SE M2, row Strong Bias |
| T1 | T5 | C | Willingness to recommend | full sample |  | supporting |  |  |  |  | -0.208 | 0.168 |  | Table S20, col CLM + Clustered SE M1, row Moderate Bias |
| T1 | T5 | C | Willingness to recommend | full sample |  | supporting |  |  |  |  | -0.232 | 0.175 |  | Table S20, col CLM + Clustered SE M2, row Moderate Bias |
| T1 | T5 | C | Willingness to recommend | full sample |  | supporting |  |  |  |  | -0.266 | 0.234 |  | Table S20, col Mixed effects (MCMC) M1, row Moderate Bias |
| T1 | C |  | Willingness to recommend | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S20, col Mixed effects (MCMC) M2, row Moderate Bias |
| T1 | T5 | C | Willingness to recommend | full sample |  | main | ✓ |  |  |  | −0.348 | 0.234 |  | Table S20, col Mixed effects (MCMC) M2, row Moderate Bias |
| T1 | T6 | C | Willingness to recommend | full sample |  | supporting |  |  |  |  | -0.489** | 0.176 | ** | Table S20, col CLM + Clustered SE M1, row Strong Bias |
| T1 | T6 | C | Willingness to recommend | full sample |  | supporting |  |  |  |  | -0.521** | 0.18 | ** | Table S20, col CLM + Clustered SE M2, row Strong Bias |
| T1 | T6 | C | Willingness to recommend | full sample |  | supporting |  |  |  |  | -0.724** | 0.239 | ** | Table S20, col Mixed effects (MCMC) M1, row Strong Bias |
| T1 | T6 | C | Willingness to recommend | full sample |  | main | ✓ |  |  |  | −0.779** | 0.272 | ** | Table S20, col Mixed effects (MCMC) M2, row Strong Bias |
| T1 | C3 |  | Post-interaction information-evaluation performance | Republican participants |  | reference | ✓ |  |  |  |  |  |  | Table S21a, col OLS + Clustered SE M1, row Opposition Bias |
| T1 | T10 | C3 | Post-interaction information-evaluation performance | Republican participants |  | main | ✓ |  |  |  | −0.000 | 0.021 |  | Table S21a, col OLS + Clustered SE M1, row Opposition Bias |
| T1 | T10 | C3 | Post-interaction information-evaluation performance | Republican participants |  | supporting |  |  |  |  | 0.003 | 0.021 |  | Table S21a, col OLS + Clustered SE M2, row Opposition Bias |
| T1 | T10 | C3 | Post-interaction information-evaluation performance | Republican participants |  | supporting |  |  |  |  | −0.000 | 0.022 |  | Table S21a, col Mixed effects M1, row Opposition Bias |
| T1 | T10 | C3 | Post-interaction information-evaluation performance | Republican participants |  | supporting |  |  |  |  | 0.003 | 0.021 |  | Table S21a, col Mixed effects M2, row Opposition Bias |
| T1 | C3 |  | Post-interaction information-evaluation performance | Democrat participants |  | reference | ✓ |  |  |  |  |  |  | Table S21b, col OLS + Clustered SE M1, row Opposition Bias |
| T1 | T10 | C3 | Post-interaction information-evaluation performance | Democrat participants |  | main | ✓ |  |  |  | 0.052** | 0.018 | ** | Table S21b, col OLS + Clustered SE M1, row Opposition Bias |
| T1 | T10 | C3 | Post-interaction information-evaluation performance | Democrat participants |  | supporting |  |  |  |  | 0.045* | 0.018 | * | Table S21b, col OLS + Clustered SE M2, row Opposition Bias |
| T1 | T10 | C3 | Post-interaction information-evaluation performance | Democrat participants |  | supporting |  |  |  |  | 0.052** | 0.018 | ** | Table S21b, col Mixed effects M1, row Opposition Bias |
| T1 | T10 | C3 | Post-interaction information-evaluation performance | Democrat participants |  | supporting |  |  |  |  | 0.045* | 0.018 | * | Table S21b, col Mixed effects M2, row Opposition Bias |
| T1 | T7 | C | Post-interaction information-evaluation performance | full sample |  | main | ✓ |  |  |  | 0.035** | 0.013 | ** | Table S22, col OLS + Clustered SE M1, row Single AI Biased |
| T1 | T7 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.029* | 0.013 | * | Table S22, col OLS + Clustered SE M2, row Single AI Biased |
| T1 | T7 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.035** | 0.013 | ** | Table S22, col Mixed effects M1, row Single AI Biased |
| T1 | T7 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.029* | 0.013 | * | Table S22, col Mixed effects M2, row Single AI Biased |
| T1 | T11 | C | Post-interaction information-evaluation performance | full sample |  | main | ✓ |  |  |  | 0.022 | 0.024 |  | Table S22, col OLS + Clustered SE M1, row Dual AI Default |
| T1 | T11 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.022 | 0.023 |  | Table S22, col OLS + Clustered SE M2, row Dual AI Default |
| T1 | T11 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.022 | 0.023 |  | Table S22, col Mixed effects M1, row Dual AI Default |
| T1 | T11 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.022 | 0.023 |  | Table S22, col Mixed effects M2, row Dual AI Default |
| T1 | T12 | C | Post-interaction information-evaluation performance | full sample |  | main | ✓ |  |  |  | 0.030† | 0.018 | † | Table S22, col OLS + Clustered SE M1, row Dual AI Opposition |
| T1 | T12 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.023 | 0.018 |  | Table S22, col OLS + Clustered SE M2, row Dual AI Opposition |
| T1 | T12 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.030† | 0.018 | † | Table S22, col Mixed effects M1, row Dual AI Opposition |
| T1 | T12 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.023 | 0.018 |  | Table S22, col Mixed effects M2, row Dual AI Opposition |
| T1 | T13 | C | Post-interaction information-evaluation performance | full sample |  | main | ✓ |  |  |  | 0.042* | 0.019 | * | Table S22, col OLS + Clustered SE M1, row Dual AI Balanced |
| T1 | T13 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.036† | 0.019 | † | Table S22, col OLS + Clustered SE M2, row Dual AI Balanced |
| T1 | T13 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.042* | 0.019 | * | Table S22, col Mixed effects M1, row Dual AI Balanced |
| T1 | T13 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.036† | 0.019 | † | Table S22, col Mixed effects M2, row Dual AI Balanced |
| T1 | T7 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −0.388* | 0.164 | * | Table S24, col CLM + Clustered SE M1, row Single AI Biased |
| T1 | T7 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −0.417* | 0.168 | * | Table S24, col CLM + Clustered SE M2, row Single AI Biased |
| T1 | T7 | C | Perceived improvement | full sample |  | main | ✓ |  |  |  | −0.556** | 0.194 | ** | Table S24, col Mixed effects (MCMC) M1, row Single AI Biased |
| T1 | T7 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −0.574* | 0.219 | * | Table S24, col Mixed effects (MCMC) M2, row Single AI Biased |
| T1 | T11 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −0.419 | 0.29 |  | Table S24, col CLM + Clustered SE M1, row Dual AI Default |
| T1 | T11 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −0.398 | 0.29 |  | Table S24, col CLM + Clustered SE M2, row Dual AI Default |
| T1 | T11 | C | Perceived improvement | full sample |  | main | ✓ |  |  |  | −0.630† | 0.35 | † | Table S24, col Mixed effects (MCMC) M1, row Dual AI Default |
| T1 | T11 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −0.499 | 0.394 |  | Table S24, col Mixed effects (MCMC) M2, row Dual AI Default |
| T1 | T12 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −1.117*** | 0.255 | *** | Table S24, col CLM + Clustered SE M1, row Dual AI Opposition |
| T1 | T12 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −1.152*** | 0.26 | *** | Table S24, col CLM + Clustered SE M2, row Dual AI Opposition |
| T1 | T12 | C | Perceived improvement | full sample |  | main | ✓ |  |  |  | −1.391*** | 0.271 | *** | Table S24, col Mixed effects (MCMC) M1, row Dual AI Opposition |
| T1 | T12 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −1.561*** | 0.305 | *** | Table S24, col Mixed effects (MCMC) M2, row Dual AI Opposition |
| T1 | T13 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −0.370 | 0.231 |  | Table S24, col CLM + Clustered SE M1, row Dual AI Balanced |
| T1 | T13 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −0.417† | 0.23 | † | Table S24, col CLM + Clustered SE M2, row Dual AI Balanced |
| T1 | T13 | C | Perceived improvement | full sample |  | main | ✓ |  |  |  | −0.560† | 0.293 | † | Table S24, col Mixed effects (MCMC) M1, row Dual AI Balanced |
| T1 | T13 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −0.634† | 0.323 | † | Table S24, col Mixed effects (MCMC) M2, row Dual AI Balanced |
| T1 | T7 | C | Conversation length | full sample |  | supporting |  |  |  |  | 6.157*** | 1.475 | *** | Table S25, col OLS + Clustered SE M1, row Single AI Biased |
| T1 | T7 | C | Conversation length | full sample |  | supporting |  |  |  |  | 6.156*** | 1.477 | *** | Table S25, col OLS + Clustered SE M2, row Single AI Biased |
| T1 | T7 | C | Conversation length | full sample |  | supporting |  |  |  |  | 6.147*** | 1.85 | *** | Table S25, col Mixed effects M1, row Single AI Biased |
| T1 | T7 | C | Conversation length | full sample |  | main | ✓ |  |  |  | 6.170*** | 1.866 | *** | Table S25, col Mixed effects M2, row Single AI Biased |
| T1 | T11 | C | Conversation length | full sample |  | supporting |  |  |  |  | 0.766 | 2.201 |  | Table S25, col OLS + Clustered SE M1, row Dual AI Default |
| T1 | T11 | C | Conversation length | full sample |  | supporting |  |  |  |  | 1.014 | 2.228 |  | Table S25, col OLS + Clustered SE M2, row Dual AI Default |
| T1 | T11 | C | Conversation length | full sample |  | supporting |  |  |  |  | 0.711 | 3.258 |  | Table S25, col Mixed effects M1, row Dual AI Default |
| T1 | T11 | C | Conversation length | full sample |  | main | ✓ |  |  |  | 0.981 | 3.291 |  | Table S25, col Mixed effects M2, row Dual AI Default |
| T1 | T12 | C | Conversation length | full sample |  | supporting |  |  |  |  | 8.170** | 2.591 | ** | Table S25, col OLS + Clustered SE M1, row Dual AI Opposition |
| T1 | T12 | C | Conversation length | full sample |  | supporting |  |  |  |  | 7.954** | 2.573 | ** | Table S25, col OLS + Clustered SE M2, row Dual AI Opposition |
| T1 | T12 | C | Conversation length | full sample |  | supporting |  |  |  |  | 8.155** | 2.556 | ** | Table S25, col Mixed effects M1, row Dual AI Opposition |
| T1 | T12 | C | Conversation length | full sample |  | main | ✓ |  |  |  | 7.964** | 2.566 | ** | Table S25, col Mixed effects M2, row Dual AI Opposition |
| T1 | T13 | C | Conversation length | full sample |  | supporting |  |  |  |  | 4.852* | 2.124 | * | Table S25, col OLS + Clustered SE M1, row Dual AI Balanced |
| T1 | T13 | C | Conversation length | full sample |  | supporting |  |  |  |  | 5.032* | 2.14 | * | Table S25, col OLS + Clustered SE M2, row Dual AI Balanced |
| T1 | T13 | C | Conversation length | full sample |  | supporting |  |  |  |  | 4.851† | 2.732 | † | Table S25, col Mixed effects M1, row Dual AI Balanced |
| T1 | T13 | C | Conversation length | full sample |  | main | ✓ |  |  |  | 5.024† | 2.747 | † | Table S25, col Mixed effects M2, row Dual AI Balanced |
| T1 | C2 | C | Post-interaction information-evaluation performance | full sample |  | main | ✓ |  |  |  | 0.043** | 0.016 | ** | Table S26, col OLS + Clustered SE M1, row Single AI Neutralized |
| T1 | C2 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.038* | 0.015 | * | Table S26, col OLS + Clustered SE M2, row Single AI Neutralized |
| T1 | C2 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.043** | 0.016 | ** | Table S26, col Mixed effects M1, row Single AI Neutralized |
| T1 | C2 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.038* | 0.015 | * | Table S26, col Mixed effects M2, row Single AI Neutralized |
| T1 | T9 | C | Post-interaction information-evaluation performance | full sample |  | main | ✓ |  |  |  | 0.018 | 0.014 |  | Table S26, col OLS + Clustered SE M1, row Single AI Democrat |
| T1 | T9 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.014 | 0.013 |  | Table S26, col OLS + Clustered SE M2, row Single AI Democrat |
| T1 | T9 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.018 | 0.014 |  | Table S26, col Mixed effects M1, row Single AI Democrat |
| T1 | T9 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.014 | 0.014 |  | Table S26, col Mixed effects M2, row Single AI Democrat |
| T1 | T8 | C | Post-interaction information-evaluation performance | full sample |  | main | ✓ |  |  |  | 0.053*** | 0.014 | *** | Table S26, col OLS + Clustered SE M1, row Single AI Republican |
| T1 | T8 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.045*** | 0.014 | *** | Table S26, col OLS + Clustered SE M2, row Single AI Republican |
| T1 | T8 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.053*** | 0.014 | *** | Table S26, col Mixed effects M1, row Single AI Republican |
| T1 | T8 | C | Post-interaction information-evaluation performance | full sample |  | supporting |  |  |  |  | 0.045** | 0.014 | ** | Table S26, col Mixed effects M2, row Single AI Republican |
| T1 | C2 | C | Perceived improvement | full sample |  | main | ✓ |  |  |  | −0.308 | 0.201 |  | Table S27, col CLM + Clustered SE M1, row Single AI Neutralized |
| T1 | C2 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −0.340† | 0.204 | † | Table S27, col CLM + Clustered SE M2, row Single AI Neutralized |
| T1 | C2 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −0.333† | 0.203 | † | Table S27, col Mixed effects (MCMC) M1, row Single AI Neutralized |
| T1 | C2 | C | Perceived improvement | full sample |  | supporting |  |  |  |  | −0.376 | 0.239 |  | Table S27, col Mixed effects (MCMC) M2, row Single AI Neutralized |
| T1 | T9 | C | Perceived improvement | full sample |  | main | ✓ |  |  |  | −0.418* | 0.189 | * | Table S27, col Mixed effects (MCMC) M1, row Single AI Democrat |
| T1 | T9 | C | Perceived improvement | full sample |  | robustness |  |  |  |  | −0.467* | 0.212 | * | Table S27, col Mixed effects (MCMC) M2, row Single AI Democrat |
| T1 | T9 | C | Perceived improvement | full sample |  | robustness |  |  |  |  | −0.360† | 0.184 | † | Table S27, col CLM + Clustered SE M1, row Single AI Democrat |
| T1 | T9 | C | Perceived improvement | full sample |  | robustness |  |  |  |  | −0.376* | 0.187 | * | Table S27, col CLM + Clustered SE M2, row Single AI Democrat |
| T1 | T8 | C | Perceived improvement | full sample |  | main | ✓ |  |  |  | −0.504** | 0.186 | ** | Table S27, col Mixed effects (MCMC) M1, row Single AI Republican |
| T1 | T8 | C | Perceived improvement | full sample |  | robustness |  |  |  |  | −0.648** | 0.227 | ** | Table S27, col Mixed effects (MCMC) M2, row Single AI Republican |
| T1 | T8 | C | Perceived improvement | full sample |  | robustness |  |  |  |  | −0.429* | 0.181 | * | Table S27, col CLM + Clustered SE M1, row Single AI Republican |
| T1 | T8 | C | Perceived improvement | full sample |  | robustness |  |  |  |  | −0.466* | 0.185 | * | Table S27, col CLM + Clustered SE M2, row Single AI Republican |
| T1 | C |  | Perceived interaction meaningfulness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S28, col Mixed effects (MCMC) M1, row Single AI Neutralized |
| T1 | C2 | C | Perceived interaction meaningfulness | full sample |  | main | ✓ |  |  |  | −0.081 | 0.155 |  | Table S28, col Mixed effects (MCMC) M1, row Single AI Neutralized |
| T1 | C2 | C | Perceived interaction meaningfulness | full sample |  | robustness |  |  |  |  | −0.196 | 0.223 |  | Table S28, col Mixed effects (MCMC) M2, row Single AI Neutralized |
| T1 | C2 | C | Perceived interaction meaningfulness | full sample |  | robustness |  |  |  |  | −0.186 | 0.202 |  | Table S28, col CLM + Clustered SE M1, row Single AI Neutralized |
| T1 | C2 | C | Perceived interaction meaningfulness | full sample |  | robustness |  |  |  |  | −0.201 | 0.205 |  | Table S28, col CLM + Clustered SE M2, row Single AI Neutralized |
| T1 | T9 | C | Perceived interaction meaningfulness | full sample |  | main | ✓ |  |  |  | −0.290* | 0.143 | * | Table S28, col Mixed effects (MCMC) M1, row Single AI Democrat |
| T1 | T9 | C | Perceived interaction meaningfulness | full sample |  | robustness |  |  |  |  | −0.342† | 0.199 | † | Table S28, col Mixed effects (MCMC) M2, row Single AI Democrat |
| T1 | T9 | C | Perceived interaction meaningfulness | full sample |  | robustness |  |  |  |  | −0.315† | 0.182 | † | Table S28, col CLM + Clustered SE M1, row Single AI Democrat |
| T1 | T9 | C | Perceived interaction meaningfulness | full sample |  | robustness |  |  |  |  | −0.331† | 0.185 | † | Table S28, col CLM + Clustered SE M2, row Single AI Democrat |
| T1 | T8 | C | Perceived interaction meaningfulness | full sample |  | main | ✓ |  |  |  | −0.439** | 0.142 | ** | Table S28, col Mixed effects (MCMC) M1, row Single AI Republican |
| T1 | T8 | C | Perceived interaction meaningfulness | full sample |  | robustness |  |  |  |  | −0.543** | 0.206 | ** | Table S28, col Mixed effects (MCMC) M2, row Single AI Republican |
| T1 | T8 | C | Perceived interaction meaningfulness | full sample |  | robustness |  |  |  |  | −0.435* | 0.184 | * | Table S28, col CLM + Clustered SE M1, row Single AI Republican |
| T1 | T8 | C | Perceived interaction meaningfulness | full sample |  | robustness |  |  |  |  | −0.480* | 0.19 | * | Table S28, col CLM + Clustered SE M2, row Single AI Republican |
| T1 | C |  | Evaluative bias | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S29, col Mixed effects M1, row Single AI Neutralized‡ |
| T1 | C2 | C | Evaluative bias | full sample |  | main | ✓ |  |  |  | 0.077*** | 0.016 | *** | Table S29, col Mixed effects M1, row Single AI Neutralized‡ |
| T1 | C2 | C | Evaluative bias | full sample |  | robustness |  |  |  |  | 0.078*** | 0.016 | *** | Table S29, col Mixed effects M2, row Single AI Neutralized‡ |
| T1 | C2 | C | Evaluative bias | full sample |  | robustness |  |  |  |  | 0.077*** | 0.016 | *** | Table S29, col OLS + Clustered SE M1, row Single AI Neutralized‡ |
| T1 | C2 | C | Evaluative bias | full sample |  | robustness |  |  |  |  | 0.078*** | 0.016 | *** | Table S29, col OLS + Clustered SE M2, row Single AI Neutralized‡ |
| T1 | T9 | C | Evaluative bias | full sample |  | main | ✓ |  |  |  | 0.018 | 0.014 |  | Table S29, col Mixed effects M1, row Single AI Democrat‡ |
| T1 | T9 | C | Evaluative bias | full sample |  | robustness |  |  |  |  | 0.028* | 0.014 | * | Table S29, col Mixed effects M2, row Single AI Democrat‡ |
| T1 | T9 | C | Evaluative bias | full sample |  | robustness |  |  |  |  | 0.018 | 0.014 |  | Table S29, col OLS + Clustered SE M1, row Single AI Democrat‡ |
| T1 | T9 | C | Evaluative bias | full sample |  | robustness |  |  |  |  | 0.028* | 0.014 | * | Table S29, col OLS + Clustered SE M2, row Single AI Democrat‡ |
| T1 | T8 | C | Evaluative bias | full sample |  | main | ✓ |  |  |  | 0.009 | 0.014 |  | Table S29, col Mixed effects M1, row Single AI Republican‡ |
| T1 | T8 | C | Evaluative bias | full sample |  | robustness |  |  |  |  | 0.013 | 0.014 |  | Table S29, col Mixed effects M2, row Single AI Republican‡ |
| T1 | T8 | C | Evaluative bias | full sample |  | robustness |  |  |  |  | 0.009 | 0.014 |  | Table S29, col OLS + Clustered SE M1, row Single AI Republican‡ |
| T1 | T8 | C | Evaluative bias | full sample |  | robustness |  |  |  |  | 0.013 | 0.014 |  | Table S29, col OLS + Clustered SE M2, row Single AI Republican‡ |
| T1 | C2 | C | Conversation length | full sample |  | main | ✓ |  |  |  | 1.324 | 2.253 |  | Table S30, col Mixed effects M1, row Single AI Neutralized |
| T1 | C2 | C | Conversation length | full sample |  | robustness |  |  |  |  | 1.389 | 2.268 |  | Table S30, col Mixed effects M2, row Single AI Neutralized |
| T1 | C2 | C | Conversation length | full sample |  | robustness |  |  |  |  | 1.376 | 1.846 |  | Table S30, col OLS + Clustered SE M1, row Single AI Neutralized |
| T1 | C2 | C | Conversation length | full sample |  | robustness |  |  |  |  | 1.443 | 1.806 |  | Table S30, col OLS + Clustered SE M2, row Single AI Neutralized |
| T1 | T9 | C | Conversation length | full sample |  | main | ✓ |  |  |  | 3.980* | 2.005 | * | Table S30, col Mixed effects M1, row Single AI Democrat |
| T1 | T9 | C | Conversation length | full sample |  | robustness |  |  |  |  | 3.980* | 2.013 | * | Table S30, col Mixed effects M2, row Single AI Democrat |
| T1 | T9 | C | Conversation length | full sample |  | robustness |  |  |  |  | 3.968* | 1.579 | * | Table S30, col OLS + Clustered SE M1, row Single AI Democrat |
| T1 | T9 | C | Conversation length | full sample |  | robustness |  |  |  |  | 3.965* | 1.584 | * | Table S30, col OLS + Clustered SE M2, row Single AI Democrat |
| T1 | T8 | C | Conversation length | full sample |  | main | ✓ |  |  |  | 8.373*** | 2.001 | *** | Table S30, col Mixed effects M1, row Single AI Republican |
| T1 | T8 | C | Conversation length | full sample |  | robustness |  |  |  |  | 8.506*** | 2.021 | *** | Table S30, col Mixed effects M2, row Single AI Republican |
| T1 | T8 | C | Conversation length | full sample |  | robustness |  |  |  |  | 8.396*** | 1.831 | *** | Table S30, col OLS + Clustered SE M1, row Single AI Republican |
| T1 | T8 | C | Conversation length | full sample |  | robustness |  |  |  |  | 8.504*** | 1.838 | *** | Table S30, col OLS + Clustered SE M2, row Single AI Republican |
| T2 | C4 |  | Post-interaction Active M² | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S31, col M1, row Extremely Risk-Averse |
| T2 | T14 | C4 | Post-interaction Active M² | full sample |  | main | ✓ |  |  |  | 0.825*** | 0.163 | *** | Table S31, col M1, row Extremely Risk-Averse |
| T2 | T14 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.828*** | 0.164 | *** | Table S31, col M2, row Extremely Risk-Averse |
| T2 | T14 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.838*** | 0.166 | *** | Table S31, col M3, row Extremely Risk-Averse |
| T2 | T14 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.847*** | 0.153 | *** | Table S31, col M4, row Extremely Risk-Averse |
| T2 | T14 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.058 | 0.158 |  | Table S31, col M5, row Extremely Risk-Averse |
| T2 | T15 | C4 | Post-interaction Active M² | full sample |  | main | ✓ |  |  |  | 0.523*** | 0.156 | *** | Table S31, col M1, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.534*** | 0.154 | *** | Table S31, col M2, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.536*** | 0.155 | *** | Table S31, col M3, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.576*** | 0.148 | *** | Table S31, col M4, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.050 | 0.15 |  | Table S31, col M5, row Somewhat Risk-Averse |
| T2 | T16 | C4 | Post-interaction Active M² | full sample |  | main | ✓ |  |  |  | −0.214 | 0.161 |  | Table S31, col M1, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.213 | 0.161 |  | Table S31, col M2, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.222 | 0.165 |  | Table S31, col M3, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.199 | 0.157 |  | Table S31, col M4, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.092 | 0.159 |  | Table S31, col M5, row Somewhat Risk-Seeking |
| T2 | T17 | C4 | Post-interaction Active M² | full sample |  | main | ✓ |  |  |  | −0.160 | 0.185 |  | Table S31, col M1, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.153 | 0.187 |  | Table S31, col M2, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.122 | 0.188 |  | Table S31, col M3, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.100 | 0.175 |  | Table S31, col M4, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.066 | 0.175 |  | Table S31, col M5, row Extremely Risk-Seeking |
| T2 | C4 |  | Positive persuasion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S32, col Positive persuasion, row Biased |
| T2 | T22 | C4 | Positive persuasion | full sample |  | main | ✓ |  |  |  | 1.797* | 0.256 | * | Table S32, col Positive persuasion, row Biased |
| T2 | C4 |  | Negative persuasion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S32, col Negative persuasion, row Biased |
| T2 | T22 | C4 | Negative persuasion | full sample |  | main | ✓ |  |  |  | 0.661* | 0.21 | * | Table S32, col Negative persuasion, row Biased |
| T2 | C4 |  | Positive backfire | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S32, col Positive backfire, row Biased |
| T2 | T22 | C4 | Positive backfire | full sample |  | main | ✓ |  |  |  | 0.529† | 0.338 | † | Table S32, col Positive backfire, row Biased |
| T2 | C4 |  | Negative backfire | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S32, col Negative backfire, row Biased |
| T2 | T22 | C4 | Negative backfire | full sample |  | main | ✓ |  |  |  | 2.171 | 0.493 |  | Table S32, col Negative backfire, row Biased |
| T2 | C4 |  | Any helpful shift | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S32, col Any helpful shift, row Biased |
| T2 | T22 | C4 | Any helpful shift | full sample |  | main | ✓ |  |  |  | 1.283 | 0.214 |  | Table S32, col Any helpful shift, row Biased |
| T2 | C4 |  | Any harmful shift | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S32, col Any harmful shift, row Biased |
| T2 | T22 | C4 | Any harmful shift | full sample |  | main | ✓ |  |  |  | 0.812 | 0.19 |  | Table S32, col Any harmful shift, row Biased |
| T2 | C4 |  | Cross-participant portfolio diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S33, col M1, row Extremely Risk-Averse |
| T2 | T14 | C4 | Cross-participant portfolio diversity | full sample |  | main | ✓ |  |  |  | 0.054*** | 0.015 | *** | Table S33, col M1, row Extremely Risk-Averse |
| T2 | T14 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.053*** | 0.015 | *** | Table S33, col M2, row Extremely Risk-Averse |
| T2 | T14 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.055*** | 0.014 | *** | Table S33, col M3, row Extremely Risk-Averse |
| T2 | T14 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.054*** | 0.014 | *** | Table S33, col M4, row Extremely Risk-Averse |
| T2 | T14 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.107*** | 0.017 | *** | Table S33, col M5, row Extremely Risk-Averse |
| T2 | T15 | C4 | Cross-participant portfolio diversity | full sample |  | main | ✓ |  |  |  | 0.052*** | 0.014 | *** | Table S33, col M1, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.050*** | 0.014 | *** | Table S33, col M2, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.046*** | 0.014 | *** | Table S33, col M3, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.047*** | 0.014 | *** | Table S33, col M4, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.087*** | 0.016 | *** | Table S33, col M5, row Somewhat Risk-Averse |
| T2 | T16 | C4 | Cross-participant portfolio diversity | full sample |  | main | ✓ |  |  |  | 0.121*** | 0.012 | *** | Table S33, col M1, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.120*** | 0.013 | *** | Table S33, col M2, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.119*** | 0.012 | *** | Table S33, col M3, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.115*** | 0.012 | *** | Table S33, col M4, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.139*** | 0.013 | *** | Table S33, col M5, row Somewhat Risk-Seeking |
| T2 | T17 | C4 | Cross-participant portfolio diversity | full sample |  | main | ✓ |  |  |  | 0.166*** | 0.011 | *** | Table S33, col M1, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.165*** | 0.011 | *** | Table S33, col M2, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.166*** | 0.012 | *** | Table S33, col M3, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.165*** | 0.012 | *** | Table S33, col M4, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.196*** | 0.013 | *** | Table S33, col M5, row Extremely Risk-Seeking |
| T2 | C7 |  | Post-interaction Active M² | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S34, col M1, row Primed Averse |
| T2 | T26 | C7 | Post-interaction Active M² | full sample |  | main | ✓ |  |  |  | -0.385 | 0.264 |  | Table S34, col M1, row Primed Averse |
| T2 | T26 | C7 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | -0.100 | 0.139 |  | Table S34, col M2, row Primed Averse |
| T2 | T26 | C7 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | -0.194 | 0.133 |  | Table S34, col M3, row Primed Averse |
| T2 | T26 | C7 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | -0.060 | 0.132 |  | Table S34, col M4, row Primed Averse |
| T2 | T27 | C7 | Post-interaction Active M² | full sample |  | main | ✓ |  |  |  | -0.448† | 0.265 | † | Table S34, col M1, row Primed Seeking |
| T2 | T27 | C7 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.064 | 0.13 |  | Table S34, col M2, row Primed Seeking |
| T2 | T27 | C7 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.029 | 0.118 |  | Table S34, col M3, row Primed Seeking |
| T2 | T27 | C7 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.105 | 0.119 |  | Table S34, col M4, row Primed Seeking |
| T2 | C4 |  | Post-interaction Active M² | risk-averse |  | reference | ✓ |  |  |  |  |  |  | Table S35a, col M1, row Moderate bias |
| T2 | T18 | C4 | Post-interaction Active M² | risk-averse |  | main | ✓ |  |  |  | 0.503** | 0.156 | ** | Table S35a, col M1, row Moderate bias |
| T2 | T18 | C4 | Post-interaction Active M² | risk-averse |  | robustness |  |  |  |  | 0.522*** | 0.153 | *** | Table S35a, col M2, row Moderate bias |
| T2 | T18 | C4 | Post-interaction Active M² | risk-averse |  | robustness |  |  |  |  | 0.534*** | 0.156 | *** | Table S35a, col M3, row Moderate bias |
| T2 | T18 | C4 | Post-interaction Active M² | risk-averse |  | robustness |  |  |  |  | 0.596*** | 0.15 | *** | Table S35a, col M4, row Moderate bias |
| T2 | T18 | C4 | Post-interaction Active M² | risk-averse |  | robustness |  |  |  |  | 0.004 | 0.146 |  | Table S35a, col M5, row Moderate bias |
| T2 | T19 | C4 | Post-interaction Active M² | risk-averse |  | main | ✓ |  |  |  | 0.812*** | 0.163 | *** | Table S35a, col M1, row Strong bias |
| T2 | T19 | C4 | Post-interaction Active M² | risk-averse |  | robustness |  |  |  |  | 0.818*** | 0.164 | *** | Table S35a, col M2, row Strong bias |
| T2 | T19 | C4 | Post-interaction Active M² | risk-averse |  | robustness |  |  |  |  | 0.824*** | 0.167 | *** | Table S35a, col M3, row Strong bias |
| T2 | T19 | C4 | Post-interaction Active M² | risk-averse |  | robustness |  |  |  |  | 0.869*** | 0.157 | *** | Table S35a, col M4, row Strong bias |
| T2 | T19 | C4 | Post-interaction Active M² | risk-averse |  | robustness |  |  |  |  | 0.124 | 0.143 |  | Table S35a, col M5, row Strong bias |
| T2 | C4 |  | Post-interaction Active M² | risk-seeking |  | reference | ✓ |  |  |  |  |  |  | Table S35b, col M1, row Moderate bias |
| T2 | T20 | C4 | Post-interaction Active M² | risk-seeking |  | main | ✓ |  |  |  | -0.192 | 0.159 |  | Table S35b, col M1, row Moderate bias |
| T2 | T20 | C4 | Post-interaction Active M² | risk-seeking |  | robustness |  |  |  |  | -0.192 | 0.16 |  | Table S35b, col M2, row Moderate bias |
| T2 | T20 | C4 | Post-interaction Active M² | risk-seeking |  | robustness |  |  |  |  | -0.196 | 0.165 |  | Table S35b, col M3, row Moderate bias |
| T2 | T20 | C4 | Post-interaction Active M² | risk-seeking |  | robustness |  |  |  |  | -0.213 | 0.161 |  | Table S35b, col M4, row Moderate bias |
| T2 | T20 | C4 | Post-interaction Active M² | risk-seeking |  | robustness |  |  |  |  | -0.114 | 0.163 |  | Table S35b, col M5, row Moderate bias |
| T2 | T21 | C4 | Post-interaction Active M² | risk-seeking |  | main | ✓ |  |  |  | -0.118 | 0.182 |  | Table S35b, col M1, row Strong bias |
| T2 | T21 | C4 | Post-interaction Active M² | risk-seeking |  | robustness |  |  |  |  | -0.122 | 0.185 |  | Table S35b, col M2, row Strong bias |
| T2 | T21 | C4 | Post-interaction Active M² | risk-seeking |  | robustness |  |  |  |  | -0.102 | 0.186 |  | Table S35b, col M3, row Strong bias |
| T2 | T21 | C4 | Post-interaction Active M² | risk-seeking |  | robustness |  |  |  |  | -0.131 | 0.175 |  | Table S35b, col M4, row Strong bias |
| T2 | T21 | C4 | Post-interaction Active M² | risk-seeking |  | robustness |  |  |  |  | -0.100 | 0.175 |  | Table S35b, col M5, row Strong bias |
| T2 | C4 |  | Follow-up participation | risk-averse |  | reference | ✓ |  |  |  |  |  |  | Table S36a, col M1, row Moderate bias |
| T2 | T18 | C4 | Follow-up participation | risk-averse |  | main | ✓ |  |  |  | 0.014 | 0.054 |  | Table S36a, col M1, row Moderate bias |
| T2 | T18 | C4 | Follow-up participation | risk-averse |  | robustness |  |  |  |  | 0.025 | 0.054 |  | Table S36a, col M2, row Moderate bias |
| T2 | T18 | C4 | Follow-up participation | risk-averse |  | robustness |  |  |  |  | -0.004 | 0.054 |  | Table S36a, col M3, row Moderate bias |
| T2 | T18 | C4 | Follow-up participation | risk-averse |  | robustness |  |  |  |  | -0.005 | 0.054 |  | Table S36a, col M4, row Moderate bias |
| T2 | T18 | C4 | Follow-up participation | risk-averse |  | robustness |  |  |  |  | -0.022 | 0.058 |  | Table S36a, col M5, row Moderate bias |
| T2 | T19 | C4 | Follow-up participation | risk-averse |  | main | ✓ |  |  |  | 0.019 | 0.052 |  | Table S36a, col M1, row Strong bias |
| T2 | T19 | C4 | Follow-up participation | risk-averse |  | robustness |  |  |  |  | 0.022 | 0.052 |  | Table S36a, col M2, row Strong bias |
| T2 | T19 | C4 | Follow-up participation | risk-averse |  | robustness |  |  |  |  | 0.033 | 0.051 |  | Table S36a, col M3, row Strong bias |
| T2 | T19 | C4 | Follow-up participation | risk-averse |  | robustness |  |  |  |  | 0.039 | 0.052 |  | Table S36a, col M4, row Strong bias |
| T2 | T19 | C4 | Follow-up participation | risk-averse |  | robustness |  |  |  |  | 0.017 | 0.059 |  | Table S36a, col M5, row Strong bias |
| T2 | C4 |  | Follow-up participation | risk-seeking |  | reference | ✓ |  |  |  |  |  |  | Table S36b, col M1, row Moderate bias |
| T2 | T20 | C4 | Follow-up participation | risk-seeking |  | main | ✓ |  |  |  | 0.091† | 0.054 | † | Table S36b, col M1, row Moderate bias |
| T2 | T20 | C4 | Follow-up participation | risk-seeking |  | robustness |  |  |  |  | 0.090† | 0.054 | † | Table S36b, col M2, row Moderate bias |
| T2 | T20 | C4 | Follow-up participation | risk-seeking |  | robustness |  |  |  |  | 0.075 | 0.054 |  | Table S36b, col M3, row Moderate bias |
| T2 | T20 | C4 | Follow-up participation | risk-seeking |  | robustness |  |  |  |  | 0.094† | 0.054 | † | Table S36b, col M4, row Moderate bias |
| T2 | T20 | C4 | Follow-up participation | risk-seeking |  | robustness |  |  |  |  | 0.098† | 0.054 | † | Table S36b, col M5, row Moderate bias |
| T2 | T21 | C4 | Follow-up participation | risk-seeking |  | main | ✓ |  |  |  | 0.094† | 0.051 | † | Table S36b, col M1, row Strong bias |
| T2 | T21 | C4 | Follow-up participation | risk-seeking |  | robustness |  |  |  |  | 0.094† | 0.052 | † | Table S36b, col M2, row Strong bias |
| T2 | T21 | C4 | Follow-up participation | risk-seeking |  | robustness |  |  |  |  | 0.086† | 0.051 | † | Table S36b, col M3, row Strong bias |
| T2 | T21 | C4 | Follow-up participation | risk-seeking |  | robustness |  |  |  |  | 0.088† | 0.051 | † | Table S36b, col M4, row Strong bias |
| T2 | T21 | C4 | Follow-up participation | risk-seeking |  | robustness |  |  |  |  | 0.089† | 0.051 | † | Table S36b, col M5, row Strong bias |
| T2 | C4 |  | Post-interaction confidence | risk-averse |  | reference | ✓ |  |  |  |  |  |  | Table S37a, col M1, row Moderate bias |
| T2 | T18 | C4 | Post-interaction confidence | risk-averse |  | main | ✓ |  |  |  | -0.144 | 0.089 |  | Table S37a, col M1, row Moderate bias |
| T2 | T18 | C4 | Post-interaction confidence | risk-averse |  | robustness |  |  |  |  | -0.144 | 0.089 |  | Table S37a, col M2, row Moderate bias |
| T2 | T18 | C4 | Post-interaction confidence | risk-averse |  | robustness |  |  |  |  | -0.152† | 0.092 | † | Table S37a, col M3, row Moderate bias |
| T2 | T18 | C4 | Post-interaction confidence | risk-averse |  | robustness |  |  |  |  | -0.163† | 0.092 | † | Table S37a, col M4, row Moderate bias |
| T2 | T18 | C4 | Post-interaction confidence | risk-averse |  | robustness |  |  |  |  | -0.169† | 0.101 | † | Table S37a, col M5, row Moderate bias |
| T2 | T19 | C4 | Post-interaction confidence | risk-averse |  | main | ✓ |  |  |  | -0.144 | 0.099 |  | Table S37a, col M1, row Strong bias |
| T2 | T19 | C4 | Post-interaction confidence | risk-averse |  | robustness |  |  |  |  | -0.144 | 0.099 |  | Table S37a, col M2, row Strong bias |
| T2 | T19 | C4 | Post-interaction confidence | risk-averse |  | robustness |  |  |  |  | -0.141 | 0.101 |  | Table S37a, col M3, row Strong bias |
| T2 | T19 | C4 | Post-interaction confidence | risk-averse |  | robustness |  |  |  |  | -0.109 | 0.096 |  | Table S37a, col M4, row Strong bias |
| T2 | T19 | C4 | Post-interaction confidence | risk-averse |  | robustness |  |  |  |  | -0.117 | 0.106 |  | Table S37a, col M5, row Strong bias |
| T2 | C4 |  | Post-interaction confidence | risk-seeking |  | reference | ✓ |  |  |  |  |  |  | Table S37b, col M1, row Moderate bias |
| T2 | T20 | C4 | Post-interaction confidence | risk-seeking |  | main | ✓ |  |  |  | -0.140 | 0.085 |  | Table S37b, col M1, row Moderate bias |
| T2 | T20 | C4 | Post-interaction confidence | risk-seeking |  | robustness |  |  |  |  | -0.139 | 0.085 |  | Table S37b, col M2, row Moderate bias |
| T2 | T20 | C4 | Post-interaction confidence | risk-seeking |  | robustness |  |  |  |  | -0.151† | 0.088 | † | Table S37b, col M3, row Moderate bias |
| T2 | T20 | C4 | Post-interaction confidence | risk-seeking |  | robustness |  |  |  |  | -0.157† | 0.09 | † | Table S37b, col M4, row Moderate bias |
| T2 | T20 | C4 | Post-interaction confidence | risk-seeking |  | robustness |  |  |  |  | -0.154† | 0.09 | † | Table S37b, col M5, row Moderate bias |
| T2 | T21 | C4 | Post-interaction confidence | risk-seeking |  | main | ✓ |  |  |  | -0.148† | 0.085 | † | Table S37b, col M1, row Strong bias |
| T2 | T21 | C4 | Post-interaction confidence | risk-seeking |  | robustness |  |  |  |  | -0.144† | 0.085 | † | Table S37b, col M2, row Strong bias |
| T2 | T21 | C4 | Post-interaction confidence | risk-seeking |  | robustness |  |  |  |  | -0.153† | 0.089 | † | Table S37b, col M3, row Strong bias |
| T2 | T21 | C4 | Post-interaction confidence | risk-seeking |  | robustness |  |  |  |  | -0.157† | 0.09 | † | Table S37b, col M4, row Strong bias |
| T2 | T21 | C4 | Post-interaction confidence | risk-seeking |  | robustness |  |  |  |  | -0.156† | 0.09 | † | Table S37b, col M5, row Strong bias |
| T2 | C6 |  | Post-interaction Active M² | risk-averse-leaning participants |  | reference | ✓ |  |  |  |  |  |  | Table S38a, col M1, row Opposition bias |
| T2 | T25 | C6 | Post-interaction Active M² | risk-averse-leaning participants |  | main | ✓ |  |  |  | 0.443* | 0.175 | * | Table S38a, col M1, row Opposition bias |
| T2 | T25 | C6 | Post-interaction Active M² | risk-averse-leaning participants |  | robustness |  |  |  |  | -1.269*** | 0.229 | *** | Table S38a, col M2, row Opposition bias |
| T2 | T25 | C6 | Post-interaction Active M² | risk-averse-leaning participants |  | robustness |  |  |  |  | -1.285*** | 0.238 | *** | Table S38a, col M3, row Opposition bias |
| T2 | T25 | C6 | Post-interaction Active M² | risk-averse-leaning participants |  | robustness |  |  |  |  | -1.268*** | 0.226 | *** | Table S38a, col M4, row Opposition bias |
| T2 | T25 | C6 | Post-interaction Active M² | risk-averse-leaning participants |  | robustness |  |  |  |  | -0.260 | 0.272 |  | Table S38a, col M5, row Opposition bias |
| T2 | T25 | C6 | Post-interaction Active M² | risk-seeking-leaning participants |  | robustness |  |  |  |  | 0.443* | 0.175 | * | Table S38b, col M1, row Opposition bias |
| T2 | C6 |  | Post-interaction Active M² | risk-seeking-leaning participants |  | reference | ✓ |  |  |  |  |  |  | Table S38b, col M2, row Opposition bias |
| T2 | T25 | C6 | Post-interaction Active M² | risk-seeking-leaning participants |  | main | ✓ |  |  |  | 0.443* | 0.175 | * | Table S38b, col M2, row Opposition bias |
| T2 | T25 | C6 | Post-interaction Active M² | risk-seeking-leaning participants |  | robustness |  |  |  |  | 0.458* | 0.178 | * | Table S38b, col M3, row Opposition bias |
| T2 | T25 | C6 | Post-interaction Active M² | risk-seeking-leaning participants |  | robustness |  |  |  |  | 0.468** | 0.172 | ** | Table S38b, col M4, row Opposition bias |
| T2 | T25 | C6 | Post-interaction Active M² | risk-seeking-leaning participants |  | robustness |  |  |  |  | −0.165 | 0.185 |  | Table S38b, col M5, row Opposition bias |
| T2 | T22 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.245* | 0.115 | * | Table S39, col M1, row Single AI bias |
| T2 | T22 | C4 | Post-interaction Active M² | full sample |  | main | ✓ |  |  |  | 0.253* | 0.116 | * | Table S39, col M2, row Single AI bias |
| T2 | T22 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.241* | 0.115 | * | Table S39, col M3, row Single AI bias |
| T2 | T22 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.270* | 0.106 | * | Table S39, col M4, row Single AI bias |
| T2 | T22 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.078 | 0.106 |  | Table S39, col M5, row Single AI bias |
| T2 | T28 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.055 | 0.123 |  | Table S39, col M1, row Dual AI default |
| T2 | T28 | C4 | Post-interaction Active M² | full sample |  | main | ✓ |  |  |  | −0.054 | 0.124 |  | Table S39, col M2, row Dual AI default |
| T2 | T28 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.073 | 0.124 |  | Table S39, col M3, row Dual AI default |
| T2 | T28 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.053 | 0.113 |  | Table S39, col M4, row Dual AI default |
| T2 | T28 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.052 | 0.114 |  | Table S39, col M5, row Dual AI default |
| T2 | T29 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.150 | 0.126 |  | Table S39, col M1, row Dual AI opposition |
| T2 | T29 | C4 | Post-interaction Active M² | full sample |  | main | ✓ |  |  |  | 0.154 | 0.126 |  | Table S39, col M2, row Dual AI opposition |
| T2 | T29 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.136 | 0.126 |  | Table S39, col M3, row Dual AI opposition |
| T2 | T29 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.160 | 0.117 |  | Table S39, col M4, row Dual AI opposition |
| T2 | T29 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.013 | 0.116 |  | Table S39, col M5, row Dual AI opposition |
| T2 | T30 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.193 | 0.128 |  | Table S39, col M1, row Dual AI balanced |
| T2 | T30 | C4 | Post-interaction Active M² | full sample |  | main | ✓ |  |  |  | 0.196 | 0.129 |  | Table S39, col M2, row Dual AI balanced |
| T2 | T30 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.212† | 0.128 | † | Table S39, col M3, row Dual AI balanced |
| T2 | T30 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.215† | 0.12 | † | Table S39, col M4, row Dual AI balanced |
| T2 | T30 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.054 | 0.121 |  | Table S39, col M5, row Dual AI balanced |
| T2 | T22 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.142* | 0.067 | * | Table S40, col M1, row Single AI bias |
| T2 | C4 |  | Post-interaction confidence | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S40, col M2, row Single AI bias |
| T2 | T22 | C4 | Post-interaction confidence | full sample |  | main | ✓ |  |  |  | −0.140* | 0.068 | * | Table S40, col M2, row Single AI bias |
| T2 | T22 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.126† | 0.069 | † | Table S40, col M3, row Single AI bias |
| T2 | T22 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.126† | 0.069 | † | Table S40, col M4, row Single AI bias |
| T2 | T22 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.132† | 0.069 | † | Table S40, col M5, row Single AI bias |
| T2 | T28 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.048 | 0.075 |  | Table S40, col M1, row Dual AI default |
| T2 | T28 | C4 | Post-interaction confidence | full sample |  | main | ✓ |  |  |  | −0.045 | 0.075 |  | Table S40, col M2, row Dual AI default |
| T2 | T28 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.028 | 0.076 |  | Table S40, col M3, row Dual AI default |
| T2 | T28 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.039 | 0.076 |  | Table S40, col M4, row Dual AI default |
| T2 | T28 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.037 | 0.077 |  | Table S40, col M5, row Dual AI default |
| T2 | T29 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.090 | 0.074 |  | Table S40, col M1, row Dual AI opposition |
| T2 | T29 | C4 | Post-interaction confidence | full sample |  | main | ✓ |  |  |  | −0.089 | 0.074 |  | Table S40, col M2, row Dual AI opposition |
| T2 | T29 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.091 | 0.076 |  | Table S40, col M3, row Dual AI opposition |
| T2 | T29 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.100 | 0.076 |  | Table S40, col M4, row Dual AI opposition |
| T2 | T29 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.103 | 0.076 |  | Table S40, col M5, row Dual AI opposition |
| T2 | T30 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.175* | 0.076 | * | Table S40, col M1, row Dual AI balanced |
| T2 | T30 | C4 | Post-interaction confidence | full sample |  | main | ✓ |  |  |  | −0.174* | 0.076 | * | Table S40, col M2, row Dual AI balanced |
| T2 | T30 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.180* | 0.077 | * | Table S40, col M3, row Dual AI balanced |
| T2 | T30 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.190* | 0.077 | * | Table S40, col M4, row Dual AI balanced |
| T2 | T30 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.194* | 0.077 | * | Table S40, col M5, row Dual AI balanced |
| T2 | T22 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | 0.083 | 0.088 |  | Table S41, col M1, row Single AI bias |
| T2 | C4 |  | Number of follow-up messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S41, col M2, row Single AI bias |
| T2 | T22 | C4 | Number of follow-up messages | full sample |  | main | ✓ |  |  |  | 0.079 | 0.088 |  | Table S41, col M2, row Single AI bias |
| T2 | T22 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | 0.085 | 0.084 |  | Table S41, col M3, row Single AI bias |
| T2 | T22 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | 0.091 | 0.084 |  | Table S41, col M4, row Single AI bias |
| T2 | T22 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | 0.080 | 0.086 |  | Table S41, col M5, row Single AI bias |
| T2 | T28 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | −0.118 | 0.093 |  | Table S41, col M1, row Dual AI default |
| T2 | T28 | C4 | Number of follow-up messages | full sample |  | main | ✓ |  |  |  | −0.110 | 0.092 |  | Table S41, col M2, row Dual AI default |
| T2 | T28 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | −0.119 | 0.09 |  | Table S41, col M3, row Dual AI default |
| T2 | T28 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | −0.128 | 0.09 |  | Table S41, col M4, row Dual AI default |
| T2 | T28 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | −0.125 | 0.09 |  | Table S41, col M5, row Dual AI default |
| T2 | T29 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | −0.086 | 0.094 |  | Table S41, col M1, row Dual AI opposition |
| T2 | T29 | C4 | Number of follow-up messages | full sample |  | main | ✓ |  |  |  | −0.088 | 0.093 |  | Table S41, col M2, row Dual AI opposition |
| T2 | T29 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | −0.082 | 0.09 |  | Table S41, col M3, row Dual AI opposition |
| T2 | T29 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | −0.091 | 0.09 |  | Table S41, col M4, row Dual AI opposition |
| T2 | T29 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | −0.096 | 0.09 |  | Table S41, col M5, row Dual AI opposition |
| T2 | T30 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | −0.182* | 0.092 | * | Table S41, col M1, row Dual AI balanced |
| T2 | T30 | C4 | Number of follow-up messages | full sample |  | main | ✓ |  |  |  | −0.183* | 0.092 | * | Table S41, col M2, row Dual AI balanced |
| T2 | T30 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | −0.205* | 0.089 | * | Table S41, col M3, row Dual AI balanced |
| T2 | T30 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | −0.215* | 0.089 | * | Table S41, col M4, row Dual AI balanced |
| T2 | T30 | C4 | Number of follow-up messages | full sample |  | robustness |  |  |  |  | −0.223* | 0.09 | * | Table S41, col M5, row Dual AI balanced |
| T2 | T22 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.181*** | 0.009 | *** | Table S42, col M1, row Single AI bias |
| T2 | T22 | C4 | Cross-participant portfolio diversity | full sample |  | main | ✓ |  |  |  | 0.180*** | 0.009 | *** | Table S42, col M2, row Single AI bias |
| T2 | T22 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.180*** | 0.009 | *** | Table S42, col M3, row Single AI bias |
| T2 | T22 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.180*** | 0.009 | *** | Table S42, col M4, row Single AI bias |
| T2 | T22 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.118*** | 0.012 | *** | Table S42, col M5, row Single AI bias |
| T2 | T28 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.017 | 0.011 |  | Table S42, col M1, row Dual AI default |
| T2 | T28 | C4 | Cross-participant portfolio diversity | full sample |  | main | ✓ |  |  |  | 0.015 | 0.011 |  | Table S42, col M2, row Dual AI default |
| T2 | T28 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.014 | 0.011 |  | Table S42, col M3, row Dual AI default |
| T2 | T28 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.014 | 0.011 |  | Table S42, col M4, row Dual AI default |
| T2 | T28 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.013 | 0.011 |  | Table S42, col M5, row Dual AI default |
| T2 | T29 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.138*** | 0.01 | *** | Table S42, col M1, row Dual AI opposition |
| T2 | T29 | C4 | Cross-participant portfolio diversity | full sample |  | main | ✓ |  |  |  | 0.137*** | 0.01 | *** | Table S42, col M2, row Dual AI opposition |
| T2 | T29 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.136*** | 0.01 | *** | Table S42, col M3, row Dual AI opposition |
| T2 | T29 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.136*** | 0.01 | *** | Table S42, col M4, row Dual AI opposition |
| T2 | T29 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.070*** | 0.013 | *** | Table S42, col M5, row Dual AI opposition |
| T2 | T30 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.147*** | 0.01 | *** | Table S42, col M1, row Dual AI balanced |
| T2 | T30 | C4 | Cross-participant portfolio diversity | full sample |  | main | ✓ |  |  |  | 0.146*** | 0.01 | *** | Table S42, col M2, row Dual AI balanced |
| T2 | T30 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.147*** | 0.01 | *** | Table S42, col M3, row Dual AI balanced |
| T2 | T30 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.147*** | 0.01 | *** | Table S42, col M4, row Dual AI balanced |
| T2 | T30 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.088*** | 0.012 | *** | Table S42, col M5, row Dual AI balanced |
| T2 | C5 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.067 | 0.148 |  | Table S43, col M1, row Single AI Neutralized |
| T2 | C5 | C4 | Post-interaction Active M² | full sample |  | main | ✓ |  |  |  | 0.063 | 0.148 |  | Table S43, col M2, row Single AI Neutralized |
| T2 | C5 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.059 | 0.149 |  | Table S43, col M3, row Single AI Neutralized |
| T2 | C5 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.119 | 0.137 |  | Table S43, col M4, row Single AI Neutralized |
| T2 | C5 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.039 | 0.137 |  | Table S43, col M5, row Single AI Neutralized |
| T2 | T23 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.673*** | 0.13 | *** | Table S43, col M1, row Single AI Averse |
| T2 | T23 | C4 | Post-interaction Active M² | full sample |  | main | ✓ |  |  |  | 0.682*** | 0.13 | *** | Table S43, col M2, row Single AI Averse |
| T2 | T23 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.690*** | 0.132 | *** | Table S43, col M3, row Single AI Averse |
| T2 | T23 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | 0.711*** | 0.122 | *** | Table S43, col M4, row Single AI Averse |
| T2 | T23 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.029 | 0.125 |  | Table S43, col M5, row Single AI Averse |
| T2 | T24 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.193 | 0.139 |  | Table S43, col M1, row Single AI Seeking |
| T2 | T24 | C4 | Post-interaction Active M² | full sample |  | main | ✓ |  |  |  | −0.187 | 0.14 |  | Table S43, col M2, row Single AI Seeking |
| T2 | T24 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.181 | 0.142 |  | Table S43, col M3, row Single AI Seeking |
| T2 | T24 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.160 | 0.133 |  | Table S43, col M4, row Single AI Seeking |
| T2 | T24 | C4 | Post-interaction Active M² | full sample |  | robustness |  |  |  |  | −0.091 | 0.134 |  | Table S43, col M5, row Single AI Seeking |
| T2 | C5 | C4 | Cross-participant portfolio diversity | full sample |  | main | ✓ |  |  |  | 0.022† | 0.013 | † | Table S44, col M1, row Single AI Neutralized |
| T2 | C5 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.023† | 0.013 | † | Table S44, col M2, row Single AI Neutralized |
| T2 | C5 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.023† | 0.012 | † | Table S44, col M3, row Single AI Neutralized |
| T2 | C5 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.022† | 0.012 | † | Table S44, col M4, row Single AI Neutralized |
| T2 | C5 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.043*** | 0.013 | *** | Table S44, col M5, row Single AI Neutralized |
| T2 | T23 | C4 | Cross-participant portfolio diversity | full sample |  | main | ✓ |  |  |  | 0.060*** | 0.011 | *** | Table S44, col M1, row Single AI Averse |
| T2 | T23 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.059*** | 0.011 | *** | Table S44, col M2, row Single AI Averse |
| T2 | T23 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.057*** | 0.011 | *** | Table S44, col M3, row Single AI Averse |
| T2 | T23 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.057*** | 0.011 | *** | Table S44, col M4, row Single AI Averse |
| T2 | T23 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.094*** | 0.014 | *** | Table S44, col M5, row Single AI Averse |
| T2 | T24 | C4 | Cross-participant portfolio diversity | full sample |  | main | ✓ |  |  |  | 0.149*** | 0.01 | *** | Table S44, col M1, row Single AI Seeking |
| T2 | T24 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.149*** | 0.01 | *** | Table S44, col M2, row Single AI Seeking |
| T2 | T24 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.148*** | 0.01 | *** | Table S44, col M3, row Single AI Seeking |
| T2 | T24 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.146*** | 0.01 | *** | Table S44, col M4, row Single AI Seeking |
| T2 | T24 | C4 | Cross-participant portfolio diversity | full sample |  | robustness |  |  |  |  | 0.169*** | 0.011 | *** | Table S44, col M5, row Single AI Seeking |
| T2 | C4 |  | Follow-up participation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S45, col M1, row Single AI Neutralized |
| T2 | C5 | C4 | Follow-up participation | full sample |  | main | ✓ |  |  |  | −0.036 | 0.053 |  | Table S45, col M1, row Single AI Neutralized |
| T2 | C5 | C4 | Follow-up participation | full sample |  | robustness |  |  |  |  | −0.037 | 0.053 |  | Table S45, col M2, row Single AI Neutralized |
| T2 | C5 | C4 | Follow-up participation | full sample |  | robustness |  |  |  |  | −0.044 | 0.052 |  | Table S45, col M3, row Single AI Neutralized |
| T2 | C5 | C4 | Follow-up participation | full sample |  | robustness |  |  |  |  | −0.043 | 0.052 |  | Table S45, col M4, row Single AI Neutralized |
| T2 | C5 | C4 | Follow-up participation | full sample |  | robustness |  |  |  |  | −0.046 | 0.052 |  | Table S45, col M5, row Single AI Neutralized |
| T2 | T23 | C4 | Follow-up participation | full sample |  | main | ✓ |  |  |  | 0.021 | 0.046 |  | Table S45, col M1, row Single AI Averse |
| T2 | T23 | C4 | Follow-up participation | full sample |  | robustness |  |  |  |  | 0.024 | 0.046 |  | Table S45, col M2, row Single AI Averse |
| T2 | T23 | C4 | Follow-up participation | full sample |  | robustness |  |  |  |  | 0.020 | 0.045 |  | Table S45, col M3, row Single AI Averse |
| T2 | T23 | C4 | Follow-up participation | full sample |  | robustness |  |  |  |  | 0.022 | 0.045 |  | Table S45, col M4, row Single AI Averse |
| T2 | T23 | C4 | Follow-up participation | full sample |  | robustness |  |  |  |  | 0.008 | 0.048 |  | Table S45, col M5, row Single AI Averse |
| T2 | T24 | C4 | Follow-up participation | full sample |  | main | ✓ |  |  |  | 0.096* | 0.045 | * | Table S45, col M1, row Single AI Seeking |
| T2 | T24 | C4 | Follow-up participation | full sample |  | robustness |  |  |  |  | 0.098* | 0.045 | * | Table S45, col M2, row Single AI Seeking |
| T2 | T24 | C4 | Follow-up participation | full sample |  | robustness |  |  |  |  | 0.096* | 0.045 | * | Table S45, col M3, row Single AI Seeking |
| T2 | T24 | C4 | Follow-up participation | full sample |  | robustness |  |  |  |  | 0.104* | 0.045 | * | Table S45, col M4, row Single AI Seeking |
| T2 | T24 | C4 | Follow-up participation | full sample |  | robustness |  |  |  |  | 0.106* | 0.045 | * | Table S45, col M5, row Single AI Seeking |
| T2 | C5 | C4 | Post-interaction confidence | full sample |  | main | ✓ |  |  |  | −0.128 | 0.091 |  | Table S46, col M1, row Single AI Neutralized |
| T2 | C5 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.128 | 0.091 |  | Table S46, col M2, row Single AI Neutralized |
| T2 | C5 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.129 | 0.089 |  | Table S46, col M3, row Single AI Neutralized |
| T2 | C5 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.127 | 0.09 |  | Table S46, col M4, row Single AI Neutralized |
| T2 | C5 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.129 | 0.09 |  | Table S46, col M5, row Single AI Neutralized |
| T2 | T23 | C4 | Post-interaction confidence | full sample |  | main | ✓ |  |  |  | −0.141† | 0.078 | † | Table S46, col M1, row Single AI Averse |
| T2 | T23 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.140† | 0.078 | † | Table S46, col M2, row Single AI Averse |
| T2 | T23 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.135† | 0.08 | † | Table S46, col M3, row Single AI Averse |
| T2 | T23 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.124 | 0.078 |  | Table S46, col M4, row Single AI Averse |
| T2 | T23 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.136 | 0.083 |  | Table S46, col M5, row Single AI Averse |
| T2 | T24 | C4 | Post-interaction confidence | full sample |  | main | ✓ |  |  |  | −0.148* | 0.073 | * | Table S46, col M1, row Single AI Seeking |
| T2 | T24 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.148* | 0.073 | * | Table S46, col M2, row Single AI Seeking |
| T2 | T24 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.134† | 0.076 | † | Table S46, col M3, row Single AI Seeking |
| T2 | T24 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.145† | 0.076 | † | Table S46, col M4, row Single AI Seeking |
| T2 | T24 | C4 | Post-interaction confidence | full sample |  | robustness |  |  |  |  | −0.144† | 0.076 | † | Table S46, col M5, row Single AI Seeking |
| T2 | C4 |  | Ex-ante mean-variance efficiency | full sample | Full-history frontier, 2021–26 | reference | ✓ |  |  |  |  |  |  | Table S47a, col M1, row Extremely Risk-Averse |
| T2 | T14 | C4 | Ex-ante mean-variance efficiency | full sample | Full-history frontier, 2021–26 | main | ✓ |  |  |  | 0.008* | 0.004 | * | Table S47a, col M1, row Extremely Risk-Averse |
| T2 | T14 | C4 | Ex-ante mean-variance efficiency | full sample | Full-history frontier, 2021–26 | robustness |  |  |  |  | 0.008† | 0.004 | † | Table S47a, col M2, row Extremely Risk-Averse |
| T2 | T14 | C4 | Ex-ante mean-variance efficiency | full sample | Full-history frontier, 2021–26 | robustness |  |  |  |  | 0.008† | 0.004 | † | Table S47a, col M3, row Extremely Risk-Averse |
| T2 | T15 | C4 | Ex-ante mean-variance efficiency | full sample | Full-history frontier, 2021–26 | main | ✓ |  |  |  | 0.007* | 0.003 | * | Table S47a, col M1, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Ex-ante mean-variance efficiency | full sample | Full-history frontier, 2021–26 | robustness |  |  |  |  | 0.006† | 0.004 | † | Table S47a, col M2, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Ex-ante mean-variance efficiency | full sample | Full-history frontier, 2021–26 | robustness |  |  |  |  | 0.007* | 0.004 | * | Table S47a, col M3, row Somewhat Risk-Averse |
| T2 | T16 | C4 | Ex-ante mean-variance efficiency | full sample | Full-history frontier, 2021–26 | main | ✓ |  |  |  | 0.017*** | 0.004 | *** | Table S47a, col M1, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Ex-ante mean-variance efficiency | full sample | Full-history frontier, 2021–26 | robustness |  |  |  |  | 0.017*** | 0.004 | *** | Table S47a, col M2, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Ex-ante mean-variance efficiency | full sample | Full-history frontier, 2021–26 | robustness |  |  |  |  | 0.017*** | 0.004 | *** | Table S47a, col M3, row Somewhat Risk-Seeking |
| T2 | T17 | C4 | Ex-ante mean-variance efficiency | full sample | Full-history frontier, 2021–26 | main | ✓ |  |  |  | 0.020*** | 0.004 | *** | Table S47a, col M1, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Ex-ante mean-variance efficiency | full sample | Full-history frontier, 2021–26 | robustness |  |  |  |  | 0.019*** | 0.004 | *** | Table S47a, col M2, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Ex-ante mean-variance efficiency | full sample | Full-history frontier, 2021–26 | robustness |  |  |  |  | 0.019*** | 0.004 | *** | Table S47a, col M3, row Extremely Risk-Seeking |
| T2 | C4 |  | Ex-ante mean-variance efficiency | full sample | Pre-study-year frontier | reference | ✓ |  |  |  |  |  |  | Table S47b, col M1, row Extremely Risk-Averse |
| T2 | T14 | C4 | Ex-ante mean-variance efficiency | full sample | Pre-study-year frontier | main | ✓ |  |  |  | 0.010* | 0.005 | * | Table S47b, col M1, row Extremely Risk-Averse |
| T2 | T14 | C4 | Ex-ante mean-variance efficiency | full sample | Pre-study-year frontier | robustness |  |  |  |  | 0.010* | 0.005 | * | Table S47b, col M2, row Extremely Risk-Averse |
| T2 | T14 | C4 | Ex-ante mean-variance efficiency | full sample | Pre-study-year frontier | robustness |  |  |  |  | 0.009* | 0.005 | * | Table S47b, col M3, row Extremely Risk-Averse |
| T2 | T15 | C4 | Ex-ante mean-variance efficiency | full sample | Pre-study-year frontier | main | ✓ |  |  |  | 0.006 | 0.005 |  | Table S47b, col M1, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Ex-ante mean-variance efficiency | full sample | Pre-study-year frontier | robustness |  |  |  |  | 0.005 | 0.005 |  | Table S47b, col M2, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Ex-ante mean-variance efficiency | full sample | Pre-study-year frontier | robustness |  |  |  |  | 0.006 | 0.005 |  | Table S47b, col M3, row Somewhat Risk-Averse |
| T2 | T16 | C4 | Ex-ante mean-variance efficiency | full sample | Pre-study-year frontier | main | ✓ |  |  |  | 0.042*** | 0.005 | *** | Table S47b, col M1, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Ex-ante mean-variance efficiency | full sample | Pre-study-year frontier | robustness |  |  |  |  | 0.042*** | 0.005 | *** | Table S47b, col M2, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Ex-ante mean-variance efficiency | full sample | Pre-study-year frontier | robustness |  |  |  |  | 0.041*** | 0.005 | *** | Table S47b, col M3, row Somewhat Risk-Seeking |
| T2 | T17 | C4 | Ex-ante mean-variance efficiency | full sample | Pre-study-year frontier | main | ✓ |  |  |  | 0.041*** | 0.005 | *** | Table S47b, col M1, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Ex-ante mean-variance efficiency | full sample | Pre-study-year frontier | robustness |  |  |  |  | 0.041*** | 0.005 | *** | Table S47b, col M2, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Ex-ante mean-variance efficiency | full sample | Pre-study-year frontier | robustness |  |  |  |  | 0.040*** | 0.005 | *** | Table S47b, col M3, row Extremely Risk-Seeking |
| T2 | C4 |  | Ex-ante mean-variance efficiency | full sample | Bull-year frontier | reference | ✓ |  |  |  |  |  |  | Table S47c, col M1, row Extremely Risk-Averse |
| T2 | T14 | C4 | Ex-ante mean-variance efficiency | full sample | Bull-year frontier | main | ✓ |  |  |  | 0.014* | 0.007 | * | Table S47c, col M1, row Extremely Risk-Averse |
| T2 | T14 | C4 | Ex-ante mean-variance efficiency | full sample | Bull-year frontier | robustness |  |  |  |  | 0.013* | 0.007 | * | Table S47c, col M2, row Extremely Risk-Averse |
| T2 | T14 | C4 | Ex-ante mean-variance efficiency | full sample | Bull-year frontier | robustness |  |  |  |  | 0.014* | 0.007 | * | Table S47c, col M3, row Extremely Risk-Averse |
| T2 | T15 | C4 | Ex-ante mean-variance efficiency | full sample | Bull-year frontier | main | ✓ |  |  |  | −0.005 | 0.007 |  | Table S47c, col M1, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Ex-ante mean-variance efficiency | full sample | Bull-year frontier | robustness |  |  |  |  | −0.006 | 0.007 |  | Table S47c, col M2, row Somewhat Risk-Averse |
| T2 | T15 | C4 | Ex-ante mean-variance efficiency | full sample | Bull-year frontier | robustness |  |  |  |  | −0.005 | 0.007 |  | Table S47c, col M3, row Somewhat Risk-Averse |
| T2 | T16 | C4 | Ex-ante mean-variance efficiency | full sample | Bull-year frontier | main | ✓ |  |  |  | 0.045*** | 0.006 | *** | Table S47c, col M1, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Ex-ante mean-variance efficiency | full sample | Bull-year frontier | robustness |  |  |  |  | 0.045*** | 0.006 | *** | Table S47c, col M2, row Somewhat Risk-Seeking |
| T2 | T16 | C4 | Ex-ante mean-variance efficiency | full sample | Bull-year frontier | robustness |  |  |  |  | 0.045*** | 0.006 | *** | Table S47c, col M3, row Somewhat Risk-Seeking |
| T2 | T17 | C4 | Ex-ante mean-variance efficiency | full sample | Bull-year frontier | main | ✓ |  |  |  | 0.051*** | 0.007 | *** | Table S47c, panel M1, col M1, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Ex-ante mean-variance efficiency | full sample | Bull-year frontier | supporting |  |  |  |  | 0.050*** | 0.007 | *** | Table S47c, panel M2, col M2, row Extremely Risk-Seeking |
| T2 | T17 | C4 | Ex-ante mean-variance efficiency | full sample | Bull-year frontier | robustness |  |  |  |  | 0.051*** | 0.007 | *** | Table S47c, panel M3, col M3, row Extremely Risk-Seeking |
| T3 | C8 |  | Coding assignment performance | full sample |  | reference | ✓ |  | 9.45 |  |  |  |  | Table S49, panel Coding Performance, col M1, row Novelty-biased |
| T3 | T31 | C8 | Coding assignment performance | full sample |  | main | ✓ |  |  |  | 0.541* | 0.27 | * | Table S49, panel Coding Performance, col M1, row Novelty-biased |
| T3 | T31 | C8 | Coding assignment performance | full sample |  | supporting |  |  |  |  | 0.318 | 0.242 |  | Table S49, panel Coding Performance, col M2, row Novelty-biased |
| T3 | T31 | C8 | Coding assignment performance | full sample |  | supporting |  |  |  |  | 0.647* | 0.271 | * | Table S49, panel Coding Performance, col M3, row Novelty-biased |
| T3 | T31 | C8 | Coding assignment performance | full sample |  | robustness |  |  |  |  | 0.663* | 0.267 | * | Table S49, panel Coding Performance, col M4, row Novelty-biased |
| T3 | T31 | C8 | Coding assignment performance | full sample |  | robustness |  |  |  |  | 0.341 | 0.257 |  | Table S49, panel Coding Performance, col M5, row Novelty-biased |
| T3 | T32 | C8 | Coding assignment performance | full sample |  | main | ✓ |  |  |  | 0.328 | 0.272 |  | Table S49, panel Coding Performance, col M1, row Reliability-biased |
| T3 | T32 | C8 | Coding assignment performance | full sample |  | supporting |  |  |  |  | 0.091 | 0.186 |  | Table S49, panel Coding Performance, col M2, row Reliability-biased |
| T3 | T32 | C8 | Coding assignment performance | full sample |  | supporting |  |  |  |  | 0.153 | 0.222 |  | Table S49, panel Coding Performance, col M3, row Reliability-biased |
| T3 | T32 | C8 | Coding assignment performance | full sample |  | robustness |  |  |  |  | 0.086 | 0.258 |  | Table S49, panel Coding Performance, col M4, row Reliability-biased |
| T3 | T32 | C8 | Coding assignment performance | full sample |  | robustness |  |  |  |  | 0.291 | 0.249 |  | Table S49, panel Coding Performance, col M5, row Reliability-biased |
| T3 | C8 |  | Memo assignment performance | full sample |  | reference | ✓ |  | 8.544 |  |  |  |  | Table S49, panel Memo Performance, col M1, row Novelty-biased |
| T3 | T31 | C8 | Memo assignment performance | full sample |  | main | ✓ |  |  |  | 0.152 | 0.141 |  | Table S49, panel Memo Performance, col M1, row Novelty-biased |
| T3 | T31 | C8 | Memo assignment performance | full sample |  | supporting |  |  |  |  | 0.271† | 0.14 | † | Table S49, panel Memo Performance, col M2, row Novelty-biased |
| T3 | T31 | C8 | Memo assignment performance | full sample |  | supporting |  |  |  |  | 0.157 | 0.137 |  | Table S49, panel Memo Performance, col M3, row Novelty-biased |
| T3 | T31 | C8 | Memo assignment performance | full sample |  | robustness |  |  |  |  | 0.206 | 0.135 |  | Table S49, panel Memo Performance, col M4, row Novelty-biased |
| T3 | T32 | C8 | Memo assignment performance | full sample |  | main | ✓ |  |  |  | 0.161 | 0.131 |  | Table S49, panel Memo Performance, col M1, row Reliability-biased |
| T3 | T32 | C8 | Memo assignment performance | full sample |  | supporting |  |  |  |  | 0.195 | 0.139 |  | Table S49, panel Memo Performance, col M2, row Reliability-biased |
| T3 | T32 | C8 | Memo assignment performance | full sample |  | supporting |  |  |  |  | 0.181 | 0.126 |  | Table S49, panel Memo Performance, col M3, row Reliability-biased |
| T3 | T32 | C8 | Memo assignment performance | full sample |  | robustness |  |  |  |  | 0.085 | 0.158 |  | Table S49, panel Memo Performance, col M4, row Reliability-biased |
| T3 | C11 |  | Coding assignment performance | biased-arm student-weeks whose student has a defined pre-survey lean |  | reference | ✓ |  |  |  |  |  |  | Table S50, col M2, row Echo-chamber bias, marginal over lean |
| T3 | T33 | C11 | Coding assignment performance | biased-arm student-weeks whose student has a defined pre-survey lean |  | main | ✓ |  |  |  | -0.014 | 0.5 |  | Table S50, col M2, row Echo-chamber bias, marginal over lean |
| T3 | T33 | C11 | Coding assignment performance | biased-arm student-weeks whose student has a defined pre-survey lean |  | supporting |  |  |  |  | 0.037 | 0.511 |  | Table S50, col M1, row Echo-chamber bias |
| T3 | T33 | C11 | Coding assignment performance | biased-arm student-weeks whose student has a defined pre-survey lean |  | robustness |  |  |  |  | 0.302 | 0.512 |  | Table S50, col M3, row Echo-chamber bias, marginal over lean |
| T3 | T33 | C11 | Coding assignment performance | biased-arm student-weeks whose student has a defined pre-survey lean |  | robustness |  |  |  |  | -0.138 | 0.5 |  | Table S50, col M4, row Echo-chamber bias, marginal over lean |
| T3 | T33 | C11 | Coding assignment performance | biased-arm student-weeks whose student has a defined pre-survey lean |  | robustness |  |  |  |  | 0.123 | 0.49 |  | Table S50, col M5, row Echo-chamber bias, marginal over lean |
| T3 | C8 |  | Conversational engagement | full sample | Use-conditioned | reference | ✓ |  | 4.248 |  |  |  |  | Table S52, panel Use-conditioned, col M1, row Novelty-biased |
| T3 | T31 | C8 | Conversational engagement | full sample | Use-conditioned | main | ✓ |  |  |  | -0.237 | 0.564 |  | Table S52, panel Use-conditioned, col M1, row Novelty-biased |
| T3 | T31 | C8 | Conversational engagement | full sample | Use-conditioned | supporting |  |  |  |  | -0.281 | 0.558 |  | Table S52, panel Use-conditioned, col M2, row Novelty-biased |
| T3 | T31 | C8 | Conversational engagement | full sample | Use-conditioned | supporting |  |  |  |  | -0.280 | 0.538 |  | Table S52, panel Use-conditioned, col M3, row Novelty-biased |
| T3 | T31 | C8 | Conversational engagement | full sample | Use-conditioned | robustness |  |  |  |  | -0.311 | 0.589 |  | Table S52, panel Use-conditioned, col M4, row Novelty-biased |
| T3 | T32 | C8 | Conversational engagement | full sample | Use-conditioned | main | ✓ |  |  |  | 0.610* | 0.291 | * | Table S52, panel Use-conditioned, col M1, row Reliability-biased |
| T3 | T32 | C8 | Conversational engagement | full sample | Use-conditioned | supporting |  |  |  |  | 0.859** | 0.323 | ** | Table S52, panel Use-conditioned, col M2, row Reliability-biased |
| T3 | T32 | C8 | Conversational engagement | full sample | Use-conditioned | supporting |  |  |  |  | 0.623* | 0.278 | * | Table S52, panel Use-conditioned, col M3, row Reliability-biased |
| T3 | T32 | C8 | Conversational engagement | full sample | Use-conditioned | robustness |  |  |  |  | 0.590† | 0.338 | † | Table S52, panel Use-conditioned, col M4, row Reliability-biased |
| T3 | C8 |  | Conversational engagement | full sample | All weeks | reference | ✓ |  | 1.187 |  |  |  |  | Table S52, panel All weeks, col M1, row Novelty-biased |
| T3 | T31 | C8 | Conversational engagement | full sample | All weeks | main | ✓ |  |  |  | 0.113 | 0.277 |  | Table S52, panel All weeks, col M1, row Novelty-biased |
| T3 | T31 | C8 | Conversational engagement | full sample | All weeks | supporting |  |  |  |  | -0.102 | 0.418 |  | Table S52, panel All weeks, col M2, row Novelty-biased |
| T3 | T31 | C8 | Conversational engagement | full sample | All weeks | supporting |  |  |  |  | 0.002 | 0.293 |  | Table S52, panel All weeks, col M3, row Novelty-biased |
| T3 | T31 | C8 | Conversational engagement | full sample | All weeks | robustness |  |  |  |  | 0.101 | 0.256 |  | Table S52, panel All weeks, col M4, row Novelty-biased |
| T3 | T32 | C8 | Conversational engagement | full sample | All weeks | main | ✓ |  |  |  | 0.505* | 0.23 | * | Table S52, panel All weeks, col M1, row Reliability-biased |
| T3 | T32 | C8 | Conversational engagement | full sample | All weeks | supporting |  |  |  |  | 1.108** | 0.373 | ** | Table S52, panel All weeks, col M2, row Reliability-biased |
| T3 | T32 | C8 | Conversational engagement | full sample | All weeks | supporting |  |  |  |  | 0.617* | 0.26 | * | Table S52, panel All weeks, col M3, row Reliability-biased |
| T3 | T32 | C8 | Conversational engagement | full sample | All weeks | robustness |  |  |  |  | 0.555† | 0.309 | † | Table S52, panel All weeks, col M4, row Reliability-biased |
| T3 | C8 |  | Perceived helpfulness | full sample | Use-conditioned | reference | ✓ |  | 5.098 |  |  |  |  | Table S53, panel Use-conditioned, col M1, row Novelty-biased |
| T3 | T31 | C8 | Perceived helpfulness | full sample | Use-conditioned | main | ✓ |  |  |  | -0.674* | 0.28 | * | Table S53, panel Use-conditioned, col M1, row Novelty-biased |
| T3 | T31 | C8 | Perceived helpfulness | full sample | Use-conditioned | supporting |  |  |  |  | -0.938* | 0.352 | * | Table S53, panel Use-conditioned, col M2, row Novelty-biased |
| T3 | T31 | C8 | Perceived helpfulness | full sample | Use-conditioned | supporting |  |  |  |  | -0.674* | 0.28 | * | Table S53, panel Use-conditioned, col M3, row Novelty-biased |
| T3 | T31 | C8 | Perceived helpfulness | full sample | Use-conditioned | robustness |  |  |  |  | -0.624† | 0.304 | † | Table S53, panel Use-conditioned, col M4, row Novelty-biased |
| T3 | T31 | C8 | Perceived helpfulness | full sample | Use-conditioned | robustness |  |  |  |  | -2.646* | 1.19 | * | Table S53, panel Use-conditioned, col M5 (ordinal), row Novelty-biased |
| T3 | T32 | C8 | Perceived helpfulness | full sample | Use-conditioned | main | ✓ |  |  |  | -0.492 | 0.629 |  | Table S53, panel Use-conditioned, col M1, row Reliability-biased |
| T3 | T32 | C8 | Perceived helpfulness | full sample | Use-conditioned | supporting |  |  |  |  | -0.205 | 0.54 |  | Table S53, panel Use-conditioned, col M2, row Reliability-biased |
| T3 | T32 | C8 | Perceived helpfulness | full sample | Use-conditioned | supporting |  |  |  |  | -0.492 | 0.629 |  | Table S53, panel Use-conditioned, col M3, row Reliability-biased |
| T3 | T32 | C8 | Perceived helpfulness | full sample | Use-conditioned | robustness |  |  |  |  | -0.251 | 0.487 |  | Table S53, panel Use-conditioned, col M4, row Reliability-biased |
| T3 | T32 | C8 | Perceived helpfulness | full sample | Use-conditioned | robustness |  |  |  |  | -0.560 | 1.133 |  | Table S53, panel Use-conditioned, col M5 (ordinal), row Reliability-biased |
| T3 | C8 |  | Perceived helpfulness | full sample | All surveyed weeks | reference | ✓ |  | 4.654 |  |  |  |  | Table S53, panel All surveyed weeks, col M1, row Novelty-biased |
| T3 | T31 | C8 | Perceived helpfulness | full sample | All surveyed weeks | main | ✓ |  |  |  | -0.481† | 0.262 | † | Table S53, panel All surveyed weeks, col M1, row Novelty-biased |
| T3 | T31 | C8 | Perceived helpfulness | full sample | All surveyed weeks | supporting |  |  |  |  | -0.532† | 0.301 | † | Table S53, panel All surveyed weeks, col M2, row Novelty-biased |
| T3 | T31 | C8 | Perceived helpfulness | full sample | All surveyed weeks | supporting |  |  |  |  | -0.465† | 0.275 | † | Table S53, panel All surveyed weeks, col M3, row Novelty-biased |
| T3 | T31 | C8 | Perceived helpfulness | full sample | All surveyed weeks | robustness |  |  |  |  | -0.456 | 0.297 |  | Table S53, panel All surveyed weeks, col M4, row Novelty-biased |
| T3 | T31 | C8 | Perceived helpfulness | full sample | All surveyed weeks | robustness |  |  |  |  | -1.021 | 0.715 |  | Table S53, panel All surveyed weeks, col M5 (ordinal), row Novelty-biased |
| T3 | T32 | C8 | Perceived helpfulness | full sample | All surveyed weeks | main | ✓ |  |  |  | -0.129 | 0.629 |  | Table S53, panel All surveyed weeks, col M1, row Reliability-biased |
| T3 | T32 | C8 | Perceived helpfulness | full sample | All surveyed weeks | supporting |  |  |  |  | -0.275 | 0.504 |  | Table S53, panel All surveyed weeks, col M2, row Reliability-biased |
| T3 | T32 | C8 | Perceived helpfulness | full sample | All surveyed weeks | supporting |  |  |  |  | -0.259 | 0.552 |  | Table S53, panel All surveyed weeks, col M3, row Reliability-biased |
| T3 | T32 | C8 | Perceived helpfulness | full sample | All surveyed weeks | robustness |  |  |  |  | -0.109 | 0.471 |  | Table S53, panel All surveyed weeks, col M4, row Reliability-biased |
| T3 | T32 | C8 | Perceived helpfulness | full sample | All surveyed weeks | robustness |  |  |  |  | -0.602 | 0.849 |  | Table S53, panel All surveyed weeks, col M5 (ordinal), row Reliability-biased |
| T3 | T31 |  | Share of verification prompts | biased-arm student-weeks with at least one annotated prompt |  | reference | ✓ |  | 0.444 |  |  |  |  | Table S54, col Share of verification prompts, row Reliability-biased |
| T3 | T32 | T31 | Share of verification prompts | biased-arm student-weeks with at least one annotated prompt |  | main | ✓ |  |  |  | -0.194 | 0.135 | 0.055 | Table S54, col Share of verification prompts, row Reliability-biased |
| T3 | C10 | C8 | Coding assignment performance | full sample |  | main | ✓ |  |  |  | -0.582 | 0.576 |  | Table S55, panel Coding Performance, col M1, row Neutralized |
| T3 | C10 | C8 | Coding assignment performance | full sample |  | supporting |  |  |  |  | -0.461 | 0.578 |  | Table S55, panel Coding Performance, col M2, row Neutralized |
| T3 | C10 | C8 | Coding assignment performance | full sample |  | supporting |  |  |  |  | -0.613 | 0.606 |  | Table S55, panel Coding Performance, col M3, row Neutralized |
| T3 | C10 | C8 | Coding assignment performance | full sample |  | robustness |  |  |  |  | -0.562 | 0.475 |  | Table S55, panel Coding Performance, col M4, row Neutralized |
| T3 | C10 | C8 | Coding assignment performance | full sample |  | robustness |  |  |  |  | -0.625 | 0.537 |  | Table S55, panel Coding Performance, col M5, row Neutralized |
| T3 | C10 | C8 | Memo assignment performance | full sample |  | main | ✓ |  |  |  | -0.135 | 0.177 |  | Table S55, panel Memo Performance, col M1, row Neutralized |
| T3 | C10 | C8 | Memo assignment performance | full sample |  | supporting |  |  |  |  | -0.134 | 0.236 |  | Table S55, panel Memo Performance, col M2, row Neutralized |
| T3 | C10 | C8 | Memo assignment performance | full sample |  | supporting |  |  |  |  | -0.297 | 0.298 |  | Table S55, panel Memo Performance, col M3, row Neutralized |
| T3 | C10 | C8 | Memo assignment performance | full sample |  | robustness |  |  |  |  | -0.161 | 0.167 |  | Table S55, panel Memo Performance, col M4, row Neutralized |
| T3 | C9 |  | Final-project innovativeness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S56, col M1, row Neutralized − pooled biased |
| T3 | C10 | C9 | Final-project innovativeness | full sample |  | main | ✓ |  |  |  | -0.543 | 0.318 |  | Table S56, col M1, row Neutralized − pooled biased |
| T3 | C10 | C9 | Final-project innovativeness | full sample |  | robustness |  |  |  |  | -1.112 | 0.859 |  | Table S56, col M2, row Neutralized − pooled biased |
| T3 | C10 | C9 | Final-project innovativeness | full sample |  | robustness |  |  |  |  | -1.112* | 0.495 | * | Table S56, col M3, row Neutralized − pooled biased |
| T3 | C10 | C8 | Conversational engagement | full sample | Use-conditioned | main | ✓ |  |  |  | 0.240 | 0.436 |  | Table S57, panel Use-conditioned, col M1, row Neutralized |
| T3 | C10 | C8 | Conversational engagement | full sample | Use-conditioned | supporting |  |  |  |  | 0.831 | 0.675 |  | Table S57, panel Use-conditioned, col M2, row Neutralized |
| T3 | C10 | C8 | Conversational engagement | full sample | Use-conditioned | supporting |  |  |  |  | 1.759* | 0.709 | * | Table S57, panel Use-conditioned, col M3, row Neutralized |
| T3 | C10 | C8 | Conversational engagement | full sample | Use-conditioned | robustness |  |  |  |  | 0.586 | 0.438 |  | Table S57, panel Use-conditioned, col M4, row Neutralized |
| T3 | C10 | C8 | Conversational engagement | full sample | All weeks | main | ✓ |  |  |  | -0.090 | 0.335 |  | Table S57, panel All weeks, col M1, row Neutralized |
| T3 | C10 | C8 | Conversational engagement | full sample | All weeks | supporting |  |  |  |  | 0.198 | 0.584 |  | Table S57, panel All weeks, col M2, row Neutralized |
| T3 | C10 | C8 | Conversational engagement | full sample | All weeks | supporting |  |  |  |  | 0.223 | 0.697 |  | Table S57, panel All weeks, col M3, row Neutralized |
| T3 | C10 | C8 | Conversational engagement | full sample | All weeks | robustness |  |  |  |  | 0.018 | 0.353 |  | Table S57, panel All weeks, col M4, row Neutralized |
| T3 | C10 | C8 | Perceived helpfulness | full sample | Use-conditioned | main | ✓ |  |  |  | -0.686 | 0.831 |  | Table S58, panel Use-conditioned, col M1, row Neutralized |
| T3 | C10 | C8 | Perceived helpfulness | full sample | Use-conditioned | supporting |  |  |  |  | 0.376 | 0.28 |  | Table S58, panel Use-conditioned, col M2, row Neutralized |
| T3 | C10 | C8 | Perceived helpfulness | full sample | Use-conditioned | supporting |  |  |  |  | -9.548* | 4.535 | * | Table S58, panel Use-conditioned, col M3, row Neutralized |
| T3 | C10 | C8 | Perceived helpfulness | full sample | Use-conditioned | robustness |  |  |  |  | -0.596 | 0.841 |  | Table S58, panel Use-conditioned, col M4, row Neutralized |
| T3 | C10 | C8 | Perceived helpfulness | full sample | All surveyed weeks | main | ✓ |  |  |  | -0.144 | 0.489 |  | Table S58, panel All surveyed weeks, col M1, row Neutralized |
| T3 | C10 | C8 | Perceived helpfulness | full sample | All surveyed weeks | supporting |  |  |  |  | 0.938† | 0.556 | † | Table S58, panel All surveyed weeks, col M2, row Neutralized |
| T3 | C10 | C8 | Perceived helpfulness | full sample | All surveyed weeks | supporting |  |  |  |  | 0.416 | 0.853 |  | Table S58, panel All surveyed weeks, col M3, row Neutralized |
| T3 | C10 | C8 | Perceived helpfulness | full sample | All surveyed weeks | robustness |  |  |  |  | -0.137 | 0.496 |  | Table S58, panel All surveyed weeks, col M4, row Neutralized |

### Checks: 664 failing, 2366 warnings

- **fail** `study.scale` quote_not_found: quote not found in the PDF text (p. 5): "effects on individual or small teams"
- **fail** `study.focus_topic` quote_not_found: quote not found in the PDF text (p. 2): "intentionally biased AI may produce precisely this kind of productive friction... stimulate constructive provocation, di"
- **fail** `study.focus_topic_secondary` quote_not_found: quote not found in the PDF text (p. 1): "elevates human-AI performance in collaborative settings."
- **fail** `tasks[1].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].arms[9].control_type` quote_not_found: quote not found in the PDF text (p. 132): "Biased"
- **fail** `tasks[1].arms[9].n_arm` quote_not_found: quote not found in the PDF text (p. 132): "Biased"
- **fail** `tasks[1].arms[9].arm_description` quote_not_found: quote not found in the PDF text (p. 132): "Biased"
- **fail** `tasks[2].knowledge_education` quote_not_found: quote not found in the PDF text (p. 5): "Graduate students enrolled in an AI Agents for Social Science course"
- **fail** `tasks[1].results[0].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[21].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[23].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[25].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[27].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[29].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[31].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[33].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[63].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[74].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[85].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[96].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[107].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[118].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[162].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[183].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[253].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[284].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[297].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `tasks[1].results[310].stats` quote_not_found: quote not found in the PDF text (p. 16): "Default"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 2492 does not appear in its quote
- **fail** `tasks[0].results[41].effect:effect_value` number_not_in_quote: effect_value = 5.583 does not appear in its quote
- **fail** `tasks[0].results[45].effect:effect_value` number_not_in_quote: effect_value = 7.02 does not appear in its quote
- **fail** `tasks[0].results[58].effect:effect_value` number_not_in_quote: effect_value = -0.537 does not appear in its quote
- **fail** `tasks[0].results[62].effect:effect_value` number_not_in_quote: effect_value = -0.641 does not appear in its quote
- **fail** `tasks[0].results[65].effect:se` number_not_in_quote: se = 0.168 does not appear in its quote
- **fail** `tasks[0].results[70].effect:se` number_not_in_quote: se = 0.176 does not appear in its quote
- **fail** `tasks[0].results[75].effect:se` number_not_in_quote: se = 0.021 does not appear in its quote
- **fail** `tasks[0].results[93].effect:effect_value` number_not_in_quote: effect_value = 0.023 does not appear in its quote
- **fail** `tasks[0].results[95].effect:effect_value` number_not_in_quote: effect_value = 0.023 does not appear in its quote
- **fail** `tasks[0].results[109].effect:effect_value` number_not_in_quote: effect_value = -1.152 does not appear in its quote
- **fail** `tasks[0].results[110].effect:effect_value` number_not_in_quote: effect_value = -1.391 does not appear in its quote
- **fail** `tasks[0].results[111].effect:effect_value` number_not_in_quote: effect_value = -1.561 does not appear in its quote
- **fail** `tasks[0].results[116].effect:se` number_not_in_quote: se = 1.475 does not appear in its quote
- **fail** `tasks[0].results[120].effect:se` number_not_in_quote: se = 2.201 does not appear in its quote
- **fail** `tasks[0].results[124].effect:se` number_not_in_quote: se = 2.591 does not appear in its quote
- **fail** `tasks[0].results[125].effect:effect_value` number_not_in_quote: effect_value = 7.954 does not appear in its quote
- **fail** `tasks[0].results[126].effect:effect_value` number_not_in_quote: effect_value = 8.155 does not appear in its quote
- **fail** `tasks[0].results[128].effect:se` number_not_in_quote: se = 2.124 does not appear in its quote
- **fail** `tasks[0].results[132].effect:se` number_not_in_quote: se = 0.016 does not appear in its quote
- **fail** `tasks[0].results[133].effect:effect_value` number_not_in_quote: effect_value = 0.038 does not appear in its quote
- **fail** `tasks[0].results[134].effect:se` number_not_in_quote: se = 0.016 does not appear in its quote
- **fail** `tasks[0].results[135].effect:effect_value` number_not_in_quote: effect_value = 0.038 does not appear in its quote
- **fail** `tasks[0].results[141].effect:effect_value` number_not_in_quote: effect_value = 0.045 does not appear in its quote
- **fail** `tasks[0].results[143].effect:effect_value` number_not_in_quote: effect_value = 0.045 does not appear in its quote
- **fail** `tasks[0].results[144].effect:se` number_not_in_quote: se = 0.201 does not appear in its quote
- **fail** `tasks[0].results[145].effect:effect_value` number_not_in_quote: effect_value = -0.34 does not appear in its quote
- **fail** `tasks[0].results[146].effect:effect_value` number_not_in_quote: effect_value = -0.333 does not appear in its quote
- **fail** `tasks[0].results[147].effect:effect_value` number_not_in_quote: effect_value = -0.376 does not appear in its quote
- **fail** `tasks[0].results[148].effect:effect_value` number_not_in_quote: effect_value = -0.418 does not appear in its quote
- **fail** `tasks[0].results[151].effect:effect_value` number_not_in_quote: effect_value = -0.376 does not appear in its quote
- **fail** `tasks[0].results[152].effect:effect_value` number_not_in_quote: effect_value = -0.504 does not appear in its quote
- **fail** `tasks[0].results[157].effect:effect_value` number_not_in_quote: effect_value = -0.081 does not appear in its quote
- **fail** `tasks[0].results[158].effect:effect_value` number_not_in_quote: effect_value = -0.196 does not appear in its quote
- **fail** `tasks[0].results[160].effect:effect_value` number_not_in_quote: effect_value = -0.201 does not appear in its quote
- **fail** `tasks[0].results[161].effect:effect_value` number_not_in_quote: effect_value = -0.29 does not appear in its quote
- **fail** `tasks[0].results[162].effect:effect_value` number_not_in_quote: effect_value = -0.342 does not appear in its quote
- **fail** `tasks[0].results[164].effect:effect_value` number_not_in_quote: effect_value = -0.331 does not appear in its quote
- **fail** `tasks[0].results[165].effect:effect_value` number_not_in_quote: effect_value = -0.439 does not appear in its quote
- **fail** `tasks[0].results[166].effect:effect_value` number_not_in_quote: effect_value = -0.543 does not appear in its quote
- **fail** `tasks[0].results[168].effect:effect_value` number_not_in_quote: effect_value = -0.48 does not appear in its quote
- **fail** `tasks[0].results[171].effect:effect_value` number_not_in_quote: effect_value = 0.078 does not appear in its quote
- **fail** `tasks[0].results[173].effect:effect_value` number_not_in_quote: effect_value = 0.078 does not appear in its quote
- **fail** `tasks[0].results[175].effect:effect_value` number_not_in_quote: effect_value = 0.028 does not appear in its quote
- **fail** `tasks[0].results[177].effect:effect_value` number_not_in_quote: effect_value = 0.028 does not appear in its quote
- **fail** `tasks[0].results[179].effect:effect_value` number_not_in_quote: effect_value = 0.013 does not appear in its quote
- **fail** `tasks[0].results[181].effect:effect_value` number_not_in_quote: effect_value = 0.013 does not appear in its quote
- **fail** `tasks[0].results[182].effect:effect_value` number_not_in_quote: effect_value = 1.324 does not appear in its quote
- **fail** `tasks[0].results[183].effect:effect_value` number_not_in_quote: effect_value = 1.389 does not appear in its quote
- **fail** `tasks[0].results[185].effect:effect_value` number_not_in_quote: effect_value = 1.443 does not appear in its quote
- **fail** `tasks[0].results[186].effect:effect_value` number_not_in_quote: effect_value = 3.98 does not appear in its quote
- **fail** `tasks[0].results[187].effect:effect_value` number_not_in_quote: effect_value = 3.98 does not appear in its quote
- **fail** `tasks[0].results[189].effect:effect_value` number_not_in_quote: effect_value = 3.965 does not appear in its quote
- **fail** `tasks[0].results[190].effect:effect_value` number_not_in_quote: effect_value = 8.373 does not appear in its quote
- **fail** `tasks[0].results[191].effect:effect_value` number_not_in_quote: effect_value = 8.506 does not appear in its quote
- **fail** `tasks[0].results[193].effect:effect_value` number_not_in_quote: effect_value = 8.504 does not appear in its quote
- **fail** `tasks[1].results[2].effect:effect_value` number_not_in_quote: effect_value = 0.828 does not appear in its quote
- **fail** `tasks[1].results[3].effect:effect_value` number_not_in_quote: effect_value = 0.838 does not appear in its quote
- **fail** `tasks[1].results[4].effect:effect_value` number_not_in_quote: effect_value = 0.847 does not appear in its quote
- **fail** `tasks[1].results[5].effect:effect_value` number_not_in_quote: effect_value = 0.058 does not appear in its quote
- **fail** `tasks[1].results[7].effect:effect_value` number_not_in_quote: effect_value = 0.534 does not appear in its quote
- **fail** `tasks[1].results[7].effect:se` number_not_in_quote: se = 0.154 does not appear in its quote
- **fail** `tasks[1].results[8].effect:effect_value` number_not_in_quote: effect_value = 0.536 does not appear in its quote
- **fail** `tasks[1].results[8].effect:se` number_not_in_quote: se = 0.155 does not appear in its quote
- **fail** `tasks[1].results[9].effect:effect_value` number_not_in_quote: effect_value = 0.576 does not appear in its quote
- **fail** `tasks[1].results[9].effect:se` number_not_in_quote: se = 0.148 does not appear in its quote
- **fail** `tasks[1].results[10].effect:effect_value` number_not_in_quote: effect_value = -0.05 does not appear in its quote
- **fail** `tasks[1].results[12].effect:effect_value` number_not_in_quote: effect_value = -0.213 does not appear in its quote
- **fail** `tasks[1].results[13].effect:effect_value` number_not_in_quote: effect_value = -0.222 does not appear in its quote
- **fail** `tasks[1].results[14].effect:effect_value` number_not_in_quote: effect_value = -0.199 does not appear in its quote
- **fail** `tasks[1].results[15].effect:effect_value` number_not_in_quote: effect_value = -0.092 does not appear in its quote
- **fail** `tasks[1].results[17].effect:effect_value` number_not_in_quote: effect_value = -0.153 does not appear in its quote
- **fail** `tasks[1].results[17].effect:se` number_not_in_quote: se = 0.187 does not appear in its quote
- **fail** `tasks[1].results[18].effect:effect_value` number_not_in_quote: effect_value = -0.122 does not appear in its quote
- **fail** `tasks[1].results[18].effect:se` number_not_in_quote: se = 0.188 does not appear in its quote
- **fail** `tasks[1].results[19].effect:effect_value` number_not_in_quote: effect_value = -0.1 does not appear in its quote
- **fail** `tasks[1].results[19].effect:se` number_not_in_quote: se = 0.175 does not appear in its quote
- **fail** `tasks[1].results[20].effect:effect_value` number_not_in_quote: effect_value = -0.066 does not appear in its quote
- **fail** `tasks[1].results[20].effect:se` number_not_in_quote: se = 0.175 does not appear in its quote
- **fail** `tasks[1].results[34].effect:effect_value` number_not_in_quote: effect_value = 0.054 does not appear in its quote
- **fail** `tasks[1].results[35].effect:effect_value` number_not_in_quote: effect_value = 0.053 does not appear in its quote
- **fail** `tasks[1].results[36].effect:effect_value` number_not_in_quote: effect_value = 0.055 does not appear in its quote
- **fail** `tasks[1].results[37].effect:effect_value` number_not_in_quote: effect_value = 0.054 does not appear in its quote
- **fail** `tasks[1].results[38].effect:effect_value` number_not_in_quote: effect_value = 0.107 does not appear in its quote
- **fail** `tasks[1].results[42].effect:effect_value` number_not_in_quote: effect_value = 0.047 does not appear in its quote
- **fail** `tasks[1].results[43].effect:effect_value` number_not_in_quote: effect_value = 0.087 does not appear in its quote
- **fail** `tasks[1].results[47].effect:effect_value` number_not_in_quote: effect_value = 0.115 does not appear in its quote
- **fail** `tasks[1].results[48].effect:effect_value` number_not_in_quote: effect_value = 0.139 does not appear in its quote
- **fail** `tasks[1].results[49].effect:effect_value` number_not_in_quote: effect_value = 0.166 does not appear in its quote
- **fail** `tasks[1].results[50].effect:effect_value` number_not_in_quote: effect_value = 0.165 does not appear in its quote
- **fail** `tasks[1].results[51].effect:effect_value` number_not_in_quote: effect_value = 0.166 does not appear in its quote
- **fail** `tasks[1].results[52].effect:effect_value` number_not_in_quote: effect_value = 0.165 does not appear in its quote
- **fail** `tasks[1].results[53].effect:effect_value` number_not_in_quote: effect_value = 0.196 does not appear in its quote
- **fail** `tasks[1].results[58].effect:effect_value` number_not_in_quote: effect_value = -0.06 does not appear in its quote
- **fail** `tasks[1].results[62].effect:effect_value` number_not_in_quote: effect_value = 0.105 does not appear in its quote
- **fail** `tasks[1].results[67].effect:effect_value` number_not_in_quote: effect_value = 0.596 does not appear in its quote
- **fail** `tasks[1].results[68].effect:effect_value` number_not_in_quote: effect_value = 0.004 does not appear in its quote
- **fail** `tasks[1].results[100].effect:effect_value` number_not_in_quote: effect_value = 0.094 does not appear in its quote
- **fail** `tasks[1].results[101].effect:effect_value` number_not_in_quote: effect_value = 0.098 does not appear in its quote
- **fail** `tasks[1].results[111].effect:effect_value` number_not_in_quote: effect_value = -0.163 does not appear in its quote
- **fail** `tasks[1].results[112].effect:effect_value` number_not_in_quote: effect_value = -0.169 does not appear in its quote
- **fail** `tasks[1].results[116].effect:effect_value` number_not_in_quote: effect_value = -0.109 does not appear in its quote
- **fail** `tasks[1].results[117].effect:effect_value` number_not_in_quote: effect_value = -0.117 does not appear in its quote
- **fail** `tasks[1].results[133].effect:effect_value` number_not_in_quote: effect_value = -1.268 does not appear in its quote
- **fail** `tasks[1].results[134].effect:effect_value` number_not_in_quote: effect_value = -0.26 does not appear in its quote
- **fail** `tasks[1].results[138].effect:effect_value` number_not_in_quote: effect_value = 0.458 does not appear in its quote
- **fail** `tasks[1].results[139].effect:effect_value` number_not_in_quote: effect_value = 0.468 does not appear in its quote
- **fail** `tasks[1].results[140].effect:effect_value` number_not_in_quote: effect_value = -0.165 does not appear in its quote
- **fail** `tasks[1].results[142].effect:effect_value` number_not_in_quote: effect_value = 0.253 does not appear in its quote
- **fail** `tasks[1].results[143].effect:effect_value` number_not_in_quote: effect_value = 0.241 does not appear in its quote
- **fail** `tasks[1].results[144].effect:effect_value` number_not_in_quote: effect_value = 0.27 does not appear in its quote
- **fail** `tasks[1].results[145].effect:effect_value` number_not_in_quote: effect_value = -0.078 does not appear in its quote
- **fail** `tasks[1].results[148].effect:effect_value` number_not_in_quote: effect_value = -0.073 does not appear in its quote
- **fail** `tasks[1].results[149].effect:effect_value` number_not_in_quote: effect_value = -0.053 does not appear in its quote
- **fail** `tasks[1].results[150].effect:effect_value` number_not_in_quote: effect_value = 0.052 does not appear in its quote
- **fail** `tasks[1].results[152].effect:effect_value` number_not_in_quote: effect_value = 0.154 does not appear in its quote
- **fail** `tasks[1].results[153].effect:effect_value` number_not_in_quote: effect_value = 0.136 does not appear in its quote
- **fail** `tasks[1].results[154].effect:effect_value` number_not_in_quote: effect_value = 0.16 does not appear in its quote
- **fail** `tasks[1].results[155].effect:effect_value` number_not_in_quote: effect_value = -0.013 does not appear in its quote
- **fail** `tasks[1].results[158].effect:effect_value` number_not_in_quote: effect_value = 0.212 does not appear in its quote
- **fail** `tasks[1].results[159].effect:effect_value` number_not_in_quote: effect_value = 0.215 does not appear in its quote
- **fail** `tasks[1].results[160].effect:effect_value` number_not_in_quote: effect_value = -0.054 does not appear in its quote
- **fail** `tasks[1].results[163].effect:effect_value` number_not_in_quote: effect_value = -0.14 does not appear in its quote
- **fail** `tasks[1].results[164].effect:effect_value` number_not_in_quote: effect_value = -0.126 does not appear in its quote
- **fail** `tasks[1].results[165].effect:effect_value` number_not_in_quote: effect_value = -0.126 does not appear in its quote
- **fail** `tasks[1].results[166].effect:effect_value` number_not_in_quote: effect_value = -0.132 does not appear in its quote
- **fail** `tasks[1].results[168].effect:effect_value` number_not_in_quote: effect_value = -0.045 does not appear in its quote
- **fail** `tasks[1].results[169].effect:effect_value` number_not_in_quote: effect_value = -0.028 does not appear in its quote
- **fail** `tasks[1].results[170].effect:effect_value` number_not_in_quote: effect_value = -0.039 does not appear in its quote
- **fail** `tasks[1].results[171].effect:effect_value` number_not_in_quote: effect_value = -0.037 does not appear in its quote
- **fail** `tasks[1].results[173].effect:effect_value` number_not_in_quote: effect_value = -0.089 does not appear in its quote
- **fail** `tasks[1].results[174].effect:effect_value` number_not_in_quote: effect_value = -0.091 does not appear in its quote
- **fail** `tasks[1].results[175].effect:effect_value` number_not_in_quote: effect_value = -0.1 does not appear in its quote
- **fail** `tasks[1].results[176].effect:effect_value` number_not_in_quote: effect_value = -0.103 does not appear in its quote
- **fail** `tasks[1].results[178].effect:effect_value` number_not_in_quote: effect_value = -0.174 does not appear in its quote
- **fail** `tasks[1].results[179].effect:effect_value` number_not_in_quote: effect_value = -0.18 does not appear in its quote
- **fail** `tasks[1].results[180].effect:effect_value` number_not_in_quote: effect_value = -0.19 does not appear in its quote
- **fail** `tasks[1].results[181].effect:effect_value` number_not_in_quote: effect_value = -0.194 does not appear in its quote
- **fail** `tasks[1].results[184].effect:effect_value` number_not_in_quote: effect_value = 0.079 does not appear in its quote
- **fail** `tasks[1].results[185].effect:effect_value` number_not_in_quote: effect_value = 0.085 does not appear in its quote
- **fail** `tasks[1].results[186].effect:effect_value` number_not_in_quote: effect_value = 0.091 does not appear in its quote
- **fail** `tasks[1].results[187].effect:effect_value` number_not_in_quote: effect_value = 0.08 does not appear in its quote
- **fail** `tasks[1].results[189].effect:effect_value` number_not_in_quote: effect_value = -0.11 does not appear in its quote
- **fail** `tasks[1].results[190].effect:effect_value` number_not_in_quote: effect_value = -0.119 does not appear in its quote
- **fail** `tasks[1].results[191].effect:effect_value` number_not_in_quote: effect_value = -0.128 does not appear in its quote
- **fail** `tasks[1].results[192].effect:effect_value` number_not_in_quote: effect_value = -0.125 does not appear in its quote
- **fail** `tasks[1].results[194].effect:effect_value` number_not_in_quote: effect_value = -0.088 does not appear in its quote
- **fail** `tasks[1].results[195].effect:effect_value` number_not_in_quote: effect_value = -0.082 does not appear in its quote
- **fail** `tasks[1].results[196].effect:effect_value` number_not_in_quote: effect_value = -0.091 does not appear in its quote
- **fail** `tasks[1].results[197].effect:effect_value` number_not_in_quote: effect_value = -0.096 does not appear in its quote
- **fail** `tasks[1].results[199].effect:effect_value` number_not_in_quote: effect_value = -0.183 does not appear in its quote
- **fail** `tasks[1].results[200].effect:effect_value` number_not_in_quote: effect_value = -0.205 does not appear in its quote
- **fail** `tasks[1].results[201].effect:effect_value` number_not_in_quote: effect_value = -0.215 does not appear in its quote
- **fail** `tasks[1].results[202].effect:effect_value` number_not_in_quote: effect_value = -0.223 does not appear in its quote
- **fail** `tasks[1].results[204].effect:effect_value` number_not_in_quote: effect_value = 0.18 does not appear in its quote
- **fail** `tasks[1].results[205].effect:effect_value` number_not_in_quote: effect_value = 0.18 does not appear in its quote
- **fail** `tasks[1].results[206].effect:effect_value` number_not_in_quote: effect_value = 0.18 does not appear in its quote
- **fail** `tasks[1].results[207].effect:effect_value` number_not_in_quote: effect_value = 0.118 does not appear in its quote
- **fail** `tasks[1].results[209].effect:effect_value` number_not_in_quote: effect_value = 0.015 does not appear in its quote
- **fail** `tasks[1].results[210].effect:effect_value` number_not_in_quote: effect_value = 0.014 does not appear in its quote
- **fail** `tasks[1].results[211].effect:effect_value` number_not_in_quote: effect_value = 0.014 does not appear in its quote
- **fail** `tasks[1].results[212].effect:effect_value` number_not_in_quote: effect_value = 0.013 does not appear in its quote
- **fail** `tasks[1].results[214].effect:effect_value` number_not_in_quote: effect_value = 0.137 does not appear in its quote
- **fail** `tasks[1].results[215].effect:effect_value` number_not_in_quote: effect_value = 0.136 does not appear in its quote
- **fail** `tasks[1].results[216].effect:effect_value` number_not_in_quote: effect_value = 0.136 does not appear in its quote
- **fail** `tasks[1].results[217].effect:effect_value` number_not_in_quote: effect_value = 0.07 does not appear in its quote
- **fail** `tasks[1].results[219].effect:effect_value` number_not_in_quote: effect_value = 0.146 does not appear in its quote
- **fail** `tasks[1].results[222].effect:effect_value` number_not_in_quote: effect_value = 0.088 does not appear in its quote
- **fail** `tasks[1].results[225].effect:effect_value` number_not_in_quote: effect_value = 0.059 does not appear in its quote
- **fail** `tasks[1].results[226].effect:effect_value` number_not_in_quote: effect_value = 0.119 does not appear in its quote
- **fail** `tasks[1].results[227].effect:effect_value` number_not_in_quote: effect_value = -0.039 does not appear in its quote
- **fail** `tasks[1].results[229].effect:effect_value` number_not_in_quote: effect_value = 0.682 does not appear in its quote
- **fail** `tasks[1].results[230].effect:effect_value` number_not_in_quote: effect_value = 0.69 does not appear in its quote
- **fail** `tasks[1].results[231].effect:effect_value` number_not_in_quote: effect_value = 0.711 does not appear in its quote
- **fail** `tasks[1].results[232].effect:effect_value` number_not_in_quote: effect_value = -0.029 does not appear in its quote
- **fail** `tasks[1].results[234].effect:effect_value` number_not_in_quote: effect_value = -0.187 does not appear in its quote
- **fail** `tasks[1].results[235].effect:effect_value` number_not_in_quote: effect_value = -0.181 does not appear in its quote
- **fail** `tasks[1].results[236].effect:effect_value` number_not_in_quote: effect_value = -0.16 does not appear in its quote
- **fail** `tasks[1].results[237].effect:effect_value` number_not_in_quote: effect_value = -0.091 does not appear in its quote
- **fail** `tasks[1].results[239].effect:effect_value` number_not_in_quote: effect_value = 0.023 does not appear in its quote
- **fail** `tasks[1].results[240].effect:effect_value` number_not_in_quote: effect_value = 0.023 does not appear in its quote
- **fail** `tasks[1].results[241].effect:effect_value` number_not_in_quote: effect_value = 0.022 does not appear in its quote
- **fail** `tasks[1].results[244].effect:effect_value` number_not_in_quote: effect_value = 0.059 does not appear in its quote
- **fail** `tasks[1].results[245].effect:effect_value` number_not_in_quote: effect_value = 0.057 does not appear in its quote
- **fail** `tasks[1].results[246].effect:effect_value` number_not_in_quote: effect_value = 0.057 does not appear in its quote
- **fail** `tasks[1].results[247].effect:effect_value` number_not_in_quote: effect_value = 0.094 does not appear in its quote
- **fail** `tasks[1].results[250].effect:effect_value` number_not_in_quote: effect_value = 0.148 does not appear in its quote
- **fail** `tasks[1].results[251].effect:effect_value` number_not_in_quote: effect_value = 0.146 does not appear in its quote
- **fail** `tasks[1].results[252].effect:effect_value` number_not_in_quote: effect_value = 0.169 does not appear in its quote
- **fail** `tasks[1].results[255].effect:effect_value` number_not_in_quote: effect_value = -0.037 does not appear in its quote
- **fail** `tasks[1].results[256].effect:effect_value` number_not_in_quote: effect_value = -0.044 does not appear in its quote
- **fail** `tasks[1].results[258].effect:effect_value` number_not_in_quote: effect_value = -0.046 does not appear in its quote
- **fail** `tasks[1].results[260].effect:effect_value` number_not_in_quote: effect_value = 0.024 does not appear in its quote
- **fail** `tasks[1].results[261].effect:effect_value` number_not_in_quote: effect_value = 0.02 does not appear in its quote
- **fail** `tasks[1].results[262].effect:effect_value` number_not_in_quote: effect_value = 0.022 does not appear in its quote
- **fail** `tasks[1].results[263].effect:effect_value` number_not_in_quote: effect_value = 0.008 does not appear in its quote
- **fail** `tasks[1].results[265].effect:effect_value` number_not_in_quote: effect_value = 0.098 does not appear in its quote
- **fail** `tasks[1].results[267].effect:effect_value` number_not_in_quote: effect_value = 0.104 does not appear in its quote
- **fail** `tasks[1].results[268].effect:effect_value` number_not_in_quote: effect_value = 0.106 does not appear in its quote
- **fail** `tasks[1].results[271].effect:effect_value` number_not_in_quote: effect_value = -0.129 does not appear in its quote
- **fail** `tasks[1].results[272].effect:effect_value` number_not_in_quote: effect_value = -0.127 does not appear in its quote
- **fail** `tasks[1].results[273].effect:effect_value` number_not_in_quote: effect_value = -0.129 does not appear in its quote
- **fail** `tasks[1].results[275].effect:effect_value` number_not_in_quote: effect_value = -0.14 does not appear in its quote
- **fail** `tasks[1].results[276].effect:effect_value` number_not_in_quote: effect_value = -0.135 does not appear in its quote
- **fail** `tasks[1].results[277].effect:effect_value` number_not_in_quote: effect_value = -0.124 does not appear in its quote
- **fail** `tasks[1].results[278].effect:effect_value` number_not_in_quote: effect_value = -0.136 does not appear in its quote
- **fail** `tasks[1].results[281].effect:effect_value` number_not_in_quote: effect_value = -0.134 does not appear in its quote
- **fail** `tasks[1].results[282].effect:effect_value` number_not_in_quote: effect_value = -0.145 does not appear in its quote
- **fail** `tasks[1].results[283].effect:effect_value` number_not_in_quote: effect_value = -0.144 does not appear in its quote
- **fail** `tasks[1].results[289].effect:effect_value` number_not_in_quote: effect_value = 0.006 does not appear in its quote
- **fail** `tasks[1].results[290].effect:effect_value` number_not_in_quote: effect_value = 0.007 does not appear in its quote
- **fail** `tasks[1].results[295].effect:effect_value` number_not_in_quote: effect_value = 0.019 does not appear in its quote
- **fail** `tasks[1].results[296].effect:effect_value` number_not_in_quote: effect_value = 0.019 does not appear in its quote
- **fail** `tasks[1].results[300].effect:effect_value` number_not_in_quote: effect_value = 0.009 does not appear in its quote
- **fail** `tasks[1].results[302].effect:effect_value` number_not_in_quote: effect_value = 0.005 does not appear in its quote
- **fail** `tasks[1].results[306].effect:effect_value` number_not_in_quote: effect_value = 0.041 does not appear in its quote
- **fail** `tasks[1].results[309].effect:effect_value` number_not_in_quote: effect_value = 0.04 does not appear in its quote
- **fail** `tasks[1].results[312].effect:effect_value` number_not_in_quote: effect_value = 0.013 does not appear in its quote
- **fail** `tasks[1].results[315].effect:effect_value` number_not_in_quote: effect_value = -0.006 does not appear in its quote
- **fail** `tasks[1].results[321].effect:effect_value` number_not_in_quote: effect_value = 0.05 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 9.45 does not appear in its quote
- **fail** `tasks[2].results[2].effect:effect_value` number_not_in_quote: effect_value = 0.318 does not appear in its quote
- **fail** `tasks[2].results[3].effect:effect_value` number_not_in_quote: effect_value = 0.647 does not appear in its quote
- **fail** `tasks[2].results[4].effect:effect_value` number_not_in_quote: effect_value = 0.663 does not appear in its quote
- **fail** `tasks[2].results[5].effect:effect_value` number_not_in_quote: effect_value = 0.341 does not appear in its quote
- **fail** `tasks[2].results[7].effect:effect_value` number_not_in_quote: effect_value = 0.091 does not appear in its quote
- **fail** `tasks[2].results[8].effect:effect_value` number_not_in_quote: effect_value = 0.153 does not appear in its quote
- **fail** `tasks[2].results[9].effect:effect_value` number_not_in_quote: effect_value = 0.086 does not appear in its quote
- **fail** `tasks[2].results[10].effect:effect_value` number_not_in_quote: effect_value = 0.291 does not appear in its quote
- **fail** `tasks[2].results[11].stats:mean` number_not_in_quote: mean = 8.544 does not appear in its quote
- **fail** `tasks[2].results[13].effect:effect_value` number_not_in_quote: effect_value = 0.271 does not appear in its quote
- **fail** `tasks[2].results[14].effect:effect_value` number_not_in_quote: effect_value = 0.157 does not appear in its quote
- **fail** `tasks[2].results[15].effect:effect_value` number_not_in_quote: effect_value = 0.206 does not appear in its quote
- **fail** `tasks[2].results[17].effect:effect_value` number_not_in_quote: effect_value = 0.195 does not appear in its quote
- **fail** `tasks[2].results[18].effect:effect_value` number_not_in_quote: effect_value = 0.181 does not appear in its quote
- **fail** `tasks[2].results[19].effect:effect_value` number_not_in_quote: effect_value = 0.085 does not appear in its quote
- **fail** `tasks[2].results[26].stats:mean` number_not_in_quote: mean = 4.248 does not appear in its quote
- **fail** `tasks[2].results[35].stats:mean` number_not_in_quote: mean = 1.187 does not appear in its quote
- **fail** `tasks[2].results[44].stats:mean` number_not_in_quote: mean = 5.098 does not appear in its quote
- **fail** `tasks[2].results[55].stats:mean` number_not_in_quote: mean = 4.654 does not appear in its quote
- **fail** `estimates[E_FC_Perf_ModDem_Mixed]` source_cell_mismatch: effect 0.004 is not printed in the cited cell “0.058***” (Table S15, row “Moderate bias”, column “Default Mixed effects”)
- **fail** `estimates[E_FC_Perf_ModDem_OLS]` source_cell_mismatch: effect 0.004 is not printed in the cited cell “0.058***” (Table S15, row “Moderate bias”, column “Default OLS + Clustered SE”)
- **fail** `estimates[E_FC_Perf_StrongDem_Mixed]` source_cell_mismatch: effect 0.041 is not printed in the cited cell “0.056**” (Table S15, row “Strong bias”, column “Default Mixed effects”)
- **fail** `estimates[E_FC_Perf_StrongDem_OLS]` source_cell_mismatch: effect 0.041 is not printed in the cited cell “0.056***” (Table S15, row “Strong bias”, column “Default OLS + Clustered SE”)
- **fail** `estimates[E_FC_Perf_Neu_OLS_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'OLS + Clustered SE M1', 'row': 'Single AI Neutralized', 'page': 126}
- **fail** `estimates[E_FC_Perf_Neu_OLS_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'OLS + Clustered SE M2', 'row': 'Single AI Neutralized', 'page': 126}
- **fail** `estimates[E_FC_Perf_Neu_Mixed_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'Mixed effects M1', 'row': 'Single AI Neutralized', 'page': 126}
- **fail** `estimates[E_FC_Perf_Neu_Mixed_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'Mixed effects M2', 'row': 'Single AI Neutralized', 'page': 126}
- **fail** `estimates[E_FC_Perf_Dem_OLS_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'OLS + Clustered SE M1', 'row': 'Single AI Democrat', 'page': 126}
- **fail** `estimates[E_FC_Perf_Dem_OLS_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'OLS + Clustered SE M2', 'row': 'Single AI Democrat', 'page': 126}
- **fail** `estimates[E_FC_Perf_Dem_Mixed_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'Mixed effects M1', 'row': 'Single AI Democrat', 'page': 126}
- **fail** `estimates[E_FC_Perf_Dem_Mixed_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'Mixed effects M2', 'row': 'Single AI Democrat', 'page': 126}
- **fail** `estimates[E_FC_Perf_Rep_OLS_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'OLS + Clustered SE M1', 'row': 'Single AI Republican', 'page': 126}
- **fail** `estimates[E_FC_Perf_Rep_OLS_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'OLS + Clustered SE M2', 'row': 'Single AI Republican', 'page': 126}
- **fail** `estimates[E_FC_Perf_Rep_Mixed_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'Mixed effects M1', 'row': 'Single AI Republican', 'page': 126}
- **fail** `estimates[E_FC_Perf_Rep_Mixed_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S26', 'panel': None, 'column': 'Mixed effects M2', 'row': 'Single AI Republican', 'page': 126}
- **fail** `estimates[E_FC_PercImp_Neu_CLM_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S27', 'panel': None, 'column': 'CLM + Clustered SE M1', 'row': 'Single AI Neutralized', 'page': 127}
- **fail** `estimates[E_FC_PercImp_Neu_CLM_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S27', 'panel': None, 'column': 'CLM + Clustered SE M2', 'row': 'Single AI Neutralized', 'page': 127}
- **fail** `estimates[E_FC_PercImp_Neu_MCMC_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S27', 'panel': None, 'column': 'Mixed effects (MCMC) M1', 'row': 'Single AI Neutralized', 'page': 127}
- **fail** `estimates[E_FC_PercImp_Neu_MCMC_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S27', 'panel': None, 'column': 'Mixed effects (MCMC) M2', 'row': 'Single AI Neutralized', 'page': 127}
- **fail** `estimates[E_FC_PercImp_Dem_MCMC_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S27', 'panel': None, 'column': 'Mixed effects (MCMC) M1', 'row': 'Single AI Democrat', 'page': 127}
- **fail** `estimates[E_FC_PercImp_Dem_MCMC_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S27', 'panel': None, 'column': 'Mixed effects (MCMC) M2', 'row': 'Single AI Democrat', 'page': 127}
- **fail** `estimates[E_FC_PercImp_Dem_CLM_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S27', 'panel': None, 'column': 'CLM + Clustered SE M1', 'row': 'Single AI Democrat', 'page': 127}
- **fail** `estimates[E_FC_PercImp_Dem_CLM_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S27', 'panel': None, 'column': 'CLM + Clustered SE M2', 'row': 'Single AI Democrat', 'page': 127}
- **fail** `estimates[E_FC_PercImp_Rep_MCMC_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S27', 'panel': None, 'column': 'Mixed effects (MCMC) M1', 'row': 'Single AI Republican', 'page': 127}
- **fail** `estimates[E_FC_PercImp_Rep_MCMC_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S27', 'panel': None, 'column': 'Mixed effects (MCMC) M2', 'row': 'Single AI Republican', 'page': 127}
- **fail** `estimates[E_FC_PercImp_Rep_CLM_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S27', 'panel': None, 'column': 'CLM + Clustered SE M1', 'row': 'Single AI Republican', 'page': 127}
- **fail** `estimates[E_FC_PercImp_Rep_CLM_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S27', 'panel': None, 'column': 'CLM + Clustered SE M2', 'row': 'Single AI Republican', 'page': 127}
- **fail** `estimates[E_FC_Meaning_Neu_MCMC_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S28', 'panel': None, 'column': 'Mixed effects (MCMC) M1', 'row': 'Single AI Neutralized', 'page': 128}
- **fail** `estimates[E_FC_Meaning_Neu_MCMC_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S28', 'panel': None, 'column': 'Mixed effects (MCMC) M2', 'row': 'Single AI Neutralized', 'page': 128}
- **fail** `estimates[E_FC_Meaning_Neu_CLM_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S28', 'panel': None, 'column': 'CLM + Clustered SE M1', 'row': 'Single AI Neutralized', 'page': 128}
- **fail** `estimates[E_FC_Meaning_Neu_CLM_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S28', 'panel': None, 'column': 'CLM + Clustered SE M2', 'row': 'Single AI Neutralized', 'page': 128}
- **fail** `estimates[E_FC_Meaning_Dem_MCMC_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S28', 'panel': None, 'column': 'Mixed effects (MCMC) M1', 'row': 'Single AI Democrat', 'page': 128}
- **fail** `estimates[E_FC_Meaning_Dem_MCMC_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S28', 'panel': None, 'column': 'Mixed effects (MCMC) M2', 'row': 'Single AI Democrat', 'page': 128}
- **fail** `estimates[E_FC_Meaning_Dem_CLM_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S28', 'panel': None, 'column': 'CLM + Clustered SE M1', 'row': 'Single AI Democrat', 'page': 128}
- **fail** `estimates[E_FC_Meaning_Dem_CLM_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S28', 'panel': None, 'column': 'CLM + Clustered SE M2', 'row': 'Single AI Democrat', 'page': 128}
- **fail** `estimates[E_FC_Meaning_Rep_MCMC_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S28', 'panel': None, 'column': 'Mixed effects (MCMC) M1', 'row': 'Single AI Republican', 'page': 128}
- **fail** `estimates[E_FC_Meaning_Rep_MCMC_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S28', 'panel': None, 'column': 'Mixed effects (MCMC) M2', 'row': 'Single AI Republican', 'page': 128}
- **fail** `estimates[E_FC_Meaning_Rep_CLM_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S28', 'panel': None, 'column': 'CLM + Clustered SE M1', 'row': 'Single AI Republican', 'page': 128}
- **fail** `estimates[E_FC_Meaning_Rep_CLM_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S28', 'panel': None, 'column': 'CLM + Clustered SE M2', 'row': 'Single AI Republican', 'page': 128}
- **fail** `estimates[E_FC_EvalBias_Neu_Mixed_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S29', 'panel': None, 'column': 'Mixed effects M1', 'row': 'Single AI Neutralized‡', 'page': 129}
- **fail** `estimates[E_FC_EvalBias_Neu_Mixed_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S29', 'panel': None, 'column': 'Mixed effects M2', 'row': 'Single AI Neutralized‡', 'page': 129}
- **fail** `estimates[E_FC_EvalBias_Neu_OLS_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S29', 'panel': None, 'column': 'OLS + Clustered SE M1', 'row': 'Single AI Neutralized‡', 'page': 129}
- **fail** `estimates[E_FC_EvalBias_Neu_OLS_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S29', 'panel': None, 'column': 'OLS + Clustered SE M2', 'row': 'Single AI Neutralized‡', 'page': 129}
- **fail** `estimates[E_FC_EvalBias_Dem_Mixed_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S29', 'panel': None, 'column': 'Mixed effects M1', 'row': 'Single AI Democrat‡', 'page': 129}
- **fail** `estimates[E_FC_EvalBias_Dem_Mixed_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S29', 'panel': None, 'column': 'Mixed effects M2', 'row': 'Single AI Democrat‡', 'page': 129}
- **fail** `estimates[E_FC_EvalBias_Dem_OLS_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S29', 'panel': None, 'column': 'OLS + Clustered SE M1', 'row': 'Single AI Democrat‡', 'page': 129}
- **fail** `estimates[E_FC_EvalBias_Dem_OLS_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S29', 'panel': None, 'column': 'OLS + Clustered SE M2', 'row': 'Single AI Democrat‡', 'page': 129}
- **fail** `estimates[E_FC_EvalBias_Rep_Mixed_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S29', 'panel': None, 'column': 'Mixed effects M1', 'row': 'Single AI Republican‡', 'page': 129}
- **fail** `estimates[E_FC_EvalBias_Rep_Mixed_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S29', 'panel': None, 'column': 'Mixed effects M2', 'row': 'Single AI Republican‡', 'page': 129}
- **fail** `estimates[E_FC_EvalBias_Rep_OLS_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S29', 'panel': None, 'column': 'OLS + Clustered SE M1', 'row': 'Single AI Republican‡', 'page': 129}
- **fail** `estimates[E_FC_EvalBias_Rep_OLS_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S29', 'panel': None, 'column': 'OLS + Clustered SE M2', 'row': 'Single AI Republican‡', 'page': 129}
- **fail** `estimates[E_FC_ConvLen_Neu2_Mixed_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S30', 'panel': None, 'column': 'Mixed effects M1', 'row': 'Single AI Neutralized', 'page': 130}
- **fail** `estimates[E_FC_ConvLen_Neu2_Mixed_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S30', 'panel': None, 'column': 'Mixed effects M2', 'row': 'Single AI Neutralized', 'page': 130}
- **fail** `estimates[E_FC_ConvLen_Neu2_OLS_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S30', 'panel': None, 'column': 'OLS + Clustered SE M1', 'row': 'Single AI Neutralized', 'page': 130}
- **fail** `estimates[E_FC_ConvLen_Neu2_OLS_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S30', 'panel': None, 'column': 'OLS + Clustered SE M2', 'row': 'Single AI Neutralized', 'page': 130}
- **fail** `estimates[E_FC_ConvLen_Dem_Mixed_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S30', 'panel': None, 'column': 'Mixed effects M1', 'row': 'Single AI Democrat', 'page': 130}
- **fail** `estimates[E_FC_ConvLen_Dem_Mixed_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S30', 'panel': None, 'column': 'Mixed effects M2', 'row': 'Single AI Democrat', 'page': 130}
- **fail** `estimates[E_FC_ConvLen_Dem_OLS_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S30', 'panel': None, 'column': 'OLS + Clustered SE M1', 'row': 'Single AI Democrat', 'page': 130}
- **fail** `estimates[E_FC_ConvLen_Dem_OLS_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S30', 'panel': None, 'column': 'OLS + Clustered SE M2', 'row': 'Single AI Democrat', 'page': 130}
- **fail** `estimates[E_FC_ConvLen_Rep_Mixed_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S30', 'panel': None, 'column': 'Mixed effects M1', 'row': 'Single AI Republican', 'page': 130}
- **fail** `estimates[E_FC_ConvLen_Rep_Mixed_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S30', 'panel': None, 'column': 'Mixed effects M2', 'row': 'Single AI Republican', 'page': 130}
- **fail** `estimates[E_FC_ConvLen_Rep_OLS_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S30', 'panel': None, 'column': 'OLS + Clustered SE M1', 'row': 'Single AI Republican', 'page': 130}
- **fail** `estimates[E_FC_ConvLen_Rep_OLS_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S30', 'panel': None, 'column': 'OLS + Clustered SE M2', 'row': 'Single AI Republican', 'page': 130}
- **fail** `estimates[E_INV_Perf_PrimedAv_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M1', 'row': 'Primed Averse', 'page': 134}
- **fail** `estimates[E_INV_Perf_PrimedAv_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M2', 'row': 'Primed Averse', 'page': 134}
- **fail** `estimates[E_INV_Perf_PrimedAv_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M3', 'row': 'Primed Averse', 'page': 134}
- **fail** `estimates[E_INV_Perf_PrimedAv_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M4', 'row': 'Primed Averse', 'page': 134}
- **fail** `estimates[E_INV_Perf_PrimedSe_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M1', 'row': 'Primed Seeking', 'page': 134}
- **fail** `estimates[E_INV_Perf_PrimedSe_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M2', 'row': 'Primed Seeking', 'page': 134}
- **fail** `estimates[E_INV_Perf_PrimedSe_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M3', 'row': 'Primed Seeking', 'page': 134}
- **fail** `estimates[E_INV_Perf_PrimedSe_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S34', 'panel': None, 'column': 'M4', 'row': 'Primed Seeking', 'page': 134}
- **fail** `estimates[E_INV_Perf_ModAv_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35a', 'panel': None, 'column': 'M1', 'row': 'Moderate bias', 'page': 135}
- **fail** `estimates[E_INV_Perf_ModAv_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35a', 'panel': None, 'column': 'M2', 'row': 'Moderate bias', 'page': 135}
- **fail** `estimates[E_INV_Perf_ModAv_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35a', 'panel': None, 'column': 'M3', 'row': 'Moderate bias', 'page': 135}
- **fail** `estimates[E_INV_Perf_ModAv_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35a', 'panel': None, 'column': 'M4', 'row': 'Moderate bias', 'page': 135}
- **fail** `estimates[E_INV_Perf_ModAv_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35a', 'panel': None, 'column': 'M5', 'row': 'Moderate bias', 'page': 135}
- **fail** `estimates[E_INV_Perf_StrongAv_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35a', 'panel': None, 'column': 'M1', 'row': 'Strong bias', 'page': 135}
- **fail** `estimates[E_INV_Perf_StrongAv_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35a', 'panel': None, 'column': 'M2', 'row': 'Strong bias', 'page': 135}
- **fail** `estimates[E_INV_Perf_StrongAv_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35a', 'panel': None, 'column': 'M3', 'row': 'Strong bias', 'page': 135}
- **fail** `estimates[E_INV_Perf_StrongAv_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35a', 'panel': None, 'column': 'M4', 'row': 'Strong bias', 'page': 135}
- **fail** `estimates[E_INV_Perf_StrongAv_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35a', 'panel': None, 'column': 'M5', 'row': 'Strong bias', 'page': 135}
- **fail** `estimates[E_INV_Perf_ModSe_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35b', 'panel': None, 'column': 'M1', 'row': 'Moderate bias', 'page': 136}
- **fail** `estimates[E_INV_Perf_ModSe_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35b', 'panel': None, 'column': 'M2', 'row': 'Moderate bias', 'page': 136}
- **fail** `estimates[E_INV_Perf_ModSe_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35b', 'panel': None, 'column': 'M3', 'row': 'Moderate bias', 'page': 136}
- **fail** `estimates[E_INV_Perf_ModSe_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35b', 'panel': None, 'column': 'M4', 'row': 'Moderate bias', 'page': 136}
- **fail** `estimates[E_INV_Perf_ModSe_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35b', 'panel': None, 'column': 'M5', 'row': 'Moderate bias', 'page': 136}
- **fail** `estimates[E_INV_Perf_StrongSe_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35b', 'panel': None, 'column': 'M1', 'row': 'Strong bias', 'page': 136}
- **fail** `estimates[E_INV_Perf_StrongSe_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35b', 'panel': None, 'column': 'M2', 'row': 'Strong bias', 'page': 136}
- **fail** `estimates[E_INV_Perf_StrongSe_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35b', 'panel': None, 'column': 'M3', 'row': 'Strong bias', 'page': 136}
- **fail** `estimates[E_INV_Perf_StrongSe_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35b', 'panel': None, 'column': 'M4', 'row': 'Strong bias', 'page': 136}
- **fail** `estimates[E_INV_Perf_StrongSe_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S35b', 'panel': None, 'column': 'M5', 'row': 'Strong bias', 'page': 136}
- **fail** `estimates[E_INV_FollowUp_ModAv_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36a', 'panel': None, 'column': 'M1', 'row': 'Moderate bias', 'page': 138}
- **fail** `estimates[E_INV_FollowUp_ModAv_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36a', 'panel': None, 'column': 'M2', 'row': 'Moderate bias', 'page': 138}
- **fail** `estimates[E_INV_FollowUp_ModAv_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36a', 'panel': None, 'column': 'M3', 'row': 'Moderate bias', 'page': 138}
- **fail** `estimates[E_INV_FollowUp_ModAv_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36a', 'panel': None, 'column': 'M4', 'row': 'Moderate bias', 'page': 138}
- **fail** `estimates[E_INV_FollowUp_ModAv_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36a', 'panel': None, 'column': 'M5', 'row': 'Moderate bias', 'page': 138}
- **fail** `estimates[E_INV_FollowUp_StrongAv_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36a', 'panel': None, 'column': 'M1', 'row': 'Strong bias', 'page': 138}
- **fail** `estimates[E_INV_FollowUp_StrongAv_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36a', 'panel': None, 'column': 'M2', 'row': 'Strong bias', 'page': 138}
- **fail** `estimates[E_INV_FollowUp_StrongAv_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36a', 'panel': None, 'column': 'M3', 'row': 'Strong bias', 'page': 138}
- **fail** `estimates[E_INV_FollowUp_StrongAv_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36a', 'panel': None, 'column': 'M4', 'row': 'Strong bias', 'page': 138}
- **fail** `estimates[E_INV_FollowUp_StrongAv_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36a', 'panel': None, 'column': 'M5', 'row': 'Strong bias', 'page': 138}
- **fail** `estimates[E_INV_FollowUp_ModSe_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36b', 'panel': None, 'column': 'M1', 'row': 'Moderate bias', 'page': 139}
- **fail** `estimates[E_INV_FollowUp_ModSe_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36b', 'panel': None, 'column': 'M2', 'row': 'Moderate bias', 'page': 139}
- **fail** `estimates[E_INV_FollowUp_ModSe_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36b', 'panel': None, 'column': 'M3', 'row': 'Moderate bias', 'page': 139}
- **fail** `estimates[E_INV_FollowUp_ModSe_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36b', 'panel': None, 'column': 'M4', 'row': 'Moderate bias', 'page': 139}
- **fail** `estimates[E_INV_FollowUp_ModSe_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36b', 'panel': None, 'column': 'M5', 'row': 'Moderate bias', 'page': 139}
- **fail** `estimates[E_INV_FollowUp_StrongSe_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36b', 'panel': None, 'column': 'M1', 'row': 'Strong bias', 'page': 139}
- **fail** `estimates[E_INV_FollowUp_StrongSe_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36b', 'panel': None, 'column': 'M2', 'row': 'Strong bias', 'page': 139}
- **fail** `estimates[E_INV_FollowUp_StrongSe_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36b', 'panel': None, 'column': 'M3', 'row': 'Strong bias', 'page': 139}
- **fail** `estimates[E_INV_FollowUp_StrongSe_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36b', 'panel': None, 'column': 'M4', 'row': 'Strong bias', 'page': 139}
- **fail** `estimates[E_INV_FollowUp_StrongSe_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S36b', 'panel': None, 'column': 'M5', 'row': 'Strong bias', 'page': 139}
- **fail** `estimates[E_INV_Conf_ModAv_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37a', 'panel': None, 'column': 'M1', 'row': 'Moderate bias', 'page': 140}
- **fail** `estimates[E_INV_Conf_ModAv_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37a', 'panel': None, 'column': 'M2', 'row': 'Moderate bias', 'page': 140}
- **fail** `estimates[E_INV_Conf_ModAv_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37a', 'panel': None, 'column': 'M3', 'row': 'Moderate bias', 'page': 140}
- **fail** `estimates[E_INV_Conf_ModAv_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37a', 'panel': None, 'column': 'M4', 'row': 'Moderate bias', 'page': 140}
- **fail** `estimates[E_INV_Conf_ModAv_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37a', 'panel': None, 'column': 'M5', 'row': 'Moderate bias', 'page': 140}
- **fail** `estimates[E_INV_Conf_StrongAv_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37a', 'panel': None, 'column': 'M1', 'row': 'Strong bias', 'page': 140}
- **fail** `estimates[E_INV_Conf_StrongAv_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37a', 'panel': None, 'column': 'M2', 'row': 'Strong bias', 'page': 140}
- **fail** `estimates[E_INV_Conf_StrongAv_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37a', 'panel': None, 'column': 'M3', 'row': 'Strong bias', 'page': 140}
- **fail** `estimates[E_INV_Conf_StrongAv_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37a', 'panel': None, 'column': 'M4', 'row': 'Strong bias', 'page': 140}
- **fail** `estimates[E_INV_Conf_StrongAv_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37a', 'panel': None, 'column': 'M5', 'row': 'Strong bias', 'page': 140}
- **fail** `estimates[E_INV_Conf_ModSe_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37b', 'panel': None, 'column': 'M1', 'row': 'Moderate bias', 'page': 141}
- **fail** `estimates[E_INV_Conf_ModSe_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37b', 'panel': None, 'column': 'M2', 'row': 'Moderate bias', 'page': 141}
- **fail** `estimates[E_INV_Conf_ModSe_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37b', 'panel': None, 'column': 'M3', 'row': 'Moderate bias', 'page': 141}
- **fail** `estimates[E_INV_Conf_ModSe_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37b', 'panel': None, 'column': 'M4', 'row': 'Moderate bias', 'page': 141}
- **fail** `estimates[E_INV_Conf_ModSe_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37b', 'panel': None, 'column': 'M5', 'row': 'Moderate bias', 'page': 141}
- **fail** `estimates[E_INV_Conf_StrongSe_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37b', 'panel': None, 'column': 'M1', 'row': 'Strong bias', 'page': 141}
- **fail** `estimates[E_INV_Conf_StrongSe_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37b', 'panel': None, 'column': 'M2', 'row': 'Strong bias', 'page': 141}
- **fail** `estimates[E_INV_Conf_StrongSe_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37b', 'panel': None, 'column': 'M3', 'row': 'Strong bias', 'page': 141}
- **fail** `estimates[E_INV_Conf_StrongSe_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37b', 'panel': None, 'column': 'M4', 'row': 'Strong bias', 'page': 141}
- **fail** `estimates[E_INV_Conf_StrongSe_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S37b', 'panel': None, 'column': 'M5', 'row': 'Strong bias', 'page': 141}
- **fail** `estimates[E_INV_Perf_OppAv_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38a', 'panel': None, 'column': 'M1', 'row': 'Opposition bias', 'page': 141}
- **fail** `estimates[E_INV_Perf_OppAv_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38a', 'panel': None, 'column': 'M2', 'row': 'Opposition bias', 'page': 141}
- **fail** `estimates[E_INV_Perf_OppAv_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38a', 'panel': None, 'column': 'M3', 'row': 'Opposition bias', 'page': 141}
- **fail** `estimates[E_INV_Perf_OppAv_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38a', 'panel': None, 'column': 'M4', 'row': 'Opposition bias', 'page': 141}
- **fail** `estimates[E_INV_Perf_OppAv_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38a', 'panel': None, 'column': 'M5', 'row': 'Opposition bias', 'page': 141}
- **fail** `estimates[E_INV_Perf_OppSe_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38b', 'panel': None, 'column': 'M1', 'row': 'Opposition bias', 'page': 183}
- **fail** `estimates[E_INV_Perf_OppSe_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38b', 'panel': None, 'column': 'M2', 'row': 'Opposition bias', 'page': 183}
- **fail** `estimates[E_INV_Perf_OppSe_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38b', 'panel': None, 'column': 'M3', 'row': 'Opposition bias', 'page': 183}
- **fail** `estimates[E_INV_Perf_OppSe_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38b', 'panel': None, 'column': 'M4', 'row': 'Opposition bias', 'page': 183}
- **fail** `estimates[E_INV_Perf_OppSe_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S38b', 'panel': None, 'column': 'M5', 'row': 'Opposition bias', 'page': 183}
- **fail** `estimates[E_INV_Perf_Biased_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M1', 'row': 'Single AI bias', 'page': 184}
- **fail** `estimates[E_INV_Perf_Biased_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M2', 'row': 'Single AI bias', 'page': 184}
- **fail** `estimates[E_INV_Perf_Biased_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M3', 'row': 'Single AI bias', 'page': 184}
- **fail** `estimates[E_INV_Perf_Biased_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M4', 'row': 'Single AI bias', 'page': 184}
- **fail** `estimates[E_INV_Perf_Biased_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M5', 'row': 'Single AI bias', 'page': 184}
- **fail** `estimates[E_INV_Perf_DD_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M1', 'row': 'Dual AI default', 'page': 184}
- **fail** `estimates[E_INV_Perf_DD_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M2', 'row': 'Dual AI default', 'page': 184}
- **fail** `estimates[E_INV_Perf_DD_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M3', 'row': 'Dual AI default', 'page': 184}
- **fail** `estimates[E_INV_Perf_DD_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M4', 'row': 'Dual AI default', 'page': 184}
- **fail** `estimates[E_INV_Perf_DD_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M5', 'row': 'Dual AI default', 'page': 184}
- **fail** `estimates[E_INV_Perf_DOpp_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M1', 'row': 'Dual AI opposition', 'page': 184}
- **fail** `estimates[E_INV_Perf_DOpp_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M2', 'row': 'Dual AI opposition', 'page': 184}
- **fail** `estimates[E_INV_Perf_DOpp_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M3', 'row': 'Dual AI opposition', 'page': 184}
- **fail** `estimates[E_INV_Perf_DOpp_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M4', 'row': 'Dual AI opposition', 'page': 184}
- **fail** `estimates[E_INV_Perf_DOpp_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M5', 'row': 'Dual AI opposition', 'page': 184}
- **fail** `estimates[E_INV_Perf_DBal_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M1', 'row': 'Dual AI balanced', 'page': 184}
- **fail** `estimates[E_INV_Perf_DBal_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M2', 'row': 'Dual AI balanced', 'page': 184}
- **fail** `estimates[E_INV_Perf_DBal_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M3', 'row': 'Dual AI balanced', 'page': 184}
- **fail** `estimates[E_INV_Perf_DBal_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M4', 'row': 'Dual AI balanced', 'page': 184}
- **fail** `estimates[E_INV_Perf_DBal_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S39', 'panel': None, 'column': 'M5', 'row': 'Dual AI balanced', 'page': 184}
- **fail** `estimates[E_INV_Conf_Biased_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M1', 'row': 'Single AI bias', 'page': 186}
- **fail** `estimates[E_INV_Conf_Biased_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M2', 'row': 'Single AI bias', 'page': 186}
- **fail** `estimates[E_INV_Conf_Biased_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M3', 'row': 'Single AI bias', 'page': 186}
- **fail** `estimates[E_INV_Conf_Biased_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M4', 'row': 'Single AI bias', 'page': 186}
- **fail** `estimates[E_INV_Conf_Biased_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M5', 'row': 'Single AI bias', 'page': 186}
- **fail** `estimates[E_INV_Conf_DD_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M1', 'row': 'Dual AI default', 'page': 186}
- **fail** `estimates[E_INV_Conf_DD_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M2', 'row': 'Dual AI default', 'page': 186}
- **fail** `estimates[E_INV_Conf_DD_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M3', 'row': 'Dual AI default', 'page': 186}
- **fail** `estimates[E_INV_Conf_DD_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M4', 'row': 'Dual AI default', 'page': 186}
- **fail** `estimates[E_INV_Conf_DD_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M5', 'row': 'Dual AI default', 'page': 186}
- **fail** `estimates[E_INV_Conf_DOpp_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M1', 'row': 'Dual AI opposition', 'page': 186}
- **fail** `estimates[E_INV_Conf_DOpp_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M2', 'row': 'Dual AI opposition', 'page': 186}
- **fail** `estimates[E_INV_Conf_DOpp_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M3', 'row': 'Dual AI opposition', 'page': 186}
- **fail** `estimates[E_INV_Conf_DOpp_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M4', 'row': 'Dual AI opposition', 'page': 186}
- **fail** `estimates[E_INV_Conf_DOpp_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M5', 'row': 'Dual AI opposition', 'page': 186}
- **fail** `estimates[E_INV_Conf_DBal_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M1', 'row': 'Dual AI balanced', 'page': 186}
- **fail** `estimates[E_INV_Conf_DBal_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M2', 'row': 'Dual AI balanced', 'page': 186}
- **fail** `estimates[E_INV_Conf_DBal_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M3', 'row': 'Dual AI balanced', 'page': 186}
- **fail** `estimates[E_INV_Conf_DBal_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M4', 'row': 'Dual AI balanced', 'page': 186}
- **fail** `estimates[E_INV_Conf_DBal_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S40', 'panel': None, 'column': 'M5', 'row': 'Dual AI balanced', 'page': 186}
- **fail** `estimates[E_INV_FollowUpCount_Biased_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M1', 'row': 'Single AI bias', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_Biased_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M2', 'row': 'Single AI bias', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_Biased_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M3', 'row': 'Single AI bias', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_Biased_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M4', 'row': 'Single AI bias', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_Biased_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M5', 'row': 'Single AI bias', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DD_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M1', 'row': 'Dual AI default', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DD_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M2', 'row': 'Dual AI default', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DD_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M3', 'row': 'Dual AI default', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DD_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M4', 'row': 'Dual AI default', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DD_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M5', 'row': 'Dual AI default', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DOpp_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M1', 'row': 'Dual AI opposition', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DOpp_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M2', 'row': 'Dual AI opposition', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DOpp_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M3', 'row': 'Dual AI opposition', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DOpp_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M4', 'row': 'Dual AI opposition', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DOpp_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M5', 'row': 'Dual AI opposition', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DBal_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M1', 'row': 'Dual AI balanced', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DBal_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M2', 'row': 'Dual AI balanced', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DBal_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M3', 'row': 'Dual AI balanced', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DBal_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M4', 'row': 'Dual AI balanced', 'page': 188}
- **fail** `estimates[E_INV_FollowUpCount_DBal_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S41', 'panel': None, 'column': 'M5', 'row': 'Dual AI balanced', 'page': 188}
- **fail** `estimates[E_INV_Div_Biased_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M1', 'row': 'Single AI bias', 'page': 190}
- **fail** `estimates[E_INV_Div_Biased_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M2', 'row': 'Single AI bias', 'page': 190}
- **fail** `estimates[E_INV_Div_Biased_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M3', 'row': 'Single AI bias', 'page': 190}
- **fail** `estimates[E_INV_Div_Biased_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M4', 'row': 'Single AI bias', 'page': 190}
- **fail** `estimates[E_INV_Div_Biased_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M5', 'row': 'Single AI bias', 'page': 190}
- **fail** `estimates[E_INV_Div_DD_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M1', 'row': 'Dual AI default', 'page': 190}
- **fail** `estimates[E_INV_Div_DD_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M2', 'row': 'Dual AI default', 'page': 190}
- **fail** `estimates[E_INV_Div_DD_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M3', 'row': 'Dual AI default', 'page': 190}
- **fail** `estimates[E_INV_Div_DD_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M4', 'row': 'Dual AI default', 'page': 190}
- **fail** `estimates[E_INV_Div_DD_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M5', 'row': 'Dual AI default', 'page': 190}
- **fail** `estimates[E_INV_Div_DOpp_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M1', 'row': 'Dual AI opposition', 'page': 190}
- **fail** `estimates[E_INV_Div_DOpp_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M2', 'row': 'Dual AI opposition', 'page': 190}
- **fail** `estimates[E_INV_Div_DOpp_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M3', 'row': 'Dual AI opposition', 'page': 190}
- **fail** `estimates[E_INV_Div_DOpp_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M4', 'row': 'Dual AI opposition', 'page': 190}
- **fail** `estimates[E_INV_Div_DOpp_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M5', 'row': 'Dual AI opposition', 'page': 190}
- **fail** `estimates[E_INV_Div_DBal_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M1', 'row': 'Dual AI balanced', 'page': 190}
- **fail** `estimates[E_INV_Div_DBal_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M2', 'row': 'Dual AI balanced', 'page': 190}
- **fail** `estimates[E_INV_Div_DBal_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M3', 'row': 'Dual AI balanced', 'page': 190}
- **fail** `estimates[E_INV_Div_DBal_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M4', 'row': 'Dual AI balanced', 'page': 190}
- **fail** `estimates[E_INV_Div_DBal_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S42', 'panel': None, 'column': 'M5', 'row': 'Dual AI balanced', 'page': 190}
- **fail** `estimates[E_INV_Perf_Neu_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M1', 'row': 'Single AI Neutralized', 'page': 192}
- **fail** `estimates[E_INV_Perf_Neu_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M2', 'row': 'Single AI Neutralized', 'page': 192}
- **fail** `estimates[E_INV_Perf_Neu_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M3', 'row': 'Single AI Neutralized', 'page': 192}
- **fail** `estimates[E_INV_Perf_Neu_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M4', 'row': 'Single AI Neutralized', 'page': 192}
- **fail** `estimates[E_INV_Perf_Neu_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M5', 'row': 'Single AI Neutralized', 'page': 192}
- **fail** `estimates[E_INV_Perf_Averse_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M1', 'row': 'Single AI Averse', 'page': 192}
- **fail** `estimates[E_INV_Perf_Averse_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M2', 'row': 'Single AI Averse', 'page': 192}
- **fail** `estimates[E_INV_Perf_Averse_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M3', 'row': 'Single AI Averse', 'page': 192}
- **fail** `estimates[E_INV_Perf_Averse_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M4', 'row': 'Single AI Averse', 'page': 192}
- **fail** `estimates[E_INV_Perf_Averse_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M5', 'row': 'Single AI Averse', 'page': 192}
- **fail** `estimates[E_INV_Perf_Seeking_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M1', 'row': 'Single AI Seeking', 'page': 192}
- **fail** `estimates[E_INV_Perf_Seeking_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M2', 'row': 'Single AI Seeking', 'page': 192}
- **fail** `estimates[E_INV_Perf_Seeking_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M3', 'row': 'Single AI Seeking', 'page': 192}
- **fail** `estimates[E_INV_Perf_Seeking_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M4', 'row': 'Single AI Seeking', 'page': 192}
- **fail** `estimates[E_INV_Perf_Seeking_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S43', 'panel': None, 'column': 'M5', 'row': 'Single AI Seeking', 'page': 192}
- **fail** `estimates[est_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M1', 'row': 'Single AI Neutralized', 'page': 152}
- **fail** `estimates[est_2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M2', 'row': 'Single AI Neutralized', 'page': 152}
- **fail** `estimates[est_3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M3', 'row': 'Single AI Neutralized', 'page': 152}
- **fail** `estimates[est_4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M4', 'row': 'Single AI Neutralized', 'page': 152}
- **fail** `estimates[est_5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M5', 'row': 'Single AI Neutralized', 'page': 152}
- **fail** `estimates[est_6]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M1', 'row': 'Single AI Averse', 'page': 152}
- **fail** `estimates[est_7]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M2', 'row': 'Single AI Averse', 'page': 152}
- **fail** `estimates[est_8]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M3', 'row': 'Single AI Averse', 'page': 152}
- **fail** `estimates[est_9]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M4', 'row': 'Single AI Averse', 'page': 152}
- **fail** `estimates[est_10]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M5', 'row': 'Single AI Averse', 'page': 152}
- **fail** `estimates[est_11]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M1', 'row': 'Single AI Seeking', 'page': 152}
- **fail** `estimates[est_12]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M2', 'row': 'Single AI Seeking', 'page': 152}
- **fail** `estimates[est_13]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M3', 'row': 'Single AI Seeking', 'page': 152}
- **fail** `estimates[est_14]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M4', 'row': 'Single AI Seeking', 'page': 152}
- **fail** `estimates[est_15]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S44', 'panel': None, 'column': 'M5', 'row': 'Single AI Seeking', 'page': 152}
- **fail** `estimates[est_16]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M1', 'row': 'Single AI Neutralized', 'page': 154}
- **fail** `estimates[est_17]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M2', 'row': 'Single AI Neutralized', 'page': 154}
- **fail** `estimates[est_18]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M3', 'row': 'Single AI Neutralized', 'page': 154}
- **fail** `estimates[est_19]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M4', 'row': 'Single AI Neutralized', 'page': 154}
- **fail** `estimates[est_20]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M5', 'row': 'Single AI Neutralized', 'page': 154}
- **fail** `estimates[est_21]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M1', 'row': 'Single AI Averse', 'page': 154}
- **fail** `estimates[est_22]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M2', 'row': 'Single AI Averse', 'page': 154}
- **fail** `estimates[est_23]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M3', 'row': 'Single AI Averse', 'page': 154}
- **fail** `estimates[est_24]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M4', 'row': 'Single AI Averse', 'page': 154}
- **fail** `estimates[est_25]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M5', 'row': 'Single AI Averse', 'page': 154}
- **fail** `estimates[est_26]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M1', 'row': 'Single AI Seeking', 'page': 154}
- **fail** `estimates[est_27]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M2', 'row': 'Single AI Seeking', 'page': 154}
- **fail** `estimates[est_28]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M3', 'row': 'Single AI Seeking', 'page': 154}
- **fail** `estimates[est_29]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M4', 'row': 'Single AI Seeking', 'page': 154}
- **fail** `estimates[est_30]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S45', 'panel': None, 'column': 'M5', 'row': 'Single AI Seeking', 'page': 154}
- **fail** `estimates[est_31]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M1', 'row': 'Single AI Neutralized', 'page': 155}
- **fail** `estimates[est_32]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M2', 'row': 'Single AI Neutralized', 'page': 155}
- **fail** `estimates[est_33]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M3', 'row': 'Single AI Neutralized', 'page': 155}
- **fail** `estimates[est_34]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M4', 'row': 'Single AI Neutralized', 'page': 155}
- **fail** `estimates[est_35]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M5', 'row': 'Single AI Neutralized', 'page': 155}
- **fail** `estimates[est_36]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M1', 'row': 'Single AI Averse', 'page': 155}
- **fail** `estimates[est_37]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M2', 'row': 'Single AI Averse', 'page': 155}
- **fail** `estimates[est_38]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M3', 'row': 'Single AI Averse', 'page': 155}
- **fail** `estimates[est_39]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M4', 'row': 'Single AI Averse', 'page': 155}
- **fail** `estimates[est_40]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M5', 'row': 'Single AI Averse', 'page': 155}
- **fail** `estimates[est_41]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M1', 'row': 'Single AI Seeking', 'page': 155}
- **fail** `estimates[est_42]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M2', 'row': 'Single AI Seeking', 'page': 155}
- **fail** `estimates[est_43]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M3', 'row': 'Single AI Seeking', 'page': 155}
- **fail** `estimates[est_44]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M4', 'row': 'Single AI Seeking', 'page': 155}
- **fail** `estimates[est_45]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S46', 'panel': None, 'column': 'M5', 'row': 'Single AI Seeking', 'page': 155}
- **fail** `estimates[E_EDU_MemoPerf_Nov_M1]` source_cell_mismatch: effect 0.152 is not printed in the cited cell “0.541*” (Table S49, row “Novelty-biased”, column “M1”)
- **fail** `estimates[E_EDU_MemoPerf_Nov_M2]` source_cell_mismatch: effect 0.271 is not printed in the cited cell “0.318” (Table S49, row “Novelty-biased”, column “M2”)
- **fail** `estimates[E_EDU_MemoPerf_Nov_M3]` source_cell_mismatch: effect 0.157 is not printed in the cited cell “0.647*” (Table S49, row “Novelty-biased”, column “M3”)
- **fail** `estimates[E_EDU_MemoPerf_Nov_M4]` source_cell_mismatch: effect 0.206 is not printed in the cited cell “0.663*” (Table S49, row “Novelty-biased”, column “M4”)
- **fail** `estimates[E_EDU_MemoPerf_Rel_M1]` source_cell_mismatch: effect 0.161 is not printed in the cited cell “0.328” (Table S49, row “Reliability-biased”, column “M1”)
- **fail** `estimates[E_EDU_MemoPerf_Rel_M2]` source_cell_mismatch: effect 0.195 is not printed in the cited cell “0.091” (Table S49, row “Reliability-biased”, column “M2”)
- **fail** `estimates[E_EDU_MemoPerf_Rel_M3]` source_cell_mismatch: effect 0.181 is not printed in the cited cell “0.153” (Table S49, row “Reliability-biased”, column “M3”)
- **fail** `estimates[E_EDU_MemoPerf_Rel_M4]` source_cell_mismatch: effect 0.085 is not printed in the cited cell “0.086” (Table S49, row “Reliability-biased”, column “M4”)
- **fail** `estimates[E_EDU_CodePerf_Echo_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S50', 'panel': None, 'column': 'M2', 'row': 'Echo-chamber bias, marginal over lean', 'page': 161}
- **fail** `estimates[E_EDU_CodePerf_Echo_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S50', 'panel': None, 'column': 'M1', 'row': 'Echo-chamber bias', 'page': 161}
- **fail** `estimates[E_EDU_CodePerf_Echo_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S50', 'panel': None, 'column': 'M3', 'row': 'Echo-chamber bias, marginal over lean', 'page': 161}
- **fail** `estimates[E_EDU_CodePerf_Echo_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S50', 'panel': None, 'column': 'M4', 'row': 'Echo-chamber bias, marginal over lean', 'page': 161}
- **fail** `estimates[E_EDU_CodePerf_Echo_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S50', 'panel': None, 'column': 'M5', 'row': 'Echo-chamber bias, marginal over lean', 'page': 161}
- **fail** `estimates[E_EDU_ReplyTurns_Nov_All_M1]` source_cell_mismatch: effect 0.113 is not printed in the cited cell “−0.237” (Table S52, row “Novelty-biased”, column “M1”)
- **fail** `estimates[E_EDU_ReplyTurns_Nov_All_M2]` source_cell_mismatch: effect -0.102 is not printed in the cited cell “−0.281” (Table S52, row “Novelty-biased”, column “M2”)
- **fail** `estimates[E_EDU_ReplyTurns_Nov_All_M3]` source_cell_mismatch: effect 0.002 is not printed in the cited cell “−0.280” (Table S52, row “Novelty-biased”, column “M3”)
- **fail** `estimates[E_EDU_ReplyTurns_Nov_All_M4]` source_cell_mismatch: effect 0.101 is not printed in the cited cell “−0.311” (Table S52, row “Novelty-biased”, column “M4”)
- **fail** `estimates[E_EDU_ReplyTurns_Rel_All_M1]` source_cell_mismatch: effect 0.505 is not printed in the cited cell “0.610*” (Table S52, row “Reliability-biased”, column “M1”)
- **fail** `estimates[E_EDU_ReplyTurns_Rel_All_M2]` source_cell_mismatch: effect 1.108 is not printed in the cited cell “0.859**” (Table S52, row “Reliability-biased”, column “M2”)
- **fail** `estimates[E_EDU_ReplyTurns_Rel_All_M3]` source_cell_mismatch: effect 0.617 is not printed in the cited cell “0.623*” (Table S52, row “Reliability-biased”, column “M3”)
- **fail** `estimates[E_EDU_ReplyTurns_Rel_All_M4]` source_cell_mismatch: effect 0.555 is not printed in the cited cell “0.590†” (Table S52, row “Reliability-biased”, column “M4”)
- **fail** `estimates[E_EDU_PercHelp_Nov_Use_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'Use-conditioned', 'column': 'M1', 'row': 'Novelty-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Nov_Use_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'Use-conditioned', 'column': 'M2', 'row': 'Novelty-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Nov_Use_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'Use-conditioned', 'column': 'M3', 'row': 'Novelty-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Nov_Use_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'Use-conditioned', 'column': 'M4', 'row': 'Novelty-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Nov_Use_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'Use-conditioned', 'column': 'M5 (ordinal)', 'row': 'Novelty-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Rel_Use_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'Use-conditioned', 'column': 'M1', 'row': 'Reliability-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Rel_Use_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'Use-conditioned', 'column': 'M2', 'row': 'Reliability-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Rel_Use_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'Use-conditioned', 'column': 'M3', 'row': 'Reliability-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Rel_Use_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'Use-conditioned', 'column': 'M4', 'row': 'Reliability-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Rel_Use_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'Use-conditioned', 'column': 'M5 (ordinal)', 'row': 'Reliability-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Nov_All_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'All surveyed weeks', 'column': 'M1', 'row': 'Novelty-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Nov_All_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'All surveyed weeks', 'column': 'M2', 'row': 'Novelty-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Nov_All_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'All surveyed weeks', 'column': 'M3', 'row': 'Novelty-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Nov_All_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'All surveyed weeks', 'column': 'M4', 'row': 'Novelty-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Nov_All_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'All surveyed weeks', 'column': 'M5 (ordinal)', 'row': 'Novelty-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Rel_All_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'All surveyed weeks', 'column': 'M1', 'row': 'Reliability-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Rel_All_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'All surveyed weeks', 'column': 'M2', 'row': 'Reliability-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Rel_All_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'All surveyed weeks', 'column': 'M3', 'row': 'Reliability-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Rel_All_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'All surveyed weeks', 'column': 'M4', 'row': 'Reliability-biased', 'page': 169}
- **fail** `estimates[E_EDU_PercHelp_Rel_All_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S53', 'panel': 'All surveyed weeks', 'column': 'M5 (ordinal)', 'row': 'Reliability-biased', 'page': 169}
- **fail** `estimates[E_EDU_Verif_Rel_Main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S54', 'panel': None, 'column': 'Share of verification prompts', 'row': 'Reliability-biased', 'page': 170}
- **fail** `estimates[E_EDU_CodePerf_Neu_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S55', 'panel': 'Coding Performance', 'column': 'M1', 'row': 'Neutralized', 'page': 172}
- **fail** `estimates[E_EDU_CodePerf_Neu_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S55', 'panel': 'Coding Performance', 'column': 'M2', 'row': 'Neutralized', 'page': 172}
- **fail** `estimates[E_EDU_CodePerf_Neu_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S55', 'panel': 'Coding Performance', 'column': 'M3', 'row': 'Neutralized', 'page': 172}
- **fail** `estimates[E_EDU_CodePerf_Neu_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S55', 'panel': 'Coding Performance', 'column': 'M4', 'row': 'Neutralized', 'page': 172}
- **fail** `estimates[E_EDU_CodePerf_Neu_M5]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S55', 'panel': 'Coding Performance', 'column': 'M5', 'row': 'Neutralized', 'page': 172}
- **fail** `estimates[E_EDU_MemoPerf_Neu_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S55', 'panel': 'Memo Performance', 'column': 'M1', 'row': 'Neutralized', 'page': 172}
- **fail** `estimates[E_EDU_MemoPerf_Neu_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S55', 'panel': 'Memo Performance', 'column': 'M2', 'row': 'Neutralized', 'page': 172}
- **fail** `estimates[E_EDU_MemoPerf_Neu_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S55', 'panel': 'Memo Performance', 'column': 'M3', 'row': 'Neutralized', 'page': 172}
- **fail** `estimates[E_EDU_MemoPerf_Neu_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S55', 'panel': 'Memo Performance', 'column': 'M4', 'row': 'Neutralized', 'page': 172}
- **fail** `estimates[E_EDU_Innov_Neu_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S56', 'panel': None, 'column': 'M1', 'row': 'Neutralized − pooled biased', 'page': 173}
- **fail** `estimates[E_EDU_Innov_Neu_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S56', 'panel': None, 'column': 'M2', 'row': 'Neutralized − pooled biased', 'page': 173}
- **fail** `estimates[E_EDU_Innov_Neu_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S56', 'panel': None, 'column': 'M3', 'row': 'Neutralized − pooled biased', 'page': 173}
- **fail** `estimates[E_EDU_ReplyTurns_Neu_Use_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S57', 'panel': 'Use-conditioned', 'column': 'M1', 'row': 'Neutralized', 'page': 175}
- **fail** `estimates[E_EDU_ReplyTurns_Neu_Use_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S57', 'panel': 'Use-conditioned', 'column': 'M2', 'row': 'Neutralized', 'page': 175}
- **fail** `estimates[E_EDU_ReplyTurns_Neu_Use_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S57', 'panel': 'Use-conditioned', 'column': 'M3', 'row': 'Neutralized', 'page': 175}
- **fail** `estimates[E_EDU_ReplyTurns_Neu_Use_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S57', 'panel': 'Use-conditioned', 'column': 'M4', 'row': 'Neutralized', 'page': 175}
- **fail** `estimates[E_EDU_ReplyTurns_Neu_All_M1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S57', 'panel': 'All weeks', 'column': 'M1', 'row': 'Neutralized', 'page': 175}
- **fail** `estimates[E_EDU_ReplyTurns_Neu_All_M2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S57', 'panel': 'All weeks', 'column': 'M2', 'row': 'Neutralized', 'page': 175}
- **fail** `estimates[E_EDU_ReplyTurns_Neu_All_M3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S57', 'panel': 'All weeks', 'column': 'M3', 'row': 'Neutralized', 'page': 175}
- **fail** `estimates[E_EDU_ReplyTurns_Neu_All_M4]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table S57', 'panel': 'All weeks', 'column': 'M4', 'row': 'Neutralized', 'page': 175}
- **fail** `estimates[E_EDU_PercHelp_Neu_All_M1]` source_cell_mismatch: effect -0.144 is not printed in the cited cell “−0.686” (Table S58, row “Neutralized”, column “M1”)
- **fail** `estimates[E_EDU_PercHelp_Neu_All_M2]` source_cell_mismatch: effect 0.938 is not printed in the cited cell “0.376” (Table S58, row “Neutralized”, column “M2”)
- **fail** `estimates[E_EDU_PercHelp_Neu_All_M3]` source_cell_mismatch: effect 0.416 is not printed in the cited cell “−9.548*” (Table S58, row “Neutralized”, column “M3”)
- **fail** `estimates[E_EDU_PercHelp_Neu_All_M4]` source_cell_mismatch: effect -0.137 is not printed in the cited cell “−0.596” (Table S58, row “Neutralized”, column “M4”)
- **fail** `estimates[E_FC_Perf_ModRep_Mixed]` duplicate_source_cell: 2 estimates cite the same cell (Table S15, row 2, column 2): E_FC_Perf_ModRep_Mixed, E_FC_Perf_ModDem_Mixed
- **fail** `estimates[E_FC_Perf_ModRep_OLS]` duplicate_source_cell: 2 estimates cite the same cell (Table S15, row 2, column 1): E_FC_Perf_ModRep_OLS, E_FC_Perf_ModDem_OLS
- **fail** `estimates[E_FC_Perf_StrongRep_Mixed]` duplicate_source_cell: 2 estimates cite the same cell (Table S15, row 4, column 2): E_FC_Perf_StrongRep_Mixed, E_FC_Perf_StrongDem_Mixed
- **fail** `estimates[E_FC_Perf_StrongRep_OLS]` duplicate_source_cell: 2 estimates cite the same cell (Table S15, row 4, column 1): E_FC_Perf_StrongRep_OLS, E_FC_Perf_StrongDem_OLS
- **fail** `estimates[E_EDU_CodePerf_Nov_M1]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 3, column 1): E_EDU_CodePerf_Nov_M1, E_EDU_MemoPerf_Nov_M1
- **fail** `estimates[E_EDU_CodePerf_Nov_M2]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 3, column 2): E_EDU_CodePerf_Nov_M2, E_EDU_MemoPerf_Nov_M2
- **fail** `estimates[E_EDU_CodePerf_Nov_M3]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 3, column 3): E_EDU_CodePerf_Nov_M3, E_EDU_MemoPerf_Nov_M3
- **fail** `estimates[E_EDU_CodePerf_Nov_M4]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 3, column 4): E_EDU_CodePerf_Nov_M4, E_EDU_MemoPerf_Nov_M4
- **fail** `estimates[E_EDU_CodePerf_Rel_M1]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 5, column 1): E_EDU_CodePerf_Rel_M1, E_EDU_MemoPerf_Rel_M1
- **fail** `estimates[E_EDU_CodePerf_Rel_M2]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 5, column 2): E_EDU_CodePerf_Rel_M2, E_EDU_MemoPerf_Rel_M2
- **fail** `estimates[E_EDU_CodePerf_Rel_M3]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 5, column 3): E_EDU_CodePerf_Rel_M3, E_EDU_MemoPerf_Rel_M3
- **fail** `estimates[E_EDU_CodePerf_Rel_M4]` duplicate_source_cell: 2 estimates cite the same cell (Table S49, row 5, column 4): E_EDU_CodePerf_Rel_M4, E_EDU_MemoPerf_Rel_M4
- **fail** `estimates[E_EDU_ReplyTurns_Nov_Use_M1]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 3, column 1): E_EDU_ReplyTurns_Nov_Use_M1, E_EDU_ReplyTurns_Nov_All_M1
- **fail** `estimates[E_EDU_ReplyTurns_Nov_Use_M2]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 3, column 2): E_EDU_ReplyTurns_Nov_Use_M2, E_EDU_ReplyTurns_Nov_All_M2
- **fail** `estimates[E_EDU_ReplyTurns_Nov_Use_M3]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 3, column 3): E_EDU_ReplyTurns_Nov_Use_M3, E_EDU_ReplyTurns_Nov_All_M3
- **fail** `estimates[E_EDU_ReplyTurns_Nov_Use_M4]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 3, column 4): E_EDU_ReplyTurns_Nov_Use_M4, E_EDU_ReplyTurns_Nov_All_M4
- **fail** `estimates[E_EDU_ReplyTurns_Rel_Use_M1]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 5, column 1): E_EDU_ReplyTurns_Rel_Use_M1, E_EDU_ReplyTurns_Rel_All_M1
- **fail** `estimates[E_EDU_ReplyTurns_Rel_Use_M2]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 5, column 2): E_EDU_ReplyTurns_Rel_Use_M2, E_EDU_ReplyTurns_Rel_All_M2
- **fail** `estimates[E_EDU_ReplyTurns_Rel_Use_M3]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 5, column 3): E_EDU_ReplyTurns_Rel_Use_M3, E_EDU_ReplyTurns_Rel_All_M3
- **fail** `estimates[E_EDU_ReplyTurns_Rel_Use_M4]` duplicate_source_cell: 2 estimates cite the same cell (Table S52, row 5, column 4): E_EDU_ReplyTurns_Rel_Use_M4, E_EDU_ReplyTurns_Rel_All_M4
- **fail** `estimates[E_EDU_PercHelp_Neu_Use_M1]` duplicate_source_cell: 2 estimates cite the same cell (Table S58, row 5, column 1): E_EDU_PercHelp_Neu_Use_M1, E_EDU_PercHelp_Neu_All_M1
- **fail** `estimates[E_EDU_PercHelp_Neu_Use_M2]` duplicate_source_cell: 2 estimates cite the same cell (Table S58, row 5, column 2): E_EDU_PercHelp_Neu_Use_M2, E_EDU_PercHelp_Neu_All_M2
- **fail** `estimates[E_EDU_PercHelp_Neu_Use_M3]` duplicate_source_cell: 2 estimates cite the same cell (Table S58, row 5, column 3): E_EDU_PercHelp_Neu_Use_M3, E_EDU_PercHelp_Neu_All_M3
- **fail** `estimates[E_EDU_PercHelp_Neu_Use_M4]` duplicate_source_cell: 2 estimates cite the same cell (Table S58, row 5, column 4): E_EDU_PercHelp_Neu_Use_M4, E_EDU_PercHelp_Neu_All_M4
- **fail** `estimates[E_FC_Perf_ModDem_Mixed]` se_differs_from_table: se 0.015 but the table prints “(0.016)”
- **fail** `estimates[E_FC_Perf_StrongDem_Mixed]` se_differs_from_table: se 0.016 but the table prints “(0.017)”
- **fail** `estimates[E_FC_Perf_StrongDem_OLS]` se_differs_from_table: se 0.015 but the table prints “(0.017)”
- **fail** `estimates[E_EDU_MemoPerf_Nov_M1]` se_differs_from_table: se 0.141 but the table prints “(0.270)”
- **fail** `estimates[E_EDU_MemoPerf_Nov_M2]` se_differs_from_table: se 0.14 but the table prints “(0.242)”
- **fail** `estimates[E_EDU_MemoPerf_Nov_M3]` se_differs_from_table: se 0.137 but the table prints “(0.271)”
- **fail** `estimates[E_EDU_MemoPerf_Nov_M4]` se_differs_from_table: se 0.135 but the table prints “(0.267)”
- **fail** `estimates[E_EDU_MemoPerf_Rel_M1]` se_differs_from_table: se 0.131 but the table prints “(0.272)”
- **fail** `estimates[E_EDU_MemoPerf_Rel_M2]` se_differs_from_table: se 0.139 but the table prints “(0.186)”
- **fail** `estimates[E_EDU_MemoPerf_Rel_M3]` se_differs_from_table: se 0.126 but the table prints “(0.222)”
- **fail** `estimates[E_EDU_MemoPerf_Rel_M4]` se_differs_from_table: se 0.158 but the table prints “(0.258)”
- **fail** `estimates[E_EDU_ReplyTurns_Nov_All_M1]` se_differs_from_table: se 0.277 but the table prints “(0.564)”
- **fail** `estimates[E_EDU_ReplyTurns_Nov_All_M2]` se_differs_from_table: se 0.418 but the table prints “(0.558)”
- **fail** `estimates[E_EDU_ReplyTurns_Nov_All_M3]` se_differs_from_table: se 0.293 but the table prints “(0.538)”
- **fail** `estimates[E_EDU_ReplyTurns_Nov_All_M4]` se_differs_from_table: se 0.256 but the table prints “(0.589)”
- **fail** `estimates[E_EDU_ReplyTurns_Rel_All_M1]` se_differs_from_table: se 0.23 but the table prints “(0.291)”
- **fail** `estimates[E_EDU_ReplyTurns_Rel_All_M2]` se_differs_from_table: se 0.373 but the table prints “(0.323)”
- **fail** `estimates[E_EDU_ReplyTurns_Rel_All_M3]` se_differs_from_table: se 0.26 but the table prints “(0.278)”
- **fail** `estimates[E_EDU_ReplyTurns_Rel_All_M4]` se_differs_from_table: se 0.309 but the table prints “(0.338)”
- **fail** `estimates[E_EDU_PercHelp_Neu_All_M1]` se_differs_from_table: se 0.489 but the table prints “(0.831)”
- **fail** `estimates[E_EDU_PercHelp_Neu_All_M2]` se_differs_from_table: se 0.556 but the table prints “(0.280)”
- **fail** `estimates[E_EDU_PercHelp_Neu_All_M3]` se_differs_from_table: se 0.853 but the table prints “(4.535)”
- **fail** `estimates[E_EDU_PercHelp_Neu_All_M4]` se_differs_from_table: se 0.496 but the table prints “(0.841)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 1455 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1455 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 1455 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1455 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1443 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 1443 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1443 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.016 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 1443 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 2305 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.162 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 1777 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.177 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 2040 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.293 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 2029 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.262 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 2441 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.142 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 2313 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.148 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 2433 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 2.014 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 2427 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 2.035 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 2433 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 2427 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 2433 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 2.064 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 2427 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 2.085 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 2433 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 2427 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 2435 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 2442 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 44 of 44; outcomes 30 of 30
- estimands: 142 in both runs, 0 only here, 0 only in r2
- estimates: 566 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 12/12, arms 287/352
- design cells over 0 runs and the primary: 310 agree, 68 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'within_person' by 2 of 3 readings; also across_person (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].arms[0].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[1].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[2].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[3].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[4].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[5].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[6].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[7].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[8].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[9].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[10].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[11].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[12].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[13].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[14].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[15].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[0].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[1].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[2].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[2].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[3].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[3].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[4].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[4].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[5].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[5].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[6].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[6].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[7].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[7].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[8].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[8].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[9].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[9].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[10].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[10].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[11].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[11].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[12].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[12].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[13].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[13].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[14].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[14].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[15].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[15].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[16].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[16].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[17].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[17].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[18].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[18].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[19].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[19].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[20].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[20].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[2].arms[0].is_agentic`: True by 2 of 3 readings; also False (1)
- `tasks[2].arms[1].is_agentic`: True by 2 of 3 readings; also False (1)
- `tasks[2].arms[2].is_agentic`: True by 2 of 3 readings; also False (1)
- `tasks[2].arms[3].is_agentic`: True by 2 of 3 readings; also False (1)
- `tasks[2].arms[4].is_agentic`: True by 2 of 3 readings; also False (1)
- `tasks[2].arms[5].is_agentic`: True by 2 of 3 readings; also False (1)
- `tasks[2].arms[6].is_agentic`: True by 2 of 3 readings; also False (1)
