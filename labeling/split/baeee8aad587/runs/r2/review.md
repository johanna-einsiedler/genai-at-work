# Split extraction, a trial — If ChatGPT can do it, where is my creativity? generative AI boosts performance but diminishes experience in creative writing (baeee8aad587)

Four passes run 2026-11-30 23:36 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 43,590 input and 13,384 output tokens, about $0.25. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Creative writing task | Describing uses for a hypothetical printer that can print anything in 2097 within a 10-minute time limit by writing a short piece. | 225 current students studying at a university in the UK | p. 5 ✓ “The creative writing task involved describing uses for a hypothetical "printer that can print anything in 2097" within a 10-min time limit by writing a short piece (approx. 100 words)” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | forbidden from using ChatGPT for the task | students randomly assigned to the control condition |  |  | p. 5 ✓ “the control condition (these participants were forbidden from using ChatGPT for the task)” |
| T1 | T1 |  |  | AI | explicitly asked to make sure they used ChatGPT for the task | students randomly assigned to the AI condition |  |  | p. 5 ✓ “the experimental condition or ‘AI group’ (these participants were explicitly asked to make sure they used ChatGPT for the task)” |
| C2 | T1 | yes | no_ai_concurrent | Human-only dyad | did not use ChatGPT or any other digital tools for the task | participants who did not use ChatGPT or any other digital tools for the task |  |  | p. 6 ✓ “Human-only (participants who did not use ChatGPT or any other digital tools for the task)” |
| T2 | T1 |  |  | AI-only dyad | entirely relied on ChatGPT to complete the task | participants who entirely relied on ChatGPT to complete the task |  |  | p. 6 ✓ “AI-only (participants who entirely relied on ChatGPT to complete the task)” |
| T3 | T1 |  |  | AI-led dyad | primarily relied on ChatGPT to complete the task | participants who primarily relied on ChatGPT to complete the task |  |  | p. 6 ✓ “AI-led (participants who primarily relied on ChatGPT to complete the task)” |
| T4 | T1 |  |  | Human-AI-dyadic | interacted actively with ChatGPT during the task | participants who interacted actively with ChatGPT during the task |  |  | p. 6 ✗ “Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | frequency of creativity | number of different uses | up | performance | output_count | productivity_time | output | total number of different uses of the printer | p. 5 ✓ “Fluency (quantity of ideas) indicated by the total number of different uses of the printer” |
| O2 | flexibility of creativity | number of unique conceptual domains | up | performance | other | productivity_quality | output | total number of unique conceptual domains represented by these uses | p. 5 ✓ “Flexibility (variety/quality of ideas) indicated by the total number of unique conceptual domains represented by these uses.” |
| O3 | inaccuracy of writing | number of grammar mistakes | down | performance | error_count | productivity_quality | output | counting the number of grammar mistakes detected by Grammarly | p. 5 ✓ “inaccuracy by counting the number of grammar mistakes (including spelling, grammar, and punctuation)” |
| O4 | unclarity of writing | number of suggestions | down | performance | error_count | productivity_quality | output | number of suggestions for word choice, sentence structure, tone adjustments detected by Grammarly | p. 5 ✓ “unclarity (the number of suggestions for word choice, sentence structure, tone adjustments)” |
| O5 | writing time | time | down | performance | duration | productivity_time | worker | time spent for completing the writing | p. 6 ✓ “writing time: time spent for completing the writing” |
| O6 | differential perceived value of creativity and writing | difference in scale points | up | subjective |  | secondary_outcome | worker | difference in participant ratings in the pre-task survey to the post-task survey | p. 7 ✓ “perceived enjoyment and value of creativity and writing also declined significantly in the AI condition.” |
| O7 | differential perceived enjoyment of creativity and writing | difference in scale points | up | subjective |  | secondary_outcome | worker | difference in participant ratings in the pre-task survey to the post-task survey | p. 8 ✓ “changes in perceived value... and enjoyment... were not statistically significant.” |
| O8 | differential intellectual difficulty of creating and writing | difference in scale points | down | subjective |  | secondary_outcome | worker | difference in participant ratings in the pre-task survey to the post-task survey | p. 7 ✓ “perceived difficulty for creative writing decreased significantly after using ChatGPT to complete the task.” |
| O9 | differential required effort for creating and writing | difference in scale points | down | subjective |  | secondary_outcome | worker | difference in participant ratings in the pre-task survey to the post-task survey | p. 7 ✓ “the required effort and perceived difficulty for creative writing decreased significantly after using ChatGPT to complete the task.” |
| O10 | differential trust in using AI for creative writing | difference in scale points | up | subjective |  | secondary_outcome | worker | difference in participant ratings in the pre-task survey to the post-task survey | p. 5 ✓ “trust in, and moral acceptance of, using generative AI for creative writing tasks.” |
| O11 | differential moral acceptance in using AI for creative writing | difference in scale points | up | subjective |  | secondary_outcome | worker | difference in participant ratings in the pre-task survey to the post-task survey | p. 8 ✓ “the mean difference (before and after the task) in moral acceptance in the control group decreased by −0.73” |
| O12 | increase in moral acceptance (with vs. without transparency) | difference in scale points | up | subjective |  | secondary_outcome | worker | difference between moral acceptance with transparency and without transparency | p. 8 ✓ “The increase in moral acceptance (with vs. without transparency) was significantly larger in the control condition” |
| O13 | group-level flexibility of creativity | score | up | performance | other | output_diversity | output | extent of creative thinking by collections of participants that share a characteristic | p. 7 ✓ “groups using ChatGPT generally demonstrate higher creativity in terms of flexibility across various conditions” |
| O14 | group-level frequency of creativity | score | up | performance | output_count | productivity_time | output | frequency of creativity performance at the group-level | p. 5 ✓ “calculated the frequency of creativity performance at the group-level to compare it with individual-level performance” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  |  | In T1, AI versus Control on frequency of creativity, for full sample | p. 5 ✓ “Significant performance differences between the AI and control conditions were observed in most of the participant groups, and also when analysed independently of the P. Mei et al. Computers” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  |  | In T1, AI versus Control on flexibility of creativity, for full sample | p. 5 ✓ “Significant performance differences between the AI and control conditions were observed in most of the participant groups, and also when analysed independently of the P. Mei et al. Computers” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In T1, AI versus Control on inaccuracy of writing, for full sample | p. 5 ✓ “Significant performance differences between the AI and control conditions were observed in most of the participant groups, and also when analysed independently of the P. Mei et al. Computers” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In T1, AI versus Control on unclarity of writing, for full sample | p. 5 ✓ “Significant performance differences between the AI and control conditions were observed in most of the participant groups, and also when analysed independently of the P. Mei et al. Computers” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  |  | In T1, AI versus Control on writing time, for full sample | p. 5 ✓ “Significant performance differences between the AI and control conditions were observed in most of the participant groups, and also when analysed independently of the P. Mei et al. Computers” |
| E6 | T1 | T1 vs C | O1 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on frequency of creativity, for Group 1 (Non-Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E7 | T1 | T1 vs C | O2 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on flexibility of creativity, for Group 1 (Non-Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E8 | T1 | T1 vs C | O3 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on inaccuracy of writing, for Group 1 (Non-Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E9 | T1 | T1 vs C | O4 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on unclarity of writing, for Group 1 (Non-Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E10 | T1 | T1 vs C | O5 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on writing time, for Group 1 (Non-Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E11 | T1 | T1 vs C | O1 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on frequency of creativity, for Group 2 (Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E12 | T1 | T1 vs C | O2 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on flexibility of creativity, for Group 2 (Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E13 | T1 | T1 vs C | O3 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on inaccuracy of writing, for Group 2 (Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E14 | T1 | T1 vs C | O4 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on unclarity of writing, for Group 2 (Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E15 | T1 | T1 vs C | O5 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on writing time, for Group 2 (Native, Inexperienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E16 | T1 | T1 vs C | O1 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on frequency of creativity, for Group 3 (Non-Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E17 | T1 | T1 vs C | O2 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on flexibility of creativity, for Group 3 (Non-Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E18 | T1 | T1 vs C | O3 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on inaccuracy of writing, for Group 3 (Non-Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E19 | T1 | T1 vs C | O4 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on unclarity of writing, for Group 3 (Non-Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E20 | T1 | T1 vs C | O5 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on writing time, for Group 3 (Non-Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E21 | T1 | T1 vs C | O1 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on frequency of creativity, for Group 4 (Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E22 | T1 | T1 vs C | O2 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on flexibility of creativity, for Group 4 (Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E23 | T1 | T1 vs C | O3 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on inaccuracy of writing, for Group 4 (Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E24 | T1 | T1 vs C | O4 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on unclarity of writing, for Group 4 (Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E25 | T1 | T1 vs C | O5 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 2 | In T1, AI versus Control on writing time, for Group 4 (Native, Experienced) | p. 6 ✓ “As shown in Fig. 2, for most groups, participants in the AI condition outperformed those in the control condition on frequency, flexibility, accuracy, and clarity, while they also spent less time completing the task.” |
| E26 | T1 | T1 vs C | O1 | age |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on frequency of creativity, for age | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E27 | T1 | T1 vs C | O2 | age |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on flexibility of creativity, for age | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E28 | T1 | T1 vs C | O3 | age |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on inaccuracy of writing, for age | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E29 | T1 | T1 vs C | O4 | age |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on unclarity of writing, for age | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E30 | T1 | T1 vs C | O5 | age |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on writing time, for age | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E31 | T1 | T1 vs C | O1 | gender |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on frequency of creativity, for gender | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E32 | T1 | T1 vs C | O2 | gender |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on flexibility of creativity, for gender | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E33 | T1 | T1 vs C | O3 | gender |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on inaccuracy of writing, for gender | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E34 | T1 | T1 vs C | O4 | gender |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on unclarity of writing, for gender | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E35 | T1 | T1 vs C | O5 | gender |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on writing time, for gender | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E36 | T1 | T1 vs C | O1 | ethnicity |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on frequency of creativity, for ethnicity | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E37 | T1 | T1 vs C | O2 | ethnicity |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on flexibility of creativity, for ethnicity | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E38 | T1 | T1 vs C | O3 | ethnicity |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on inaccuracy of writing, for ethnicity | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E39 | T1 | T1 vs C | O4 | ethnicity |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on unclarity of writing, for ethnicity | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E40 | T1 | T1 vs C | O5 | ethnicity |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on writing time, for ethnicity | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E41 | T1 | T1 vs C | O1 | socioeconomic status |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on frequency of creativity, for socioeconomic status | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E42 | T1 | T1 vs C | O2 | socioeconomic status |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on flexibility of creativity, for socioeconomic status | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E43 | T1 | T1 vs C | O3 | socioeconomic status |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on inaccuracy of writing, for socioeconomic status | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E44 | T1 | T1 vs C | O4 | socioeconomic status |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on unclarity of writing, for socioeconomic status | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E45 | T1 | T1 vs C | O5 | socioeconomic status |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on writing time, for socioeconomic status | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E46 | T1 | T1 vs C | O1 | degree |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on frequency of creativity, for degree | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E47 | T1 | T1 vs C | O2 | degree |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on flexibility of creativity, for degree | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E48 | T1 | T1 vs C | O3 | degree |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on inaccuracy of writing, for degree | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E49 | T1 | T1 vs C | O4 | degree |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on unclarity of writing, for degree | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E50 | T1 | T1 vs C | O5 | degree |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on writing time, for degree | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E51 | T1 | T1 vs C | O1 | subject |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on frequency of creativity, for subject | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E52 | T1 | T1 vs C | O2 | subject |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on flexibility of creativity, for subject | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E53 | T1 | T1 vs C | O3 | subject |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on inaccuracy of writing, for subject | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E54 | T1 | T1 vs C | O4 | subject |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on unclarity of writing, for subject | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E55 | T1 | T1 vs C | O5 | subject |  | ai_vs_no_ai |  | Figure 3 | In T1, AI versus Control on writing time, for subject | p. 6 ✓ “Across the remaining 21 demographic subgroups, we compared participants’ performance in both the AI and control conditions.” |
| E56 | T1 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, AI-only dyad versus Human-only dyad on frequency of creativity, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E57 | T1 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, AI-only dyad versus Human-only dyad on flexibility of creativity, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E58 | T1 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, AI-only dyad versus Human-only dyad on inaccuracy of writing, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E59 | T1 | T2 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, AI-only dyad versus Human-only dyad on unclarity of writing, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E60 | T1 | T2 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, AI-only dyad versus Human-only dyad on writing time, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E61 | T1 | T3 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, AI-led dyad versus Human-only dyad on frequency of creativity, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E62 | T1 | T3 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, AI-led dyad versus Human-only dyad on flexibility of creativity, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E63 | T1 | T3 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, AI-led dyad versus Human-only dyad on inaccuracy of writing, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E64 | T1 | T3 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, AI-led dyad versus Human-only dyad on unclarity of writing, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E65 | T1 | T3 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, AI-led dyad versus Human-only dyad on writing time, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E66 | T1 | T4 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, Human-AI-dyadic versus Human-only dyad on frequency of creativity, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E67 | T1 | T4 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, Human-AI-dyadic versus Human-only dyad on flexibility of creativity, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E68 | T1 | T4 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, Human-AI-dyadic versus Human-only dyad on inaccuracy of writing, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E69 | T1 | T4 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, Human-AI-dyadic versus Human-only dyad on unclarity of writing, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E70 | T1 | T4 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, Human-AI-dyadic versus Human-only dyad on writing time, for full sample | p. 7 ✓ “Performance was highest in the AI-only condition, followed by the AI-led and Human-AI-dyadic conditions” |
| E71 | T1 | T1 vs C | O6 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential perceived value of creativity and writing, for Group 1 (Non-Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E72 | T1 | T1 vs C | O7 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential perceived enjoyment of creativity and writing, for Group 1 (Non-Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E73 | T1 | T1 vs C | O8 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential intellectual difficulty of creating and writing, for Group 1 (Non-Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E74 | T1 | T1 vs C | O9 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential required effort for creating and writing, for Group 1 (Non-Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E75 | T1 | T1 vs C | O6 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential perceived value of creativity and writing, for Group 2 (Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E76 | T1 | T1 vs C | O7 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential perceived enjoyment of creativity and writing, for Group 2 (Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E77 | T1 | T1 vs C | O8 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential intellectual difficulty of creating and writing, for Group 2 (Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E78 | T1 | T1 vs C | O9 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential required effort for creating and writing, for Group 2 (Native, Inexperienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E79 | T1 | T1 vs C | O6 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential perceived value of creativity and writing, for Group 3 (Non-Native, Experienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E80 | T1 | T1 vs C | O7 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential perceived enjoyment of creativity and writing, for Group 3 (Non-Native, Experienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E81 | T1 | T1 vs C | O8 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential intellectual difficulty of creating and writing, for Group 3 (Non-Native, Experienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E82 | T1 | T1 vs C | O9 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential required effort for creating and writing, for Group 3 (Non-Native, Experienced) | p. 7 ✓ “The changes in perception for creative writing showed a similar pattern in Groups 1 (Non-native, Inexperienced), 2 (Native, Inexperienced), and 3 (Non-native, Experienced).” |
| E83 | T1 | T1 vs C | O6 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential perceived value of creativity and writing, for Group 4 (Native, Experienced) | p. 7 ✓ “However, the above perception changes were not found in Group 4 (Native, Experienced).” |
| E84 | T1 | T1 vs C | O7 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential perceived enjoyment of creativity and writing, for Group 4 (Native, Experienced) | p. 7 ✓ “However, the above perception changes were not found in Group 4 (Native, Experienced).” |
| E85 | T1 | T1 vs C | O8 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential intellectual difficulty of creating and writing, for Group 4 (Native, Experienced) | p. 7 ✓ “However, the above perception changes were not found in Group 4 (Native, Experienced).” |
| E86 | T1 | T1 vs C | O9 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential required effort for creating and writing, for Group 4 (Native, Experienced) | p. 7 ✓ “However, the above perception changes were not found in Group 4 (Native, Experienced).” |
| E87 | T1 | T1 vs C | O10 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential trust in using AI for creative writing, for Group 1 (Non-Native, Inexperienced) | p. 8 ✓ “Participants’ moral judgements changed consistently across all 4 participant groups.” |
| E88 | T1 | T1 vs C | O11 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential moral acceptance in using AI for creative writing, for Group 1 (Non-Native, Inexperienced) | p. 8 ✓ “Participants’ moral judgements changed consistently across all 4 participant groups.” |
| E89 | T1 | T1 vs C | O10 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential trust in using AI for creative writing, for Group 2 (Native, Inexperienced) | p. 8 ✓ “Participants’ moral judgements changed consistently across all 4 participant groups.” |
| E90 | T1 | T1 vs C | O11 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential moral acceptance in using AI for creative writing, for Group 2 (Native, Inexperienced) | p. 8 ✓ “Participants’ moral judgements changed consistently across all 4 participant groups.” |
| E91 | T1 | T1 vs C | O10 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential trust in using AI for creative writing, for Group 3 (Non-Native, Experienced) | p. 8 ✓ “Participants’ moral judgements changed consistently across all 4 participant groups.” |
| E92 | T1 | T1 vs C | O11 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential moral acceptance in using AI for creative writing, for Group 3 (Non-Native, Experienced) | p. 8 ✓ “Participants’ moral judgements changed consistently across all 4 participant groups.” |
| E93 | T1 | T1 vs C | O10 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential trust in using AI for creative writing, for Group 4 (Native, Experienced) | p. 8 ✓ “Participants’ moral judgements changed consistently across all 4 participant groups.” |
| E94 | T1 | T1 vs C | O11 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 6 | In T1, AI versus Control on differential moral acceptance in using AI for creative writing, for Group 4 (Native, Experienced) | p. 8 ✓ “Participants’ moral judgements changed consistently across all 4 participant groups.” |
| E95 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  |  | In T1, AI versus Control on increase in moral acceptance (with vs. without transparency), for full sample | p. 8 ✓ “The increase in moral acceptance (with vs. without transparency) was significantly larger in the control condition (M = 1.83, SE = 0.12) compared to the AI condition” |
| E96 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Figure 5 | In T1, AI versus Control on group-level flexibility of creativity, for full sample | p. 7 ✓ “The most pronounced difference is observed in the Task Treatment group (Grp 9 in Fig. 5), where people using ChatGPT outperform the Control group in both Flexibility (635 vs. 552) and Frequency (442 vs. 313).” |
| E97 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Figure 5 | In T1, AI versus Control on group-level frequency of creativity, for full sample | p. 7 ✓ “The most pronounced difference is observed in the Task Treatment group (Grp 9 in Fig. 5), where people using ChatGPT outperform the Control group in both Flexibility (635 vs. 552) and Frequency (442 vs. 313).” |
| E98 | T1 | T1 vs C | O13 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 5 | In T1, AI versus Control on group-level flexibility of creativity, for Group 1 (Non-Native, Inexperienced) | p. 7 ✓ “When breaking down the groups into different combinations of English proficiency and prior experience with ChatGPT, higher flexibility scores were found in all AI conditions” |
| E99 | T1 | T1 vs C | O14 | Group 1 (Non-Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 5 | In T1, AI versus Control on group-level frequency of creativity, for Group 1 (Non-Native, Inexperienced) | p. 7 ✓ “When breaking down the groups into different combinations of English proficiency and prior experience with ChatGPT, higher flexibility scores were found in all AI conditions” |
| E100 | T1 | T1 vs C | O13 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 5 | In T1, AI versus Control on group-level flexibility of creativity, for Group 2 (Native, Inexperienced) | p. 7 ✓ “When breaking down the groups into different combinations of English proficiency and prior experience with ChatGPT, higher flexibility scores were found in all AI conditions” |
| E101 | T1 | T1 vs C | O14 | Group 2 (Native, Inexperienced) |  | ai_vs_no_ai |  | Figure 5 | In T1, AI versus Control on group-level frequency of creativity, for Group 2 (Native, Inexperienced) | p. 7 ✓ “When breaking down the groups into different combinations of English proficiency and prior experience with ChatGPT, higher flexibility scores were found in all AI conditions” |
| E102 | T1 | T1 vs C | O13 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 5 | In T1, AI versus Control on group-level flexibility of creativity, for Group 3 (Non-Native, Experienced) | p. 7 ✓ “When breaking down the groups into different combinations of English proficiency and prior experience with ChatGPT, higher flexibility scores were found in all AI conditions” |
| E103 | T1 | T1 vs C | O14 | Group 3 (Non-Native, Experienced) |  | ai_vs_no_ai |  | Figure 5 | In T1, AI versus Control on group-level frequency of creativity, for Group 3 (Non-Native, Experienced) | p. 7 ✓ “When breaking down the groups into different combinations of English proficiency and prior experience with ChatGPT, higher flexibility scores were found in all AI conditions” |
| E104 | T1 | T1 vs C | O13 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 5 | In T1, AI versus Control on group-level flexibility of creativity, for Group 4 (Native, Experienced) | p. 7 ✓ “When breaking down the groups into different combinations of English proficiency and prior experience with ChatGPT, higher flexibility scores were found in all AI conditions” |
| E105 | T1 | T1 vs C | O14 | Group 4 (Native, Experienced) |  | ai_vs_no_ai |  | Figure 5 | In T1, AI versus Control on group-level frequency of creativity, for Group 4 (Native, Experienced) | p. 7 ✓ “When breaking down the groups into different combinations of English proficiency and prior experience with ChatGPT, higher flexibility scores were found in all AI conditions” |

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

### E1 — In T1, AI versus Control on frequency of creativity, for full sample

*No estimate mapped.*

### E2 — In T1, AI versus Control on flexibility of creativity, for full sample

*No estimate mapped.*

### E3 — In T1, AI versus Control on inaccuracy of writing, for full sample

*No estimate mapped.*

### E4 — In T1, AI versus Control on unclarity of writing, for full sample

*No estimate mapped.*

### E5 — In T1, AI versus Control on writing time, for full sample

*No estimate mapped.*

### E6 — In T1, AI versus Control on frequency of creativity, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E7 — In T1, AI versus Control on flexibility of creativity, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E8 — In T1, AI versus Control on inaccuracy of writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E9 — In T1, AI versus Control on unclarity of writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E10 — In T1, AI versus Control on writing time, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E11 — In T1, AI versus Control on frequency of creativity, for Group 2 (Native, Inexperienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | text | regression |  |  |  |  |  |  |  | 0.91 | 0.91 | regression_coefficient | outcome_units | 2.3 |  | 0.69 | .69 |  |  | p. 6 ✓ “Namely, in Group 2 (Native, Inexperienced), no significant differences were observed for frequency ( b = 0.91, SE = 2.30, p = .69) or clarity ( b = 1.30, SE = 1.90, p = .51)” |  |

*Why est_E11 is the main estimate:* Reported in text as a specific finding.

### E12 — In T1, AI versus Control on flexibility of creativity, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E13 — In T1, AI versus Control on inaccuracy of writing, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E14 — In T1, AI versus Control on unclarity of writing, for Group 2 (Native, Inexperienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | text | regression |  |  |  |  |  |  |  | 1.30 | 1.3 | regression_coefficient | outcome_units | 1.9 |  | 0.51 | .51 |  |  | p. 6 ✓ “Namely, in Group 2 (Native, Inexperienced), no significant differences were observed for frequency ( b = 0.91, SE = 2.30, p = .69) or clarity ( b = 1.30, SE = 1.90, p = .51)” |  |

*Why est_E14 is the main estimate:* Reported in text as a specific finding.

### E15 — In T1, AI versus Control on writing time, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E16 — In T1, AI versus Control on frequency of creativity, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E17 — In T1, AI versus Control on flexibility of creativity, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E18 — In T1, AI versus Control on inaccuracy of writing, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E19 — In T1, AI versus Control on unclarity of writing, for Group 3 (Non-Native, Experienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | text | regression |  |  |  |  |  |  |  | 2.30 | 2.3 | regression_coefficient | outcome_units | 1.5 |  | 0.14 | .14 |  |  | p. 6 ✓ “and in Group 3 (Non-Native, Experienced) ( b = 2.30, SE = 1.50, p = .14), clarity differences were also non-significant.” |  |

*Why est_E19 is the main estimate:* Reported in text as a specific finding.

### E20 — In T1, AI versus Control on writing time, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E21 — In T1, AI versus Control on frequency of creativity, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E22 — In T1, AI versus Control on flexibility of creativity, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E23 — In T1, AI versus Control on inaccuracy of writing, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E24 — In T1, AI versus Control on unclarity of writing, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E25 — In T1, AI versus Control on writing time, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E26 — In T1, AI versus Control on frequency of creativity, for age

*No estimate mapped.*

### E27 — In T1, AI versus Control on flexibility of creativity, for age

*No estimate mapped.*

### E28 — In T1, AI versus Control on inaccuracy of writing, for age

*No estimate mapped.*

### E29 — In T1, AI versus Control on unclarity of writing, for age

*No estimate mapped.*

### E30 — In T1, AI versus Control on writing time, for age

*No estimate mapped.*

### E31 — In T1, AI versus Control on frequency of creativity, for gender

*No estimate mapped.*

### E32 — In T1, AI versus Control on flexibility of creativity, for gender

*No estimate mapped.*

### E33 — In T1, AI versus Control on inaccuracy of writing, for gender

*No estimate mapped.*

### E34 — In T1, AI versus Control on unclarity of writing, for gender

*No estimate mapped.*

### E35 — In T1, AI versus Control on writing time, for gender

*No estimate mapped.*

### E36 — In T1, AI versus Control on frequency of creativity, for ethnicity

*No estimate mapped.*

### E37 — In T1, AI versus Control on flexibility of creativity, for ethnicity

*No estimate mapped.*

### E38 — In T1, AI versus Control on inaccuracy of writing, for ethnicity

*No estimate mapped.*

### E39 — In T1, AI versus Control on unclarity of writing, for ethnicity

*No estimate mapped.*

### E40 — In T1, AI versus Control on writing time, for ethnicity

*No estimate mapped.*

### E41 — In T1, AI versus Control on frequency of creativity, for socioeconomic status

*No estimate mapped.*

### E42 — In T1, AI versus Control on flexibility of creativity, for socioeconomic status

*No estimate mapped.*

### E43 — In T1, AI versus Control on inaccuracy of writing, for socioeconomic status

*No estimate mapped.*

### E44 — In T1, AI versus Control on unclarity of writing, for socioeconomic status

*No estimate mapped.*

### E45 — In T1, AI versus Control on writing time, for socioeconomic status

*No estimate mapped.*

### E46 — In T1, AI versus Control on frequency of creativity, for degree

*No estimate mapped.*

### E47 — In T1, AI versus Control on flexibility of creativity, for degree

*No estimate mapped.*

### E48 — In T1, AI versus Control on inaccuracy of writing, for degree

*No estimate mapped.*

### E49 — In T1, AI versus Control on unclarity of writing, for degree

*No estimate mapped.*

### E50 — In T1, AI versus Control on writing time, for degree

*No estimate mapped.*

### E51 — In T1, AI versus Control on frequency of creativity, for subject

*No estimate mapped.*

### E52 — In T1, AI versus Control on flexibility of creativity, for subject

*No estimate mapped.*

### E53 — In T1, AI versus Control on inaccuracy of writing, for subject

*No estimate mapped.*

### E54 — In T1, AI versus Control on unclarity of writing, for subject

*No estimate mapped.*

### E55 — In T1, AI versus Control on writing time, for subject

*No estimate mapped.*

### E56 — In T1, AI-only dyad versus Human-only dyad on frequency of creativity, for full sample

*No estimate mapped.*

### E57 — In T1, AI-only dyad versus Human-only dyad on flexibility of creativity, for full sample

*No estimate mapped.*

### E58 — In T1, AI-only dyad versus Human-only dyad on inaccuracy of writing, for full sample

*No estimate mapped.*

### E59 — In T1, AI-only dyad versus Human-only dyad on unclarity of writing, for full sample

*No estimate mapped.*

### E60 — In T1, AI-only dyad versus Human-only dyad on writing time, for full sample

*No estimate mapped.*

### E61 — In T1, AI-led dyad versus Human-only dyad on frequency of creativity, for full sample

*No estimate mapped.*

### E62 — In T1, AI-led dyad versus Human-only dyad on flexibility of creativity, for full sample

*No estimate mapped.*

### E63 — In T1, AI-led dyad versus Human-only dyad on inaccuracy of writing, for full sample

*No estimate mapped.*

### E64 — In T1, AI-led dyad versus Human-only dyad on unclarity of writing, for full sample

*No estimate mapped.*

### E65 — In T1, AI-led dyad versus Human-only dyad on writing time, for full sample

*No estimate mapped.*

### E66 — In T1, Human-AI-dyadic versus Human-only dyad on frequency of creativity, for full sample

*No estimate mapped.*

### E67 — In T1, Human-AI-dyadic versus Human-only dyad on flexibility of creativity, for full sample

*No estimate mapped.*

### E68 — In T1, Human-AI-dyadic versus Human-only dyad on inaccuracy of writing, for full sample

*No estimate mapped.*

### E69 — In T1, Human-AI-dyadic versus Human-only dyad on unclarity of writing, for full sample

*No estimate mapped.*

### E70 — In T1, Human-AI-dyadic versus Human-only dyad on writing time, for full sample

*No estimate mapped.*

### E71 — In T1, AI versus Control on differential perceived value of creativity and writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E72 — In T1, AI versus Control on differential perceived enjoyment of creativity and writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E73 — In T1, AI versus Control on differential intellectual difficulty of creating and writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E74 — In T1, AI versus Control on differential required effort for creating and writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E75 — In T1, AI versus Control on differential perceived value of creativity and writing, for Group 2 (Native, Inexperienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E75 | main | text | regression |  |  |  |  |  |  |  | 0.31 | 0.31 | regression_coefficient | outcome_units | 0.24 |  | 0.2 | .20 |  |  | p. 8 ✓ “Specifically, in Group 2 (Native, Inexperienced), the changes in perceived value ( b = 0.31, SE = 0.24, p = .20) and enjoyment ( b = 0.44, SE = 0.22, p = .06) were not statistically significant.” |  |

*Why est_E75 is the main estimate:* Reported in text as a specific finding.

### E76 — In T1, AI versus Control on differential perceived enjoyment of creativity and writing, for Group 2 (Native, Inexperienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E76 | main | text | regression |  |  |  |  |  |  |  | 0.44 | 0.44 | regression_coefficient | outcome_units | 0.22 |  | 0.06 | .06 |  |  | p. 8 ✓ “Specifically, in Group 2 (Native, Inexperienced), the changes in perceived value ( b = 0.31, SE = 0.24, p = .20) and enjoyment ( b = 0.44, SE = 0.22, p = .06) were not statistically significant.” |  |

*Why est_E76 is the main estimate:* Reported in text as a specific finding.

### E77 — In T1, AI versus Control on differential intellectual difficulty of creating and writing, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E78 — In T1, AI versus Control on differential required effort for creating and writing, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E79 — In T1, AI versus Control on differential perceived value of creativity and writing, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E80 — In T1, AI versus Control on differential perceived enjoyment of creativity and writing, for Group 3 (Non-Native, Experienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E80 | main | text | regression |  |  |  |  |  |  |  | 0.10 | 0.1 | regression_coefficient | outcome_units | 0.21 |  | 0.66 | .66 |  |  | p. 8 ✓ “Similarly, Group 3 (Non-native, Experienced) showed no significant change in enjoyment ( b = 0.10, SE = 0.21, p = .66).” |  |

*Why est_E80 is the main estimate:* Reported in text as a specific finding.

### E81 — In T1, AI versus Control on differential intellectual difficulty of creating and writing, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E82 — In T1, AI versus Control on differential required effort for creating and writing, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E83 — In T1, AI versus Control on differential perceived value of creativity and writing, for Group 4 (Native, Experienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E83 | main | text | regression |  |  |  |  |  |  |  | 0.06 | 0.06 | regression_coefficient | outcome_units | 0.18 |  | 0.73 | .73 |  |  | p. 8 ✓ “experience reported similar levels of perceived value ( b =   0.06, SE = 0.18, p = .73), enjoyment ( b =   0.12, SE = 0.25, p = .62), difficulty ( b =   0.05, SE = 0.21, p = .81), and effort ( b =   0.16, SE = 0.21, p = .45) both before and after completing the task” |  |

*Why est_E83 is the main estimate:* Reported in text as a specific finding.

### E84 — In T1, AI versus Control on differential perceived enjoyment of creativity and writing, for Group 4 (Native, Experienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E84 | main | text | regression |  |  |  |  |  |  |  | 0.12 | 0.12 | regression_coefficient | outcome_units | 0.25 |  | 0.62 | .62 |  |  | p. 8 ✓ “experience reported similar levels of perceived value ( b =   0.06, SE = 0.18, p = .73), enjoyment ( b =   0.12, SE = 0.25, p = .62), difficulty ( b =   0.05, SE = 0.21, p = .81), and effort ( b =   0.16, SE = 0.21, p = .45) both before and after completing the task” |  |

*Why est_E84 is the main estimate:* Reported in text as a specific finding.

### E85 — In T1, AI versus Control on differential intellectual difficulty of creating and writing, for Group 4 (Native, Experienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E85 | main | text | regression |  |  |  |  |  |  |  | 0.05 | 0.05 | regression_coefficient | outcome_units | 0.21 |  | 0.81 | .81 |  |  | p. 8 ✓ “experience reported similar levels of perceived value ( b =   0.06, SE = 0.18, p = .73), enjoyment ( b =   0.12, SE = 0.25, p = .62), difficulty ( b =   0.05, SE = 0.21, p = .81), and effort ( b =   0.16, SE = 0.21, p = .45) both before and after completing the task” |  |

*Why est_E85 is the main estimate:* Reported in text as a specific finding.

### E86 — In T1, AI versus Control on differential required effort for creating and writing, for Group 4 (Native, Experienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E86 | main | text | regression |  |  |  |  |  |  |  | 0.16 | 0.16 | regression_coefficient | outcome_units | 0.21 |  | 0.45 | .45 |  |  | p. 8 ✓ “experience reported similar levels of perceived value ( b =   0.06, SE = 0.18, p = .73), enjoyment ( b =   0.12, SE = 0.25, p = .62), difficulty ( b =   0.05, SE = 0.21, p = .81), and effort ( b =   0.16, SE = 0.21, p = .45) both before and after completing the task” |  |

*Why est_E86 is the main estimate:* Reported in text as a specific finding.

### E87 — In T1, AI versus Control on differential trust in using AI for creative writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E88 — In T1, AI versus Control on differential moral acceptance in using AI for creative writing, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E89 — In T1, AI versus Control on differential trust in using AI for creative writing, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E90 — In T1, AI versus Control on differential moral acceptance in using AI for creative writing, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E91 — In T1, AI versus Control on differential trust in using AI for creative writing, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E92 — In T1, AI versus Control on differential moral acceptance in using AI for creative writing, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E93 — In T1, AI versus Control on differential trust in using AI for creative writing, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E94 — In T1, AI versus Control on differential moral acceptance in using AI for creative writing, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E95 — In T1, AI versus Control on increase in moral acceptance (with vs. without transparency), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E95 | main | text | mean comparison |  | 1.83 |  |  | 1.05 |  |  |  |  | mean_difference | outcome_units |  | [0.36, 0.9] | 0.001 | < .001 | t (220) = 4.72 |  | p. 8 ✓ “The increase in moral acceptance (with vs. without transparency) was significantly larger in the control condition ( M = 1.83, SE = 0.12) compared to the AI condition ( M = 1.05, SE = 0.11), t (220) = 4.72, p < .001, 95 % CI [0.36, 0.90].” |  |

*Why est_E95 is the main estimate:* Reported in text as a main finding for moral acceptance and transparency.

### E96 — In T1, AI versus Control on group-level flexibility of creativity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E96 | main | text | mean comparison |  | 552 |  |  | 635 |  |  |  |  | mean_difference | outcome_units |  |  |  |  |  |  | p. 7 ✓ “The most pronounced difference is observed in the Task Treatment group ( Grp 9 in Fig. 5 ), where people using ChatGPT outperform the Control group in both Flexibility (635 vs. 552) and Frequency (442 vs. 313).” |  |

*Why est_E96 is the main estimate:* Reported in text as a specific finding for group-level flexibility.

### E97 — In T1, AI versus Control on group-level frequency of creativity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E97 | main | text | mean comparison |  | 313 |  |  | 442 |  |  |  |  | mean_difference | outcome_units |  |  |  |  |  |  | p. 7 ✓ “The most pronounced difference is observed in the Task Treatment group ( Grp 9 in Fig. 5 ), where people using ChatGPT outperform the Control group in both Flexibility (635 vs. 552) and Frequency (442 vs. 313).” |  |

*Why est_E97 is the main estimate:* Reported in text as a specific finding for group-level frequency.

### E98 — In T1, AI versus Control on group-level flexibility of creativity, for Group 1 (Non-Native, Inexperienced)

*No estimate mapped.*

### E99 — In T1, AI versus Control on group-level frequency of creativity, for Group 1 (Non-Native, Inexperienced)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E99 | main | text | mean comparison |  | 193 |  |  | 140 |  |  |  |  | mean_difference | outcome_units |  |  |  |  |  |  | p. 7 ✓ “In terms of frequency, participants in the AI conditions outperformed those in the control condition in most cases, with exceptions in two groups: Non-Native and Inexperienced (Grp 1 in Fig. 5 : 140 vs. 193)” |  |

*Why est_E99 is the main estimate:* Reported in text to highlight a specific finding for group-level frequency.

### E100 — In T1, AI versus Control on group-level flexibility of creativity, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E101 — In T1, AI versus Control on group-level frequency of creativity, for Group 2 (Native, Inexperienced)

*No estimate mapped.*

### E102 — In T1, AI versus Control on group-level flexibility of creativity, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E103 — In T1, AI versus Control on group-level frequency of creativity, for Group 3 (Non-Native, Experienced)

*No estimate mapped.*

### E104 — In T1, AI versus Control on group-level flexibility of creativity, for Group 4 (Native, Experienced)

*No estimate mapped.*

### E105 — In T1, AI versus Control on group-level frequency of creativity, for Group 4 (Native, Experienced)

*No estimate mapped.*

### Estimands without a number

- E1: Text states AI outperformed Control across all aspects for full sample, but prints no numbers.
- E2: Text states AI outperformed Control across all aspects for full sample, but prints no numbers.
- E3: Text states AI outperformed Control across all aspects for full sample, but prints no numbers.
- E4: Text states AI outperformed Control across all aspects for full sample, but prints no numbers.
- E5: Text states AI outperformed Control across all aspects for full sample, but prints no numbers.
- E6: Figure 2 presents results graphically without printing numbers.
- E7: Figure 2 presents results graphically without printing numbers.
- E8: Figure 2 presents results graphically without printing numbers.
- E9: Figure 2 presents results graphically without printing numbers.
- E10: Figure 2 presents results graphically without printing numbers.
- E12: Figure 2 presents results graphically without printing numbers.
- E13: Figure 2 presents results graphically without printing numbers.
- E15: Figure 2 presents results graphically without printing numbers.
- E16: Figure 2 presents results graphically without printing numbers.
- E17: Figure 2 presents results graphically without printing numbers.
- E18: Figure 2 presents results graphically without printing numbers.
- E20: Figure 2 presents results graphically without printing numbers.
- E21: Figure 2 presents results graphically without printing numbers.
- E22: Figure 2 presents results graphically without printing numbers.
- E23: Figure 2 presents results graphically without printing numbers.
- E24: Figure 2 presents results graphically without printing numbers.
- E25: Figure 2 presents results graphically without printing numbers.
- E26: Figure 3 presents results graphically without printing numbers.
- E27: Figure 3 presents results graphically without printing numbers.
- E28: Figure 3 presents results graphically without printing numbers.
- E29: Figure 3 presents results graphically without printing numbers.
- E30: Figure 3 presents results graphically without printing numbers.
- E31: Figure 3 presents results graphically without printing numbers.
- E32: Figure 3 presents results graphically without printing numbers.
- E33: Figure 3 presents results graphically without printing numbers.
- E34: Figure 3 presents results graphically without printing numbers.
- E35: Figure 3 presents results graphically without printing numbers.
- E36: Figure 3 presents results graphically without printing numbers.
- E37: Figure 3 presents results graphically without printing numbers.
- E38: Figure 3 presents results graphically without printing numbers.
- E39: Figure 3 presents results graphically without printing numbers.
- E40: Figure 3 presents results graphically without printing numbers.
- E41: Figure 3 presents results graphically without printing numbers.
- E42: Figure 3 presents results graphically without printing numbers.
- E43: Figure 3 presents results graphically without printing numbers.
- E44: Figure 3 presents results graphically without printing numbers.
- E45: Figure 3 presents results graphically without printing numbers.
- E46: Figure 3 presents results graphically without printing numbers.
- E47: Figure 3 presents results graphically without printing numbers.
- E48: Figure 3 presents results graphically without printing numbers.
- E49: Figure 3 presents results graphically without printing numbers.
- E50: Figure 3 presents results graphically without printing numbers.
- E51: Figure 3 presents results graphically without printing numbers.
- E52: Figure 3 presents results graphically without printing numbers.
- E53: Figure 3 presents results graphically without printing numbers.
- E54: Figure 3 presents results graphically without printing numbers.
- E55: Figure 3 presents results graphically without printing numbers.
- E56: Figure 4 presents results graphically without printing numbers.
- E57: Figure 4 presents results graphically without printing numbers.
- E58: Figure 4 presents results graphically without printing numbers.
- E59: Figure 4 presents results graphically without printing numbers.
- E60: Figure 4 presents results graphically without printing numbers.
- E61: Figure 4 presents results graphically without printing numbers.
- E62: Figure 4 presents results graphically without printing numbers.
- E63: Figure 4 presents results graphically without printing numbers.
- E64: Figure 4 presents results graphically without printing numbers.
- E65: Figure 4 presents results graphically without printing numbers.
- E66: Figure 4 presents results graphically without printing numbers.
- E67: Figure 4 presents results graphically without printing numbers.
- E68: Figure 4 presents results graphically without printing numbers.
- E69: Figure 4 presents results graphically without printing numbers.
- E70: Figure 4 presents results graphically without printing numbers.
- E71: Figure 6 presents results graphically without printing numbers.
- E72: Figure 6 presents results graphically without printing numbers.
- E73: Figure 6 presents results graphically without printing numbers.
- E74: Figure 6 presents results graphically without printing numbers.
- E77: Figure 6 presents results graphically without printing numbers.
- E78: Figure 6 presents results graphically without printing numbers.
- E79: Figure 6 presents results graphically without printing numbers.
- E81: Figure 6 presents results graphically without printing numbers.
- E82: Figure 6 presents results graphically without printing numbers.
- E87: Figure 6 presents results graphically without printing numbers.
- E88: Figure 6 presents results graphically without printing numbers.
- E89: Figure 6 presents results graphically without printing numbers.
- E90: Figure 6 presents results graphically without printing numbers.
- E91: Figure 6 presents results graphically without printing numbers.
- E92: Figure 6 presents results graphically without printing numbers.
- E93: Figure 6 presents results graphically without printing numbers.
- E94: Figure 6 presents results graphically without printing numbers.
- E98: Figure 5 presents results graphically without printing numbers.
- E100: Figure 5 presents results graphically without printing numbers.
- E101: Figure 5 presents results graphically without printing numbers.
- E102: Figure 5 presents results graphically without printing numbers.
- E103: Figure 5 presents results graphically without printing numbers.
- E104: Figure 5 presents results graphically without printing numbers.
- E105: Figure 5 presents results graphically without printing numbers.

### Effect estimates in the exhibits that belong to no estimand

- text, page 7: In T1, AI versus Control on group-level frequency of creativity, for Group 7 (Inexperienced)
- text, page 8: In T1, AI versus Control on differential moral acceptance, for full sample

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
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
| preregistration_id | "https://osf.io/dt5up" (p. 12 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | "other" [proposed: creativity and learning] (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 9 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study randomly assigns 225 UK university students recruited via Prolific to complete a creative writing task with or without ChatGPT. The research further categorizes participants post-hoc into subgroups based on how they self-reported interacting with the AI (AI-only, AI-led, Dyadic, Human-only)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Creative writing task — Describing uses for a hypothetical printer that can print anything in 2097 within a 10-minute time limit by writing a short piece." |
| task_label | "thinking_creatively" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants described uses for a hypothetical 2097 printer. Performance was evaluated on creativity (fluency/flexibility) and writing quality using Grammarly and LLM-assisted counting." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "current students studying at a university in the United Kingdom" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Kingdom"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "forbidden from using ChatGPT for the task" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "current students studying at a university in the United Kingdom" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Kingdom"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "explicitly asked to make sure they used ChatGPT for the task" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Human-only dyad" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "current students studying at a university in the United Kingdom" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Kingdom"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "did not use ChatGPT or any other digital tools for the task" (p. 6 ✓) |
| arm_notes | "This is an observational subgroup defined post-hoc based on reported usage." |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-only dyad" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "current students studying at a university in the United Kingdom" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Kingdom"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "entirely relied on ChatGPT to complete the task" (p. 6 ✓) |
| arm_notes | "Observational subgroup within the AI condition based on self-reported interaction." |
| ai_model | "ChatGPT" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI-led dyad" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "current students studying at a university in the United Kingdom" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Kingdom"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "primarily relied on ChatGPT to complete the task" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Human-AI-dyadic" |
| is_baseline | false |
| control_type | null (p. 6 ✗) |
| sample_population | "current students studying at a university in the United Kingdom" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Kingdom"] (p. 4 ✓) |
| n_arm | null (p. 6 ✗) |
| arm_description | "interacted actively with ChatGPT during the task" (p. 6 ✗) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✗) |
| ai_role | "open_ended_assistance" (p. 7 ✗) |
| ai_use_required | "required" (p. 7 ✗) |
| is_agentic | false (p. 7 ✗) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 28 result row(s) (14 reference-arm rows, 28 marked main). Quotes found: 126/133.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | frequency of creativity | Group 2 (Native, Inexperienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | frequency of creativity | Group 2 (Native, Inexperienced) |  | main | ✓ |  |  |  | 0.91 | 2.3 | 0.69 | text |
| T1 | C |  | unclarity of writing | Group 2 (Native, Inexperienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | unclarity of writing | Group 2 (Native, Inexperienced) |  | main | ✓ |  |  |  | 1.30 | 1.9 | 0.51 | text |
| T1 | C |  | unclarity of writing | Group 3 (Non-Native, Experienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | unclarity of writing | Group 3 (Non-Native, Experienced) |  | main | ✓ |  |  |  | 2.30 | 1.5 | 0.14 | text |
| T1 | C |  | differential perceived value of creativity and writing | Group 2 (Native, Inexperienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | differential perceived value of creativity and writing | Group 2 (Native, Inexperienced) |  | main | ✓ |  |  |  | 0.31 | 0.24 | 0.2 | text |
| T1 | C |  | differential perceived enjoyment of creativity and writing | Group 2 (Native, Inexperienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | differential perceived enjoyment of creativity and writing | Group 2 (Native, Inexperienced) |  | main | ✓ |  |  |  | 0.44 | 0.22 | 0.06 | text |
| T1 | C |  | differential perceived enjoyment of creativity and writing | Group 3 (Non-Native, Experienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | differential perceived enjoyment of creativity and writing | Group 3 (Non-Native, Experienced) |  | main | ✓ |  |  |  | 0.10 | 0.21 | 0.66 | text |
| T1 | C |  | differential perceived value of creativity and writing | Group 4 (Native, Experienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | differential perceived value of creativity and writing | Group 4 (Native, Experienced) |  | main | ✓ |  |  |  | 0.06 | 0.18 | 0.73 | text |
| T1 | C |  | differential perceived enjoyment of creativity and writing | Group 4 (Native, Experienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | differential perceived enjoyment of creativity and writing | Group 4 (Native, Experienced) |  | main | ✓ |  |  |  | 0.12 | 0.25 | 0.62 | text |
| T1 | C |  | differential intellectual difficulty of creating and writing | Group 4 (Native, Experienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | differential intellectual difficulty of creating and writing | Group 4 (Native, Experienced) |  | main | ✓ |  |  |  | 0.05 | 0.21 | 0.81 | text |
| T1 | C |  | differential required effort for creating and writing | Group 4 (Native, Experienced) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | differential required effort for creating and writing | Group 4 (Native, Experienced) |  | main | ✓ |  |  |  | 0.16 | 0.21 | 0.45 | text |
| T1 | C |  | increase in moral acceptance (with vs. without transparency) | full sample |  | reference | ✓ |  | 1.83 |  |  |  |  | text |
| T1 | T1 | C | increase in moral acceptance (with vs. without transparency) | full sample |  | main | ✓ |  | 1.05 |  |  |  | < .001 | text |
| T1 | C |  | group-level flexibility of creativity | full sample |  | reference | ✓ |  | 552 |  |  |  |  | text |
| T1 | T1 | C | group-level flexibility of creativity | full sample |  | main | ✓ |  | 635 |  |  |  |  | text |
| T1 | C |  | group-level frequency of creativity | full sample |  | reference | ✓ |  | 313 |  |  |  |  | text |
| T1 | T1 | C | group-level frequency of creativity | full sample |  | main | ✓ |  | 442 |  |  |  |  | text |
| T1 | C |  | group-level frequency of creativity | Group 1 (Non-Native, Inexperienced) |  | reference | ✓ |  | 193 |  |  |  |  | text |
| T1 | T1 | C | group-level frequency of creativity | Group 1 (Non-Native, Inexperienced) |  | main | ✓ |  | 140 |  |  |  |  | text |

### Checks: 7 failing, 104 warnings

- **fail** `tasks[0].arms[5].control_type` quote_not_found: quote not found in the PDF text (p. 6): "Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)"
- **fail** `tasks[0].arms[5].n_arm` quote_not_found: quote not found in the PDF text (p. 6): "Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)"
- **fail** `tasks[0].arms[5].arm_description` quote_not_found: quote not found in the PDF text (p. 6): "Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)"
- **fail** `tasks[0].arms[5].ai_model` quote_not_found: quote not found in the PDF text (p. 7): "Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)"
- **fail** `tasks[0].arms[5].ai_role` quote_not_found: quote not found in the PDF text (p. 7): "Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)"
- **fail** `tasks[0].arms[5].ai_use_required` quote_not_found: quote not found in the PDF text (p. 7): "Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)"
- **fail** `tasks[0].arms[5].is_agentic` quote_not_found: quote not found in the PDF text (p. 7): "Human-AI-dyadic (participants who interacted actively with ChatGPT during the task)"
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O12
- …
