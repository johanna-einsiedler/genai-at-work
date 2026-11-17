# Split extraction, a trial — If ChatGPT can do it, where is my creativity? generative AI boosts performance but diminishes experience in creative writing (baeee8aad587)

Four passes run 2026-11-17 23:44 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 130,970 input and 86,887 output tokens, about $1.30. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Creative writing task and surveys | Participants described uses for a hypothetical printer from 2097 within a 10-minute limit. The task was flanked by pre-task and post-task surveys measuring their perceptions of creative writing and generative AI. | Current students studying at a university in the United Kingdom | p. 5 ✓ “The creative writing task involved describing uses for a hypothetical "printer that can print anything in 2097" within a 10-min time limit by writing a short piece (approx. 100 words), "to best demonstrate their creativity and writing quality".” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control condition | Participants were forbidden from using ChatGPT for the task. | Current students studying at a university in the United Kingdom |  |  | p. 5 ✓ “the control condition (these participants were forbidden from using ChatGPT for the task)” |
| T1 | T1 |  |  | AI condition | Participants were explicitly asked to make sure they used ChatGPT for the task. | Current students studying at a university in the United Kingdom |  |  | p. 5 ✓ “the experimental condition or ‘AI group’ (these participants were explicitly asked to make sure they used ChatGPT for the task).” |
| C2 | T1 | yes | no_ai_concurrent | Human-only dyad | Participants who did not use ChatGPT or any other digital tools for the task. | Current students studying at a university in the United Kingdom |  |  | p. 6 ✓ “Human-only (participants who did not use ChatGPT or any other digital tools for the task)” |
| T2 | T1 |  |  | AI-only dyad | Participants who entirely relied on ChatGPT to complete the task. | Current students studying at a university in the United Kingdom |  |  | p. 6 ✓ “AI-only (participants who entirely relied on ChatGPT to complete the task)” |
| T3 | T1 |  |  | AI-led dyad | Participants who primarily relied on ChatGPT to complete the task. | Current students studying at a university in the United Kingdom |  |  | p. 6 ✓ “AI-led (participants who primarily relied on ChatGPT to complete the task)” |
| T4 | T1 |  |  | Human-AI-dyadic | Participants who interacted actively with ChatGPT during the task. | Current students studying at a university in the United Kingdom |  |  | p. 7 ✗ “Human-AI-dyadic (participants who interacted actively with ChatGPT during the task).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Frequency of creativity | number of different uses | up | performance | output_count | productivity_time | output | Total number of different uses of the printer, automatically counted using large language models | p. 5 ✓ “Fluency (quantity of ideas) indicated by the total number of different uses of the printer” |
| O2 | Flexibility of creativity | number of unique conceptual domains | up | performance | other | productivity_quality | output | Total number of unique conceptual domains represented by the generated uses, automatically counted using large language models | p. 5 ✓ “Flexibility (variety/quality of ideas) indicated by the total number of unique conceptual domains represented by these uses.” |
| O3 | Inaccuracy of writing | number of grammar mistakes | down | performance | error_count | productivity_quality | output | Assessed using Grammarly by counting the number of detected grammar mistakes | p. 5 ✓ “We evaluated the inaccuracy by counting the number of grammar mistakes (including spelling, grammar, and punctuation)” |
| O4 | Unclarity of writing | number of clarity suggestions | down | performance | error_count | productivity_quality | output | Assessed using Grammarly by counting the number of suggestions for word choice, sentence structure, and tone adjustments | p. 5 ✓ “unclarity (the number of suggestions for word choice, sentence structure, tone adjustments) detected by Grammarly.” |
| O5 | Writing time | time spent | down | performance | duration | productivity_time | worker | Time spent by the participant to complete the writing task | p. 5 ✓ “using frequency, flexibility, inaccuracy, unclarity, and writing time, as the dependent variable.” |
| O6 | Change in perceived value of creative writing | points on a 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Difference in participant ratings before and after the task on a 5-point Likert scale | p. 7 ✓ “the perceived enjoyment and value of creativity and writing also declined significantly in the AI condition.” |
| O7 | Change in enjoyment of creative writing | points on a 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Difference in participant ratings before and after the task on a 5-point Likert scale | p. 7 ✓ “the perceived enjoyment and value of creativity and writing also declined significantly in the AI condition.” |
| O8 | Change in intellectual difficulty of creative writing | points on a 5-point Likert scale | down | subjective |  | secondary_outcome | worker | Difference in participant ratings before and after the task on a 5-point Likert scale | p. 7 ✓ “both the required effort and perceived difficulty for creative writing decreased significantly after using ChatGPT” |
| O9 | Change in effort required for creative writing | points on a 5-point Likert scale | down | subjective |  | secondary_outcome | worker | Difference in participant ratings before and after the task on a 5-point Likert scale | p. 7 ✓ “both the required effort and perceived difficulty for creative writing decreased significantly after using ChatGPT” |
| O10 | Change in trust in AI for creative writing | points on a 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Difference in participant ratings before and after the task on a 5-point Likert scale | p. 8 ✓ “participants who used ChatGPT during the task displayed increased trust and moral acceptance of AI afterward.” |
| O11 | Change in moral acceptance of AI for creative writing | points on a 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Difference in participant ratings before and after the task on a 5-point Likert scale | p. 8 ✓ “participants who used ChatGPT during the task displayed increased trust and moral acceptance of AI afterward.” |
| O12 | Increase in moral acceptance with transparency | points on a 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Difference between moral acceptance ratings with and without transparency | p. 8 ✓ “The increase in moral acceptance (with vs. without transparency) was significantly larger in the control condition” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Frequency of creativity, for Full sample | p. 5 ✓ “Significant performance differences between the AI and control conditions were observed in most of the participant groups, and also when analysed independently of the P. Mei et al. Computers” |
| E2 | T1 | T1 vs C | O1 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Frequency of creativity, for Group 1 (Non-Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E3 | T1 | T1 vs C | O1 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Frequency of creativity, for Group 2 (Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E4 | T1 | T1 vs C | O1 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Frequency of creativity, for Group 3 (Non-Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E5 | T1 | T1 vs C | O1 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Frequency of creativity, for Group 4 (Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E6 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Flexibility of creativity, for Full sample | p. 5 ✓ “Significant performance differences between the AI and control conditions were observed in most of the participant groups, and also when analysed independently of the P. Mei et al. Computers” |
| E7 | T1 | T1 vs C | O2 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Flexibility of creativity, for Group 1 (Non-Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E8 | T1 | T1 vs C | O2 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Flexibility of creativity, for Group 2 (Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E9 | T1 | T1 vs C | O2 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Flexibility of creativity, for Group 3 (Non-Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E10 | T1 | T1 vs C | O2 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Flexibility of creativity, for Group 4 (Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E11 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Inaccuracy of writing, for Full sample | p. 5 ✓ “Significant performance differences between the AI and control conditions were observed in most of the participant groups, and also when analysed independently of the P. Mei et al. Computers” |
| E12 | T1 | T1 vs C | O3 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Inaccuracy of writing, for Group 1 (Non-Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E13 | T1 | T1 vs C | O3 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Inaccuracy of writing, for Group 2 (Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E14 | T1 | T1 vs C | O3 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Inaccuracy of writing, for Group 3 (Non-Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E15 | T1 | T1 vs C | O3 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Inaccuracy of writing, for Group 4 (Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E16 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Unclarity of writing, for Full sample | p. 5 ✓ “Significant performance differences between the AI and control conditions were observed in most of the participant groups, and also when analysed independently of the P. Mei et al. Computers” |
| E17 | T1 | T1 vs C | O4 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Unclarity of writing, for Group 1 (Non-Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E18 | T1 | T1 vs C | O4 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Unclarity of writing, for Group 2 (Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E19 | T1 | T1 vs C | O4 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Unclarity of writing, for Group 3 (Non-Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E20 | T1 | T1 vs C | O4 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Unclarity of writing, for Group 4 (Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E21 | T1 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Writing time, for Full sample | p. 5 ✓ “Significant performance differences between the AI and control conditions were observed in most of the participant groups, and also when analysed independently of the P. Mei et al. Computers” |
| E22 | T1 | T1 vs C | O5 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Writing time, for Group 1 (Non-Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E23 | T1 | T1 vs C | O5 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Writing time, for Group 2 (Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E24 | T1 | T1 vs C | O5 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Writing time, for Group 3 (Non-Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E25 | T1 | T1 vs C | O5 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on Writing time, for Group 4 (Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time” |
| E26 | T1 | T1 vs C | O1 | Age |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Frequency of creativity, for Age | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E27 | T1 | T1 vs C | O2 | Age |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Flexibility of creativity, for Age | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E28 | T1 | T1 vs C | O3 | Age |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Inaccuracy of writing, for Age | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E29 | T1 | T1 vs C | O4 | Age |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Unclarity of writing, for Age | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E30 | T1 | T1 vs C | O5 | Age |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Writing time, for Age | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E31 | T1 | T1 vs C | O1 | Gender |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Frequency of creativity, for Gender | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E32 | T1 | T1 vs C | O2 | Gender |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Flexibility of creativity, for Gender | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E33 | T1 | T1 vs C | O3 | Gender |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Inaccuracy of writing, for Gender | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E34 | T1 | T1 vs C | O4 | Gender |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Unclarity of writing, for Gender | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E35 | T1 | T1 vs C | O5 | Gender |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Writing time, for Gender | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E36 | T1 | T1 vs C | O1 | Ethnicity |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Frequency of creativity, for Ethnicity | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E37 | T1 | T1 vs C | O2 | Ethnicity |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Flexibility of creativity, for Ethnicity | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E38 | T1 | T1 vs C | O3 | Ethnicity |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Inaccuracy of writing, for Ethnicity | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E39 | T1 | T1 vs C | O4 | Ethnicity |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Unclarity of writing, for Ethnicity | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E40 | T1 | T1 vs C | O5 | Ethnicity |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Writing time, for Ethnicity | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E41 | T1 | T1 vs C | O1 | Socioeconomic status |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Frequency of creativity, for Socioeconomic status | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E42 | T1 | T1 vs C | O2 | Socioeconomic status |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Flexibility of creativity, for Socioeconomic status | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E43 | T1 | T1 vs C | O3 | Socioeconomic status |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Inaccuracy of writing, for Socioeconomic status | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E44 | T1 | T1 vs C | O4 | Socioeconomic status |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Unclarity of writing, for Socioeconomic status | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E45 | T1 | T1 vs C | O5 | Socioeconomic status |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Writing time, for Socioeconomic status | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E46 | T1 | T1 vs C | O1 | Degree |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Frequency of creativity, for Degree | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E47 | T1 | T1 vs C | O2 | Degree |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Flexibility of creativity, for Degree | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E48 | T1 | T1 vs C | O3 | Degree |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Inaccuracy of writing, for Degree | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E49 | T1 | T1 vs C | O4 | Degree |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Unclarity of writing, for Degree | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E50 | T1 | T1 vs C | O5 | Degree |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Writing time, for Degree | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E51 | T1 | T1 vs C | O1 | Subject |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Frequency of creativity, for Subject | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E52 | T1 | T1 vs C | O2 | Subject |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Flexibility of creativity, for Subject | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E53 | T1 | T1 vs C | O3 | Subject |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Inaccuracy of writing, for Subject | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E54 | T1 | T1 vs C | O4 | Subject |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Unclarity of writing, for Subject | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E55 | T1 | T1 vs C | O5 | Subject |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C on Writing time, for Subject | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions. As shown in Fig. 3” |
| E56 | T1 | T2 vs C2 | O1 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T2 versus C_HAI on Frequency of creativity, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E57 | T1 | T3 vs C2 | O1 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T3 versus C_HAI on Frequency of creativity, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E58 | T1 | T4 vs C2 | O1 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T4 versus C_HAI on Frequency of creativity, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E59 | T1 | T2 vs C2 | O2 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T2 versus C_HAI on Flexibility of creativity, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E60 | T1 | T3 vs C2 | O2 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T3 versus C_HAI on Flexibility of creativity, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E61 | T1 | T4 vs C2 | O2 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T4 versus C_HAI on Flexibility of creativity, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E62 | T1 | T2 vs C2 | O3 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T2 versus C_HAI on Inaccuracy of writing, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E63 | T1 | T3 vs C2 | O3 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T3 versus C_HAI on Inaccuracy of writing, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E64 | T1 | T4 vs C2 | O3 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T4 versus C_HAI on Inaccuracy of writing, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E65 | T1 | T2 vs C2 | O4 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T2 versus C_HAI on Unclarity of writing, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E66 | T1 | T3 vs C2 | O4 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T3 versus C_HAI on Unclarity of writing, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E67 | T1 | T4 vs C2 | O4 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T4 versus C_HAI on Unclarity of writing, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E68 | T1 | T2 vs C2 | O5 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T2 versus C_HAI on Writing time, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E69 | T1 | T3 vs C2 | O5 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T3 versus C_HAI on Writing time, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E70 | T1 | T4 vs C2 | O5 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T4 versus C_HAI on Writing time, for Full sample | p. 7 ✓ “As shown in Fig. 4, we found that participants demonstrated the lowest levels of creativity, writing quality, and time efficiency in the Human-only dyad condition compared to the other conditions” |
| E71 | T1 | T1 vs C | O1 | Task Treatment group (Group-level) |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C on Frequency of creativity, for Task Treatment group (Group-level) | p. 7 ✓ “Fig. 5 suggests that groups using ChatGPT generally demonstrate higher creativity in terms of flexibility across various conditions, while results for frequency are more varied” |
| E72 | T1 | T1 vs C | O2 | Task Treatment group (Group-level) |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C on Flexibility of creativity, for Task Treatment group (Group-level) | p. 7 ✓ “Fig. 5 suggests that groups using ChatGPT generally demonstrate higher creativity in terms of flexibility across various conditions, while results for frequency are more varied” |
| E73 | T1 | T1 vs C | O1 | Combinations of English proficiency and prior experience (Group-level) |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C on Frequency of creativity, for Combinations of English proficiency and prior experience (Group-level) | p. 7 ✓ “Fig. 5 suggests that groups using ChatGPT generally demonstrate higher creativity in terms of flexibility across various conditions, while results for frequency are more varied” |
| E74 | T1 | T1 vs C | O2 | Combinations of English proficiency and prior experience (Group-level) |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C on Flexibility of creativity, for Combinations of English proficiency and prior experience (Group-level) | p. 7 ✓ “Fig. 5 suggests that groups using ChatGPT generally demonstrate higher creativity in terms of flexibility across various conditions, while results for frequency are more varied” |
| E75 | T1 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Change in perceived value of creative writing, for Full sample | p. 5 ✓ “The same analysis was repeated for all four groups, as well as across groups.” |
| E76 | T1 | T1 vs C | O6 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in perceived value of creative writing, for Group 1 (Non-Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E77 | T1 | T1 vs C | O6 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in perceived value of creative writing, for Group 2 (Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E78 | T1 | T1 vs C | O6 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in perceived value of creative writing, for Group 3 (Non-Native, Experienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E79 | T1 | T1 vs C | O6 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in perceived value of creative writing, for Group 4 (Native, Experienced) | p. 7 ✓ “However, the above perception changes were not found in Group 4 (Native, Experienced).” |
| E80 | T1 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Change in enjoyment of creative writing, for Full sample | p. 5 ✓ “The same analysis was repeated for all four groups, as well as across groups.” |
| E81 | T1 | T1 vs C | O7 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in enjoyment of creative writing, for Group 1 (Non-Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E82 | T1 | T1 vs C | O7 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in enjoyment of creative writing, for Group 2 (Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E83 | T1 | T1 vs C | O7 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in enjoyment of creative writing, for Group 3 (Non-Native, Experienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E84 | T1 | T1 vs C | O7 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in enjoyment of creative writing, for Group 4 (Native, Experienced) | p. 7 ✓ “However, the above perception changes were not found in Group 4 (Native, Experienced).” |
| E85 | T1 | T1 vs C | O8 | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Change in intellectual difficulty of creative writing, for Full sample | p. 5 ✓ “The same analysis was repeated for all four groups, as well as across groups.” |
| E86 | T1 | T1 vs C | O8 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in intellectual difficulty of creative writing, for Group 1 (Non-Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E87 | T1 | T1 vs C | O8 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in intellectual difficulty of creative writing, for Group 2 (Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E88 | T1 | T1 vs C | O8 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in intellectual difficulty of creative writing, for Group 3 (Non-Native, Experienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E89 | T1 | T1 vs C | O8 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in intellectual difficulty of creative writing, for Group 4 (Native, Experienced) | p. 7 ✓ “However, the above perception changes were not found in Group 4 (Native, Experienced).” |
| E90 | T1 | T1 vs C | O9 | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Change in effort required for creative writing, for Full sample | p. 5 ✓ “The same analysis was repeated for all four groups, as well as across groups.” |
| E91 | T1 | T1 vs C | O9 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in effort required for creative writing, for Group 1 (Non-Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E92 | T1 | T1 vs C | O9 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in effort required for creative writing, for Group 2 (Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E93 | T1 | T1 vs C | O9 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in effort required for creative writing, for Group 3 (Non-Native, Experienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E94 | T1 | T1 vs C | O9 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in effort required for creative writing, for Group 4 (Native, Experienced) | p. 7 ✓ “However, the above perception changes were not found in Group 4 (Native, Experienced).” |
| E95 | T1 | T1 vs C | O10 | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Change in trust in AI for creative writing, for Full sample | p. 5 ✓ “The same analysis was repeated for all four groups, as well as across groups.” |
| E96 | T1 | T1 vs C | O10 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in trust in AI for creative writing, for Group 1 (Non-Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E97 | T1 | T1 vs C | O10 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in trust in AI for creative writing, for Group 2 (Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E98 | T1 | T1 vs C | O10 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in trust in AI for creative writing, for Group 3 (Non-Native, Experienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E99 | T1 | T1 vs C | O10 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in trust in AI for creative writing, for Group 4 (Native, Experienced) | p. 7 ✓ “However, the above perception changes were not found in Group 4 (Native, Experienced).” |
| E100 | T1 | T1 vs C | O11 | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Change in moral acceptance of AI for creative writing, for Full sample | p. 5 ✓ “The same analysis was repeated for all four groups, as well as across groups.” |
| E101 | T1 | T1 vs C | O11 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in moral acceptance of AI for creative writing, for Group 1 (Non-Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E102 | T1 | T1 vs C | O11 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in moral acceptance of AI for creative writing, for Group 2 (Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E103 | T1 | T1 vs C | O11 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in moral acceptance of AI for creative writing, for Group 3 (Non-Native, Experienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E104 | T1 | T1 vs C | O11 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Change in moral acceptance of AI for creative writing, for Group 4 (Native, Experienced) | p. 7 ✓ “However, the above perception changes were not found in Group 4 (Native, Experienced).” |
| E105 | T1 | T1 vs C | O12 | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Increase in moral acceptance with transparency, for Full sample | p. 8 ✓ “The increase in moral acceptance (with vs. without transparency) was significantly larger in the control condition (M = 1.83, SE = 0.12) compared to the AI condition” |

## b. The exhibits as printed

### Figure 1 (p. 4) — Fig. 1. Study design overview.

Shows the study design involving four subgroups based on English proficiency and ChatGPT experience, randomly assigned to AI and Control conditions.

### Figure 2 (p. 6) — Fig. 2. P erformance compared across 4 subgroups.

Displays performance outcomes (creativity frequency/flexibility, writing inaccuracy/unclarity, writing time) comparing AI vs Control across 4 groups.

### Figure 3 (p. 7) — Fig. 3. P erformance compared across demographics.

Displays performance outcomes comparing AI vs Control conditions across multiple demographic subgroups.

### Figure 4 (p. 8) — Fig. 4. P erformance compared across Human-AI Dyad (HAI).

Displays performance outcomes across four specific types of human-AI interaction dyads.

### Figure 5 (p. 9) — Fig. 5. Performance compared at group-level for creativity.

Displays group-level flexibility and frequency scores of creativity under AI and Control conditions.

### Figure 6 (p. 10) — Fig. 6. Perception (changes before and after task ) compared across 4 subgroups.

Displays changes in perceived trust, moral acceptance, effort, difficulty, enjoyment, and value of creativity across four subgroups.

### Numbers stated in the text

- p. 4 ✓ “A total of 266 participants completed the study, all current students studying at a university in the United Kingdom.” — Initial total sample size
- p. 4 ✓ “Forty-three people who failed the attention check were excluded from further analysis, leaving a final sample of 225.” — Exclusions and final sample size
- p. 4 ✓ “The sample had an average age of 29.07 years (SD = 8.59 years), with 51 % male participants, 48 % female and 1 % identifying as other genders.” — Age and gender demographics of sample
- p. 4 ✓ “The ethnic composition included 46 % White, 29 % Black, 18 % Asian, and 8 % from mixed or other racial backgrounds.” — Ethnic composition of sample
- p. 4 ✓ “Participants self-rated their socio-economic status on a 10-point scale, where 1 represents "worst off" and 10 represents "best off", with a mean rating of 5.74 (SD = 1.53).” — Socio-economic status of sample
- p. 4 ✓ “Regarding education levels, 60 % of participants were undergraduates, while 31 % were postgraduates (including 13 PhD students), and 4 % were studying other degrees.” — Educational levels of sample
- p. 4 ✓ “Their academic interests spanned a wide range of disciplines: 48 % were studying Social Sciences (e.g., Psychology, History, Economics), 26 % were in Natural Sciences (e.g., Biology, Physics, Chemistry), 18 % were in Formal Sciences (e.g., Mathematics, Computer Science), and 19 % were studying Applied Sciences and professional degrees (e.g., Medicine, Engineering, Law, Architecture).” — Academic disciplines of sample
- p. 4 ✓ “An additional, 4 % of participants were studying other subjects.” — Other academic disciplines of sample
- p. 4 ✓ “● Group 1 (Non-Native, Inexperienced): Non-native English speakers with no prior use of ChatGPT, n = 58 (26 %);” — Size of Group 1 arm
- p. 4 ✓ “● Group 2 (Native, Inexperienced): Native English speakers with no prior experience with ChatGPT, n = 60 (27 %);” — Size of Group 2 arm
- p. 4 ✓ “● Group 3 (Non-Native, Experienced): Non-native English speakers with prior experience using ChatGPT, n = 54 (24 %);” — Size of Group 3 arm
- p. 4 ✓ “● Group 4 (Native, Experienced): Native English speakers with prior experience using ChatGPT, n = 53 (24 %).” — Size of Group 4 arm
- p. 4 ✓ “Among the 107 participants (47 % of the total sample) with prior experience with ChatGPT: 50 % used it occasionally, 48 % used it regularly, and 2 % work in a relevant field and have explored many of its advanced capabilities.” — Frequency of ChatGPT usage among experienced participants
- p. 5 ✓ “These perceptions were measured using a 5-point Likert scale (1 ‘not at all ’ - 5 ‘very much ’ ).” — Scale used for measuring perceptions
- p. 5 ✓ “The creative writing task involved describing uses for a hypothetical " printer that can print anything in 2097 ″ within a 10-min time limit by writing a short piece (approx. 100 words), "to best demonstrate their creativity and writing quality".” — Details and constraints of the creative writing task
- p. 5 ✓ “More specifically, we selected a random sample of 40 responses (5 from each group and condition) to be annotated by three human raters from the research team.” — Sample size used for manual human rating validation
- p. 5 ✓ “The average ICC score among the human raters was 0.81 for both frequency and flexibility, indicating good agreement.” — Inter-rater agreement for human annotators
- p. 5 ✓ “Furthermore, when comparing the average ratings from the human raters with those from GPT-4o, we observed ICC scores of 0.93 for frequency and 0.83 for flexibility, demonstrating strong alignment between human and LLM assessments.” — Agreement scores between human raters and LLM
- p. 6 ✓ “Namely, in Group 2 (Native, Inexperienced), no significant differences were observed for frequency ( b = 0.91, SE = 2.30, p = .69) or clarity ( b = 1.30, SE = 1.90, p = .51), and in Group 3 (Non-Native, Experienced) ( b =   2.30, SE = 1.50, p = .14), clarity differences were also non-significant.” — Statistical effects on frequency and clarity in Groups 2 and 3
- p. 6 ✓ “The self-reported tool usage for the task reveals that a significant majority (90 %) in the control condition did not use any digital tools during the task.” — Percentage of control condition users not using digital tools
- p. 6 ✓ “However, participants in the AI condition reported varied interactions with ChatGPT: 27 % relied entirely on ChatGPT to complete the task, 47 % made minor or major changes to the AI-generated output, and 21 % used their own prompts or engaged in a feedback loop with ChatGPT.” — Breakdown of interaction types among AI condition users
- p. 6 ✓ “Additionally, 5 % of the usage was unclassified.” — Percentage of unclassified ChatGPT usage
- p. 7 ✓ “The most pronounced difference is observed in the Task Treatment group ( Grp 9 in Fig. 5 ), where people using ChatGPT outperform the Control group in both Flexibility (635 vs. 552) and Frequency (442 vs. 313).” — Group-level performance differences for Flexibility and Frequency
- p. 7 ✓ “In terms of frequency, participants in the AI conditions outperformed those in the control condition in most cases, with exceptions in two groups: Non-Native and Inexperienced (Grp 1 in Fig. 5 : 140 vs. 193) and Inexperienced ( Grp 7 in Fig. 5 : 312 vs. 344).” — Group-level frequency performance exceptions
- p. 8 ✓ “experience reported similar levels of perceived value ( b =   0.06, SE = 0.18, p = .73), enjoyment ( b =   0.12, SE = 0.25, p = .62), difficulty ( b = 0.05, SE = 0.21, p = .81), and effort ( b =   0.16, SE = 0.21, p = .45) both before and after completing the task.” — Effect sizes for changes in perceived value, enjoyment, difficulty, and effort for Native Experienced group
- p. 8 ✓ “Specifically, in Group 2 (Native, Inexperienced), the changes in perceived value ( b = 0.31, SE = 0.24, p = .20) and enjoyment ( b = 0.44, SE = 0.22, p = .06) were not statistically significant.” — Effect sizes for perceived value and enjoyment changes in Group 2
- p. 8 ✓ “Similarly, Group 3 (Non-native, Experienced) showed no significant change in enjoyment ( b =   0.10, SE = 0.21, p = .66).” — Effect size for enjoyment change in Group 3
- p. 8 ✓ “Specifically, the mean difference (before and after the task) in moral acceptance in the control group decreased by   0.73 ( SE = 0.11), and the mean difference in trust decreased by   0.80 ( SE = 0.11).” — Mean decrease in moral acceptance and trust in the control group
- p. 8 ✓ “The AI group showed a mean increase of 0.76 ( SE = 0.09) in trust and 0.63 ( SE = 0.12) in moral acceptance.” — Mean increase in trust and moral acceptance in the AI group
- p. 8 ✓ “Participants ’ moral acceptance changed significantly in conditions if people were transparent about their use of generative AI tools , difference =   1.44, t (221) =   16.70, p < .001, Cohen ’ s d =   1.12.” — Effect of transparency on moral acceptance
- p. 8 ✓ “The mean moral acceptance with transparency ( M = 3.75, SE = 0.07) was significantly higher than without ( M = 2.31, SE = 0.07), t (221) = 16.51, p < .001, 95 % CI [1.27, 1.61].” — Statistical comparison of moral acceptance with and without transparency
- p. 8 ✓ “The increase in moral acceptance (with vs. without transparency) was significantly larger in the control condition ( M = 1.83, SE = 0.12) compared to the AI condition ( M = 1.05, SE = 0.11), t (220) = 4.72, p < .001, 95 % CI [0.36, 0.90].” — Comparison of increase in moral acceptance between control and AI conditions
- p. 11 ✓ “In this study, we conducted agreement checks among three human raters on a random subset (approx. 20 %) of the entire dataset, and found evidence of high interrater reliability.” — Percentage of dataset evaluated for interrater reliability validation

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on Frequency of creativity, for Full sample

*No estimate mapped.*

### E2 — In T1, T1 versus C on Frequency of creativity, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E3 — In T1, T1 versus C on Frequency of creativity, for Group 2 (Native, Inexperienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | text | Group 2 (Native, Inexperienced) |  |  |  |  |  |  |  | 0.91 | 0.91 | regression_coefficient |  | 2.3 |  | 0.69 |  |  |  | p. 6 ✓ “Namely, in Group 2 (Native, Inexperienced), no significant differences were observed for frequency ( b = 0.91, SE = 2.30, p = .69)” |  |

*Why est_1 is the main estimate:* The only estimate reported for this estimand.

### E4 — In T1, T1 versus C on Frequency of creativity, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E5 — In T1, T1 versus C on Frequency of creativity, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E6 — In T1, T1 versus C on Flexibility of creativity, for Full sample

*No estimate mapped.*

### E7 — In T1, T1 versus C on Flexibility of creativity, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E8 — In T1, T1 versus C on Flexibility of creativity, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E9 — In T1, T1 versus C on Flexibility of creativity, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E10 — In T1, T1 versus C on Flexibility of creativity, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E11 — In T1, T1 versus C on Inaccuracy of writing, for Full sample

*No estimate mapped.*

### E12 — In T1, T1 versus C on Inaccuracy of writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E13 — In T1, T1 versus C on Inaccuracy of writing, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E14 — In T1, T1 versus C on Inaccuracy of writing, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E15 — In T1, T1 versus C on Inaccuracy of writing, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E16 — In T1, T1 versus C on Unclarity of writing, for Full sample

*No estimate mapped.*

### E17 — In T1, T1 versus C on Unclarity of writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E18 — In T1, T1 versus C on Unclarity of writing, for Group 2 (Native, Inexperienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | text | Group 2 (Native, Inexperienced) |  |  |  |  |  |  |  | 1.30 | 1.3 | regression_coefficient |  | 1.9 |  | 0.51 |  |  |  | p. 6 ✓ “or clarity ( b = 1.30, SE = 1.90, p = .51)” |  |

*Why est_2 is the main estimate:* The only estimate reported for this estimand.

### E19 — In T1, T1 versus C on Unclarity of writing, for Group 3 (Non-Native, Experienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | text | Group 3 (Non-Native, Experienced) |  |  |  |  |  |  |  |   2.30 | 2.3 | regression_coefficient |  | 1.5 |  | 0.14 |  |  |  | p. 6 ✓ “and in Group 3 (Non-Native, Experienced) ( b =   2.30, SE = 1.50, p = .14), clarity differences were also non-significant.” |  |

*Why est_3 is the main estimate:* The only estimate reported for this estimand.

### E20 — In T1, T1 versus C on Unclarity of writing, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E21 — In T1, T1 versus C on Writing time, for Full sample

*No estimate mapped.*

### E22 — In T1, T1 versus C on Writing time, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E23 — In T1, T1 versus C on Writing time, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E24 — In T1, T1 versus C on Writing time, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E25 — In T1, T1 versus C on Writing time, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E26 — In T1, T1 versus C on Frequency of creativity, for Age

*No estimate mapped.*

### E27 — In T1, T1 versus C on Flexibility of creativity, for Age

*No estimate mapped.*

### E28 — In T1, T1 versus C on Inaccuracy of writing, for Age

*No estimate mapped.*

### E29 — In T1, T1 versus C on Unclarity of writing, for Age

*No estimate mapped.*

### E30 — In T1, T1 versus C on Writing time, for Age

*No estimate mapped.*

### E31 — In T1, T1 versus C on Frequency of creativity, for Gender

*No estimate mapped.*

### E32 — In T1, T1 versus C on Flexibility of creativity, for Gender

*No estimate mapped.*

### E33 — In T1, T1 versus C on Inaccuracy of writing, for Gender

*No estimate mapped.*

### E34 — In T1, T1 versus C on Unclarity of writing, for Gender

*No estimate mapped.*

### E35 — In T1, T1 versus C on Writing time, for Gender

*No estimate mapped.*

### E36 — In T1, T1 versus C on Frequency of creativity, for Ethnicity

*No estimate mapped.*

### E37 — In T1, T1 versus C on Flexibility of creativity, for Ethnicity

*No estimate mapped.*

### E38 — In T1, T1 versus C on Inaccuracy of writing, for Ethnicity

*No estimate mapped.*

### E39 — In T1, T1 versus C on Unclarity of writing, for Ethnicity

*No estimate mapped.*

### E40 — In T1, T1 versus C on Writing time, for Ethnicity

*No estimate mapped.*

### E41 — In T1, T1 versus C on Frequency of creativity, for Socioeconomic status

*No estimate mapped.*

### E42 — In T1, T1 versus C on Flexibility of creativity, for Socioeconomic status

*No estimate mapped.*

### E43 — In T1, T1 versus C on Inaccuracy of writing, for Socioeconomic status

*No estimate mapped.*

### E44 — In T1, T1 versus C on Unclarity of writing, for Socioeconomic status

*No estimate mapped.*

### E45 — In T1, T1 versus C on Writing time, for Socioeconomic status

*No estimate mapped.*

### E46 — In T1, T1 versus C on Frequency of creativity, for Degree

*No estimate mapped.*

### E47 — In T1, T1 versus C on Flexibility of creativity, for Degree

*No estimate mapped.*

### E48 — In T1, T1 versus C on Inaccuracy of writing, for Degree

*No estimate mapped.*

### E49 — In T1, T1 versus C on Unclarity of writing, for Degree

*No estimate mapped.*

### E50 — In T1, T1 versus C on Writing time, for Degree

*No estimate mapped.*

### E51 — In T1, T1 versus C on Frequency of creativity, for Subject

*No estimate mapped.*

### E52 — In T1, T1 versus C on Flexibility of creativity, for Subject

*No estimate mapped.*

### E53 — In T1, T1 versus C on Inaccuracy of writing, for Subject

*No estimate mapped.*

### E54 — In T1, T1 versus C on Unclarity of writing, for Subject

*No estimate mapped.*

### E55 — In T1, T1 versus C on Writing time, for Subject

*No estimate mapped.*

### E56 — In T1, T2 versus C_HAI on Frequency of creativity, for Full sample

*No estimate mapped.*

### E57 — In T1, T3 versus C_HAI on Frequency of creativity, for Full sample

*No estimate mapped.*

### E58 — In T1, T4 versus C_HAI on Frequency of creativity, for Full sample

*No estimate mapped.*

### E59 — In T1, T2 versus C_HAI on Flexibility of creativity, for Full sample

*No estimate mapped.*

### E60 — In T1, T3 versus C_HAI on Flexibility of creativity, for Full sample

*No estimate mapped.*

### E61 — In T1, T4 versus C_HAI on Flexibility of creativity, for Full sample

*No estimate mapped.*

### E62 — In T1, T2 versus C_HAI on Inaccuracy of writing, for Full sample

*No estimate mapped.*

### E63 — In T1, T3 versus C_HAI on Inaccuracy of writing, for Full sample

*No estimate mapped.*

### E64 — In T1, T4 versus C_HAI on Inaccuracy of writing, for Full sample

*No estimate mapped.*

### E65 — In T1, T2 versus C_HAI on Unclarity of writing, for Full sample

*No estimate mapped.*

### E66 — In T1, T3 versus C_HAI on Unclarity of writing, for Full sample

*No estimate mapped.*

### E67 — In T1, T4 versus C_HAI on Unclarity of writing, for Full sample

*No estimate mapped.*

### E68 — In T1, T2 versus C_HAI on Writing time, for Full sample

*No estimate mapped.*

### E69 — In T1, T3 versus C_HAI on Writing time, for Full sample

*No estimate mapped.*

### E70 — In T1, T4 versus C_HAI on Writing time, for Full sample

*No estimate mapped.*

### E71 — In T1, T1 versus C on Frequency of creativity, for Task Treatment group (Group-level)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | text | Task Treatment group |  | 313 |  |  | 442 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “where people using ChatGPT outperform the Control group in both Flexibility (635 vs. 552) and Frequency (442 vs. 313).” |  |

*Why est_4 is the main estimate:* The only estimate reported for this estimand.

### E72 — In T1, T1 versus C on Flexibility of creativity, for Task Treatment group (Group-level)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | text | Task Treatment group |  | 552 |  |  | 635 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “where people using ChatGPT outperform the Control group in both Flexibility (635 vs. 552) and Frequency (442 vs. 313).” |  |

*Why est_5 is the main estimate:* The only estimate reported for this estimand.

### E73 — In T1, T1 versus C on Frequency of creativity, for Combinations of English proficiency and prior experience (Group-level)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | text | Non-Native and Inexperienced (Grp 1) |  | 193 |  |  | 140 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “with exceptions in two groups: Non-Native and Inexperienced (Grp 1 in Fig. 5 : 140 vs. 193)” |  |
| est_7 | supporting | text | Inexperienced (Grp 7) |  | 344 |  |  | 312 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “and Inexperienced ( Grp 7 in Fig. 5 : 312 vs. 344).” |  |

*Why est_6 is the main estimate:* One of the two combinations reported.

### E74 — In T1, T1 versus C on Flexibility of creativity, for Combinations of English proficiency and prior experience (Group-level)

*No estimate mapped.*

### E75 — In T1, T1 versus C on Change in perceived value of creative writing, for Full sample

*No estimate mapped.*

### E76 — In T1, T1 versus C on Change in perceived value of creative writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E77 — In T1, T1 versus C on Change in perceived value of creative writing, for Group 2 (Native, Inexperienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | text | Group 2 (Native, Inexperienced) |  |  |  |  |  |  |  | 0.31 | 0.31 | regression_coefficient | points | 0.24 |  | 0.2 |  |  |  | p. 8 ✓ “the changes in perceived value ( b = 0.31, SE = 0.24, p = .20)” |  |

*Why est_12 is the main estimate:* The only estimate reported for this estimand.

### E78 — In T1, T1 versus C on Change in perceived value of creative writing, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E79 — In T1, T1 versus C on Change in perceived value of creative writing, for Group 4 (Native, Experienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | text | Group 4 (Native, Experienced) |  |  |  |  |  |  |  |   0.06 | 0.06 | regression_coefficient | points | 0.18 |  | 0.73 |  |  |  | p. 8 ✓ “experience reported similar levels of perceived value ( b =   0.06, SE = 0.18, p = .73)” |  |

*Why est_8 is the main estimate:* The only estimate reported for this estimand.

### E80 — In T1, T1 versus C on Change in enjoyment of creative writing, for Full sample

*No estimate mapped.*

### E81 — In T1, T1 versus C on Change in enjoyment of creative writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E82 — In T1, T1 versus C on Change in enjoyment of creative writing, for Group 2 (Native, Inexperienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | text | Group 2 (Native, Inexperienced) |  |  |  |  |  |  |  | 0.44 | 0.44 | regression_coefficient | points | 0.22 |  | 0.06 |  |  |  | p. 8 ✓ “and enjoyment ( b = 0.44, SE = 0.22, p = .06) were not statistically significant.” |  |

*Why est_13 is the main estimate:* The only estimate reported for this estimand.

### E83 — In T1, T1 versus C on Change in enjoyment of creative writing, for Group 3 (Non-Native, Experienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | text | Group 3 (Non-native, Experienced) |  |  |  |  |  |  |  |   0.10 | 0.1 | regression_coefficient | points | 0.21 |  | 0.66 |  |  |  | p. 8 ✓ “Similarly, Group 3 (Non-native, Experienced) showed no significant change in enjoyment ( b =   0.10, SE = 0.21, p = .66).” |  |

*Why est_14 is the main estimate:* The only estimate reported for this estimand.

### E84 — In T1, T1 versus C on Change in enjoyment of creative writing, for Group 4 (Native, Experienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | text | Group 4 (Native, Experienced) |  |  |  |  |  |  |  |   0.12 | 0.12 | regression_coefficient | points | 0.25 |  | 0.62 |  |  |  | p. 8 ✓ “enjoyment ( b =   0.12, SE = 0.25, p = .62)” |  |

*Why est_9 is the main estimate:* The only estimate reported for this estimand.

### E85 — In T1, T1 versus C on Change in intellectual difficulty of creative writing, for Full sample

*No estimate mapped.*

### E86 — In T1, T1 versus C on Change in intellectual difficulty of creative writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E87 — In T1, T1 versus C on Change in intellectual difficulty of creative writing, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E88 — In T1, T1 versus C on Change in intellectual difficulty of creative writing, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E89 — In T1, T1 versus C on Change in intellectual difficulty of creative writing, for Group 4 (Native, Experienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | text | Group 4 (Native, Experienced) |  |  |  |  |  |  |  | 0.05 | 0.05 | regression_coefficient | points | 0.21 |  | 0.81 |  |  |  | p. 8 ✓ “difficulty ( b = 0.05, SE = 0.21, p = .81)” |  |

*Why est_10 is the main estimate:* The only estimate reported for this estimand.

### E90 — In T1, T1 versus C on Change in effort required for creative writing, for Full sample

*No estimate mapped.*

### E91 — In T1, T1 versus C on Change in effort required for creative writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E92 — In T1, T1 versus C on Change in effort required for creative writing, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E93 — In T1, T1 versus C on Change in effort required for creative writing, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E94 — In T1, T1 versus C on Change in effort required for creative writing, for Group 4 (Native, Experienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | text | Group 4 (Native, Experienced) |  |  |  |  |  |  |  |   0.16 | 0.16 | regression_coefficient | points | 0.21 |  | 0.45 |  |  |  | p. 8 ✓ “effort ( b =   0.16, SE = 0.21, p = .45)” |  |

*Why est_11 is the main estimate:* The only estimate reported for this estimand.

### E95 — In T1, T1 versus C on Change in trust in AI for creative writing, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | text | Full sample |  | -0.8 |  |  | 0.76 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “and the mean difference in trust decreased by   0.80 ( SE = 0.11). The AI group showed a mean increase of 0.76 ( SE = 0.09) in trust” |  |

*Why est_15 is the main estimate:* The only estimate reported for this estimand.

### E96 — In T1, T1 versus C on Change in trust in AI for creative writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E97 — In T1, T1 versus C on Change in trust in AI for creative writing, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E98 — In T1, T1 versus C on Change in trust in AI for creative writing, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E99 — In T1, T1 versus C on Change in trust in AI for creative writing, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E100 — In T1, T1 versus C on Change in moral acceptance of AI for creative writing, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | text | Full sample |  | -0.73 |  |  | 0.63 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Specifically, the mean difference (before and after the task) in moral acceptance in the control group decreased by   0.73 ( SE = 0.11) [...] and 0.63 ( SE = 0.12) in moral acceptance.” |  |

*Why est_16 is the main estimate:* The only estimate reported for this estimand.

### E101 — In T1, T1 versus C on Change in moral acceptance of AI for creative writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E102 — In T1, T1 versus C on Change in moral acceptance of AI for creative writing, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E103 — In T1, T1 versus C on Change in moral acceptance of AI for creative writing, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E104 — In T1, T1 versus C on Change in moral acceptance of AI for creative writing, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E105 — In T1, T1 versus C on Increase in moral acceptance with transparency, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | text | Full sample |  | 1.83 |  |  | 1.05 |  |  |  |  |  |  |  | [0.36, 0.9] |  | < .001 | t (220) = 4.72 |  | p. 8 ✓ “The increase in moral acceptance (with vs. without transparency) was significantly larger in the control condition ( M = 1.83, SE = 0.12) compared to the AI condition ( M = 1.05, SE = 0.11), t (220) = 4.72, p < .001, 95 % CI [0.36, 0.90].” |  |

*Why est_17 is the main estimate:* The only estimate reported for this estimand.

### Estimands without a number

- E1: No numbers printed in text for the full sample on this outcome.
- E2: Figure 2 prints no numbers for this subgroup.
- E4: Figure 2 prints no numbers for this subgroup.
- E5: Figure 2 prints no numbers for this subgroup.
- E6: No numbers printed in text for the full sample on this outcome.
- E7: Figure 2 prints no numbers for this subgroup.
- E8: Figure 2 prints no numbers for this subgroup.
- E9: Figure 2 prints no numbers for this subgroup.
- E10: Figure 2 prints no numbers for this subgroup.
- E11: No numbers printed in text for the full sample on this outcome.
- E12: Figure 2 prints no numbers for this subgroup.
- E13: Figure 2 prints no numbers for this subgroup.
- E14: Figure 2 prints no numbers for this subgroup.
- E15: Figure 2 prints no numbers for this subgroup.
- E16: No numbers printed in text for the full sample on this outcome.
- E17: Figure 2 prints no numbers for this subgroup.
- E20: Figure 2 prints no numbers for this subgroup.
- E21: No numbers printed in text for the full sample on this outcome.
- E22: Figure 2 prints no numbers for this subgroup.
- E23: Figure 2 prints no numbers for this subgroup.
- E24: Figure 2 prints no numbers for this subgroup.
- E25: Figure 2 prints no numbers for this subgroup.
- E26: Figure 3 prints no numbers for this subgroup.
- E27: Figure 3 prints no numbers for this subgroup.
- E28: Figure 3 prints no numbers for this subgroup.
- E29: Figure 3 prints no numbers for this subgroup.
- E30: Figure 3 prints no numbers for this subgroup.
- E31: Figure 3 prints no numbers for this subgroup.
- E32: Figure 3 prints no numbers for this subgroup.
- E33: Figure 3 prints no numbers for this subgroup.
- E34: Figure 3 prints no numbers for this subgroup.
- E35: Figure 3 prints no numbers for this subgroup.
- E36: Figure 3 prints no numbers for this subgroup.
- E37: Figure 3 prints no numbers for this subgroup.
- E38: Figure 3 prints no numbers for this subgroup.
- E39: Figure 3 prints no numbers for this subgroup.
- E40: Figure 3 prints no numbers for this subgroup.
- E41: Figure 3 prints no numbers for this subgroup.
- E42: Figure 3 prints no numbers for this subgroup.
- E43: Figure 3 prints no numbers for this subgroup.
- E44: Figure 3 prints no numbers for this subgroup.
- E45: Figure 3 prints no numbers for this subgroup.
- E46: Figure 3 prints no numbers for this subgroup.
- E47: Figure 3 prints no numbers for this subgroup.
- E48: Figure 3 prints no numbers for this subgroup.
- E49: Figure 3 prints no numbers for this subgroup.
- E50: Figure 3 prints no numbers for this subgroup.
- E51: Figure 3 prints no numbers for this subgroup.
- E52: Figure 3 prints no numbers for this subgroup.
- E53: Figure 3 prints no numbers for this subgroup.
- E54: Figure 3 prints no numbers for this subgroup.
- E55: Figure 3 prints no numbers for this subgroup.
- E56: Figure 4 prints no numbers for this subgroup.
- E57: Figure 4 prints no numbers for this subgroup.
- E58: Figure 4 prints no numbers for this subgroup.
- E59: Figure 4 prints no numbers for this subgroup.
- E60: Figure 4 prints no numbers for this subgroup.
- E61: Figure 4 prints no numbers for this subgroup.
- E62: Figure 4 prints no numbers for this subgroup.
- E63: Figure 4 prints no numbers for this subgroup.
- E64: Figure 4 prints no numbers for this subgroup.
- E65: Figure 4 prints no numbers for this subgroup.
- E66: Figure 4 prints no numbers for this subgroup.
- E67: Figure 4 prints no numbers for this subgroup.
- E68: Figure 4 prints no numbers for this subgroup.
- E69: Figure 4 prints no numbers for this subgroup.
- E70: Figure 4 prints no numbers for this subgroup.
- E74: Figure 5 prints no specific values for this combination.
- E75: No numbers printed in text for the full sample on this outcome.
- E76: Figure 6 prints no numbers for this subgroup.
- E78: Figure 6 prints no numbers for this subgroup.
- E80: No numbers printed in text for the full sample on this outcome.
- E81: Figure 6 prints no numbers for this subgroup.
- E85: No numbers printed in text for the full sample on this outcome.
- E86: Figure 6 prints no numbers for this subgroup.
- E87: Figure 6 prints no numbers for this subgroup.
- E88: Figure 6 prints no numbers for this subgroup.
- E90: No numbers printed in text for the full sample on this outcome.
- E91: Figure 6 prints no numbers for this subgroup.
- E92: Figure 6 prints no numbers for this subgroup.
- E93: Figure 6 prints no numbers for this subgroup.
- E96: Figure 6 prints no numbers for this subgroup.
- E97: Figure 6 prints no numbers for this subgroup.
- E98: Figure 6 prints no numbers for this subgroup.
- E99: Figure 6 prints no numbers for this subgroup.
- E101: Figure 6 prints no numbers for this subgroup.
- E102: Figure 6 prints no numbers for this subgroup.
- E103: Figure 6 prints no numbers for this subgroup.
- E104: Figure 6 prints no numbers for this subgroup.

### Effect estimates in the exhibits that belong to no estimand

- text, p. 8: Overall effect of transparency on moral acceptance across both conditions.
- text, p. 8: Overall means of moral acceptance by transparency across both conditions.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 225 (p. 4 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | "other" [proposed: creative thinking and perception] (p. 1 ✓) |
| focus_topic_secondary | ["productivity"] (p. 9 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The study evaluates students' creative writing performance and perceptions." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Creative writing task" |
| task_label | "ideation" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants described uses for a hypothetical printer from 2097 within a 10-minute limit." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "Current students studying at a university in the United Kingdom" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Kingdom"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Participants were forbidden from using ChatGPT for the task." (p. 5 ✓) |
| arm_notes | "" |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI condition" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Current students studying at a university in the United Kingdom" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Kingdom"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Participants were explicitly asked to make sure they used ChatGPT for the task." (p. 5 ✓) |
| arm_notes | "" |
| ai_model | "ChatGPT" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Human-only dyad" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "Current students studying at a university in the United Kingdom" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Kingdom"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Participants who did not use ChatGPT or any other digital tools for the task." (p. 6 ✓) |
| arm_notes | "This arm is from the subgroup analysis based on actual interaction." |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-only dyad" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Current students studying at a university in the United Kingdom" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Kingdom"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Participants who entirely relied on ChatGPT to complete the task." (p. 6 ✓) |
| arm_notes | "" |
| ai_model | "ChatGPT" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "observed_usage" (p. 6 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI-led dyad" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Current students studying at a university in the United Kingdom" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Kingdom"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Participants who primarily relied on ChatGPT to complete the task." (p. 6 ✓) |
| arm_notes | "" |
| ai_model | "ChatGPT" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "observed_usage" (p. 6 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Human-AI-dyadic" |
| is_baseline | false |
| control_type | null (p. 7 ✗) |
| sample_population | "Current students studying at a university in the United Kingdom" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Kingdom"] (p. 4 ✓) |
| n_arm | null (p. 7 ✗) |
| arm_description | "Participants who interacted actively with ChatGPT during the task." (p. 7 ✗) |
| arm_notes | "" |
| ai_model | "ChatGPT" (p. 6 ✗) |
| ai_role | "open_ended_assistance" (p. 6 ✗) |
| is_agentic | false (p. 6 ✗) |
| ai_measure | "observed_usage" (p. 6 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 33 result row(s) (16 reference-arm rows, 32 marked main). Quotes found: 130/136.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Frequency of creativity | Group 2 (Native, Inexperienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Frequency of creativity | Group 2 (Native, Inexperienced) |  | main | ✓ |  |  |  | 0.91 | 2.3 | 0.69 | text |
| T1 | C |  | Unclarity of writing | Group 2 (Native, Inexperienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Unclarity of writing | Group 2 (Native, Inexperienced) |  | main | ✓ |  |  |  | 1.30 | 1.9 | 0.51 | text |
| T1 | C |  | Unclarity of writing | Group 3 (Non-Native, Experienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Unclarity of writing | Group 3 (Non-Native, Experienced) |  | main | ✓ |  |  |  |   2.30 | 1.5 | 0.14 | text |
| T1 | C |  | Frequency of creativity | Task Treatment group (Group-level) |  | reference | ✓ |  | 313 |  |  |  |  | text |
| T1 | T1 | C | Frequency of creativity | Task Treatment group (Group-level) |  | main | ✓ |  | 442 |  |  |  |  | text |
| T1 | C |  | Flexibility of creativity | Task Treatment group (Group-level) |  | reference | ✓ |  | 552 |  |  |  |  | text |
| T1 | T1 | C | Flexibility of creativity | Task Treatment group (Group-level) |  | main | ✓ |  | 635 |  |  |  |  | text |
| T1 | C |  | Frequency of creativity | Combinations of English proficiency and prior experience (Group-level) |  | reference | ✓ |  | 193 |  |  |  |  | text |
| T1 | T1 | C | Frequency of creativity | Combinations of English proficiency and prior experience (Group-level) |  | main | ✓ |  | 140 |  |  |  |  | text |
| T1 | T1 | C | Frequency of creativity | Combinations of English proficiency and prior experience (Group-level) |  | supporting |  |  | 312 |  |  |  |  | text |
| T1 | C |  | Change in perceived value of creative writing | Group 4 (Native, Experienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Change in perceived value of creative writing | Group 4 (Native, Experienced) |  | main | ✓ |  |  |  |   0.06 | 0.18 | 0.73 | text |
| T1 | C |  | Change in enjoyment of creative writing | Group 4 (Native, Experienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Change in enjoyment of creative writing | Group 4 (Native, Experienced) |  | main | ✓ |  |  |  |   0.12 | 0.25 | 0.62 | text |
| T1 | C |  | Change in intellectual difficulty of creative writing | Group 4 (Native, Experienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Change in intellectual difficulty of creative writing | Group 4 (Native, Experienced) |  | main | ✓ |  |  |  | 0.05 | 0.21 | 0.81 | text |
| T1 | C |  | Change in effort required for creative writing | Group 4 (Native, Experienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Change in effort required for creative writing | Group 4 (Native, Experienced) |  | main | ✓ |  |  |  |   0.16 | 0.21 | 0.45 | text |
| T1 | C |  | Change in perceived value of creative writing | Group 2 (Native, Inexperienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Change in perceived value of creative writing | Group 2 (Native, Inexperienced) |  | main | ✓ |  |  |  | 0.31 | 0.24 | 0.2 | text |
| T1 | C |  | Change in enjoyment of creative writing | Group 2 (Native, Inexperienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Change in enjoyment of creative writing | Group 2 (Native, Inexperienced) |  | main | ✓ |  |  |  | 0.44 | 0.22 | 0.06 | text |
| T1 | C |  | Change in enjoyment of creative writing | Group 3 (Non-Native, Experienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Change in enjoyment of creative writing | Group 3 (Non-Native, Experienced) |  | main | ✓ |  |  |  |   0.10 | 0.21 | 0.66 | text |
| T1 | C |  | Change in trust in AI for creative writing | Full sample |  | reference | ✓ |  | -0.8 |  |  |  |  | text |
| T1 | T1 | C | Change in trust in AI for creative writing | Full sample |  | main | ✓ |  | 0.76 |  |  |  |  | text |
| T1 | C |  | Change in moral acceptance of AI for creative writing | Full sample |  | reference | ✓ |  | -0.73 |  |  |  |  | text |
| T1 | T1 | C | Change in moral acceptance of AI for creative writing | Full sample |  | main | ✓ |  | 0.63 |  |  |  |  | text |
| T1 | C |  | Increase in moral acceptance with transparency | Full sample |  | reference | ✓ |  | 1.83 |  |  |  |  | text |
| T1 | T1 | C | Increase in moral acceptance with transparency | Full sample |  | main | ✓ |  | 1.05 |  |  |  | < .001 | text |

### Checks: 6 failing, 69 warnings

- **fail** `tasks[0].arms[5].control_type` quote_not_found: quote not found in the PDF text (p. 7): "Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)."
- **fail** `tasks[0].arms[5].n_arm` quote_not_found: quote not found in the PDF text (p. 7): "Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)."
- **fail** `tasks[0].arms[5].arm_description` quote_not_found: quote not found in the PDF text (p. 7): "Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)."
- **fail** `tasks[0].arms[5].ai_model` quote_not_found: quote not found in the PDF text (p. 6): "Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)"
- **fail** `tasks[0].arms[5].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)"
- **fail** `tasks[0].arms[5].is_agentic` quote_not_found: quote not found in the PDF text (p. 6): "Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)"
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O9
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 6 of 6; outcomes 12 of 12
- estimands: 105 in both runs, 0 only here, 0 only in r2
- estimates: 17 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 3/4, arms 47/48
- design cells over 0 runs and the primary: 62 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('inequality',) (1)
- `tasks[0].task_label`: 'ideation' by 2 of 3 readings; also writing (1)
- `tasks[0].arms[3].ai_role`: 'ai_only' by 2 of 3 readings; also open_ended_assistance (1)
