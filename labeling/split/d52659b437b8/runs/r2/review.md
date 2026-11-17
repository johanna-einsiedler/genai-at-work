# Split extraction, a trial — Scaling Laws for Economic Productivity: Experimental Evidence in LLM-Assisted Translation (d52659b437b8)

Four passes run 2026-11-17 12:18 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 25,678 input and 11,821 output tokens, about $0.19. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Five translation tasks | Five short translation tasks covering a range of materials including business, academic, and literary texts. Participants also completed a baseline task without AI to assess baseline skill. | 300 professional translators | p. 5 ✓ “The participants then completed five more tasks during the experiment. The tasks were all short, taking almost exactly ten minutes to complete each on average.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (No AI) | Completed tasks without any AI assistance. | Professional translators |  |  | p. 2 ✓ “or to a control group where they completed tasks without any AI assistance.” |
| T1 | T1 |  |  | Treatment (Any AI) | Access to one of thirteen LLMs of differing model training compute. | Professional translators |  |  | p. 2 ✓ “assigned to either treatment groups where they could utilize one of thirteen LLMs of differing model training compute to help them complete their task” |
| C2 | T1 | yes | other_ai | Lower Compute AI | An LLM with a given baseline amount of model training compute. | Professional translators |  |  | p. 2 ✓ “how translator’s time taken, quality of tasks completed, and earnings per minute (inclusive of bonuses) varied by model training compute.” |
| T2 | T1 |  |  | Higher Compute AI | An LLM with an order of magnitude (10x) greater model training compute. | Professional translators |  |  | p. 7 ✓ “When participants were given access to a model with an increase in the amount of training compute of 10x this was associated with a 12.3% reduction in time” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_time | Time taken | seconds | down | performance | duration | productivity_time | worker | Timed completion of the translation task. | p. 6 ✓ “the average time taken by participants to conduct a task without access to any AI model was almost exactly ten minutes (600.7 seconds).” |
| O_time_log | Time taken (log) | log seconds | down | performance | duration | productivity_time | worker | Natural logarithm of time taken to complete the task. | p. 20 ✓ “The second set of regression results illustrate the impact of model training compute on the time taken by participants to complete tasks.” |
| O_quality | Quality grade | points (1-7 scale) | up | performance | rating | productivity_quality | output | Evaluated by three experienced professionals in the field. | p. 6 ✓ “These grades consisted of the average of three professional translators who went through more stringent vetting” |
| O_epm | Earnings per minute | $/minute | up | performance | throughput | productivity_time | worker | Calculated based on flat rate and quality bonus over time taken. | p. 9 ✓ “The average participant earned $1.18 per minute of completing tasks.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_time | full sample |  | ai_vs_no_ai |  | Figure 1, Table 2 | In Five translation tasks, Treatment (Any AI) versus Control (No AI) on Time taken, for full sample | p. 6 ✓ “With access to any AI model this was reduced to 413.8 seconds (p=0.000), a statistically significant reduction in time of 31.1%.” |
| E2 | T1 | T1 vs C | O_quality | full sample |  | ai_vs_no_ai |  | Figure 1, Table 2 | In Five translation tasks, Treatment (Any AI) versus Control (No AI) on Quality grade, for full sample | p. 7 ✓ “When participants were able to use an AI model this increased to 4.71, an increase of 0.2 points on a seven-point scale.” |
| E3 | T1 | T2 vs C2 | O_time | full sample |  | ai_vs_ai |  | Figure 2, Table 3 | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for full sample | p. 7 ✓ “When participants were given access to a model with an increase in the amount of training compute of 10x this was associated with a 12.3% reduction in time” |
| E4 | T1 | T2 vs C2 | O_time_log | full sample |  | ai_vs_ai |  | Table 3 | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken (log), for full sample | p. 20 ✓ “The second set of regression results illustrate the impact of model training compute on the time taken by participants to complete tasks.” |
| E5 | T1 | T2 vs C2 | O_quality | full sample |  | ai_vs_ai |  | Figure 3, Table 4 | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Quality grade, for full sample | p. 8 ✓ “participants scored on average 0.25 points higher (on a 7 point grading scheme) when given a model with training compute size an order of magnitude greater” |
| E6 | T1 | T2 vs C2 | O_epm | full sample |  | ai_vs_ai |  | Figure 4, Table 5 | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Earnings per minute, for full sample | p. 9 ✓ “This increased by $0.19 a minute for every 10x increase in compute the model they received was given in training (p= 0.001).” |
| E7 | T1 | T2 vs C2 | O_time | high-skill |  | ai_vs_ai |  | Table 1 | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for high-skill | p. 11 ✓ “high-skilled participants reduce their time taken by 4.9% for every 10x increase in compute” |
| E8 | T1 | T2 vs C2 | O_time | low-skill |  | ai_vs_ai |  | Table 1 | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for low-skill | p. 11 ✓ “whilst high-skilled participants reduce their time taken by 4.9% for every 10x increase in compute those with low-skill have a 21.1% reduction (p=0.017).” |
| E9 | T1 | T2 vs C2 | O_time | high-skill vs low-skill |  | interaction |  | Table 1 | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for high-skill vs low-skill | p. 11 ✓ “there is a significant difference in the gains of using AI models with greater training compute by skill level.” |

## b. The exhibits as printed

### Table 1 (p. 12) — Heterogeneity of Scaling Laws on Time Taken by Baseline SKill Level

Cells found on the page: 56/56 (table_cells).

| V ARIABLES | (1) Coeﬃcient | (1) Std. Err. | (2) Coeﬃcient | (2) Std. Err. |
|---|---|---|---|---|
| Skill | 2,084.416*** | 722.866 | 2,015.373*** | 728.927 |
| Skill (SE) | (2.88) |  | (2.76) |  |
| Skill logmodelcompute | -69.399** | 29.141 | -66.523** | 29.386 |
| Skill logmodelcompute (SE) | (-2.38) |  | (-2.26) |  |
| logmodelcompute | -20.845 | 20.449 | -22.725 | 20.642 |
| logmodelcompute (SE) | (-1.02) |  | (-1.10) |  |
| hindi |  |  | -22.599 | 30.038 |
| hindi (SE) |  |  | (-0.75) |  |
| arabic |  |  | 57.941 | 29.608 |
| arabic (SE) |  |  | (1.96) |  |
| task2 |  |  | 150.326*** | 38.930 |
| task2 (SE) |  |  | (3.86) |  |
| task3 |  |  | 79.537** | 38.747 |
| task3 (SE) |  |  | (2.05) |  |
| task4 |  |  | 172.353*** | 38.808 |
| task4 (SE) |  |  | (4.44) |  |
| task5 |  |  | 44.856 | 38.683 |
| task5 (SE) |  |  | (1.16) |  |
| cons | 649.382 | 507.939 | 796.711 | 511.689 |
| cons (SE) | (1.28) |  | (1.56) |  |
| Observations | 1,392 |  | 1,392 |  |
| R-squared | 0.1671 |  | 0.1460 |  |
| Adj R-squared | 0.1617 |  | 0.1441 |  |

*Notes:* Notes: *** p¡0.01, ** p¡0.05, * p¡0.1

### Table 2 (p. 20) — Impact on Time Taken and Quality of any AI Model Usage

Cells found on the page: 60/60 (table_cells).

|  | (1) Time | (1) Grade | (2) Time | (2) Grade |
|---|---|---|---|---|
| AI | -186.8728 | 0.2038 | -188.6417 | 0.2438 |
| AI (SE) | (50.9583) | (0.1408) | (50.5810) | (0.1023) |
| Arabic |  |  | 65.3232 | -1.6788 |
| Arabic (SE) |  |  | (31.6758) | (0.0641) |
| Hindi |  |  | -12.8134 | 0.5786 |
| Hindi (SE) |  |  | (32.0924) | (0.0649) |
| Task 2 |  |  | 137.2470 | -0.3586 |
| Task 2 (SE) |  |  | (41.3007) | (0.0836) |
| Task 3 |  |  | 74.4368 | -0.4753 |
| Task 3 (SE) |  |  | (41.3196) | (0.0836) |
| Task 4 |  |  | 177.9198 | -0.0784 |
| Task 4 (SE) |  |  | (41.3100) | (0.0836) |
| Task 5 |  |  | 32.9588 | -0.3572 |
| Task 5 (SE) |  |  | (41.3320) | (0.0837) |
| Constant | 600.7017 | 4.5094 | 499.9389 | 5.1055 |
| Constant (SE) | (49.0895) | (0.1357) | (57.5884) | (0.1165) |
| Observations | 1,500 | 1,499 | 1,500 | 1,499 |
| R-squared | 0.0089 | 0.0014 | 0.0297 | 0.4765 |
| Adj R-squared | 0.0082 | 0.0007 | 0.0251 | 0.4741 |

### Table 3 (p. 21) — Table 3: Scaling Laws for Time Taken

Cells found on the page: 44/44 (table_cells).

|  | (1) Time | (2) Time | (3) Time (log) | (4) Time (log) |
|---|---|---|---|---|
| Training Compute (log) | -51.35 | -50.85 | -0.0956 | -0.0933 |
| Training Compute (log) (SE) | (15.82) | (15.68) | (0.0375) | (0.0363) |
| Arabic |  | 67.49 |  | -0.0711 |
| Arabic (SE) |  | (31.91) |  | (0.0739) |
| Hindi |  | -28.95 |  | -0.564 |
| Hindi (SE) |  | (32.38) |  | (0.0750) |
| Task 2 |  | 149.8 |  | 0.526 |
| Task 2 (SE) |  | (41.96) |  | (0.0972) |
| Task 3 |  | 84.69 |  | 0.270 |
| Task 3 (SE) |  | (41.78) |  | (0.0967) |
| Task 4 |  | 171.8 |  | 0.341 |
| Task 4 (SE) |  | (41.84) |  | (0.0969) |
| Task 5 |  | 47.25 |  | 0.153 |
| Task 5 (SE) |  | (41.70) |  | (0.0966) |
| Observations | 1392 | 1392 | 1392 | 1392 |

*Notes:* Standard errors in parentheses

### Table 4 (p. 22) — Scaling Laws for Quality

Cells found on the page: 36/36 (table_cells).

|  | (1) Grade | (2) Grade |
|---|---|---|
| logmodelcompute | 0.2584 | 0.2510 |
| logmodelcompute (SE) | (0.0442) | (0.0322) |
| Arabic |  | -1.6261 |
| Arabic (SE) |  | (0.0656) |
| Hindi |  | 0.6024 |
| Hindi (SE) |  | (0.0665) |
| Task 2 |  | -0.3295 |
| Task 2 (SE) |  | (0.0863) |
| Task 3 |  | -0.4503 |
| Task 3 (SE) |  | (0.0859) |
| Task 4 |  | -0.1030 |
| Task 4 (SE) |  | (0.0860) |
| Task 5 |  | -0.3730 |
| Task 5 (SE) |  | (0.0857) |
| Constant | -1.6922 | -0.9017 |
| Constant (SE) | (1.0970) | (0.8023) |
| Observations | 1,391 | 1,391 |
| R-squared | 0.0240 | 0.4847 |
| Adj R-squared | 0.0233 | 0.4820 |
| Root MSE | 1.3865 | 1.0097 |

### Table 5 (p. 23) — Scaling Laws for Total Earnings

Cells found on the page: 36/36 (table_cells).

|  | (1) Total epm | (2) Total epm |
|---|---|---|
| logmodelcompute | 0.1921 | 0.1856 |
| logmodelcompute (SE) | (0.0755) | (0.0718) |
| Arabic |  | -0.0258 |
| Arabic (SE) |  | (0.1462) |
| Hindi |  | 1.4830 |
| Hindi (SE) |  | (0.1483) |
| Task 2 |  | -0.7958 |
| Task 2 (SE) |  | (0.1922) |
| Task 3 |  | -0.5834 |
| Task 3 (SE) |  | (0.1914) |
| Task 4 |  | -0.3019 |
| Task 4 (SE) |  | (0.1917) |
| Task 5 |  | -0.3183 |
| Task 5 (SE) |  | (0.1910) |
| Constant | -3.5670 | -3.4693 |
| Constant (SE) | (1.8725) | (1.7888) |
| Observations | 1,392 | 1,392 |
| R-squared | 0.0046 | 0.1035 |
| Adj R-squared | 0.0039 | 0.0990 |
| Root MSE | 2.3672 | 2.2514 |

### Figure 1 (p. 7) — Impact on Time Taken and Quality of any AI Model Usage

Bar charts comparing time taken and mean quality between Without AI and With AI groups.

| label | value |
|---|---|
| Without AI Time Taken | 600.7 |
| With AI Time Taken | 413.83 |
| Time Taken Y-axis | 200 |
| Time Taken Y-axis | 400 |
| Time Taken Y-axis | 600 |
| Without AI Mean Quality | 4.51 |
| With AI Mean Quality | 4.71 |
| Mean Quality Y-axis | 2 |
| Mean Quality Y-axis | 4 |
| Mean Quality Y-axis | 6 |

Numbers found on the page: 10/10.

### Figure 2 (p. 8) — Time Taken as a Function of Model Training Compute (Log Scale)

Scatter plot showing time taken versus model training compute with a downward trendline.

| label | value |
|---|---|
| Time Taken (in seconds) | 100 |
| Time Taken (in seconds) | 200 |
| Time Taken (in seconds) | 300 |
| Time Taken (in seconds) | 400 |
| Time Taken (in seconds) | 500 |
| Model Training Compute | 23.5 |
| Model Training Compute | 24 |
| Model Training Compute | 24.5 |
| Model Training Compute | 25 |
| Model Training Compute | 25.5 |
| Model Training Compute | 260 |
| quicker per 10x compute | 12.65% |

Numbers found on the page: 12/12.

### Figure 3 (p. 9) — Mean Grade as a Function of Model Training Compute (Log Scale)

Scatter plot showing mean grade versus model training compute with an upward trendline.

| label | value |
|---|---|
| Mean Grade | 4 |
| Mean Grade | 4.2 |
| Mean Grade | 4.4 |
| Mean Grade | 4.6 |
| Mean Grade | 4.8 |
| Mean Grade | 5 |
| Model Training Compute | 23.5 |
| Model Training Compute | 24 |
| Model Training Compute | 24.5 |
| Model Training Compute | 25 |
| Model Training Compute | 25.5 |
| Model Training Compute | 264 |
| points per 10x compute | 0.25 |

Numbers found on the page: 13/13.

### Figure 4 (p. 10) — Productivity as a Function of Model Training Compute (Log Scale)

Scatter plot of productivity versus model training compute.

| label | value |
|---|---|
| Productivity | 0.8 |
| Productivity | 1 |
| Productivity | 1.2 |
| Productivity | 1.4 |
| Productivity | 1.6 |
| Model Training Compute | 23.5 |
| Model Training Compute | 24 |
| Model Training Compute | 24.5 |
| Model Training Compute | 25 |
| Model Training Compute | 25.5 |
| Model Training Compute | 26 |
| epm increase per 10x Compute | 16.1% |

Numbers found on the page: 12/12.

### Numbers stated in the text

- p. 2 ✓ “It conducts a randomized controlled trial (RCT) involving 300 profe ssional translators conducting 1800 tasks of varying complexities.” — sample size
- p. 2 ✓ “The pa rticipants were randomly assigned to either treatment groups where they co uld utilize one of thirteen LLMs of diﬀering model training compute to help them com- plete their task or to a control group where they completed tasks without any AI assistance.” — number of treatment arms (13 LLMs)
- p. 2 ✓ “For every 10x increase in model training co mpute, translator’s managed to complete a task 12.3% quicker (p=0.001).” — time reduction per 10x compute increase
- p. 2 ✓ “C onverted into ‘GPT-jumps’, denoting the 70x diﬀerence in model training compu te between successively numbered GPT models, this equates to a 22.7% de- crease in time per model jump.” — time decrease per GPT-jump
- p. 2 ✓ “For every 10x in- crease in model compute grades improved by 0.25 points on a 7-point scale or by 0.18 standard deviations (p=0.000).” — grade improvement per 10x compute increase
- p. 2 ✓ “This means that the tran slator’s overall productivity improvements (measured in earnings per minut e, inclu- sive of bonuses) was even greater than the reduction in time taken alone with a 16.1% increase in earnings per 10x increase in model compute or a 29 .7% increase per ‘GPT-jump’ (p=0.001).” — earnings increase per 10x compute and GPT-jump
- p. 3 ✓ “Those with ‘high-s kill’ re- duced their time taken per task by 4.9% whilst those with ‘low-skill’ saw a more than 4x larger reduction of 21.1% (p=0.017).” — time reduction by skill level
- p. 3 ✓ “These c hanges leads to a signiﬁcantly higher productivity estimate of around a magnitude higher than in Acemoglu (2024) with an estimate 6.9% productivity growth.” — aggregate productivity growth estimate
- p. 3 ✓ “For instance, Noy and Zhang (2 023) found that ChatGPT can lead to productivity improvements of 37% for a ra nge of professional writing tasks including data analysis and marketing.” — existing literature productivity effects
- p. 5 ✓ “For this experiment, three hundred participants were recruited t hrough on- line recruiting platforms Freelancer and Fiverr.” — number of participants
- p. 5 ✓ “Over 70% of eligible participants had at least three years of profess ional experience as a translator and just over a third had at least ﬁve ye ars of ex- perience as a professional.” — participant experience
- p. 5 ✓ “In self-reported analysis, translator s judged their translation abilities between English and the target language at 4.52/ 5 and their professional ﬂuency in the desired language at 4.85/5.” — self-reported translation ability and fluency
- p. 5 ✓ “Furth er, they reported a familiarity of AI tools for translation of 4.15/5 and self-e valuated their abilities in using AI tools for translation at 4.18/5.” — familiarity and ability with AI tools
- p. 5 ✓ “The tasks were all short, taking almost exactly ten minutes to comp lete each on average.” — average task duration
- p. 6 ✓ “Participants overall reported that the tasks had an overall similarity score with those they completed professionally o f 3.53 out of 5.” — task similarity to professional work
- p. 6 ✓ “In return for completing the full survey all participants we re paid $10.” — fixed payment for participation
- p. 6 ✓ “These were paid out as $2 per task that they achieved a score of six points or higher out of seven.” — bonus payment per task and score threshold
- p. 6 ✓ “As de- picted by Figure 1 below, the average time taken by participants to c onduct a task without access to any AI model was almost exactly ten minute s (600.7 seconds).” — average time taken without AI
- p. 6 ✓ “With access to any AI model this was reduced to 413.8 se conds (p=0.000), a statistically signiﬁcant reduction in time of 31.1%.” — average time taken with AI and percentage reduction
- p. 7 ✓ “The average grade without access to an AI mod el was 4.51.” — average grade without AI
- p. 7 ✓ “When participants were able to use an AI model this increas ed to 4.71, an increase of 0.2 points on a seven-point scale.” — average grade with AI and point increase
- p. 7 ✓ “This equate s to an increase of 0.14 standard deviations in the average grade.” — standard deviation increase in grade with AI
- p. 7 ✓ “When participants were given access to a model with an in- crease in the amount of training compute of 10x this was associated with a 12.3% reduction in time in completing tasks (p=0.001).” — time reduction per 10x compute increase
- p. 7 ✗ “This implies that a ‘GPT-jump’ in models, denoting the roughly 70x increase in training co m- pute between successively numbered GPT model versions, is assoc iated with a 22.7% decrease in the amount of time spent by participants.” — time decrease per GPT-jump
- p. 8 ✓ “Instead, as summarized in Figure 3 (and in Table 3 of Ap- pendix A), participants scored on average 0.25 points higher (on a 7 point grading scheme) when given a model with training compute size an ord er of magnitude greater (p=0.000).” — grade improvement per 10x compute increase
- p. 8 ✓ “This is equivalent to a 0.18 standard d eviation improvement in grades.” — standard deviation improvement in grades per 10x compute increase
- p. 8 ✗ “A ‘GPT-jump’ of a 70x increase in model comp ute is therefore associated with a 0.33 standard deviation increase in gr ades.” — standard deviation increase in grades per GPT-jump
- p. 9 ✓ “Participants were oﬀered a ﬂat rate of $10 for completing all six tasks to a satisfactory standard and were oﬀered a $2 bonus per task for a high-quality completion.” — fixed payment and bonus structure
- p. 9 ✓ “The average participant earned $1.18 per minute of completing tasks.” — average earnings per minute
- p. 9 ✓ “This increased by $0.19 a minute for every 10x increase in compute the model they received was given in training (p= 0.001).” — earnings per minute increase per 10x compute
- p. 9 ✗ “As such, the average participant gained an 16.1% increase in earning s for ev- ery 10x increase in model training compute or a 29.7% increase for ev ery ‘GPT-jump’.” — percentage earnings increase per 10x compute and GPT-jump
- p. 11 ✓ “In particular, whilst high-skilled participants re duce their time taken by 4.9% for every 10x increase in compute those with low- skill have a 21.1% reduction (p=0.017).” — time reduction by skill level per 10x compute increase
- p. 11 ✓ “These translate into 9% and 3 9.0% reductions in time taken per ’GPT-Jump’.” — time reduction by skill level per GPT-jump
- p. 11 ✓ “Firstly, an estimate of the share of ta sks exposed to AI is used from Eloundou et al (2023) which estimates it at 19.9%.” — share of tasks exposed to AI
- p. 11 ✓ “Secondly, as some tasks involve a combination of labor and capital the (AI-exp osure adjusted) labor share of 0.57 is used.” — labor share parameter
- p. 11 ✓ “The estimate comes f rom an average of the two productivity eﬀect sizes which is 27%.” — average productivity effect estimate in existing literature
- p. 13 ✓ “In particular, the 14% estimate comes from a model estimated to be trained on the order of 10 23 training FLOPs of model compute whilst the 40% estimate comes from a model estimated to be trained on the ord er of 1024 training FLOPs.” — previous estimates and compute sizes
- p. 13 ✓ “This compares to models trained on the order of 10 25 training FLOPs in this study.” — model compute scale in this study
- p. 13 ✓ “Nonetheless, evidence from Table 2 suggests that for translation 54.9% of the gains from using the largest AI model in this study, Claude-3.5 So nnet, would be received by a model of the size used in Brynjolfsson et al (2 023) and 72.8% of the gains from the model of the size used in Noy and Zhan g (2023).” — proportion of maximum gains achieved by older models
- p. 14 ✓ “This therefore estimates that if these studies were replic ated with the largest currently available models their productivity eﬀects would be 25.5% and 54.9% respectively for an average of 40.2%.” — estimated productivity effects with current frontier models
- p. 14 ✓ “Again utilizing evidence from Table 2, and assuming the ratio of progress between the jump from no models to smaller models and the jump from smaller models to larger models mirrors the estimates for trans lation, we estimate that replications of Brynjolfsson et al (2023) with the best mod- els available in 2030 would have a 39.1% productivity boost whilst similar replications of Noy and Zhang (2023) would see a 84.4% boost.” — projected productivity boosts for 2030 models
- p. 14 ✓ “This yie lds an average of a 61.2% productivity eﬀect in ten years time when we acco unt for (both past and) future model scaling, compared to the original 27 % estimate.” — average projected productivity effect in 10 years
- p. 14 ✓ “Here, he uses an estimate from Svanberg et al (2024) suggesting 23% of automatable tasks would be economically feasible to do so within then years.” — percentage of automatable tasks that are economically feasible
- p. 14 ✓ “Indeed the inference costs for all 3 00 trans- lators completing nearly 1,400 tasks with AI assistance combined cam e to signiﬁcantly less than a dollar.” — total inference costs for the experiment
- p. 14 ✓ “More generally, the inference cost of one of the leading models as of the time of writing is $1 for 100 , 000 syllables of writing.” — current inference cost for leading models
- p. 15 ✓ “The share of tasks that can be automated (19.9%) multiplied by the average pr oduc- tivity eﬀect using scaling laws (61.2%) multiplied by the labor share of co sts (57%).” — parameters for calculating aggregate productivity gains
- p. 15 ✓ “This yields an estimate of 6.95% productivity growth over the next decade from LLMs, a signiﬁcant amount of growth.” — estimated productivity growth over the next decade
- p. 25 ✓ “The fraction donating $500 or more remained relatively constant over this period, with about 47% answering they had donated in both 1991 and 2021.” — text description for a task mentioning fraction donating
- p. 25 ✓ “The fraction of households volunteering time declined consistently after 2005 from 34% to 26%.” — text description for a task mentioning fraction volunteering

## c. The estimates mapped to the estimands

### E1 — In Five translation tasks, Treatment (Any AI) versus Control (No AI) on Time taken, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_1 | main | Table 2, col (1) Time, row AI | No controls |  | 600.7017 |  |  |  |  | 1500 | -186.8728 | -186.8728 | mean_difference | seconds | 50.9583 |  | 0.0 |  |  |  | p. 20 ✓ “AI \| -186.8728 \| 0.2038 \| -188.6417 \| 0.2438” | p. 6 ✓ “With access to any AI model this was reduced to 413.8 seconds (p=0.000), a statistically signiﬁcant reduction in time of 31.1%.” |
| est_1_2 | supporting | Table 2, col (2) Time, row AI | With task and language controls |  |  |  |  |  |  | 1500 | -188.6417 | -188.6417 | mean_difference | seconds | 50.581 |  |  |  |  |  | p. 20 ✓ “AI \| -186.8728 \| 0.2038 \| -188.6417 \| 0.2438” |  |
| est_1_3 | supporting | text | Percentage change |  |  |  |  |  |  |  | 31.1% | -31.1 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “a statistically signiﬁcant reduction in time of 31.1%.” |  |

*Why est_1_1 is the main estimate:* Main estimate of time reduction without controls, quoted in text.

### E2 — In Five translation tasks, Treatment (Any AI) versus Control (No AI) on Quality grade, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_1 | main | Table 2, col (1) Grade, row AI | No controls |  | 4.5094 |  |  |  |  | 1499 | 0.2038 | 0.2038 | mean_difference | points | 0.1408 |  | 0.148 |  |  |  | p. 20 ✓ “AI \| -186.8728 \| 0.2038 \| -188.6417 \| 0.2438” | p. 7 ✓ “When participants were able to use an AI model this increased to 4.71, an increase of 0.2 points on a seven-point scale.” |
| est_2_2 | supporting | Table 2, col (2) Grade, row AI | With task and language controls |  |  |  |  |  |  | 1499 | 0.2438 | 0.2438 | mean_difference | points | 0.1023 |  |  |  |  |  | p. 20 ✓ “AI \| -186.8728 \| 0.2038 \| -188.6417 \| 0.2438” |  |
| est_2_3 | supporting | text | Standardized effect size |  |  |  |  |  |  |  | 0.14 | 0.14 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “This equates to an increase of 0.14 standard deviations in the average grade.” |  |

*Why est_2_1 is the main estimate:* Main specification for grade improvement, quoted in text.

### E3 — In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_1 | main | Table 3, col (1) Time, row Training Compute (log) | No controls |  |  |  |  |  |  | 1392 | -51.35 | -51.35 | regression_coefficient | seconds | 15.82 |  | 0.001 |  |  |  | p. 21 ✓ “Training Compute (log) \| -51.35 \| -50.85 \| -0.0956 \| -0.0933” | p. 7 ✓ “When participants were given access to a model with an increase in the amount of training compute of 10x this was associated with a 12.3% reduction in time in completing tasks (p=0.001).” |
| est_3_2 | supporting | Table 3, col (2) Time, row Training Compute (log) | With task and language controls |  |  |  |  |  |  | 1392 | -50.85 | -50.85 | regression_coefficient | seconds | 15.68 |  |  |  |  |  | p. 21 ✓ “Training Compute (log) \| -51.35 \| -50.85 \| -0.0956 \| -0.0933” |  |
| est_3_3 | supporting | text | Percentage change |  |  |  |  |  |  |  | 12.3% | -12.3 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “associated with a 12.3% reduction in time in completing tasks” |  |

*Why est_3_1 is the main estimate:* Main specification for time taken on compute scale without controls.

### E4 — In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken (log), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_1 | main | Table 3, col (3) Time (log), row Training Compute (log) | No controls |  |  |  |  |  |  | 1392 | -0.0956 | -0.0956 | regression_coefficient | log points | 0.0375 |  |  |  |  |  | p. 21 ✓ “Training Compute (log) \| -51.35 \| -50.85 \| -0.0956 \| -0.0933” |  |
| est_4_2 | supporting | Table 3, col (4) Time (log), row Training Compute (log) | With task and language controls |  |  |  |  |  |  | 1392 | -0.0933 | -0.0933 | regression_coefficient | log points | 0.0363 |  |  |  |  |  | p. 21 ✓ “Training Compute (log) \| -51.35 \| -50.85 \| -0.0956 \| -0.0933” |  |

*Why est_4_1 is the main estimate:* Log specification without controls.

### E5 — In Five translation tasks, Higher Compute AI versus Lower Compute AI on Quality grade, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_1 | main | Table 4, col (1) Grade, row logmodelcompute | No controls |  |  |  |  |  |  | 1391 | 0.2584 | 0.2584 | regression_coefficient | points | 0.0442 |  | 0.0 |  |  |  | p. 22 ✓ “logmodelcompute \| 0.2584 \| 0.2510” | p. 8 ✓ “participants scored on average 0.25 points higher (on a 7 point grading scheme) when given a model with training compute size an order of magnitude greater (p=0.000).” |
| est_5_2 | supporting | Table 4, col (2) Grade, row logmodelcompute | With task and language controls |  |  |  |  |  |  | 1391 | 0.2510 | 0.251 | regression_coefficient | points | 0.0322 |  |  |  |  |  | p. 22 ✓ “logmodelcompute \| 0.2584 \| 0.2510” |  |
| est_5_3 | supporting | text | Standardized effect size |  |  |  |  |  |  |  | 0.18 | 0.18 | standardized_difference | SDs |  |  |  |  |  |  | p. 8 ✓ “This is equivalent to a 0.18 standard deviation improvement in grades.” |  |

*Why est_5_1 is the main estimate:* Quoted in text as the main grade improvement per 10x compute.

### E6 — In Five translation tasks, Higher Compute AI versus Lower Compute AI on Earnings per minute, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_1 | main | Table 5, col (1) Total epm, row logmodelcompute | No controls |  |  |  |  |  |  | 1392 | 0.1921 | 0.1921 | regression_coefficient | $/minute | 0.0755 |  | 0.001 |  |  |  | p. 23 ✓ “logmodelcompute \| 0.1921 \| 0.1856” | p. 9 ✓ “This increased by $0.19 a minute for every 10x increase in compute the model they received was given in training (p= 0.001).” |
| est_6_2 | supporting | Table 5, col (2) Total epm, row logmodelcompute | With task and language controls |  |  |  |  |  |  | 1392 | 0.1856 | 0.1856 | regression_coefficient | $/minute | 0.0718 |  |  |  |  |  | p. 23 ✓ “logmodelcompute \| 0.1921 \| 0.1856” |  |
| est_6_3 | supporting | text | Percentage change |  |  |  |  |  |  |  | 16.1% | 16.1 | percent_change | percent |  |  |  |  |  |  | p. 9 ✓ “the average participant gained an 16.1% increase in earnings for every 10x increase in model training compute” |  |

*Why est_6_1 is the main estimate:* Quoted in text as the main effect on earnings per minute.

### E7 — In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for high-skill

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_1 | main | Table 1, col (1) Coeﬃcient, row logmodelcompute | Base category effect (Skill=0) |  |  |  |  |  |  | 1392 | -20.845 | -20.845 | regression_coefficient | seconds | 20.449 |  |  |  | -1.02 |  | p. 12 ✓ “logmodelcompute \| -20.845 \| 20.449 \| -22.725 \| 20.642” |  |
| est_7_2 | supporting | Table 1, col (2) Coeﬃcient, row logmodelcompute | Base category effect with controls |  |  |  |  |  |  | 1392 | -22.725 | -22.725 | regression_coefficient | seconds | 20.642 |  |  |  | -1.10 |  | p. 12 ✓ “logmodelcompute \| -20.845 \| 20.449 \| -22.725 \| 20.642” |  |
| est_7_3 | supporting | text | Percentage change |  |  |  |  |  |  |  | 4.9% | -4.9 | percent_change | percent |  |  |  |  |  |  | p. 11 ✓ “whilst high-skilled participants reduce their time taken by 4.9% for every 10x increase in compute” |  |

*Why est_7_1 is the main estimate:* Main specification for high-skill effect.

### E8 — In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for low-skill

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_1 | main | text | Percentage change |  |  |  |  |  |  |  | 21.1% | -21.1 | percent_change | percent |  |  |  |  |  |  | p. 11 ✓ “those with low-skill have a 21.1% reduction” |  |

*Why est_8_1 is the main estimate:* The only reported effect size for the low-skill subgroup.

### E9 — In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for high-skill vs low-skill

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_1 | main | Table 1, col (1) Coeﬃcient, row Skill logmodelcompute | Interaction term |  |  |  |  |  |  | 1392 | -69.399** | -69.399 | interaction | seconds | 29.141 |  | 0.017 | ** | -2.38 |  | p. 12 ✓ “Skill logmodelcompute \| -69.399** \| 29.141 \| -66.523** \| 29.386” | p. 11 ✓ “those with low-skill have a 21.1% reduction (p=0.017).” |
| est_9_2 | supporting | Table 1, col (2) Coeﬃcient, row Skill logmodelcompute | Interaction term with controls |  |  |  |  |  |  | 1392 | -66.523** | -66.523 | interaction | seconds | 29.386 |  |  | ** | -2.26 |  | p. 12 ✓ “Skill logmodelcompute \| -69.399** \| 29.141 \| -66.523** \| 29.386” |  |

*Why est_9_1 is the main estimate:* Main interaction specification without controls.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 300 (p. 2 ✓) |
| preregistered | "yes" (p. 1 ✓) |
| incentivized | "yes" (p. 2 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper uses 13 different LLMs of different compute sizes and analyzes the continuous effect of model training compute scaling, while also pooling all 13 models together for a general AI vs Control comparison." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Five short translation tasks" |
| task_label | "translation" (p. 5 ✓) |
| soc_major_group | "27" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "The paper also includes an initial baseline task without AI used for checking baseline skill levels, before the five main randomized tasks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (No AI)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "professional translators" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Completed tasks without any AI assistance." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (Any AI)" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "professional translators" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Access to one of thirteen LLMs of differing model training compute." (p. 2 ✓) |
| arm_notes | "All 13 AI models are pooled together for a general AI vs Control comparison." |
| ai_model | "one of thirteen LLMs" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✗) |
| is_agentic | false (p. 6 ✗) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Lower Compute AI" |
| is_baseline | true |
| control_type | "other_ai" (p. 2 ✓) |
| sample_population | "professional translators" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "An LLM with a given baseline amount of model training compute." (p. 2 ✓) |
| arm_notes | "Implicit baseline in the scaling law analysis." |
| ai_model | "one of thirteen LLMs" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✗) |
| is_agentic | false (p. 6 ✗) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Higher Compute AI" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "professional translators" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "An LLM with an order of magnitude (10x) greater model training compute." (p. 7 ✓) |
| arm_notes | "Implicit treatment in the scaling law analysis representing a 10x shift in compute." |
| ai_model | "model with training compute size an order of magnitude greater" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✗) |
| is_agentic | false (p. 6 ✗) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 32 result row(s) (9 reference-arm rows, 18 marked main). Quotes found: 114/120.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time taken | full sample |  | reference | ✓ |  | 600.7017 |  |  |  |  | Table 2, col (1) Time, row AI |
| T1 | T1 | C | Time taken | full sample |  | main | ✓ |  |  |  | -186.8728 | 50.9583 | 0.0 | Table 2, col (1) Time, row AI |
| T1 | T1 | C | Time taken | full sample |  | supporting |  |  |  |  | -188.6417 | 50.581 |  | Table 2, col (2) Time, row AI |
| T1 | T1 | C | Time taken | full sample |  | supporting |  |  |  |  | 31.1% |  |  | text |
| T1 | C |  | Quality grade | full sample |  | reference | ✓ |  | 4.5094 |  |  |  |  | Table 2, col (1) Grade, row AI |
| T1 | T1 | C | Quality grade | full sample |  | main | ✓ |  |  |  | 0.2038 | 0.1408 | 0.148 | Table 2, col (1) Grade, row AI |
| T1 | T1 | C | Quality grade | full sample |  | supporting |  |  |  |  | 0.2438 | 0.1023 |  | Table 2, col (2) Grade, row AI |
| T1 | T1 | C | Quality grade | full sample |  | supporting |  |  |  |  | 0.14 |  |  | text |
| T1 | C2 |  | Time taken | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (1) Time, row Training Compute (log) |
| T1 | T2 | C2 | Time taken | full sample |  | main | ✓ |  |  |  | -51.35 | 15.82 | 0.001 | Table 3, col (1) Time, row Training Compute (log) |
| T1 | T2 | C2 | Time taken | full sample |  | supporting |  |  |  |  | -50.85 | 15.68 |  | Table 3, col (2) Time, row Training Compute (log) |
| T1 | T2 | C2 | Time taken | full sample |  | supporting |  |  |  |  | 12.3% |  |  | text |
| T1 | C2 |  | Time taken (log) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (3) Time (log), row Training Compute (log) |
| T1 | T2 | C2 | Time taken (log) | full sample |  | main | ✓ |  |  |  | -0.0956 | 0.0375 |  | Table 3, col (3) Time (log), row Training Compute (log) |
| T1 | T2 | C2 | Time taken (log) | full sample |  | supporting |  |  |  |  | -0.0933 | 0.0363 |  | Table 3, col (4) Time (log), row Training Compute (log) |
| T1 | C2 |  | Quality grade | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) Grade, row logmodelcompute |
| T1 | T2 | C2 | Quality grade | full sample |  | main | ✓ |  |  |  | 0.2584 | 0.0442 | 0.0 | Table 4, col (1) Grade, row logmodelcompute |
| T1 | T2 | C2 | Quality grade | full sample |  | supporting |  |  |  |  | 0.2510 | 0.0322 |  | Table 4, col (2) Grade, row logmodelcompute |
| T1 | T2 | C2 | Quality grade | full sample |  | supporting |  |  |  |  | 0.18 |  |  | text |
| T1 | C2 |  | Earnings per minute | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Total epm, row logmodelcompute |
| T1 | T2 | C2 | Earnings per minute | full sample |  | main | ✓ |  |  |  | 0.1921 | 0.0755 | 0.001 | Table 5, col (1) Total epm, row logmodelcompute |
| T1 | T2 | C2 | Earnings per minute | full sample |  | supporting |  |  |  |  | 0.1856 | 0.0718 |  | Table 5, col (2) Total epm, row logmodelcompute |
| T1 | T2 | C2 | Earnings per minute | full sample |  | supporting |  |  |  |  | 16.1% |  |  | text |
| T1 | C2 |  | Time taken | high-skill |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (1) Coeﬃcient, row logmodelcompute |
| T1 | T2 | C2 | Time taken | high-skill |  | main | ✓ |  |  |  | -20.845 | 20.449 |  | Table 1, col (1) Coeﬃcient, row logmodelcompute |
| T1 | T2 | C2 | Time taken | high-skill |  | supporting |  |  |  |  | -22.725 | 20.642 |  | Table 1, col (2) Coeﬃcient, row logmodelcompute |
| T1 | T2 | C2 | Time taken | high-skill |  | supporting |  |  |  |  | 4.9% |  |  | text |
| T1 | C2 |  | Time taken | low-skill |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Time taken | low-skill |  | main | ✓ |  |  |  | 21.1% |  |  | text |
| T1 | C2 |  | Time taken | high-skill vs low-skill |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (1) Coeﬃcient, row Skill logmodelcompute |
| T1 | T2 | C2 | Time taken | high-skill vs low-skill |  | main | ✓ |  |  |  | -69.399** | 29.141 | ** | Table 1, col (1) Coeﬃcient, row Skill logmodelcompute |
| T1 | T2 | C2 | Time taken | high-skill vs low-skill |  | supporting |  |  |  |  | -66.523** | 29.386 | ** | Table 1, col (2) Coeﬃcient, row Skill logmodelcompute |

### Checks: 12 failing, 82 warnings

- **fail** `tasks[0].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "assigned either one of thirteen AI models to aid them... they were given access to the desired model and their interacti"
- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 6): "assigned either one of thirteen AI models to aid them... they were given access to the desired model and their interacti"
- **fail** `tasks[0].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "assigned either one of thirteen AI models to aid them... they were given access to the desired model and their interacti"
- **fail** `tasks[0].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 6): "assigned either one of thirteen AI models to aid them... they were given access to the desired model and their interacti"
- **fail** `tasks[0].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "assigned either one of thirteen AI models to aid them... they were given access to the desired model and their interacti"
- **fail** `tasks[0].arms[3].is_agentic` quote_not_found: quote not found in the PDF text (p. 6): "assigned either one of thirteen AI models to aid them... they were given access to the desired model and their interacti"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 600.7017 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 4.5094 does not appear in its quote
- **fail** `estimates[est_7_1]` se_differs_from_table: se 20.449 but the table prints “(-1.02)”
- **fail** `estimates[est_7_2]` se_differs_from_table: se 20.642 but the table prints “(-1.10)”
- **fail** `estimates[est_9_1]` se_differs_from_table: se 29.141 but the table prints “(-2.38)”
- **fail** `estimates[est_9_2]` se_differs_from_table: se 29.386 but the table prints “(-2.26)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1500 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 50.9583 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 1500 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 50.581 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 1499 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.1408 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:p_value` number_on_page_not_in_quote: p_value = 0.148 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 1499 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.1023 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1392 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 15.82 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 1392 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 15.68 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1392 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.0375 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 1392 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.0363 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 1391 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.0442 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1391 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.0322 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` n_not_in_quote: n_obs = 1392 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.0755 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1392 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.0718 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 1392 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1392 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 1392 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 1392 is on the cited page but not in the quote
- **warn** `estimates[est_1_1]` number_not_in_source_row: mean_ref = 600.7017 is not in the cited row “AI” nor its SE row
- **warn** `estimates[est_2_1]` number_not_in_source_row: p_value = 0.148 is not in the cited row “AI” nor its SE row
- **warn** `estimates[est_2_1]` number_not_in_source_row: mean_ref = 4.5094 is not in the cited row “AI” nor its SE row
- **warn** `estimates[est_3_1]` number_not_in_source_row: p_value = 0.001 is not in the cited row “Training Compute (log)” nor its SE row
- **warn** `estimates[est_6_1]` number_not_in_source_row: p_value = 0.001 is not in the cited row “logmodelcompute” nor its SE row
- **warn** `estimates[est_9_1]` number_not_in_source_row: p_value = 0.017 is not in the cited row “Skill logmodelcompute” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “Skill” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[6]` exhibit_row_unreferenced: row “hindi” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[8]` exhibit_row_unreferenced: row “arabic” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[10]` exhibit_row_unreferenced: row “task2” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[12]` exhibit_row_unreferenced: row “task3” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[14]` exhibit_row_unreferenced: row “task4” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[16]` exhibit_row_unreferenced: row “task5” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[18]` exhibit_row_unreferenced: row “cons” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “(1) Std. Err.” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[4]` exhibit_column_unreferenced: column “(2) Std. Err.” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Arabic” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[4]` exhibit_row_unreferenced: row “Hindi” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[6]` exhibit_row_unreferenced: row “Task 2” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[8]` exhibit_row_unreferenced: row “Task 3” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[10]` exhibit_row_unreferenced: row “Task 4” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[12]` exhibit_row_unreferenced: row “Task 5” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[14]` exhibit_row_unreferenced: row “Constant” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[2]` exhibit_row_unreferenced: row “Arabic” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[4]` exhibit_row_unreferenced: row “Hindi” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[6]` exhibit_row_unreferenced: row “Task 2” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[8]` exhibit_row_unreferenced: row “Task 3” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[10]` exhibit_row_unreferenced: row “Task 4” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[12]` exhibit_row_unreferenced: row “Task 5” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[2]` exhibit_row_unreferenced: row “Arabic” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[4]` exhibit_row_unreferenced: row “Hindi” of Table 4 carries coefficients but no estimate cites it
- …
