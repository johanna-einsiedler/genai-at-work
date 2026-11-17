# Split extraction, a trial — Does a general-purpose large language model improve physicians’ clinical reasoning? (a3204a47fc83)

Four passes run 2026-11-17 09:22 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 131,658 input and 93,697 output tokens, about $1.39. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical vignettes (Indonesia) | Physicians completed 4-5 clinical patient vignettes and a follow-up survey to assess clinical reasoning and AI tool perceptions. | 81 resident physicians in Indonesia | p. 11 ✓ “Through university networks in the participating institutions, we recruited 249 physicians to complete 4-5 clinical patent vignettes in controlled environments...” |
| T2 | Clinical vignettes (Kenya) | Physicians completed 4-5 clinical patient vignettes and a follow-up survey to assess clinical reasoning and AI tool perceptions. | 60 resident physicians in Kenya | p. 11 ✓ “...Kenya enrolled 60 residents (30 intervention, 30 control) with a median of 11 years...” |
| T3 | Clinical vignettes (Netherlands) | Physicians completed 4-5 clinical patient vignettes and a follow-up survey to assess clinical reasoning and AI tool perceptions. | 109 physicians in the Netherlands | p. 11 ✓ “...and the Netherlands enrolled 109 participants (50 intervention, 58 control), comprising mostly residents (84%) alongside some attendings (16%)...” |
| T4 | Clinical vignettes (Pooled cross-country) | Cross-country pooled data of physicians completing clinical vignettes to estimate differences in the AI effect across locations. | Physicians in Indonesia, Kenya, and the Netherlands | p. 15 ✓ “Table 3 reports on the statistical significance of cross-country differences.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Indonesia Control | Completed clinical vignettes without access to an LLM, internet search, or traditional scientific manuals. | Resident physicians in Indonesia | 40 | p. 11 ✓ “Indonesia enrolled 81 residents (41 intervention, 40 control) with a median of approximately 13 years since starting medical education...” | p. 11 ✓ “Indonesia enrolled 81 residents (41 intervention, 40 control) with a median of approximately 13 years since starting medical education...” |
| T1 | T1 |  |  | Indonesia Intervention | Completed clinical vignettes with access to GPT-4o, with prompting instructions. | Resident physicians in Indonesia | 41 | p. 11 ✓ “Indonesia enrolled 81 residents (41 intervention, 40 control) with a median of approximately 13 years since starting medical education...” | p. 11 ✓ “Indonesia enrolled 81 residents (41 intervention, 40 control) with a median of approximately 13 years since starting medical education...” |
| C2 | T2 | yes | no_ai_concurrent | Kenya Control | Completed clinical vignettes without access to an LLM, internet search, or traditional scientific manuals. | Resident physicians in Kenya | 30 | p. 11 ✓ “...Kenya enrolled 60 residents (30 intervention, 30 control) with a median of 11 years...” | p. 11 ✓ “...Kenya enrolled 60 residents (30 intervention, 30 control) with a median of 11 years...” |
| T2 | T2 |  |  | Kenya Intervention | Completed clinical vignettes with access to GPT-4o, with prompting instructions. | Resident physicians in Kenya | 30 | p. 11 ✓ “...Kenya enrolled 60 residents (30 intervention, 30 control) with a median of 11 years...” | p. 11 ✓ “...Kenya enrolled 60 residents (30 intervention, 30 control) with a median of 11 years...” |
| C3 | T3 | yes | no_ai_concurrent | Netherlands Control | Completed clinical vignettes without access to an LLM, internet search, or traditional scientific manuals. | Physicians in the Netherlands | 58 | p. 11 ✓ “...and the Netherlands enrolled 109 participants (50 intervention, 58 control), comprising mostly residents (84%) alongside some attendings (16%)...” | p. 11 ✓ “...and the Netherlands enrolled 109 participants (50 intervention, 58 control), comprising mostly residents (84%) alongside some attendings (16%)...” |
| T3 | T3 |  |  | Netherlands Intervention | Completed clinical vignettes with access to GPT-4o, with prompting instructions. | Physicians in the Netherlands | 50 | p. 11 ✓ “...and the Netherlands enrolled 109 participants (50 intervention, 58 control), comprising mostly residents (84%) alongside some attendings (16%)...” | p. 11 ✓ “...and the Netherlands enrolled 109 participants (50 intervention, 58 control), comprising mostly residents (84%) alongside some attendings (16%)...” |
| C4 | T1, T2, T3 | yes | ai_alone | LLM Alone (Zero-shot) | Vignette cases inputted exactly as shown to physicians into GPT-4o just once. | AI model output |  |  | p. 16 ✓ “To assess the baseline performance of the LLM alone, we input the vignette cases exactly as they were shown to physicians into GPT-4o just once, using no fine-tuned prompting (i.e. zero shot learning).” |
| C5 | T1, T2, T3 | yes | none | No Comparison | Descriptive measurement without comparison group. | Intervention group participants |  |  | p. 13 ✓ “Second, intervention group participants reported on whether using the LLM made their diagnostic work faster, easier, and more effective” |
| T4 | T1 |  |  | High Usage (Indonesia) | High LLM usage (above median). | Resident physicians in Indonesia with high LLM usage |  |  | p. 16 ✓ “We then classified participants into two subgroups, based on the median value for each country. If the participant was above the median, they were classified into a High Usage subgroup, if they used below, they were classified into a Low Usage subgroup.” |
| C6 | T1 | yes | other | Low Usage (Indonesia) | Low LLM usage (below median). | Resident physicians in Indonesia with low LLM usage |  |  | p. 16 ✓ “We then classified participants into two subgroups, based on the median value for each country. If the participant was above the median, they were classified into a High Usage subgroup, if they used below, they were classified into a Low Usage subgroup.” |
| T5 | T2 |  |  | High Usage (Kenya) | High LLM usage (above median). | Resident physicians in Kenya with high LLM usage |  |  | p. 16 ✓ “We then classified participants into two subgroups, based on the median value for each country. If the participant was above the median, they were classified into a High Usage subgroup, if they used below, they were classified into a Low Usage subgroup.” |
| C7 | T2 | yes | other | Low Usage (Kenya) | Low LLM usage (below median). | Resident physicians in Kenya with low LLM usage |  |  | p. 16 ✓ “We then classified participants into two subgroups, based on the median value for each country. If the participant was above the median, they were classified into a High Usage subgroup, if they used below, they were classified into a Low Usage subgroup.” |
| T6 | T3 |  |  | High Usage (Netherlands) | High LLM usage (above median). | Physicians in the Netherlands with high LLM usage |  |  | p. 16 ✓ “We then classified participants into two subgroups, based on the median value for each country. If the participant was above the median, they were classified into a High Usage subgroup, if they used below, they were classified into a Low Usage subgroup.” |
| C8 | T3 | yes | other | Low Usage (Netherlands) | Low LLM usage (below median). | Physicians in the Netherlands with low LLM usage |  |  | p. 16 ✓ “We then classified participants into two subgroups, based on the median value for each country. If the participant was above the median, they were classified into a High Usage subgroup, if they used below, they were classified into a Low Usage subgroup.” |
| C9 | T4 | yes | no_ai_concurrent | Pooled Control | Completed clinical vignettes without LLM access. | Pooled control physicians across countries | 128 |  | p. 15 ✓ “Table 3 reports on the statistical significance of cross-country differences.” |
| T7 | T4 |  |  | Pooled Intervention | Completed clinical vignettes with LLM access. | Pooled intervention physicians across countries | 121 |  | p. 15 ✓ “Table 3 reports on the statistical significance of cross-country differences.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Percent correct score per vignette | Percentage (%) | up | performance | rating | productivity_quality | output | Open-ended participant responses were independently graded by two reviewers using locally adapted rubrics. | p. 13 ✓ “The primary outcome was calculated as the weighted sum of present items divided by the weighted sum of total possible items, creating a percent correct score per vignette.” |
| O2 | Inter-quartile Range (IQR) of scores | Percentage points | neutral | performance | dispersion | performance_dispersion | output | Calculated from the distribution of percent correct scores. | p. 14 ✓ “In Indonesia, we found a larger dispersion of scores or Inter-quartile Range (IQR) for physicians with access (17.7%) compared to those without (10.1%).” |
| O3 | Difference between the lowest and highest scores | Percentage points | neutral | performance | dispersion | performance_dispersion | output | Calculated from the distribution of percent correct scores. | p. 14 ✓ “In the Indonesian sample, the difference between the lowest and the highest scorers was greater for those with access (49.5%) than without (42.2%) (See Table 2) .” |
| O4 | Standard deviation of scores | Percentage points | neutral | performance | dispersion | performance_dispersion | output | Calculated from the distribution of percent correct scores. | p. 14 ✓ “Standard deviations were larger for physicians with access in Indonesia (12.9) compared to those without (9.5)...” |
| O5 | Agreement with 'My occupation is at risk of being replaced by Generative AI in the next 10 years' | Scale/Distribution of responses | neutral | subjective |  | secondary_outcome | worker | Self-reported on a follow-up survey. | p. 19 ✓ “In response to the statement: “My occupation is at the risk of being replaced by Generative AI in the next 10 years,” most doctors in all three countries disagreed with the statement” |
| O6 | Agreement with 'Generative AI will make workers in my occupation more productive in the next 5 years' | Scale/Distribution of responses | up | subjective |  | secondary_outcome | worker | Self-reported on a follow-up survey. | p. 20 ✓ “The majority of doctors in all three countries agreed with the statement, “Generative AI will make workers in my occupation more productive in the next 5 years”” |
| O7 | Agreement with 'Using Generative AI at work will reduce my stress' | Scale/Distribution of responses | up | subjective |  | secondary_outcome | worker | Self-reported on a follow-up survey. | p. 21 ✓ “Another dimension of perceived usefulness is whether the doctors agree with the statement, “Using Generative AI at work will reduce my stress.” (See Figure 7).” |
| O8 | Agreement with 'using the chatbot improved my performance in this experiment' | Scale/Distribution of responses | up | subjective |  | secondary_outcome | worker | Self-reported on a follow-up survey by the intervention group. | p. 22 ✓ “Figure 8. Responses to “using the chatbot improved my performance in this experiment”, Indonesia and Kenya only” |
| O9 | Agreement with 'using the chatbot was useful in providing diagnosis' | Scale/Distribution of responses | up | subjective |  | secondary_outcome | worker | Self-reported on a follow-up survey by the intervention group. | p. 22 ✓ “With respect to the tasks that it was most useful for, doctors in Indonesia and Kenya overwhelmingly reported that it was useful for diagnoses (see Figure 9].” |
| O10 | Percentage of steps per vignette for which the participant made use of the LLM | Percentage (%) | up | behaviour |  | adoption_usage | worker | Recorded through the online environment interface. | p. 16 ✓ “We used the average of the percentage of steps per vignette for which the participant made use of the LLM.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Figure 2, Table 2 | In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Percent correct score per vignette, for Full sample | p. 14 ✓ “The results of the experiment demonstrated that overall physicians in all three countries “with access” to the LLM performed better than those without access.” |
| E2 | T1 | T4 vs C6 | O1 | Full sample |  | dose |  | Figure 3 | In Clinical vignettes (Indonesia), High Usage (Indonesia) versus Low Usage (Indonesia) on Percent correct score per vignette, for Full sample | p. 16 ✓ “Figure 3 reports the estimated additional score difference between the high and low use groups.” |
| E3 | T1 | T1 vs C4 | O1 | Highest scoring physicians |  | human_ai_vs_ai |  |  | In Clinical vignettes (Indonesia), Indonesia Intervention versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians | p. 16 ✓ “In Indonesia, the LLM scored 66.7%, putting it below the 90th percentile (69.4%).” |
| E4 | T1 | C vs C4 | O1 | Highest scoring physicians |  | human_ai_vs_ai |  |  | In Clinical vignettes (Indonesia), Indonesia Control versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians | p. 16 ✓ “the model outperformed the highest-scoring physicians who did not have access to an LLM in Indonesia (LLM=66.7%, Best Physician=59.8%)” |
| E5 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 2, Figure 2 | In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Inter-quartile Range (IQR) of scores, for Full sample | p. 14 ✓ “In Indonesia, we found a larger dispersion of scores or Inter-quartile Range (IQR) for physicians with access (17.7%) compared to those without (10.1%).” |
| E6 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Difference between the lowest and highest scores, for Full sample | p. 14 ✓ “In the Indonesian sample, the difference between the lowest and the highest scorers was greater for those with access (49.5%) than without (42.2%) (See Table 2) .” |
| E7 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Standard deviation of scores, for Full sample | p. 14 ✓ “Standard deviations were larger for physicians with access in Indonesia (12.9) compared to those without (9.5)...” |
| E8 | T1 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Figure 5 | In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Agreement with 'My occupation is at risk of being replaced by Generative AI in the next 10 years', for Full sample | p. 19 ✓ “In response to the statement: “My occupation is at the risk of being replaced by Generative AI in the next 10 years,” most doctors in all three countries disagreed with the statement... In Indonesia and Kenya, these sentiments were slightly stronger amongst the treatment group than the control group” |
| E9 | T1 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Figure 6 | In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Agreement with 'Generative AI will make workers in my occupation more productive in the next 5 years', for Full sample | p. 20 ✓ “The majority of doctors in all three countries agreed with the statement, “Generative AI will make workers in my occupation more productive in the next 5 years,” with the treatment group responding slightly more positively in Kenya and the Netherlands” |
| E10 | T1 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Agreement with 'Using Generative AI at work will reduce my stress', for Full sample | p. 21 ✓ “For this question, doctors in the Netherlands, particularly in the treatment group, are overwhelmingly neutral... In Indonesia and Kenya, on the other hand, most doctors agreed that it would reduce their stress.” |
| E11 | T1 | T1 vs C5 | O8 | Full sample |  | other |  | Figure 8 | In Clinical vignettes (Indonesia), Indonesia Intervention versus No Comparison on Agreement with 'using the chatbot improved my performance in this experiment', for Full sample | p. 21 ✓ “The doctors were also asked about their perceptions about the overall usefulness of the LLM in improving performance... In Indonesia, 60% agreed...” |
| E12 | T1 | T1 vs C5 | O9 | Full sample |  | other |  | Figure 9 | In Clinical vignettes (Indonesia), Indonesia Intervention versus No Comparison on Agreement with 'using the chatbot was useful in providing diagnosis', for Full sample | p. 22 ✓ “With respect to the tasks that it was most useful for, doctors in Indonesia and Kenya overwhelmingly reported that it was useful for diagnoses (see Figure 9].” |
| E13 | T1 | T1 vs C5 | O10 | Full sample |  | other |  | Figure 3 | In Clinical vignettes (Indonesia), Indonesia Intervention versus No Comparison on Percentage of steps per vignette for which the participant made use of the LLM, for Full sample | p. 16 ✓ “For Indonesia, the median use was for 44% of steps (IQR 0.19 to 0.83) the lowest in our sample” |
| E14 | T2 | T2 vs C2 | O1 | Full sample |  | ai_vs_no_ai |  | Figure 2, Table 2 | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Percent correct score per vignette, for Full sample | p. 14 ✓ “The results of the experiment demonstrated that overall physicians in all three countries “with access” to the LLM performed better than those without access.” |
| E15 | T2 | T5 vs C7 | O1 | Full sample |  | dose |  | Figure 3 | In Clinical vignettes (Kenya), High Usage (Kenya) versus Low Usage (Kenya) on Percent correct score per vignette, for Full sample | p. 16 ✓ “In Kenya, the estimated difference was 8.4%.” |
| E16 | T2 | T2 vs C4 | O1 | Highest scoring physicians |  | human_ai_vs_ai |  |  | In Clinical vignettes (Kenya), Kenya Intervention versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians | p. 16 ✓ “In Kenya, the LLM scored 70.2%, putting it below the 75th percentile (72.4%).” |
| E17 | T2 | C2 vs C4 | O1 | Highest scoring physicians |  | human_ai_vs_ai |  |  | In Clinical vignettes (Kenya), Kenya Control versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians | p. 16 ✓ “the model outperformed the highest-scoring physicians who did not have access... Kenya (LLM=70.2%, Best Physician=64.5%)” |
| E18 | T2 | T2 vs C2 | O1 | Internal Medicine specialists |  | ai_vs_no_ai |  | Figure 4 | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Percent correct score per vignette, for Internal Medicine specialists | p. 17 ✓ “The estimated mean difference for the internal medicine subgroup in Kenya is 10.7, while for the physicians in other specialisations the effect is 20.4.” |
| E19 | T2 | T2 vs C2 | O1 | Other specialisations |  | ai_vs_no_ai |  | Figure 4 | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Percent correct score per vignette, for Other specialisations | p. 17 ✓ “The estimated mean difference for the internal medicine subgroup in Kenya is 10.7, while for the physicians in other specialisations the effect is 20.4.” |
| E20 | T2 | T2 vs C2 | O1 | Internal Medicine specialists vs Other specialisations |  | interaction |  | Figure 4 | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Percent correct score per vignette, for Internal Medicine specialists vs Other specialisations | p. 17 ✓ “This indicates that LLM access may reduce performance variability between internal medicine specialists and non-specialists.” |
| E21 | T2 | T2 vs C2 | O2 | Full sample |  | ai_vs_no_ai |  | Table 2, Figure 2 | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Inter-quartile Range (IQR) of scores, for Full sample | p. 14 ✓ “In contrast, for the Kenyan samples the dispersion (IQR) was narrower for those with access (9.7%) compared to those without (16.9%).” |
| E22 | T2 | T2 vs C2 | O3 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Difference between the lowest and highest scores, for Full sample | p. 15 ✓ “In Kenya, we detected a similar difference for those with access (39.9%) compared to those without (37.4%).” |
| E23 | T2 | T2 vs C2 | O4 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Standard deviation of scores, for Full sample | p. 14 ✓ “Standard deviations were broadly similar in Kenya.” |
| E24 | T2 | T2 vs C2 | O5 | Full sample |  | ai_vs_no_ai |  | Figure 5 | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Agreement with 'My occupation is at risk of being replaced by Generative AI in the next 10 years', for Full sample | p. 19 ✓ “In response to the statement: “My occupation is at the risk of being replaced by Generative AI in the next 10 years,” most doctors in all three countries disagreed with the statement... In Indonesia and Kenya, these sentiments were slightly stronger amongst the treatment group than the control group” |
| E25 | T2 | T2 vs C2 | O6 | Full sample |  | ai_vs_no_ai |  | Figure 6 | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Agreement with 'Generative AI will make workers in my occupation more productive in the next 5 years', for Full sample | p. 20 ✓ “The majority of doctors in all three countries agreed with the statement, “Generative AI will make workers in my occupation more productive in the next 5 years,” with the treatment group responding slightly more positively in Kenya and the Netherlands” |
| E26 | T2 | T2 vs C2 | O7 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Agreement with 'Using Generative AI at work will reduce my stress', for Full sample | p. 21 ✓ “For this question, doctors in the Netherlands, particularly in the treatment group, are overwhelmingly neutral... In Indonesia and Kenya, on the other hand, most doctors agreed that it would reduce their stress.” |
| E27 | T2 | T2 vs C5 | O8 | Full sample |  | other |  | Figure 8 | In Clinical vignettes (Kenya), Kenya Intervention versus No Comparison on Agreement with 'using the chatbot improved my performance in this experiment', for Full sample | p. 21 ✓ “The doctors were also asked about their perceptions about the overall usefulness of the LLM in improving performance... Kenyan doctors were also overwhelmingly positive” |
| E28 | T2 | T2 vs C5 | O9 | Full sample |  | other |  | Figure 9 | In Clinical vignettes (Kenya), Kenya Intervention versus No Comparison on Agreement with 'using the chatbot was useful in providing diagnosis', for Full sample | p. 22 ✓ “With respect to the tasks that it was most useful for, doctors in Indonesia and Kenya overwhelmingly reported that it was useful for diagnoses (see Figure 9].” |
| E29 | T2 | T2 vs C5 | O10 | Full sample |  | other |  | Figure 3 | In Clinical vignettes (Kenya), Kenya Intervention versus No Comparison on Percentage of steps per vignette for which the participant made use of the LLM, for Full sample | p. 16 ✓ “Kenya had the highest use, using it on average for 93% of steps (IQR 0.78 to 0.97)” |
| E30 | T3 | T3 vs C3 | O1 | Full sample |  | ai_vs_no_ai |  | Figure 2, Table 2 | In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Percent correct score per vignette, for Full sample | p. 14 ✓ “The results of the experiment demonstrated that overall physicians in all three countries “with access” to the LLM performed better than those without access.” |
| E31 | T3 | T6 vs C8 | O1 | Full sample |  | dose |  | Figure 3 | In Clinical vignettes (Netherlands), High Usage (Netherlands) versus Low Usage (Netherlands) on Percent correct score per vignette, for Full sample | p. 16 ✓ “In the Netherlands, the difference was 7.5%.” |
| E32 | T3 | T3 vs C4 | O1 | Highest scoring physicians |  | human_ai_vs_ai |  |  | In Clinical vignettes (Netherlands), Netherlands Intervention versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians | p. 16 ✓ “While, in the Netherlands the LLM scored 74.2%, putting it above the 90th percentile (72.9%), but below the 95th percentile (77.4%).” |
| E33 | T3 | C3 vs C4 | O1 | Highest scoring physicians |  | human_ai_vs_ai |  |  | In Clinical vignettes (Netherlands), Netherlands Control versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians | p. 16 ✓ “the model outperformed the highest-scoring physicians who did not have access... the Netherlands (LLM=74.2%, Best Physician=64.4%).” |
| E34 | T3 | T3 vs C3 | O2 | Full sample |  | ai_vs_no_ai |  | Table 2, Figure 2 | In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Inter-quartile Range (IQR) of scores, for Full sample | p. 14 ✓ “In the Netherlands, we observed a similar IQR for those with access (10.8%) to those without (9%).” |
| E35 | T3 | T3 vs C3 | O3 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Difference between the lowest and highest scores, for Full sample | p. 18 ✓ “ILO Working Paper 175 for the Netherlands, where the difference for those with access (55.9%) was larger than for those without (25.4” |
| E36 | T3 | T3 vs C3 | O4 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Standard deviation of scores, for Full sample | p. 14 ✓ “...and also for those with access in the Netherlands (10.9) compared to without (6.5).” |
| E37 | T3 | T3 vs C3 | O5 | Full sample |  | ai_vs_no_ai |  | Figure 5 | In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Agreement with 'My occupation is at risk of being replaced by Generative AI in the next 10 years', for Full sample | p. 19 ✓ “In response to the statement: “My occupation is at the risk of being replaced by Generative AI in the next 10 years,” most doctors in all three countries disagreed with the statement; views were even more sanguine in the Netherlands...” |
| E38 | T3 | T3 vs C3 | O6 | Full sample |  | ai_vs_no_ai |  | Figure 6 | In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Agreement with 'Generative AI will make workers in my occupation more productive in the next 5 years', for Full sample | p. 20 ✓ “The majority of doctors in all three countries agreed with the statement, “Generative AI will make workers in my occupation more productive in the next 5 years,” with the treatment group responding slightly more positively in Kenya and the Netherlands” |
| E39 | T3 | T3 vs C3 | O7 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Agreement with 'Using Generative AI at work will reduce my stress', for Full sample | p. 21 ✓ “For this question, doctors in the Netherlands, particularly in the treatment group, are overwhelmingly neutral... ” |
| E40 | T3 | T3 vs C5 | O10 | Full sample |  | other |  | Figure 3 | In Clinical vignettes (Netherlands), Netherlands Intervention versus No Comparison on Percentage of steps per vignette for which the participant made use of the LLM, for Full sample | p. 16 ✓ “physicians in the Netherlands used it in 68% of steps (IQR 0.44 to 0.88).” |
| E41 | T4 | T7 vs C9 | O1 | Indonesia vs Kenya |  | interaction |  | Table 3 | In Clinical vignettes (Pooled cross-country), Pooled Intervention versus Pooled Control on Percent correct score per vignette, for Indonesia vs Kenya | p. 15 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5% and a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3%.” |
| E42 | T4 | T7 vs C9 | O1 | Indonesia vs The Netherlands |  | interaction |  | Table 3 | In Clinical vignettes (Pooled cross-country), Pooled Intervention versus Pooled Control on Percent correct score per vignette, for Indonesia vs The Netherlands | p. 15 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5% and a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3%.” |
| E43 | T4 | T7 vs C9 | O1 | Kenya vs The Netherlands |  | interaction |  | Table 3 | In Clinical vignettes (Pooled cross-country), Pooled Intervention versus Pooled Control on Percent correct score per vignette, for Kenya vs The Netherlands | p. 15 ✓ “We found a significant reduction in the cross-country difference in mean physicians scores between the Kenyan and Dutch samples (-10.8%).” |

## b. The exhibits as printed

### Table 1 (p. 11) — Baseline Characteristics

Cells found on the page: 36/36 (table_cells).

|  | Indonesia Intervention | Indonesia Control | Kenya Intervention | Kenya Control | Netherlands Intervention | Netherlands Control |
|---|---|---|---|---|---|---|
| Career Stage |  |  |  |  |  |  |
| Attending | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 8 (16%) | 9 (16%) |
| Resident | 41 (100%) | 40 (100%) | 30 (100%) | 30 (100%) | 42 (84%) | 49 (84%) |
| Specialty |  |  |  |  |  |  |
| Internal/Family | 41 (100%) | 40 (100%) | 18 (60%) | 9 (30%) | 50 (100%) | 58 (100%) |
| Other | 41 (100%) | 40 (100%) | 30 (100%) | 30 (100%) | 50 (100%) | 58 (100%) |
| Years Since Start of Medical Education |  |  |  |  |  |  |
| Mean (SD) | 12.9 (3) | 13 (3.5) | 11.8 (3) | 11.8 (3.9) | 14.6 (8.8) | 13.3 (8) |
| Median(IQR) | 13 (12-15) | 13 (11.5-14) | 11 (10-13) | 11 (9-13) | 11 (9-15) | 11 (9-13) |

### Table 2 (p. 15) — Scores of those doctors “without access” and those “with access”

Cells found on the page: 18/18 (table_cells).

|  | Without Access | With Access |
|---|---|---|
| Indonesia |  |  |
| Mean score (Std. Dev) | 39.2 (9.5) | 49.9 (12.9) |
| Median score (IQR) | 38.9 (34.4-44.5) | 49.0 (39.7-57.4) |
| Min-Max diff. (Min-Max) | 42.2 (17.6-59.8) | 49.5 (27.1-76.6) |
| Kenya |  |  |
| Mean score (Std. Dev) | 47.0 (10.0) | 65.0 (10.4) |
| Median score (IQR) | 48.1 (37.8-54.7) | 66.8 (62.7-72.4) |
| Min-Max diff. (Min-Max) | 37.4 (27.1-64.5) | 39.9 (41-80.9) |
| The Netherlands |  |  |
| Mean score (Std. Dev) | 54.2 (6.5) | 61.4 (10.9) |
| Median score (IQR) | 55.5 (50.6-59.6) | 61.9 (57.9-68.7) |
| Min-Max diff. (Min-Max) | 25.4 (39-64.4) | 55.9 (24.4-80.3) |

### Table 3 (p. 15) — Cross-country differences in scores

Cells found on the page: 3/3 (table_cells).

|  |  |
|---|---|
| Indonesia - Kenya | 7.3% (95% CI: 0.1 to 14.5, p=0.05) |
| Indonesia - The Netherlands ভর্তি | -3.5% (95% CI: -9.6 to 2.5, p=0.25) |
| Kenya - The Netherlands | -10.8% (95% CI: -17 to -4.6, p<0.001) |

### Table A.1 (p. 31) — Potential task automation score and justification, Generalist Medical Practitioner (ISCO 2211)

Cells found on the page: 11/11 (table_cells).

| Tasks of Generalist Medical Practitioner (2211) | Score | Justification summary1 |
|---|---|---|
| Conducting physical examinations of patients and interviewing them and their families to determine their health status; | 0.155 | Primarily a hands-on, human-centric task requiring significant medical expertise, interpersonal skills, and real-time decision-making. Generative AI could potentially assist with some aspects, such as summarizing patient history or generating preliminary reports based on symptoms. |
| Ordering laboratory tests, X-rays and other diagnostic procedures and analysing findings to determine the nature of disorders or illnesses; | 0.35 | Requires significant expertise and clinical judgment. Generative AI can aid in the processing and analysis of medical data, suggesting preliminary interpretations or highlighting potential issues based on extensive data sets. However, the nuanced understanding of patient history, symptoms, and complex medical data needed for accurate diagnosis remains largely dependent on human expertise. |
| Providing continuing medical care for patients including prescribing, administering, counselling on and monitoring curative treatments and preventive measures; | 0.215 | Requires a high degree of medical expertise, clinical judgment, and interpersonal skills. While Generative AI could potentially assist with certain administrative tasks (e.g., accessing patient records, generating summaries of medical literature), the core aspects of this task—diagnosis, treatment planning, patient interaction, and monitoring—demand human expertise and cannot be fully automated. |
| Performing surgery and other clinical procedures; | 0.13 | Requires precise manual dexterity, real-time decision-making, and patient interaction—all areas where Generative AI currently offers minimal direct automation potential. While AI might assist in pre-operative planning, data analysis, and supporting decision-making processes, the core surgical activities remain fundamentally human-centric. |
| Advising individuals, families and communities on health, nutrition and lifestyle which aid prevention or treatment of disease and disorders; | 0.31 | Involves significant human interaction, personalized guidance, and adaptability, which are challenging for Generative AI to fully automate. However, AI can play a supportive role in providing content and data analysis. |
| Providing referrals to patients and families for specialized care in hospitals, rehabilitation centres or other types of health care centres; | 0.31 | Involves clinical assessment and referral decisions based on patient-specific factors. AI may assist with information retrieval and administrative streamlining, but decision authority remains with the physician. |
| Identifying, managing and providing referrals for complications before, during and after childbirth; | 0.22 | Requires diagnosis, risk assessment and personalised care planning under uncertainty. GenAI can assist with information retrieval, but core clinical judgment remains essential. |
| Recording patients' medical information and history and exchanging information with specialist practitioners and other health workers as required for continuing medical care; | 0.355 | While Generative AI can assist with data entry, summarizing patient histories, and potentially generating standardized reports, it cannot replace the human element of clinical judgment, patient interaction, and the need to handle sensitive medical information responsibly. Considering the balance between automatable and non-automatable aspects, the score reflects a moderate potential for automation, acknowledging AI's supportive role but emphasizing the continued importance of human medical professionals. |
| Reporting births, deaths and notifiable diseases to government authorities to meet legal and professional requirements; | 0.373 | Includes structured reporting and compliance activities where AI can support drafting and data processing. Human judgment remains necessary to ensure accuracy, legal compliance and case interpretation. |
| Conducting research in human health and medical services and disseminating the findings such as through scientific reports | 0.478 | Involves several steps amenable to Generative AI assistance but also retains crucial elements requiring human expertise. The task requires human oversight to ensure accuracy, interpret complex data, and provide nuanced insights, though there is potential for AI to contribute to the writing and data analysis aspects. |
| Planning and participating in programmes designed to prevent the occurrence and spread of common diseases. | 0.313 | Generative AI can assist in aspects like generating educational materials, analyzing epidemiological data, and potentially optimizing resource allocation. However, the crucial elements of program design, implementation, and adaptation to specific contexts require human expertise and judgment. |

*Notes:* 1 From Gmyrek et al. 2025. See full justifications in 4-digit scores here: https://github.com/pgmyrek/2025_GenAI_scores_ISCO08

### Figure 1 (p. 8) — Distribution of Potential Task Automation Scores in 6-Digit Medical Occupations in Poland

Distribution of potential task automation scores

### Figure 2 (p. 14) — Performance results of physicians with LLM access compared with those without LLM access, Indonesia, Kenya and the Netherlands

Performance results of physicians with and without LLM access

### Figure 3 (p. 17) — Physician performance with LLM depending on degree of usage

Physician performance with LLM depending on degree of usage

### Figure 4 (p. 18) — Performance of physicians in internal medicine and other specializations

Performance of physicians in internal medicine and other specializations

### Figure 5 (p. 20) — Responses to “my occupation is at risk of being replaced by Generative AI”

Responses to occupation replacement risk

### Figure 6 (p. 20) — Responses to “Generative AI will make workers in my occupation more productive”

Responses to productivity increase

### Figure 7 (p. 21) — Responses to “using Generative AI at work will reduce my stress”

Responses to stress reduction

### Figure 8 (p. 22) — Responses to “using the chatbot improved my performance in this experiment”, Indonesia and Kenya only

Responses to performance improvement

### Figure 9 (p. 23) — Responses to “using the chatbot was useful in providing diagnosis”, Indonesia and Kenya only

Responses to usefulness in diagnosis

### Numbers stated in the text

- p. 9 ✓ “By 2030, the World Health Organization estimates a shortfall of roughly 11 million healthcare workers, with the burden concentrated in low and lower-middle-income countries (WHO, 2024).” — Shortfall of healthcare workers
- p. 10 ✓ “The average potential task automation score for generalist medical practitioner (2211) at 0.29 is relatively low, compared with other ISCO-08 occupations in the ILO index.” — Task automation score for generalist medical practitioners
- p. 10 ✓ “Dispersion across tasks is also limited (standard deviation of 0.1), indicating that exposure to GenAI is not driven by a small subset of highly automatable tasks but rather reflects the overall structure of medical work.” — Standard deviation of task automation score
- p. 11 ✓ “Through university networks in the participating institutions, we recruited 249 physicians to complete 4-5 clinical patent vignettes in controlled environments: computer labs in Indonesia and the Netherlands, and educational consultation rooms in Kenya.” — Number of recruited physicians and vignettes
- p. 11 ✓ “Table 1 reports sample characteristics for participants recruited across the three sites, Indonesia enrolled 81 residents (41 intervention, 40 control) with a median of approximately 13 years since starting medical education; Kenya enrolled 60 residents (30 intervention, 30 control) with a median of 11 years; and the Netherlands enrolled 109 participants (50 intervention, 58 control), comprising mostly residents (84%) alongside some attendings (16%), with a median of 11 years since starting medical education.” — Sample characteristics and assignment by country
- p. 12 ✓ “Participants across all three countries reported high levels of agreement: 89% in Indonesia, 92% in Kenya, and 94% in the Netherlands.” — Agreement that patient cases were representative
- p. 13 ✓ “Graders were recruited through university networks and included recently graduated internal medicine physicians in Indonesia (n=11) and Kenya (n=4), and final-year medical students in the Netherlands (n=8).” — Number of graders per country
- p. 14 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18%, followed by Indonesia 10.7% and the Netherlands 7.2%.” — Score difference between physicians with and without LLM access
- p. 14 ✓ “In Indonesia, we found a larger dispersion of scores or Inter-quartile Range (IQR) for physicians with access (17.7%) compared to those without (10.1%).” — Score dispersion for Indonesian physicians
- p. 14 ✓ “In contrast, for the Kenyan samples the dispersion (IQR) was narrower for those with access (9.7%) compared to those without (16.9%).” — Score dispersion for Kenyan physicians
- p. 14 ✓ “In the Netherlands, we observed a similar IQR for those with access (10.8%) to those without (9%).” — Score dispersion for Dutch physicians
- p. 14 ✓ “Standard deviations were larger for physicians with access in Indonesia (12.9) compared to those without (9.5) and also for those with access in the Netherlands (10.9) compared to without (6.5).” — Standard deviations of scores
- p. 14 ✓ “In the Indonesian sample, the difference between the lowest and the highest scorers was greater for those with access (49.5%) than without (42.2%) (See Table 2).” — Min-max score difference in Indonesia
- p. 18 ✓ “ILO Working Paper 175 for the Netherlands, where the difference for those with access (55.9%) was larger than for those without (25.4” — Min-max score difference in the Netherlands
- p. 15 ✓ “In Kenya, we detected a similar difference for those with access (39.9%) compared to those without (37.4%).” — Min-max score difference in Kenya
- p. 15 ✓ “Intriguingly, in the Netherlands, we found the lowest scores in the group with access (24.4%).” — Lowest score in the Netherlands with access
- p. 15 ✓ “Investigating cross-country differences, we found that physicians without LLM access had the lowest mean score in Indonesia (39.2%), followed by those in Kenya (47%) and in the Netherlands (54.2%).” — Mean scores without LLM access
- p. 15 ✓ “For those with access, we found the lowest mean score in Indonesia (49.9%), followed by the Netherlands (61.4%), and Kenya (65%).” — Mean scores with LLM access
- p. 15 ✓ “We found a significant reduction in the cross-country difference in mean physicians scores between the Kenyan and Dutch samples (-10.8%).” — Reduction in cross-country difference
- p. 15 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5% and a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3%.” — Cross-country differences
- p. 16 ✓ “Returning to Figure 2, we see that the model outperformed the highest-scoring physicians who did not have access to an LLM in Indonesia (LLM=66.7%, Best Physician=59.8%), Kenya (LLM=70.2%, Best Physician=64.5%), and the Netherlands (LLM=74.2%, Best Physician=64.4%).” — LLM benchmark vs best physicians without access
- p. 16 ✓ “In Indonesia, the LLM scored 66.7%, putting it below the 90th percentile (69.4%).” — LLM performance percentile in Indonesia
- p. 16 ✓ “In Kenya, the LLM scored 70.2%, putting it below the 75th percentile (72.4%).” — LLM performance percentile in Kenya
- p. 16 ✓ “While, in the Netherlands the LLM scored 74.2%, putting it above the 90th percentile (72.9%), but below the 95th percentile (77.4%).” — LLM performance percentile in the Netherlands
- p. 16 ✓ “For Indonesia, the median use was for 44% of steps (IQR 0.19 to 0.83) the lowest in our sample; Kenya had the highest use, using it on average for 93% of steps (IQR 0.78 to 0.97); physicians in the Netherlands used it in 68% of steps (IQR 0.44 to 0.88).” — Median LLM usage per vignette step
- p. 16 ✓ “In Indonesia, we found that the High Usage sub-group scored higher than the Low Usage subgroup on our vignettes by 16.1%.” — Score difference by usage subgroup in Indonesia
- p. 16 ✓ “In Kenya, the estimated difference was 8.4%. In the Netherlands, the difference was 7.5%.” — Score difference by usage subgroup in Kenya and Netherlands
- p. 17 ✓ “The estimated mean difference for the internal medicine subgroup in Kenya is 10.7, while for the physicians in other specialisations the effect is 20.4.” — Mean difference in scores by specialisation in Kenya
- p. 19 ✓ “In addition, in-depth, qualitative interviews were undertaken with 15 doctors in Indonesia and 19 doctors in Kenya.” — Qualitative interview sample size
- p. 21 ✓ “In Indonesia, 60% agreed and 10% strongly agreed with the statement that it improved performance, whereas 10% disagreed.” — Perceived improvement in performance in Indonesia
- p. 21 ✓ “Kenyan doctors were also overwhelmingly positive with 70% agreeing, 10% strongly agreeing and 10% disagreeing.” — Perceived improvement in performance in Kenya
- p. 22 ✓ “For the question on whether it “was useful”, 80% of Indonesian and Kenyan doctors agreed or strongly agreed with the statement.” — Perceived usefulness of LLM
- p. 23 ✓ “Yes, it’s quite helpful. But around 20% of the responses don’t seem accurate, and when we cross-check manually, the answers often don’t match.” — Perceived inaccuracy rate of LLM
- p. 26 ✓ “The study demonstrates that LLM access produced the largest performance improvement in Kenya (+18 percentage points) and reduced cross-country gaps in average physician scores.” — LLM access performance improvement in Kenya
- p. 27 ✓ “Even among frontier proprietary models, benchmarking on clinically derived electronic health record tasks reveals substantial performance ceilings, with the best-performing model achieving a 70 per cent success rate across 300 physician-written scenarios underscoring that the gap between open-weight alternatives and proprietary systems compounds an already incomplete level of reliability (Jiang et al, 2025).” — AI benchmark success rate on clinical scenarios
- p. 28 ✓ “A systematic review of 24 studies evaluating demographic disparities in medical LLMs found measurable biases in over 90 per cent of cases examined (Omar et al., 2025).” — Prevalence of demographic bias in medical LLMs

## c. The estimates mapped to the estimands

### E1 — In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Percent correct score per vignette, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 2, panel Indonesia, row Mean score (Std. Dev) | Difference in means | 40 | 39.2 | 9.5 | 41 | 49.9 | 12.9 | 81 | 10.7% | 10.7 | mean_difference | percentage points |  |  |  |  |  |  | p. 15 ✓ “Mean score (Std. Dev) 39.2 (9.5) 49.9 (12.9)” | p. 14 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18%, followed by Indonesia 10.7% and the Netherlands 7.2%.” |

*Why E1_main is the main estimate:* Main result reported in the text and Table 2 for Indonesia.

### E2 — In Clinical vignettes (Indonesia), High Usage (Indonesia) versus Low Usage (Indonesia) on Percent correct score per vignette, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | text | Difference between high and low usage subgroups |  |  |  |  |  |  |  | 16.1% | 16.1 | mean_difference | percentage points |  |  |  |  |  |  | p. 16 ✓ “In Indonesia, we found that the High Usage sub-group scored higher than the Low Usage subgroup on our vignettes by 16.1%.” |  |

*Why E2_main is the main estimate:* Stated in the text as the main difference between high and low usage subgroups in Indonesia.

### E3 — In Clinical vignettes (Indonesia), Indonesia Intervention versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians

*No estimate mapped.*

### E4 — In Clinical vignettes (Indonesia), Indonesia Control versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | text | Comparison of LLM benchmark to best physician without access |  | 66.7 |  |  | 59.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “the model outperformed the highest-scoring physicians who did not have access to an LLM in Indonesia (LLM=66.7%, Best Physician=59.8%)” |  |

*Why E4_main is the main estimate:* Text compares best physician without access to LLM alone.

### E5 — In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Inter-quartile Range (IQR) of scores, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 2, panel Indonesia, row Median score (IQR) | Comparison of Inter-quartile Range |  | 10.1 |  |  | 17.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Median score (IQR) 38.9 (34.4-44.5) 49.0 (39.7-57.4)” | p. 14 ✓ “In Indonesia, we found a larger dispersion of scores or Inter-quartile Range (IQR) for physicians with access (17.7%) compared to those without (10.1%).” |

*Why E5_main is the main estimate:* IQR comparison reported in Table 2 and the text.

### E6 — In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Difference between the lowest and highest scores, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 2, panel Indonesia, row Min-Max diff. (Min-Max) | Comparison of Min-Max difference |  | 42.2 |  |  | 49.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Min-Max diff. (Min-Max) 42.2 (17.6-59.8) 49.5 (27.1-76.6)” | p. 14 ✓ “In the Indonesian sample, the difference between the lowest and the highest scorers was greater for those with access (49.5%) than without (42.2%) (See Table 2).” |

*Why E6_main is the main estimate:* Min-max difference reported in Table 2 and the text.

### E7 — In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Standard deviation of scores, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 2, panel Indonesia, row Mean score (Std. Dev) | Comparison of Standard Deviation |  | 9.5 |  |  | 12.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Mean score (Std. Dev) 39.2 (9.5) 49.9 (12.9)” | p. 14 ✓ “Standard deviations were larger for physicians with access in Indonesia (12.9) compared to those without (9.5)” |

*Why E7_main is the main estimate:* SD comparison reported in Table 2 and the text.

### E8 — In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Agreement with 'My occupation is at risk of being replaced by Generative AI in the next 10 years', for Full sample

*No estimate mapped.*

### E9 — In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Agreement with 'Generative AI will make workers in my occupation more productive in the next 5 years', for Full sample

*No estimate mapped.*

### E10 — In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Agreement with 'Using Generative AI at work will reduce my stress', for Full sample

*No estimate mapped.*

### E11 — In Clinical vignettes (Indonesia), Indonesia Intervention versus No Comparison on Agreement with 'using the chatbot improved my performance in this experiment', for Full sample

*No estimate mapped.*

### E12 — In Clinical vignettes (Indonesia), Indonesia Intervention versus No Comparison on Agreement with 'using the chatbot was useful in providing diagnosis', for Full sample

*No estimate mapped.*

### E13 — In Clinical vignettes (Indonesia), Indonesia Intervention versus No Comparison on Percentage of steps per vignette for which the participant made use of the LLM, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | text | Median LLM usage per vignette step |  |  |  |  | 44 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “For Indonesia, the median use was for 44% of steps (IQR 0.19 to 0.83) the lowest in our sample;” |  |

*Why E13_main is the main estimate:* Descriptive usage statistic reported in the text.

### E14 — In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Percent correct score per vignette, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table 2, panel Kenya, row Mean score (Std. Dev) | Difference in means | 30 | 47.0 | 10.0 | 30 | 65.0 | 10.4 | 60 | 18% | 18 | mean_difference | percentage points |  |  |  |  |  |  | p. 15 ✓ “Mean score (Std. Dev) 47.0 (10.0) 65.0 (10.4)” | p. 14 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18%” |

*Why E14_main is the main estimate:* Main result reported in the text and Table 2 for Kenya.

### E15 — In Clinical vignettes (Kenya), High Usage (Kenya) versus Low Usage (Kenya) on Percent correct score per vignette, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | text | Difference between high and low usage subgroups |  |  |  |  |  |  |  | 8.4% | 8.4 | mean_difference | percentage points |  |  |  |  |  |  | p. 16 ✓ “In Kenya, the estimated difference was 8.4%.” |  |

*Why E15_main is the main estimate:* Stated in the text as the difference between high and low usage subgroups in Kenya.

### E16 — In Clinical vignettes (Kenya), Kenya Intervention versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians

*No estimate mapped.*

### E17 — In Clinical vignettes (Kenya), Kenya Control versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | text | Comparison of LLM benchmark to best physician without access |  | 70.2 |  |  | 64.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “Kenya (LLM=70.2%, Best Physician=64.5%)” |  |

*Why E17_main is the main estimate:* Text compares best physician without access to LLM alone.

### E18 — In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Percent correct score per vignette, for Internal Medicine specialists

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | text | Difference in means for internal medicine subgroup |  |  |  |  |  |  |  | 10.7 | 10.7 | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “The estimated mean difference for the internal medicine subgroup in Kenya is 10.7” |  |

*Why E18_main is the main estimate:* Stated in the text for the Internal Medicine subgroup in Kenya.

### E19 — In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Percent correct score per vignette, for Other specialisations

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | text | Difference in means for other specialisations subgroup |  |  |  |  |  |  |  | 20.4 | 20.4 | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “while for the physicians in other specialisations the effect is 20.4.” |  |

*Why E19_main is the main estimate:* Stated in the text for the other specialisations subgroup in Kenya.

### E20 — In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Percent correct score per vignette, for Internal Medicine specialists vs Other specialisations

*No estimate mapped.*

### E21 — In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Inter-quartile Range (IQR) of scores, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table 2, panel Kenya, row Median score (IQR) | Comparison of Inter-quartile Range |  | 16.9 |  |  | 9.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Median score (IQR) 48.1 (37.8-54.7) 66.8 (62.7-72.4)” | p. 14 ✓ “for the Kenyan samples the dispersion (IQR) was narrower for those with access (9.7%) compared to those without (16.9%).” |

*Why E21_main is the main estimate:* IQR comparison reported in Table 2 and the text.

### E22 — In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Difference between the lowest and highest scores, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table 2, panel Kenya, row Min-Max diff. (Min-Max) | Comparison of Min-Max difference |  | 37.4 |  |  | 39.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Min-Max diff. (Min-Max) 37.4 (27.1-64.5) 39.9 (41-80.9)” | p. 15 ✓ “In Kenya, we detected a similar difference for those with access (39.9%) compared to those without (37.4%).” |

*Why E22_main is the main estimate:* Min-max difference reported in Table 2 and the text.

### E23 — In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Standard deviation of scores, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table 2, panel Kenya, row Mean score (Std. Dev) | Comparison of Standard Deviation |  | 10.0 |  |  | 10.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Mean score (Std. Dev) 47.0 (10.0) 65.0 (10.4)” |  |

*Why E23_main is the main estimate:* SD comparison reported in Table 2 and the text.

### E24 — In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Agreement with 'My occupation is at risk of being replaced by Generative AI in the next 10 years', for Full sample

*No estimate mapped.*

### E25 — In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Agreement with 'Generative AI will make workers in my occupation more productive in the next 5 years', for Full sample

*No estimate mapped.*

### E26 — In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Agreement with 'Using Generative AI at work will reduce my stress', for Full sample

*No estimate mapped.*

### E27 — In Clinical vignettes (Kenya), Kenya Intervention versus No Comparison on Agreement with 'using the chatbot improved my performance in this experiment', for Full sample

*No estimate mapped.*

### E28 — In Clinical vignettes (Kenya), Kenya Intervention versus No Comparison on Agreement with 'using the chatbot was useful in providing diagnosis', for Full sample

*No estimate mapped.*

### E29 — In Clinical vignettes (Kenya), Kenya Intervention versus No Comparison on Percentage of steps per vignette for which the participant made use of the LLM, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | text | Median LLM usage per vignette step |  |  |  |  | 93 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “Kenya had the highest use, using it on average for 93% of steps (IQR 0.78 to 0.97);” |  |

*Why E29_main is the main estimate:* Descriptive usage statistic reported in the text.

### E30 — In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Percent correct score per vignette, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table 2, panel The Netherlands, row Mean score (Std. Dev) | Difference in means | 58 | 54.2 | 6.5 | 50 | 61.4 | 10.9 | 108 | 7.2% | 7.2 | mean_difference | percentage points |  |  |  |  |  |  | p. 15 ✓ “Mean score (Std. Dev) 54.2 (6.5) 61.4 (10.9)” | p. 14 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18%, followed by Indonesia 10.7% and the Netherlands 7.2%.” |

*Why E30_main is the main estimate:* Main result reported in the text and Table 2 for the Netherlands.

### E31 — In Clinical vignettes (Netherlands), High Usage (Netherlands) versus Low Usage (Netherlands) on Percent correct score per vignette, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | text | Difference between high and low usage subgroups |  |  |  |  |  |  |  | 7.5% | 7.5 | mean_difference | percentage points |  |  |  |  |  |  | p. 16 ✓ “In the Netherlands, the difference was 7.5%.” |  |

*Why E31_main is the main estimate:* Stated in the text as the difference between high and low usage subgroups in the Netherlands.

### E32 — In Clinical vignettes (Netherlands), Netherlands Intervention versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians

*No estimate mapped.*

### E33 — In Clinical vignettes (Netherlands), Netherlands Control versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | text | Comparison of LLM benchmark to best physician without access |  | 74.2 |  |  | 64.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “the Netherlands (LLM=74.2%, Best Physician=64.4%)” |  |

*Why E33_main is the main estimate:* Text compares best physician without access to LLM alone.

### E34 — In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Inter-quartile Range (IQR) of scores, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | Table 2, panel The Netherlands, row Median score (IQR) | Comparison of Inter-quartile Range |  | 9.0 |  |  | 10.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Median score (IQR) 55.5 (50.6-59.6) 61.9 (57.9-68.7)” | p. 14 ✓ “In the Netherlands, we observed a similar IQR for those with access (10.8%) to those without (9%).” |

*Why E34_main is the main estimate:* IQR comparison reported in Table 2 and the text.

### E35 — In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Difference between the lowest and highest scores, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | Table 2, panel The Netherlands, row Min-Max diff. (Min-Max) | Comparison of Min-Max difference |  | 25.4 |  |  | 55.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Min-Max diff. (Min-Max) 25.4 (39-64.4) 55.9 (24.4-80.3)” | p. 18 ✓ “ILO Working Paper 175 for the Netherlands, where the difference for those with access (55.9%) was larger than for those without (25.4” |

*Why E35_main is the main estimate:* Min-max difference reported in Table 2 and the text.

### E36 — In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Standard deviation of scores, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | Table 2, panel The Netherlands, row Mean score (Std. Dev) | Comparison of Standard Deviation |  | 6.5 |  |  | 10.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Mean score (Std. Dev) 54.2 (6.5) 61.4 (10.9)” | p. 14 ✓ “also for those with access in the Netherlands (10.9) compared to without (6.5).” |

*Why E36_main is the main estimate:* SD comparison reported in Table 2 and the text.

### E37 — In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Agreement with 'My occupation is at risk of being replaced by Generative AI in the next 10 years', for Full sample

*No estimate mapped.*

### E38 — In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Agreement with 'Generative AI will make workers in my occupation more productive in the next 5 years', for Full sample

*No estimate mapped.*

### E39 — In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Agreement with 'Using Generative AI at work will reduce my stress', for Full sample

*No estimate mapped.*

### E40 — In Clinical vignettes (Netherlands), Netherlands Intervention versus No Comparison on Percentage of steps per vignette for which the participant made use of the LLM, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_main | main | text | Median LLM usage per vignette step |  |  |  |  | 68 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “physicians in the Netherlands used it in 68% of steps (IQR 0.44 to 0.88).” |  |

*Why E40_main is the main estimate:* Descriptive usage statistic reported in the text.

### E41 — In Clinical vignettes (Pooled cross-country), Pooled Intervention versus Pooled Control on Percent correct score per vignette, for Indonesia vs Kenya

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_main | main | Table 3, row Indonesia - Kenya | Difference-in-differences across countries |  |  |  |  |  |  |  | 7.3% | 7.3 | difference_in_differences | percentage points |  | [0.1, 14.5] | 0.05 |  |  |  | p. 15 ✓ “Indonesia - Kenya 7.3% (95% CI: 0.1 to 14.5, p=0.05)” | p. 15 ✓ “and a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3%.” |

*Why E41_main is the main estimate:* Main interaction result in Table 3.

### E42 — In Clinical vignettes (Pooled cross-country), Pooled Intervention versus Pooled Control on Percent correct score per vignette, for Indonesia vs The Netherlands

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_main | main | Table 3, row Indonesia - The Netherlands ভর্তি | Difference-in-differences across countries |  |  |  |  |  |  |  | -3.5% | -3.5 | difference_in_differences | percentage points |  | [-9.6, 2.5] | 0.25 |  |  |  | p. 15 ✓ “Indonesia - The Netherlands ভর্তি -3.5% (95% CI: -9.6 to 2.5, p=0.25)” | p. 15 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5%” |

*Why E42_main is the main estimate:* Main interaction result in Table 3.

### E43 — In Clinical vignettes (Pooled cross-country), Pooled Intervention versus Pooled Control on Percent correct score per vignette, for Kenya vs The Netherlands

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_main | main | Table 3, row Kenya - The Netherlands | Difference-in-differences across countries |  |  |  |  |  |  |  | -10.8% | -10.8 | difference_in_differences | percentage points |  | [-17.0, -4.6] |  | <0.001 |  |  | p. 15 ✓ “Kenya - The Netherlands -10.8% (95% CI: -17 to -4.6, p<0.001)” | p. 15 ✓ “We found a significant reduction in the cross-country difference in mean physicians scores between the Kenyan and Dutch samples (-10.8%).” |

*Why E43_main is the main estimate:* Main interaction result in Table 3.

### Estimands without a number

- E3: The text compares the AI performance to the 90th percentile of human physicians with AI access but does not provide a direct difference or estimate for this specific estimand.
- E8: Figure 5 is a bar chart providing visual distributions without printing numerical estimates or percentages for the differences.
- E9: Figure 6 is a bar chart providing visual distributions without printing numerical estimates or percentages for the differences.
- E10: Figure 7 is a bar chart providing visual distributions without printing numerical estimates or percentages for the differences.
- E11: The text mentions that '60% agreed and 10% strongly agreed' but does not present a single clean point estimate for the whole arm.
- E12: The text mentions '80% of Indonesian and Kenyan doctors agreed or strongly agreed' but combines the countries and does not provide an isolated estimate.
- E16: The text compares the AI performance to the 75th percentile of human physicians with AI access but does not provide a true mean estimate.
- E20: The text states the effects for the Internal Medicine subgroup and the other specialisations subgroup, but a formal interaction term is not estimated.
- E24: Figure 5 is a bar chart providing visual distributions without printing numerical estimates or percentages for the differences.
- E25: Figure 6 is a bar chart providing visual distributions without printing numerical estimates or percentages for the differences.
- E26: Figure 7 is a bar chart providing visual distributions without printing numerical estimates or percentages for the differences.
- E27: The text states '70% agreeing, 10% strongly agreeing' but does not present a single point estimate for the whole arm.
- E28: The text states '80% of Indonesian and Kenyan doctors agreed or strongly agreed' but combines the countries and does not provide an isolated estimate.
- E32: The text compares the AI performance to the 95th percentile of human physicians with AI access but does not provide a direct difference or estimate for this specific estimand.
- E37: Figure 5 is a bar chart providing visual distributions without printing numerical estimates or percentages for the differences.
- E38: Figure 6 is a bar chart providing visual distributions without printing numerical estimates or percentages for the differences.
- E39: Figure 7 is a bar chart providing visual distributions without printing numerical estimates or percentages for the differences.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 12 ✓) |
| research_design | "lab_rct" (p. 13 ✓) |
| identification_strategy | "random_assignment" (p. 13 ✓) |
| experimental_design | "across_person" (p. 14 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["experimental_data"] (p. 13 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 249 (p. 13 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 12 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 12 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Clinical vignettes (Indonesia)" |
| task_label | "problem_solving_reasoning" (p. 14 ✓) |
| soc_major_group | "29" (p. 10 ✓) |
| task_structure | "open_ended" (p. 14 ✓) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Indonesia Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "residents" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["Indonesia"] (p. 13 ✓) |
| n_arm | 40 (p. 11 ✓) |
| arm_description | "Completed clinical vignettes without access to an LLM, internet search, or traditional scientific manuals." (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Indonesia Intervention" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "residents" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["Indonesia"] (p. 13 ✓) |
| n_arm | 41 (p. 11 ✓) |
| arm_description | "Completed clinical vignettes with access to GPT-4o, with prompting instructions." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o via the OpenAI API" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "LLM Alone (Zero-shot)" |
| is_baseline | true |
| control_type | "ai_alone" (p. 16 ✓) |
| sample_population | "LLM alone" (p. 18 ✓) |
| sample_population_type | "other" [proposed: AI model] (p. 18 ✓) |
| sample_expertise | "not_applicable" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["online, unspecified"] (p. 18 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Vignette cases inputted exactly as shown to physicians into GPT-4o just once." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 18 ✓) |
| ai_role | "ai_only" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "No Comparison" |
| is_baseline | true |
| control_type | "none" (p. 13 ✓) |
| sample_population | "Intervention group participants" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Indonesia"] (p. 15 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Descriptive measurement without comparison group." (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "High Usage (Indonesia)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "High Usage subgroup" (p. 18 ✓) |
| sample_population_type | "professionals_in_domain" (p. 18 ✓) |
| sample_expertise | "expert" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["Indonesia"] (p. 18 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "High LLM usage (above median)." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o via the OpenAI API" (p. 18 ✓) |
| ai_role | "open_ended_assistance" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Low Usage (Indonesia)" |
| is_baseline | true |
| control_type | "other" (p. 16 ✓) |
| sample_population | "Low Usage subgroup" (p. 18 ✓) |
| sample_population_type | "professionals_in_domain" (p. 18 ✓) |
| sample_expertise | "expert" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["Indonesia"] (p. 18 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Low LLM usage (below median)." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o via the OpenAI API" (p. 18 ✓) |
| ai_role | "open_ended_assistance" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Clinical vignettes (Kenya)" |
| task_label | "problem_solving_reasoning" (p. 14 ✓) |
| soc_major_group | "29" (p. 10 ✓) |
| task_structure | "open_ended" (p. 14 ✓) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Kenya Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "residents" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["Kenya"] (p. 13 ✓) |
| n_arm | 30 (p. 11 ✓) |
| arm_description | "Completed clinical vignettes without access to an LLM, internet search, or traditional scientific manuals." (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Kenya Intervention" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "residents" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["Kenya"] (p. 13 ✓) |
| n_arm | 30 (p. 11 ✓) |
| arm_description | "Completed clinical vignettes with access to GPT-4o, with prompting instructions." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o via the OpenAI API" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "LLM Alone (Zero-shot)" |
| is_baseline | true |
| control_type | "ai_alone" (p. 16 ✓) |
| sample_population | "LLM alone" (p. 18 ✓) |
| sample_population_type | "other" [proposed: AI model] (p. 18 ✓) |
| sample_expertise | "not_applicable" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["online, unspecified"] (p. 18 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Vignette cases inputted exactly as shown to physicians into GPT-4o just once." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 18 ✓) |
| ai_role | "ai_only" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "No Comparison" |
| is_baseline | true |
| control_type | "none" (p. 13 ✓) |
| sample_population | "Intervention group participants" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Kenya"] (p. 15 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Descriptive measurement without comparison group." (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "High Usage (Kenya)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "High Usage subgroup" (p. 18 ✓) |
| sample_population_type | "professionals_in_domain" (p. 18 ✓) |
| sample_expertise | "expert" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["Kenya"] (p. 18 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "High LLM usage (above median)." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o via the OpenAI API" (p. 18 ✓) |
| ai_role | "open_ended_assistance" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Low Usage (Kenya)" |
| is_baseline | true |
| control_type | "other" (p. 16 ✓) |
| sample_population | "Low Usage subgroup" (p. 18 ✓) |
| sample_population_type | "professionals_in_domain" (p. 18 ✓) |
| sample_expertise | "expert" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["Kenya"] (p. 18 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Low LLM usage (below median)." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o via the OpenAI API" (p. 18 ✓) |
| ai_role | "open_ended_assistance" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Clinical vignettes (Netherlands)" |
| task_label | "problem_solving_reasoning" (p. 14 ✓) |
| soc_major_group | "29" (p. 10 ✓) |
| task_structure | "open_ended" (p. 14 ✓) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Netherlands Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "participants" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["Netherlands"] (p. 13 ✓) |
| n_arm | 58 (p. 11 ✓) |
| arm_description | "Completed clinical vignettes without access to an LLM, internet search, or traditional scientific manuals." (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Netherlands Intervention" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "participants" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["Netherlands"] (p. 13 ✓) |
| n_arm | 50 (p. 11 ✓) |
| arm_description | "Completed clinical vignettes with access to GPT-4o, with prompting instructions." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o via the OpenAI API" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "LLM Alone (Zero-shot)" |
| is_baseline | true |
| control_type | "ai_alone" (p. 16 ✓) |
| sample_population | "LLM alone" (p. 18 ✓) |
| sample_population_type | "other" [proposed: AI model] (p. 18 ✓) |
| sample_expertise | "not_applicable" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["online, unspecified"] (p. 18 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Vignette cases inputted exactly as shown to physicians into GPT-4o just once." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 18 ✓) |
| ai_role | "ai_only" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "No Comparison" |
| is_baseline | true |
| control_type | "none" (p. 13 ✓) |
| sample_population | "Intervention group participants" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Netherlands"] (p. 15 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Descriptive measurement without comparison group." (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "High Usage (Netherlands)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "High Usage subgroup" (p. 18 ✓) |
| sample_population_type | "professionals_in_domain" (p. 18 ✓) |
| sample_expertise | "expert" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["Netherlands"] (p. 18 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "High LLM usage (above median)." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o via the OpenAI API" (p. 18 ✓) |
| ai_role | "open_ended_assistance" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Low Usage (Netherlands)" |
| is_baseline | true |
| control_type | "other" (p. 16 ✓) |
| sample_population | "Low Usage subgroup" (p. 18 ✓) |
| sample_population_type | "professionals_in_domain" (p. 18 ✓) |
| sample_expertise | "expert" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["Netherlands"] (p. 18 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Low LLM usage (below median)." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o via the OpenAI API" (p. 18 ✓) |
| ai_role | "open_ended_assistance" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Clinical vignettes (Pooled cross-country)" |
| task_label | "problem_solving_reasoning" (p. 14 ✓) |
| soc_major_group | "29" (p. 10 ✓) |
| task_structure | "open_ended" (p. 14 ✓) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | null |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Pooled Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 15 ✓) |
| sample_population | "physicians" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["Indonesia", "Kenya", "Netherlands"] (p. 13 ✓) |
| n_arm | 128 (p. 15 ✓) |
| arm_description | "Completed clinical vignettes without LLM access." (p. 15 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Pooled Intervention" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "physicians" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["Indonesia", "Kenya", "Netherlands"] (p. 13 ✓) |
| n_arm | 121 (p. 15 ✓) |
| arm_description | "Completed clinical vignettes with LLM access." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o via the OpenAI API" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

## The assembled record and its checks

4 task(s), 20 arm(s), 52 result row(s) (26 reference-arm rows, 52 marked main). Quotes found: 347/347.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Percent correct score per vignette | Full sample |  | reference | ✓ | 40 | 39.2 | 9.5 |  |  |  | Table 2, panel Indonesia, row Mean score (Std. Dev) |
| T1 | T1 | C | Percent correct score per vignette | Full sample |  | main | ✓ | 41 | 49.9 | 12.9 | 10.7% |  |  | Table 2, panel Indonesia, row Mean score (Std. Dev) |
| T1 | C6 |  | Percent correct score per vignette | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T4 | C6 | Percent correct score per vignette | Full sample |  | main | ✓ |  |  |  | 16.1% |  |  | text |
| T1 | C4 |  | Percent correct score per vignette | Highest scoring physicians |  | reference | ✓ |  | 66.7 |  |  |  |  | text |
| T1 | C | C4 | Percent correct score per vignette | Highest scoring physicians |  | main | ✓ |  | 59.8 |  |  |  |  | text |
| T1 | C |  | Inter-quartile Range (IQR) of scores | Full sample |  | reference | ✓ |  | 10.1 |  |  |  |  | Table 2, panel Indonesia, row Median score (IQR) |
| T1 | T1 | C | Inter-quartile Range (IQR) of scores | Full sample |  | main | ✓ |  | 17.7 |  |  |  |  | Table 2, panel Indonesia, row Median score (IQR) |
| T1 | C |  | Difference between the lowest and highest scores | Full sample |  | reference | ✓ |  | 42.2 |  |  |  |  | Table 2, panel Indonesia, row Min-Max diff. (Min-Max) |
| T1 | T1 | C | Difference between the lowest and highest scores | Full sample |  | main | ✓ |  | 49.5 |  |  |  |  | Table 2, panel Indonesia, row Min-Max diff. (Min-Max) |
| T1 | C |  | Standard deviation of scores | Full sample |  | reference | ✓ |  | 9.5 |  |  |  |  | Table 2, panel Indonesia, row Mean score (Std. Dev) |
| T1 | T1 | C | Standard deviation of scores | Full sample |  | main | ✓ |  | 12.9 |  |  |  |  | Table 2, panel Indonesia, row Mean score (Std. Dev) |
| T1 | C5 |  | Percentage of steps per vignette for which the participant made use of the LLM | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C5 | Percentage of steps per vignette for which the participant made use of the LLM | Full sample |  | main | ✓ |  | 44 |  |  |  |  | text |
| T2 | C2 |  | Percent correct score per vignette | Full sample |  | reference | ✓ | 30 | 47.0 | 10.0 |  |  |  | Table 2, panel Kenya, row Mean score (Std. Dev) |
| T2 | T2 | C2 | Percent correct score per vignette | Full sample |  | main | ✓ | 30 | 65.0 | 10.4 | 18% |  |  | Table 2, panel Kenya, row Mean score (Std. Dev) |
| T2 | C7 |  | Percent correct score per vignette | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T5 | C7 | Percent correct score per vignette | Full sample |  | main | ✓ |  |  |  | 8.4% |  |  | text |
| T2 | C4 |  | Percent correct score per vignette | Highest scoring physicians |  | reference | ✓ |  | 70.2 |  |  |  |  | text |
| T2 | C2 | C4 | Percent correct score per vignette | Highest scoring physicians |  | main | ✓ |  | 64.5 |  |  |  |  | text |
| T2 | C2 |  | Percent correct score per vignette | Internal Medicine specialists |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Percent correct score per vignette | Internal Medicine specialists |  | main | ✓ |  |  |  | 10.7 |  |  | text |
| T2 | C2 |  | Percent correct score per vignette | Other specialisations |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Percent correct score per vignette | Other specialisations |  | main | ✓ |  |  |  | 20.4 |  |  | text |
| T2 | C2 |  | Inter-quartile Range (IQR) of scores | Full sample |  | reference | ✓ |  | 16.9 |  |  |  |  | Table 2, panel Kenya, row Median score (IQR) |
| T2 | T2 | C2 | Inter-quartile Range (IQR) of scores | Full sample |  | main | ✓ |  | 9.7 |  |  |  |  | Table 2, panel Kenya, row Median score (IQR) |
| T2 | C2 |  | Difference between the lowest and highest scores | Full sample |  | reference | ✓ |  | 37.4 |  |  |  |  | Table 2, panel Kenya, row Min-Max diff. (Min-Max) |
| T2 | T2 | C2 | Difference between the lowest and highest scores | Full sample |  | main | ✓ |  | 39.9 |  |  |  |  | Table 2, panel Kenya, row Min-Max diff. (Min-Max) |
| T2 | C2 |  | Standard deviation of scores | Full sample |  | reference | ✓ |  | 10.0 |  |  |  |  | Table 2, panel Kenya, row Mean score (Std. Dev) |
| T2 | T2 | C2 | Standard deviation of scores | Full sample |  | main | ✓ |  | 10.4 |  |  |  |  | Table 2, panel Kenya, row Mean score (Std. Dev) |
| T2 | C5 |  | Percentage of steps per vignette for which the participant made use of the LLM | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C5 | Percentage of steps per vignette for which the participant made use of the LLM | Full sample |  | main | ✓ |  | 93 |  |  |  |  | text |
| T3 | C3 |  | Percent correct score per vignette | Full sample |  | reference | ✓ | 58 | 54.2 | 6.5 |  |  |  | Table 2, panel The Netherlands, row Mean score (Std. Dev) |
| T3 | T3 | C3 | Percent correct score per vignette | Full sample |  | main | ✓ | 50 | 61.4 | 10.9 | 7.2% |  |  | Table 2, panel The Netherlands, row Mean score (Std. Dev) |
| T3 | C8 |  | Percent correct score per vignette | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C8 | Percent correct score per vignette | Full sample |  | main | ✓ |  |  |  | 7.5% |  |  | text |
| T3 | C4 |  | Percent correct score per vignette | Highest scoring physicians |  | reference | ✓ |  | 74.2 |  |  |  |  | text |
| T3 | C3 | C4 | Percent correct score per vignette | Highest scoring physicians |  | main | ✓ |  | 64.4 |  |  |  |  | text |
| T3 | C3 |  | Inter-quartile Range (IQR) of scores | Full sample |  | reference | ✓ |  | 9.0 |  |  |  |  | Table 2, panel The Netherlands, row Median score (IQR) |
| T3 | T3 | C3 | Inter-quartile Range (IQR) of scores | Full sample |  | main | ✓ |  | 10.8 |  |  |  |  | Table 2, panel The Netherlands, row Median score (IQR) |
| T3 | C3 |  | Difference between the lowest and highest scores | Full sample |  | reference | ✓ |  | 25.4 |  |  |  |  | Table 2, panel The Netherlands, row Min-Max diff. (Min-Max) |
| T3 | T3 | C3 | Difference between the lowest and highest scores | Full sample |  | main | ✓ |  | 55.9 |  |  |  |  | Table 2, panel The Netherlands, row Min-Max diff. (Min-Max) |
| T3 | C3 |  | Standard deviation of scores | Full sample |  | reference | ✓ |  | 6.5 |  |  |  |  | Table 2, panel The Netherlands, row Mean score (Std. Dev) |
| T3 | T3 | C3 | Standard deviation of scores | Full sample |  | main | ✓ |  | 10.9 |  |  |  |  | Table 2, panel The Netherlands, row Mean score (Std. Dev) |
| T3 | C5 |  | Percentage of steps per vignette for which the participant made use of the LLM | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C5 | Percentage of steps per vignette for which the participant made use of the LLM | Full sample |  | main | ✓ |  | 68 |  |  |  |  | text |
| T4 | C9 |  | Percent correct score per vignette | Indonesia vs Kenya |  | reference | ✓ |  |  |  |  |  |  | Table 3, row Indonesia - Kenya |
| T4 | T7 | C9 | Percent correct score per vignette | Indonesia vs Kenya |  | main | ✓ |  |  |  | 7.3% |  | 0.05 | Table 3, row Indonesia - Kenya |
| T4 | C9 |  | Percent correct score per vignette | Indonesia vs The Netherlands |  | reference | ✓ |  |  |  |  |  |  | Table 3, row Indonesia - The Netherlands ভর্তি |
| T4 | T7 | C9 | Percent correct score per vignette | Indonesia vs The Netherlands |  | main | ✓ |  |  |  | -3.5% |  | 0.25 | Table 3, row Indonesia - The Netherlands ভর্তি |
| T4 | C9 |  | Percent correct score per vignette | Kenya vs The Netherlands |  | reference | ✓ |  |  |  |  |  |  | Table 3, row Kenya - The Netherlands |
| T4 | T7 | C9 | Percent correct score per vignette | Kenya vs The Netherlands |  | main | ✓ |  |  |  | -10.8% |  | <0.001 | Table 3, row Kenya - The Netherlands |

### Checks: 2 failing, 230 warnings

- **fail** `tasks[3].arms[0].n_arm` number_not_in_quote: n_arm = 128 does not appear in its quote
- **fail** `tasks[3].arms[1].n_arm` number_not_in_quote: n_arm = 121 does not appear in its quote
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 81 is on the cited page but not in the quote
- **warn** `tasks[1].results[0].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 60 is on the cited page but not in the quote
- **warn** `tasks[2].results[0].stats:n` number_on_page_not_in_quote: n = 58 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].stats:n` number_on_page_not_in_quote: n = 50 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 108 is on the cited page but not in the quote
- **warn** `tasks[0].arms` baseline_ai_role: a no-AI reference arm has an AI role
- **warn** `tasks[1].arms` baseline_ai_role: a no-AI reference arm has an AI role
- **warn** `tasks[2].arms` baseline_ai_role: a no-AI reference arm has an AI role
- **warn** `tasks[0].arms[5].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[1].arms[5].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[2].arms[5].control_type` other_without_term: control_type is other without a proposed term
- **warn** `estimates[E5_main]` number_not_in_source_row: mean_ref = 10.1 is not in the cited row “Median score (IQR)” nor its SE row
- **warn** `estimates[E5_main]` number_not_in_source_row: mean_treat = 17.7 is not in the cited row “Median score (IQR)” nor its SE row
- **warn** `estimates[E14_main]` number_not_in_source_row: mean_ref = 47.0 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E14_main]` number_not_in_source_row: mean_treat = 65.0 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E14_main]` number_not_in_source_row: sd_ref = 10.0 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E14_main]` number_not_in_source_row: sd_treat = 10.4 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E21_main]` number_not_in_source_row: mean_ref = 16.9 is not in the cited row “Median score (IQR)” nor its SE row
- **warn** `estimates[E21_main]` number_not_in_source_row: mean_treat = 9.7 is not in the cited row “Median score (IQR)” nor its SE row
- **warn** `estimates[E22_main]` number_not_in_source_row: mean_ref = 37.4 is not in the cited row “Min-Max diff. (Min-Max)” nor its SE row
- **warn** `estimates[E22_main]` number_not_in_source_row: mean_treat = 39.9 is not in the cited row “Min-Max diff. (Min-Max)” nor its SE row
- **warn** `estimates[E23_main]` number_not_in_source_row: mean_ref = 10.0 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E23_main]` number_not_in_source_row: mean_treat = 10.4 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E30_main]` number_not_in_source_row: mean_ref = 54.2 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E30_main]` number_not_in_source_row: mean_treat = 61.4 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E30_main]` number_not_in_source_row: sd_ref = 6.5 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E30_main]` number_not_in_source_row: sd_treat = 10.9 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E34_main]` number_not_in_source_row: mean_ref = 9.0 is not in the cited row “Median score (IQR)” nor its SE row
- **warn** `estimates[E34_main]` number_not_in_source_row: mean_treat = 10.8 is not in the cited row “Median score (IQR)” nor its SE row
- **warn** `estimates[E35_main]` number_not_in_source_row: mean_ref = 25.4 is not in the cited row “Min-Max diff. (Min-Max)” nor its SE row
- **warn** `estimates[E35_main]` number_not_in_source_row: mean_treat = 55.9 is not in the cited row “Min-Max diff. (Min-Max)” nor its SE row
- **warn** `estimates[E36_main]` number_not_in_source_row: mean_ref = 6.5 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E36_main]` number_not_in_source_row: mean_treat = 10.9 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[7]` exhibit_row_unreferenced: row “Min-Max diff. (Min-Max)” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Without Access” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “With Access” of Table 2 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C6 on O10
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 16 of 16; outcomes 10 of 10
- estimands: 43 in both runs, 0 only here, 0 only in r2
- estimates: 26 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 16/16, arms 140/160
- design cells over 0 runs and the primary: 158 agree, 32 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also () (1)
- `tasks[0].task_label`: 'problem_solving_reasoning' by 2 of 3 readings; also advising_recommending (1)
- `tasks[0].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[0].arms[0].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[1].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[3].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[4].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[4].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
- `tasks[0].arms[5].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[5].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
- `tasks[1].task_label`: 'problem_solving_reasoning' by 2 of 3 readings; also advising_recommending (1)
- `tasks[1].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[1].arms[0].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[1].arms[1].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[1].arms[3].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[1].arms[4].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[1].arms[4].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
- `tasks[1].arms[5].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[1].arms[5].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
- `tasks[2].task_label`: 'problem_solving_reasoning' by 2 of 3 readings; also advising_recommending (1)
- `tasks[2].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[2].arms[0].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[2].arms[1].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[2].arms[3].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[2].arms[4].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[2].arms[4].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
- `tasks[2].arms[5].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[2].arms[5].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
- `tasks[3].task_label`: 'problem_solving_reasoning' by 2 of 3 readings; also advising_recommending (1)
- `tasks[3].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[3].arms[0].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[3].arms[1].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
