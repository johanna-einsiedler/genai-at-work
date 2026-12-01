# Split extraction, a trial — Beyond Performance: Replacing a Human Coworker with AI Enhances Motivation (8f275deb6b1c)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 193,864 input and 118,965 output tokens, about $1.82. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Book cover task | Participants developed a book title, genre description, and background image description based on a short book summary. | U.S.-based Prolific workers | p. 9 ✓ “The cooperative task consisted of proposing a book title, a genre description, and a background image description based on a short book summary.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-Human team | Collaborating with another human participant via a real-time chat interface | U.S.-based Prolific workers | 698 | p. 3 ✓ “In the Human–Human treatment ( n = 698)” | p. 3 ✓ “In the Human–Human treatment ( n = 698), participants collaborated with another participant via a real-time chat interface” |
| T1 | T1 |  |  | Human-AI team | Collaborating with a prompted GenAI system (ChatGPT-5.2) via a real-time chat interface | U.S.-based Prolific workers | 393 | p. 3 ✓ “in the Human–AI treatment (n = 393)” | p. 3 ✓ “in the Human–AI treatment (n = 393), they collaborated with a prompted GenAI system using the same interface.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Job Interest | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 10 ✓ “participants completed validated psychological scales assessing core psychological needs, job satisfaction, and job interest” |
| O2 | Job Satisfaction | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 3 ✓ “The positive impact of GenAI on both core psychological needs and team climate led to higher levels of job satisfaction” |
| O3 | Perceived Relatedness | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 3 ✓ “We measured the conjectured mechanisms underlying workers’ motivation using validated psychological scales capturing both core needs (relatedness, competence, and autonomy)” |
| O4 | Task Orientation | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 3 ✓ “and team climate (task orientation and psychological safety)” |
| O5 | Perceived Competence | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 2 ✓ “It may reduce perceived competence, the need to feel capable of performing tasks effectively” |
| O6 | Perceived Autonomy | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 2 ✓ “undermine autonomy, the need to experience one’s actions as self-directed and volitional” |
| O7 | Psychological Safety | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 7 ✓ “Psychological safety, defined as the extent to which team members feel able to share ideas and express themselves without fear of negative judgment” |
| O8 | Core Psychological Needs | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Average of relatedness, autonomy, and competence scores | p. 14 ✓ “We define core psychological needs as the average of relatedness, autonomy, and competence scores” |
| O9 | Team Climate | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Average of task orientation and psychological safety scores | p. 14 ✓ “team climate is defined as the average of task orientation and psychological safety scores” |
| O10 | Willingness to repeat task | 1 to 10 scale | up | behaviour |  | secondary_outcome | worker | Switching point in a multiple price list of choices between tasks | p. 11 ✓ “The switching point identifies the minimum duration of the clicking task at which a participant prefers the book task.” |
| O11 | Overall Quality | 1-10 scale | up | performance | rating | productivity_quality | output | Average rating by independent raters | p. 21 ✓ “overall output quality, computed as the average rating across the three dimensions (title, genre, and background)” |
| O12 | Title Quality | 1-10 scale | up | performance | rating | productivity_quality | output | Rating by independent raters | p. 11 ✓ “Each rater evaluated up to 20 randomly assigned responses per component (title, genre description, and background image description).” |
| O13 | Genre Quality | 1-10 scale | up | performance | rating | productivity_quality | output | Rating by independent raters | p. 11 ✓ “Raters scored each component across five dimensions (relevance, clarity, creativity, effort, and appeal) on a 1–10 scale.” |
| O14 | Background Quality | 1-10 scale | up | performance | rating | productivity_quality | output | Rating by independent raters | p. 11 ✓ “The quality of the collaborative task output was evaluated by independent raters.” |
| O15 | Job Interest (Chat) | 1 to 7 scale | up | behaviour |  | secondary_outcome | worker | Inferred from team chats by a large language model | p. 12 ✓ “we prompted a large language model to infer each participant’s most likely responses on the psychological scales administered at the end of the main task, using only the team conversation as input.” |
| O16 | Job Satisfaction (Chat) | 1 to 7 scale | up | behaviour |  | secondary_outcome | worker | Inferred from team chats by a large language model | p. 13 ✓ “The chat-extracted measures showed high internal validity (Average Cronbach’s α = 0.94), in line with the original metrics” |
| O17 | Relatedness (Chat) | 1 to 7 scale | up | behaviour |  | secondary_outcome | worker | Inferred from team chats by a large language model | p. 13 ✓ “Overall, the correlation between measures for core psychological needs, team climate, job interest, and satisfaction was 0.19, 0.33, 0.12, and 0.23” |
| O18 | Task Orientation (Chat) | 1 to 7 scale | up | behaviour |  | secondary_outcome | worker | Inferred from team chats by a large language model | p. 13 ✓ “they suggest that the chat-extracted measures capture meaningful variation in our variables of interest beyond what is reflected in self-reports.” |
| O19 | Autonomy (Chat) | 1 to 7 scale | up | behaviour |  | secondary_outcome | worker | Inferred from team chats by a large language model | p. 13 ✓ “Results were robust to setting the temperature to its minimum value (0.01), yielding Cronbach’s α = 0.92” |
| O20 | Competence (Chat) | 1 to 7 scale | up | behaviour |  | secondary_outcome | worker | Inferred from team chats by a large language model | p. 13 ✓ “At this temperature, 88.9% of model answers were identical across five iterations” |
| O21 | Psychological Safety (Chat) | 1 to 7 scale | up | behaviour |  | secondary_outcome | worker | Inferred from team chats by a large language model | p. 13 ✓ “so our estimates were based on a single request per chat” |
| O22 | Core Psychological Needs (Chat) | 1 to 7 scale | up | behaviour |  | secondary_outcome | worker | Average of chat-extracted relatedness, autonomy, and competence scores | p. 18 ✓ “The same pattern of results was replicated using the chat-extracted measures in both the preregistered and comprehensive models” |
| O23 | Team Climate (Chat) | 1 to 7 scale | up | behaviour |  | secondary_outcome | worker | Average of chat-extracted task orientation and psychological safety scores | p. 18 ✓ “effect sizes of Human-AI teams on core psychological needs, team climate, job satisfaction, and job interest were larger than those based on self-reported measures” |
| O24 | Share of task-related content in chats | percentage | up | behaviour |  | other | worker | Inferred from team chats by a large language model | p. 13 ✓ “we estimated the share of content that related to the work task, finding that, on average, 86 .6% of the chat content was task-related.” |
| O25 | Number of messages sent | count | neutral | behaviour |  | other | worker | Logged by chat interface | p. 15 ✓ “Participants sent more messages in the Human-Human treatment ( mean = 8.0, SD = 6.0) than in the Human–AI treatment” |
| O26 | Words per message | words | neutral | behaviour |  | other | worker | Logged by chat interface | p. 15 ✓ “messages were substantially longer in the Human–AI treatment” |
| O27 | Total words sent | count | neutral | behaviour |  | other | worker | Logged by chat interface | p. 15 ✓ “participants in the Human–AI treatment sent, on average, 36.6% more words” |
| O28 | Proportion rating team climate above neutral | share | up | subjective |  | secondary_outcome | worker | Share of participants scoring above 4 on the team climate scale | p. 16 ✓ “about 73 .5% of the workers rated team climate as above neutral” |
| O29 | Interquartile spread of Job Interest | 1 to 7 scale | neutral | subjective |  | other | worker | Difference between 75th and 25th percentiles of Job Interest | p. 21 ✓ “the interquartile spread is significantly reduced in the Human–AI treatment for job interest” |
| O30 | Interquartile spread of Job Satisfaction | 1 to 7 scale | neutral | subjective |  | other | worker | Difference between 75th and 25th percentiles of Job Satisfaction | p. 21 ✓ “but not for job satisfaction” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table B.3, Table B.5, Table B.6, Table B.7, Figure 2, Figure 3, Figure B.5, Figure B.9 | In Book cover task, Human-AI team versus Human-Human team on Job Interest | p. 14 ✓ “Figure 2 shows that mean values are consistently and significantly higher in the Human–AI treatment across all self-reported variables.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table B.3, Table B.5, Table B.6, Table B.7, Figure 2, Figure 3, Figure 4, Figure B.5, Figure B.8, Figure B.9 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction | p. 17 ✓ “The direct effect of the treatment on job satisfaction (β3 = 0.06) is similar in magnitude” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table B.3, Table B.5, Table B.6, Figure 2, Figure 3, Figure B.5, Figure B.8 | In Book cover task, Human-AI team versus Human-Human team on Perceived Relatedness | p. 17 ✓ “where Human–AI teams increased rather than decreased perceived relatedness.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table B.3, Table B.5, Table B.6, Figure 2, Figure 3, Figure B.5, Figure B.8 | In Book cover task, Human-AI team versus Human-Human team on Task Orientation | p. 3 ✓ “GenAI has a positive effect on team climate, especially by increasing task orientation.” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table B.5, Figure 2, Figure B.8 | In Book cover task, Human-AI team versus Human-Human team on Perceived Competence | p. 59 ✗ “Competence; Psychological Safety; Job Interest (Chat); Job Satisfaction (Chat)” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table B.5, Figure 2, Figure B.8 | In Book cover task, Human-AI team versus Human-Human team on Perceived Autonomy | p. 59 ✗ “Autonomy; Competence; Psychological Safety; Job Interest (Chat); Job Satisfaction (Chat); Relatedness (Chat)” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table B.5, Figure 2, Figure B.8 | In Book cover task, Human-AI team versus Human-Human team on Psychological Safety | p. 59 ✗ “Psychological Safety; Job Interest (Chat); Job Satisfaction (Chat); Relatedness (Chat); Task Orientation (Chat)” |
| E8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table B.3, Table B.7, Figure 2, Figure 3, Figure B.5 | In Book cover task, Human-AI team versus Human-Human team on Core Psychological Needs | p. 18 ✓ “The indirect effect of Human-AI teams on job satisfaction via team climate ( β2 × δ3 = 0.10, p < 0.001) was slightly larger” |
| E9 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table B.3, Table B.7, Figure 2, Figure 3, Figure B.5 | In Book cover task, Human-AI team versus Human-Human team on Team Climate | p. 18 ✓ “than the indirect effect via core psychological needs (β1 × γ3 = 0.07, p = 0.001).” |
| E10 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table B.3, Table B.6, Table B.7, Figure 2, Figure 3, Figure B.5, Figure B.6, Figure B.7 | In Book cover task, Human-AI team versus Human-Human team on Willingness to repeat task | p. 14 ✓ “The difference in the willingness to repeat the book task is negligible.” |
| E11 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 2 | In Book cover task, Human-AI team versus Human-Human team on Overall Quality | p. 22 ✓ “The results show that Human-AI teams outperform Human-Human teams regardless of the metric used” |
| E12 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 2 | In Book cover task, Human-AI team versus Human-Human team on Title Quality | p. 22 ✓ “with an average effect size for overall quality (Cohen’s d = 0.33)” |
| E13 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 2 | In Book cover task, Human-AI team versus Human-Human team on Genre Quality | p. 22 ✓ “similar to previous results obtained in the context of individual tasks” |
| E14 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 2 | In Book cover task, Human-AI team versus Human-Human team on Background Quality | p. 22 ✓ “and comparable in magnitude to the effects on intrinsic motivation.” |
| E15 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table B.5, Figure B.6, Figure B.7 | In Book cover task, Human-AI team versus Human-Human team on Job Interest (Chat) | p. 59 ✓ “Table B.5: Effect size estimates (Cohen’s d and Hedges’ g) comparing Human-AI and Human-Human treatments” |
| E16 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table B.5, Figure B.6, Figure B.7 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction (Chat) | p. 59 ✗ “Job Interest (Chat); Job Satisfaction (Chat); Relatedness (Chat); Task Orientation (Chat); Autonomy (Chat); Competence (Chat); Psychological Safety (Chat)” |
| E17 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  | Table B.5, Figure B.6, Figure B.7 | In Book cover task, Human-AI team versus Human-Human team on Relatedness (Chat) | p. 59 ✗ “Relatedness (Chat); Task Orientation (Chat); Autonomy (Chat); Competence (Chat); Psychological Safety (Chat)” |
| E18 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  | Table B.5, Figure B.6, Figure B.7 | In Book cover task, Human-AI team versus Human-Human team on Task Orientation (Chat) | p. 59 ✗ “Task Orientation (Chat); Autonomy (Chat); Competence (Chat); Psychological Safety (Chat)” |
| E19 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai |  | Table B.5 | In Book cover task, Human-AI team versus Human-Human team on Autonomy (Chat) | p. 59 ✗ “Autonomy (Chat); Competence (Chat); Psychological Safety (Chat)” |
| E20 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai |  | Table B.5 | In Book cover task, Human-AI team versus Human-Human team on Competence (Chat) | p. 58 ✓ “(Chat) 7 .84 Psychological Safety (Chat” |
| E21 | T1 | T1 vs C | O21 | full sample |  | ai_vs_no_ai |  | Table B.5 | In Book cover task, Human-AI team versus Human-Human team on Psychological Safety (Chat) | p. 59 ✓ “Psychological Safety (Chat)” |
| E22 | T1 | T1 vs C | O22 | full sample |  | ai_vs_no_ai |  | Figure B.6, Figure B.7 | In Book cover task, Human-AI team versus Human-Human team on Core Psychological Needs (Chat) | p. 64 ✓ “ML estimation of the comprehensive structural equation model in Figure 1 using the chat-extracted measures” |
| E23 | T1 | T1 vs C | O23 | full sample |  | ai_vs_no_ai |  | Figure B.6, Figure B.7 | In Book cover task, Human-AI team versus Human-Human team on Team Climate (Chat) | p. 64 ✓ “including all core psychological needs and team climate variables.” |
| E24 | T1 | T1 vs C | O24 | full sample |  | ai_vs_no_ai |  |  | In Book cover task, Human-AI team versus Human-Human team on Share of task-related content in chats | p. 13 ✓ “This share of work-related chats was significantly higher in the Human-AI treatment (96 .1%) than in the Human-Human treatment (81 .1%)” |
| E25 | T1 | T1 vs C | O25 | full sample |  | ai_vs_no_ai |  |  | In Book cover task, Human-AI team versus Human-Human team on Number of messages sent | p. 15 ✓ “Participants sent more messages in the Human-Human treatment ( mean = 8.0, SD = 6.0) than in the Human–AI treatment” |
| E26 | T1 | T1 vs C | O26 | full sample |  | ai_vs_no_ai |  |  | In Book cover task, Human-AI team versus Human-Human team on Words per message | p. 15 ✓ “messages were substantially longer in the Human–AI treatment” |
| E27 | T1 | T1 vs C | O27 | full sample |  | ai_vs_no_ai |  |  | In Book cover task, Human-AI team versus Human-Human team on Total words sent | p. 15 ✓ “participants in the Human–AI treatment sent, on average, 36.6% more words” |
| E28 | T1 | T1 vs C | O28 | full sample |  | ai_vs_no_ai |  |  | In Book cover task, Human-AI team versus Human-Human team on Proportion rating team climate above neutral | p. 16 ✓ “This positive pattern was more pronounced in Human-AI (83 .5%) than in Human-Human (67 .9%)” |
| E29 | T1 | T1 vs C | O29 | full sample |  | ai_vs_no_ai |  |  | In Book cover task, Human-AI team versus Human-Human team on Interquartile spread of Job Interest | p. 21 ✓ “the interquartile spread is significantly reduced in the Human–AI treatment for job interest” |
| E30 | T1 | T1 vs C | O30 | full sample |  | ai_vs_no_ai |  |  | In Book cover task, Human-AI team versus Human-Human team on Interquartile spread of Job Satisfaction | p. 21 ✓ “but not for job satisfaction” |
| E31 | T1 | T1 vs C | O2 | higher Team Experience vs lower Team Experience |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Team Experience vs lower Team Experience | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment” |
| E32 | T1 | T1 vs C | O2 | higher English Proficiency vs lower English Proficiency |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher English Proficiency vs lower English Proficiency | p. 19 ✓ “along with our full set of individual characteristics and their interactions with the treatment.” |
| E33 | T1 | T1 vs C | O2 | higher Agreeableness vs lower Agreeableness |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Agreeableness vs lower Agreeableness | p. 62 ✗ “Agreeableness; Agreeableness (SE); Human-AI × Agreeableness; Human-AI × Agreeableness (SE);” |
| E34 | T1 | T1 vs C | O2 | higher Extraversion vs lower Extraversion |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Extraversion vs lower Extraversion | p. 62 ✗ “Extraversion; Extraversion (SE); Human-AI × Extraversion; Human-AI × Extraversion (SE);” |
| E35 | T1 | T1 vs C | O2 | higher Neuroticism vs lower Neuroticism |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Neuroticism vs lower Neuroticism | p. 62 ✗ “Neuroticism; Neuroticism (SE); Human-AI × Neuroticism; Human-AI × Neuroticism (SE);” |
| E36 | T1 | T1 vs C | O2 | higher Openness vs lower Openness |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Openness vs lower Openness | p. 62 ✗ “Openness; Openness (SE); Human-AI × Openness; Human-AI × Openness (SE);” |
| E37 | T1 | T1 vs C | O2 | older vs younger |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for older vs younger | p. 62 ✗ “Age; Age (SE); Human-AI × Age; Human-AI × Age (SE);” |
| E38 | T1 | T1 vs C | O2 | higher Team Working vs lower Team Working |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Team Working vs lower Team Working | p. 62 ✗ “Team Working; Team Working (SE); Human-AI × Team Working; Human-AI × Team Working (SE);” |
| E39 | T1 | T1 vs C | O2 | higher AI Use vs lower AI Use |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher AI Use vs lower AI Use | p. 62 ✗ “AI Use; AI Use (SE); Human-AI × AI Use; Human-AI × AI Use (SE);” |
| E40 | T1 | T1 vs C | O2 | Woman vs Man |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for Woman vs Man | p. 62 ✓ “Table B.9: Regression results: individual characteristics and treatment effect Job Satisfaction Job” |
| E41 | T1 | T1 vs C | O2 | higher Conscientiousness vs lower Conscientiousness |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Conscientiousness vs lower Conscientiousness | p. 11 ✓ “the short version of the Big Five personality trait questionnaire” |
| E42 | T1 | T1 vs C | O1 | higher Team Experience vs lower Team Experience |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Team Experience vs lower Team Experience | p. 20 ✓ “None of the remaining interaction effects are significant, whether we use job satisfaction or job interest” |
| E43 | T1 | T1 vs C | O1 | higher English Proficiency vs lower English Proficiency |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher English Proficiency vs lower English Proficiency | p. 20 ✓ “as the dependent variable.” |
| E44 | T1 | T1 vs C | O1 | higher Agreeableness vs lower Agreeableness |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Agreeableness vs lower Agreeableness | p. 62 ✓ “Human-AI × Agreeableness (SE)” |
| E45 | T1 | T1 vs C | O1 | higher Extraversion vs lower Extraversion |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Extraversion vs lower Extraversion | p. 62 ✓ “Human-AI × Extraversion (SE)” |
| E46 | T1 | T1 vs C | O1 | higher Neuroticism vs lower Neuroticism |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Neuroticism vs lower Neuroticism | p. 62 ✓ “Human-AI × Neuroticism (SE)” |
| E47 | T1 | T1 vs C | O1 | higher Openness vs lower Openness |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Openness vs lower Openness | p. 62 ✗ “Human-AI × Openness (SE)” |
| E48 | T1 | T1 vs C | O1 | older vs younger |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for older vs younger | p. 62 ✗ “Human-AI × Age (SE)” |
| E49 | T1 | T1 vs C | O1 | higher Team Working vs lower Team Working |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Team Working vs lower Team Working | p. 62 ✓ “Human-AI × Team Working (SE)” |
| E50 | T1 | T1 vs C | O1 | higher AI Use vs lower AI Use |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher AI Use vs lower AI Use | p. 62 ✗ “Human-AI × AI Use (SE)” |
| E51 | T1 | T1 vs C | O1 | Woman vs Man |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for Woman vs Man | p. 4 ✓ “including personality, gender, age, and preference for teamwork.” |
| E52 | T1 | T1 vs C | O1 | higher Conscientiousness vs lower Conscientiousness |  | interaction |  | Table B.9, Figure 5 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Conscientiousness vs lower Conscientiousness | p. 4 ✓ “The positive effect of GenAI on job interest appeared to be robust across many workers’ individual characteristics” |
| E53 | T1 | T1 vs C | O1 | bottom quartile of outcome distribution |  | ai_vs_no_ai |  | Table 1 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for bottom quartile of outcome distribution | p. 20 ✓ “We examine this possibility using quantile regressions, focusing on the first, second, and third quartiles.” |
| E54 | T1 | T1 vs C | O1 | median of outcome distribution |  | ai_vs_no_ai |  | Table 1 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for median of outcome distribution | p. 21 ✓ “Table 1: Quartile regressions predicting job interest and job satisfaction” |
| E55 | T1 | T1 vs C | O1 | top quartile of outcome distribution |  | ai_vs_no_ai |  | Table 1 | In Book cover task, Human-AI team versus Human-Human team on Job Interest, for top quartile of outcome distribution | p. 20 ✓ “Results in Table 1 show that the effect of the treatment is not quartile-specific.” |
| E56 | T1 | T1 vs C | O2 | bottom quartile of outcome distribution |  | ai_vs_no_ai |  | Table 1 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for bottom quartile of outcome distribution | p. 20 ✓ “Despite the Human-AI coefficient being larger for the bottom quartile than for the top quartile, this difference is not statistically significant” |
| E57 | T1 | T1 vs C | O2 | median of outcome distribution |  | ai_vs_no_ai |  | Table 1 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for median of outcome distribution | p. 20 ✓ “whether we consider job interest (F (1, 1089) = 0.64, p = 0.426) or job satisfaction” |
| E58 | T1 | T1 vs C | O2 | top quartile of outcome distribution |  | ai_vs_no_ai |  | Table 1 | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for top quartile of outcome distribution | p. 21 ✓ “Although we observe a significant effect of the Human–AI treatment on job interest and job satisfaction across quartiles” |

## b. The exhibits as printed

### Table 1 (p. 21) — Table 1: Quartile regressions predicting job interest and job satisfaction

Cells found on the page: 37/37 (table_cells).

|  | Q25 | Q50 | Q75 | Q25 | Q50 | Q75 |
|---|---|---|---|---|---|---|
| Human-AI | 0.429** | 0.286* | 0.286** | 0.429** | 0.429*** | 0.286*** |
| Human-AI (SE) | (0.149) | (0.111) | (0.109) | (0.149) | (0.119) | (0.079) |
| Constant | 4.571*** | 5.571*** | 6.429*** | 3.571*** | 4.571*** | 5.429*** |
| Constant (SE) | (0.090) | (0.066) | (0.065) | (0.090) | (0.072) | (0.047) |
| N | 1,091 | 1,091 | 1,091 | 1,091 | 1,091 | 1,091 |
| Pseudo R2 | 0.005 | 0.009 | 0.007 | 0.016 | 0.014 | 0.010 |

*Notes:* Clustered standard errors at the team level. ∗p < 0.05, ∗∗p < 0.01, ∗∗∗p < 0.001

### Table 2 (p. 22) — Table 2: Impact of Human-AI teams on performance

Cells found on the page: 29/29 (table_cells).

|  | (1) Quality (overall) | (2) Title | (3) Genre | (4) Background |
|---|---|---|---|---|
| Human-AI | 0.413*** | 0.377*** | 0.546*** | 0.251** |
| Human-AI (SE) | (0.081) | (0.113) | (0.124) | (0.111) |
| Constant | 5.670*** | 5.696*** | 5.331*** | 5.989*** |
| Constant (SE) | (0.050) | (0.068) | (0.077) | (0.066) |
| N | 983 | 1058 | 1047 | 1051 |
| R2 | 0.027 | 0.011 | 0.019 | 0.005 |
| F-statistics | 25.74 | 11.07 | 19.29 | 5.136 |

*Notes:* Clustered standard errors at the team level. ∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01

### Table B.1 (p. 55) — Table B.1: Balance tests

Cells found on the page: 60/60 (table_cells).

|  | (1) Human-Human | (2) Human-AI | (3) t-test (p-value) |
|---|---|---|---|
| English Proficiency | 4.32 | 4.33 | -0.26 |
| English Proficiency (SE) | (0.83) | (0.85) | (0.79) |
| Team Experience | 2.98 | 2.98 | -0.08 |
| Team Experience (SE) | (1.21) | (1.20) | (0.93) |
| Team Orientation | 3.52 | 3.56 | -0.79 |
| Team Orientation (SE) | (0.89) | (0.87) | (0.43) |
| AI use | 4.57 | 4.46 | 1.18 |
| AI use (SE) | (1.46) | (1.58) | (0.24) |
| Openness | 7.76 | 7.79 | -0.22 |
| Openness (SE) | (1.90) | (1.94) | (0.83) |
| Conscientiousness | 8.25 | 8.11 | 1.23 |
| Conscientiousness (SE) | (1.71) | (1.78) | (0.22) |
| Extraversion | 5.58 | 5.80 | -1.56 |
| Extraversion (SE) | (2.18) | (2.14) | (0.12) |
| Agreeableness | 7.28 | 7.18 | 0.80 |
| Agreeableness (SE) | (2.00) | (2.04) | (0.43) |
| Neuroticism | 5.27 | 5.28 | -0.13 |
| Neuroticism (SE) | (2.41) | (2.32) | (0.89) |
| Woman | 0.54 | 0.56 | -0.75 |
| Woman (SE) | (0.50) | (0.50) | (0.45) |
| Age (years) | 44.04 | 43.10 | -1.09 |
| Age (years) (SE) | (13.80) | (13.56) | (0.28) |
| N | 698 | 393 | 1091 |

### Table B.2 (p. 56) — Table B.2: Correlations Among Study Variables

Cells found on the page: 60/60 (table_cells).

| Variables | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (1’) | (2’) | (3’) | (4’) | (5’) | (6’) | (7’) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (1) Job Interest | 1.00 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| (2) Job Satisfaction | .64* | 1.00 |  |  |  |  |  |  |  |  |  |  |  |  |
| (3) Relatedness | .51* | .87* | 1.00 |  |  |  |  |  |  |  |  |  |  |  |
| (4) Autonomy | .27* | .23* | .18* | 1.00 |  |  |  |  |  |  |  |  |  |  |
| (5) Competence | .53* | .34* | .28* | .29* | 1.00 |  |  |  |  |  |  |  |  |  |
| (6) Task Orientation | .40* | .76* | .72* | .22* | .27* | 1.00 |  |  |  |  |  |  |  |  |
| (7) Psychological Safety | .39* | .76* | .75* | .25* | .29* | .85* | 1.00 |  |  |  |  |  |  |  |
| (1’) Job Interest (Chat) | .13* | .19* | .18* | .07 | .03 | .20* | .24* | 1.00 |  |  |  |  |  |  |
| (2’) Job Satisfaction (Chat) | .14* | .23* | .20* | .06 | .04 | .24* | .26* | .92* | 1.00 |  |  |  |  |  |
| (3’) Relatedness (Chat) | .15* | .24* | .23* | .10* | .07 | .22* | .25* | .72* | .81* | 1.00 |  |  |  |  |
| (4’) Autonomy (Chat) | .14* | .22* | .19* | .06 | .03 | .23* | .25* | .91* | .99* | .81* | 1.00 |  |  |  |
| (5’) Competence (Chat) | .16* | .21* | .19* | .10* | .12* | .18* | .25* | .76* | .79* | .72* | .79* | 1.00 |  |  |
| (6’) Task Orientation (Chat) | .18* | .29* | .26* | .11* | .07 | .30* | .32* | .81* | .87* | .82* | .88* | .83* | 1.00 |  |
| (7’) Psychological Safety (Chat) | .13* | .28* | .25* | .07 | .03 | .30* | .32* | .81* | .88* | .80* | .88* | .81* | .94* | 1.00 |

*Notes:* Note: * p < . 05 for Pearson correlations.

### Table B.3 (p. 57) — Table B.3: Averages of the main variables of interest, by treatment

Cells found on the page: 45/45 (table_cells).

|  | (1) Human - Human | (2) Human - AI | (3) Difference |
|---|---|---|---|
| Relatedness | 4.13 | 4.42 | -0.29*** |
| Relatedness (SE) | (1.52) | (1.59) | (0.10) |
| Task Orientation | 4.42 | 5.26 | -0.84*** |
| Task Orientation (SE) | (1.83) | (1.41) | (0.11) |
| Core Psychological Needs | 4.34 | 4.74 | -0.39*** |
| Core Psychological Needs (SE) | (1.03) | (1.13) | (0.07) |
| Team Climate | 4.69 | 5.31 | -0.62*** |
| Team Climate (SE) | (1.72) | (1.35) | (0.10) |
| Job Satisfaction | 4.39 | 4.77 | -0.39*** |
| Job Satisfaction (SE) | (1.22) | (1.16) | (0.08) |
| Interest | 5.30 | 5.55 | -0.26*** |
| Interest (SE) | (1.43) | (1.38) | (0.09) |
| Preference for book task | 4.63 | 4.66 | -0.03 |
| Preference for book task (SE) | (3.54) | (3.50) | (0.22) |
| Observations | 698 | 393 | 1091 |

### Table B.4 (p. 58) — Table B.4: Internal reliability

Cells found on the page: 28/28 (table_cells).

| Measure Type (scale) | Items ( k) | Cronbach’s α |
|---|---|---|
| Self-reported |  |  |
| Job Interest | 7 | .95 |
| Job Satisfaction | 7 | .95 |
| Relatedness | 8 | .90 |
| Task Orientation | 4 | .91 |
| Competence | 5 | .92 |
| Autonomy | 7 | .92 |
| Psychological Safety | 4 | .89 |
| Chat-extracted |  |  |
| Job Interest (Chat) | 7 | .97 |
| Job Satisfaction (Chat) | 7 | .98 |
| Relatedness (Chat) | 8 | .86 |
| Task Orientation (Chat) | 4 | .98 |
| Competence (Chat) | 5 | .99 |
| Autonomy (Chat) | 7 | .84 |
| Psychological Safety (Chat) | 4 | .98 |

*Notes:* Note: Values report Cronbach’s α coefficients for internal consistency reliability.

### Table B.5 (p. 59) — Table B.5: Effect size estimates (Cohen’s d and Hedges’ g) comparing Human-AI and Human-Human treatments

Cells found on the page: 28/28 (table_cells).

| Variable | Cohen’s d [95% CI] | Hedges’ g [95% CI] |
|---|---|---|
| Job Interest | 0.182 [0.058, 0.306] | 0.182 [0.058, 0.306] |
| Job Satisfaction | 0.323 [0.199, 0.448] | 0.323 [0.199, 0.447] |
| Relatedness | 0.189 [0.066, 0.313] | 0.189 [0.066, 0.313] |
| Task Orientation | 0.498 [0.372, 0.623] | 0.497 [0.372, 0.622] |
| Autonomy | 0.480 [0.354, 0.605] | 0.479 [0.354, 0.604] |
| Competence | 0.138 [0.014, 0.262] | 0.138 [0.014, 0.262] |
| Psychological Safety | 0.249 [0.124, 0.373] | 0.248 [0.124, 0.373] |
| Job Interest (Chat) | 0.528 [0.399, 0.657] | 0.528 [0.399, 0.656] |
| Job Satisfaction (Chat) | 0.669 [0.539, 0.799] | 0.669 [0.538, 0.798] |
| Relatedness (Chat) | 0.378 [0.250, 0.506] | 0.378 [0.250, 0.505] |
| Task Orientation (Chat) | 0.600 [0.470, 0.729] | 0.599 [0.470, 0.728] |
| Autonomy (Chat) | 0.275 [0.148, 0.403] | 0.275 [0.148, 0.402] |
| Competence (Chat) | 0.353 [0.225, 0.480] | 0.352 [0.225, 0.480] |
| Psychological Safety (Chat) | 0.713 [0.583, 0.844] | 0.713 [0.582, 0.843] |

### Table B.6 (p. 60) — Table B.6: Standardized structural equation model estimates for the preregistered model in Figure 3 [Top Panel]

Cells found on the page: 54/54 (table_cells).

| Path | Coeff. | SE | z | p | 95% CI |
|---|---|---|---|---|---|
| (1) HAI → Relatedness | 0.091 | 0.030 | 2.95 | .003 | [0.034, 0.151] |
| (2) HAI → Task Orientation | 0.233 | 0.026 | 8.84 | <.001 | [0.181, 0.284] |
| (3) Relatedness → Job Satisfaction | 0.665 | 0.022 | 30.52 | <.001 | [0.623, 0.708] |
| (3) Task Orientation → Job Satisfaction | 0.291 | 0.024 | 12.30 | <.001 | [0.245, 0.337] |
| (3) HAI → Job Satisfaction | 0.063 | 0.014 | 4.53 | <.001 | [0.036, 0.091] |
| (4) Job Satisfaction → Job Interest | 0.630 | 0.023 | 27.70 | <.001 | [0.585, 0.674] |
| (4) HAI → Job Interest | -0.033 | 0.023 | -1.42 | .156 | [-0.079, 0.013] |
| (5) Job Interest → Willingness to Repeat Task | 0.162 | 0.030 | 5.37 | <.001 | [0.103, 0.221] |
| (5) HAI → Willingness to Repeat Task | -0.010 | 0.030 | -0.33 | .740 | [-0.069, 0.049] |

*Notes:* Note. N = 1,091. Coefficients are standardized. Model estimated using maximum likelihood. Likelihood-ratio test of the model versus the saturated model: χ2(5) = 54.47, p < 0.001. HAI takes the value 1 when a worker is assigned to the Human-AI treatment and 0 otherwise. Core Needs is the average score on the perceived relatedness, competence, and autonomy scales. Residual covariance between relatedness and task orientation was estimated.

### Table B.7 (p. 61) — Table B.7: Standardized Structural Equation Model Estimates for Comprehensive Model in Figure 3 [Bottom Panel]

Cells found on the page: 54/54 (table_cells).

| Corresponding Equation Number and Path | Coeff. | SE | z | p | 95% CI |
|---|---|---|---|---|---|
| (1) HAI → Core Needs | 0.173 | 0.030 | 5.70 | <.001 | [0.114, 0.232] |
| (2) HAI → Team Climate | 0.184 | 0.028 | 6.68 | <.001 | [0.130, 0.238] |
| (3) Core Needs → Job Satisfaction | 0.431 | 0.022 | 19.69 | <.001 | [0.388, 0.474] |
| (3) Team Climate → Job Satisfaction | 0.537 | 0.024 | 22.67 | <.001 | [0.490, 0.583] |
| (3) HAI → Job Satisfaction | 0.018 | 0.016 | 1.14 | .256 | [-0.013, 0.048] |
| (4) Job Satisfaction → Job Interest | 0.630 | 0.023 | 27.70 | <.001 | [0.585, 0.674] |
| (4) HAI → Job Interest | -0.033 | 0.023 | -1.42 | 0.156 | [-0.079, 0.013] |
| (5) Job Interest → Willingness to Repeat Task | 0.162 | 0.030 | 5.37 | <.001 | [0.103, 0.221] |
| (5) HAI → Willingness to Repeat Task | -0.010 | 0.030 | -0.33 | .740 | [-0.069, 0.049] |

*Notes:* Note: N = 1 ,091. Coefficients are standardized. Model estimated using Maximum Likelihood. Likelihood-ratio test of the model versus the saturated model: χ2(5) = 167.64, p < 0.001. HAI takes the value 1 when a worker is assigned to the Human-AI treatment and 0 otherwise. Core Needs is the average score on the perceived relatedness, competence, and autonomy scales. Team Climate is the average score of the task orientation and psychological safety scales. Residual covariance between Core Needs and Team Climate was estimated.

### Table B.8 (p. 61) — Table B.8: Internal reliability for Chat-extracted measures with low temperature (0.01)

Cells found on the page: 14/14 (table_cells).

| Scale (chat-extracted) | Items ( k) | Cronbach’s α |
|---|---|---|
| Job Interest (Chat) | 7 | .95 |
| Job Satisfaction (Chat) | 7 | .95 |
| Relatedness (Chat) | 8 | .82 |
| Task Orientation (Chat) | 4 | .95 |
| Competence (Chat) | 5 | .98 |
| Autonomy (Chat) | 7 | .80 |
| Psychological Safety (Chat) | 4 | .97 |

*Notes:* Note: Values report Cronbach’s α coefficients for internal consistency reliability.

### Table B.9 (p. 62) — Table B.9: Regression results: individual characteristics and treatment effect

Cells found on the page: 60/60 (table_cells).

|  | Job Satisfaction | Job Interest |
|---|---|---|
| Human-AI | 0.422*** | 0.189*** |
| Human-AI (SE) | (0.055) | (0.058) |
| Team Experience | 0.095** | -0.008 |
| Team Experience (SE) | (0.047) | (0.048) |
| Human-AI × Team Experience | -0.226*** | -0.107 |
| Human-AI × Team Experience (SE) | (0.068) | (0.077) |
| English Proficiency | 0.024 | -0.033 |
| English Proficiency (SE) | (0.035) | (0.035) |
| Human-AI × English Proficiency | -0.092* | -0.073 |
| Human-AI × English Proficiency (SE) | (0.053) | (0.058) |
| Agreeableness | 0.149*** | 0.142*** |
| Agreeableness (SE) | (0.043) | (0.046) |
| Human-AI × Agreeableness | -0.084 | -0.118* |
| Human-AI × Agreeableness (SE) | (0.065) | (0.071) |
| Extraversion | 0.026 | 0.032 |
| Extraversion (SE) | (0.043) | (0.048) |
| Human-AI × Extraversion | -0.036 | -0.008 |
| Human-AI × Extraversion (SE) | (0.067) | (0.075) |
| Neuroticism | 0.019 | -0.022 |
| Neuroticism (SE) | (0.049) | (0.049) |
| Human-AI × Neuroticism | -0.026 | -0.007 |
| Human-AI × Neuroticism (SE) | (0.075) | (0.079) |
| Openness | 0.013 | 0.129*** |
| Openness (SE) | (0.036) | (0.042) |
| Human-AI × Openness | -0.000 | 0.009 |
| Human-AI × Openness (SE) | (0.058) | (0.067) |
| Age | 0.060 | 0.031 |
| Age (SE) | (0.038) | (0.037) |
| Human-AI × Age | 0.042 | 0.007 |
| Human-AI × Age (SE) | (0.057) | (0.064) |
| Team Working | 0.191*** | 0.177*** |
| Team Working (SE) | (0.044) | (0.049) |
| Human-AI × Team Working | 0.023 | -0.000 |
| Human-AI × Team Working (SE) | (0.070) | (0.082) |
| AI Use | 0.033 | 0.080** |
| AI Use (SE) | (0.038) | (0.038) |
| Human-AI × AI Use | 0.347*** | 0.039 |
| Human-AI × AI Use (SE) | (0.061) | (0.066) |
| Woman | -0.011 | 0.058 |
| Woman (SE) | (0.036) | (0.037) |
| Human-AI × Woman | 0.014 | -0.083 |
| Human-AI × Woman (SE) | (0.056) | (0.060) |
| Conscientiousness | 0.033 | 0.002 |
| Conscientiousness (SE) | (0.042) | (0.043) |
| Human-AI × Conscientiousness | 0.054 | 0.102 |
| Human-AI × Conscientiousness (SE) | (0.064) | (0.069) |
| Constant | -0.153*** | -0.068* |
| Constant (SE) | (0.038) | (0.035) |
| N | 1,091 | 1,091 |
| R2 | 0.219 | 0.124 |
| F-statistic | 17.00 | 7.16 |

*Notes:* Clustered standard errors at the team level. All variables standardized except Human-AI dummy. ∗p < 0.05, ∗∗p < 0.01, ∗∗∗p < 0.001

### Figure 1 (p. 7) — Figure 1: Conceptual Framework

Path diagrams showing the conceptual framework for the preregistered and comprehensive models with hypothesized positive and negative relationships.

### Figure 2 (p. 15) — Figure 2: Averages of variables of interest by treatment along with 95% confidence intervals

Bar chart showing the averages of variables of interest by treatment along with 95% confidence intervals.

### Figure 3 (p. 18) — Figure 3: Structural estimates of Figure 1

Top Panel: ML estimation of the preregistered structural equation model in Figure 1 with standard errors clustered at the team level. Bottom Panel: ML estimation of the comprehensive structural equation model (Comprehensive model) with standard errors clustered at the team level.

| label | value |
|---|---|
| β1 | 0.09** |
| β2 | 0.23*** |
| γ3 | 0.67*** |
| δ3 | 0.29*** |
| γ4 | 0.64*** |
| γ5 | 0.16*** |
| β3 | 0.06*** |
| β4 | -0.03 |
| β5 | -0.01 |
| β1 | 0.17*** |
| β2 | 0.18*** |
| γ3 | 0.43*** |
| δ3 | 0.54*** |
| γ4 | 0.63*** |
| γ5 | 0.16*** |
| β3 | 0.02 |
| β4 | -0.03 |
| β5 | -0.01 |

Numbers found on the page: 18/18.

### Figure 4 (p. 19) — Figure 4: Share of positive effect of Human-AI on job satisfaction due to each mediator (range of blues), and share due to direct effect (green)

Pie chart illustrating the share of positive effect of Human-AI on job satisfaction due to each mediator.

### Figure 5 (p. 20) — Figure 5: Interaction effects on Job Satisfaction and Job Interest

Coefficient plots showing interaction effects on Job Satisfaction and Job Interest.

### Figure B.5 (p. 63) — Kernel densities of all the variables

Kernel density plots of various variables of interest comparing Human-Human and Human-AI treatments.

### Figure B.6 (p. 64) — Figure B.6: Structural estimates of Figure 1 using Chat-extracted measures

ML estimation of the structural equation model in Figure 1 using the chat-extracted measures. Includes both preregistered and comprehensive model's predictions with standardized coefficients.

| label | value |
|---|---|
| β1 | 0.018*** |
| β2 | 0.28*** |
| γ3 | 0.37*** |
| δ3 | 0.59*** |
| γ4 | 0.97*** |
| γ5 | -0.01 |
| β3 | 0.08*** |
| β4 | -0.05*** |
| β5 | -0.002 |
| β1 | 0.17** |
| β2 | 0.30*** |
| γ3 | 0.39*** |
| δ3 | 0.57*** |
| γ4 | 0.97*** |
| γ5 | 0.01 |
| β3 | 0.07*** |
| β4 | 0.05*** |
| β5 | -0.002 |

Numbers found on the page: 18/18.

### Figure B.7 (p. 65) — Figure B.7: Structural estimates of Figure 1 using Chat-extracted measures with a low-temperature model (0.01)

ML estimation of the structural equation model in Figure 1 using the chat-extracted measures and a low-temperature model (0.01). Includes preregistered and comprehensive model's predictions with standardized coefficients.

| label | value |
|---|---|
| β1 | 0.013*** |
| β2 | 0.27*** |
| γ3 | 0.34*** |
| δ3 | 0.60*** |
| γ4 | 0.94*** |
| γ5 | 0.03 |
| β3 | 0.11*** |
| β4 | -0.12*** |
| β5 | 0.002 |
| β1 | 0.13** |
| β2 | 0.27*** |
| γ3 | 0.24*** |
| δ3 | 0.66*** |
| γ4 | 0.94*** |
| γ5 | 0.03 |
| β3 | 0.12*** |
| β4 | -0.12*** |
| β5 | -0.002 |

Numbers found on the page: 18/18.

### Figure B.8 (p. 65) — Figure B.8: Structural equation model estimates for all 5 mediator paths from Human-AI to Job Satisfaction

ML estimation of the structural equation model, including all 5 individual mediators. Standardized coefficients are shown.

| label | value |
|---|---|
| Path coefficient | 0.07* |
| Path coefficient | 0.22*** |
| Path coefficient | 0.09** |
| Path coefficient | 0.23*** |
| Path coefficient | 0.12*** |
| Path coefficient | 0.06*** |
| Path coefficient | 0.07*** |
| Path coefficient | 0.60*** |
| Path coefficient | 0.24*** |
| Path coefficient | 0.07* |
| Path coefficient | 0.052*** |

Numbers found on the page: 11/11.

### Numbers stated in the text

- p. 3 ✓ “We then experimentally tested this framework using a between-subjects design with online workers ( n = 1, 091) who performed a creative task, namely, developing the main elements of a book cover, either with another human (Human–Human treatment) or with GenAI (Human–AI treatment).” — Sample size
- p. 3 ✓ “In the Human–Human treatment ( n = 698), participants collaborated with another participant via a real-time chat interface, and in the Human–AI treatment (n = 393), they collaborated with a prompted GenAI system using the same interface.” — Sample size by arm
- p. 3 ✓ “Quantitatively, the overall effect sizes of GenAI on core psychological needs and team climate (Cohen’s d ranging from 0.1 to 0.5) were at least as large as those observed for work performance (Cohen’s d = 0 .3).” — Effect sizes of GenAI on core psychological needs, team climate, and work performance
- p. 3 ✓ “These performance effects are broadly consistent with meta-analytic findings of 0.23 and 0.27 reported in Holzner et al. (2025) and Vaccaro et al. (2024), as well as the estimate of 0.40 in Noy and Zhang (2023).” — Meta-analytic effect sizes of GenAI on performance in prior literature
- p. 4 ✓ “Second, Ju and Aral (2026) show that individuals randomly assigned to use AI in an ad-creation task outperform human teams on one of three creativity metrics.” — Prior evidence on AI vs human teams on creativity metrics
- p. 8 ✓ “The experiment was conducted online via Prolific between December 2025 and January 2026, recruiting 1 , 091 U.S.-based participants with no demographic restrictions.” — Total sample size and recruitment details
- p. 8 ✓ “Participants received a fixed payment of £3 for completing the task.” — Fixed payment for the task
- p. 8 ✓ “Data collection continued until the target sample was reached, with 698 participants assigned to the HH treatment and 393 to the HAI treatment.” — Sample size per treatment arm
- p. 8 ✓ “Total payment consisted of a fixed payment of £3 and a performance-based bonus of up to £2, contingent on participants’ decisions, the accuracy of their comprehension 2To deploy our experiment” — Compensation components
- p. 9 ✓ “Participants spent an average of approximately 40 minutes completing the experiment, including 15 minutes dedicated to the collaborative task itself, and received an average total payment of £3.95.4” — Average time spent and total payment
- p. 9 ✓ “This check served as an exclusion criterion: participants who answered more than one question incorrectly were excluded and did not receive payment (50 participants; see Appendix A for details).” — Number of participants excluded for failing the comprehension check
- p. 9 ✓ “In the HH treatment, participants were paired with another Prolific participant based on arrival time and could wait up to five minutes for a match.” — Maximum waiting time for matching
- p. 9 ✓ “Participants who were not matched within this time exited the experiment and received £1.50.” — Payment for unmatched participants
- p. 9 ✓ “This included 218 participants who could not find a match.” — Number of unmatched participants
- p. 9 ✓ “We also had 58 participants (8.3% of the sample) whose partners did not complete the cooperative task.” — Number and percentage of participants whose partners dropped out
- p. 9 ✓ “Overall, the cost of paying unmatched participants was small, accounting for approximately 6% of the cost per observation.” — Cost of unmatched participants
- p. 9 ✓ “Instead, participants earned £0.25 for each correct answer on the first attempt, thereby providing a financial incentive to carefully read the task materials.” — Bonus payment for comprehension check
- p. 9 ✓ “Once matched, teams had a 1.5-minute communication phase to exchange messages before response fields became available and could continue chatting while submitting individual answers.” — Duration of communication phase
- p. 9 ✓ “Participants were required to spend at least five minutes on the task.” — Minimum time required on the task
- p. 10 ✓ “In the HAI treatment, participants were immediately paired with a prompted ChatGPT system (version 5.2), accessible directly from the experiment interface (see Figure A.1).” — AI system used in the HAI treatment
- p. 10 ✓ “Participants made 10 choices between the book task (fixed at 5 minutes) and the alternative clicking task (varying from 1 to 10 minutes per decision).” — Choice options in the multiple price list
- p. 11 ✓ “One of the ten decisions was randomly selected for implementation, and completion was incentivized with an additional fixed payment of £1.” — Bonus payment for the second task
- p. 11 ✓ “Each rater evaluated up to 20 randomly assigned responses per component (title, genre description, and background image description).” — Number of responses evaluated by each rater
- p. 11 ✓ “Raters scored each component across five dimensions (relevance, clarity, creativity, effort, and appeal) on a 1–10 scale.” — Rating scale for task outputs
- p. 11 ✓ “Each response was evaluated by an average of 3 independent raters.” — Average number of raters per response
- p. 11 ✓ “Overall, the mean agreement level was 72.2%.” — Mean inter-rater agreement level
- p. 12 ✓ “For the performance rating, we recruited 180 raters.” — Number of independent raters recruited
- p. 12 ✓ “Each rater received a fixed payment of £3 to evaluate a set of responses from participants in the main study; the rating session lasted 29 minutes on average.” — Rater compensation and average session duration
- p. 12 ✓ “We used an open source model (Mistral-3.2-24B-Instruct-2506) with a temperature of 0.7, which is the default” — AI model and parameter used to infer psychological scales
- p. 13 ✓ “At this temperature, we calculated the average reported value across 5 independent requests for each chat and each item of the psychological scales to account for stochastic variations.” — Number of requests to the AI model
- p. 13 ✓ “The chat-extracted measures showed high internal validity (Average Cronbach’s α = 0.94), in line with the original metrics (0.92, see Table B.4 in Appendix B) and were also positively and significantly correlated with the original self-reported metrics (see Table B.2).” — Internal validity of chat-extracted measures and original metrics
- p. 13 ✓ “Overall, the correlation between measures for core psychological needs, team climate, job interest, and satisfaction was 0.19, 0.33, 0.12, and 0.23 (all p’s < 0.001), respectively.” — Correlations between chat-extracted and self-reported measures
- p. 13 ✓ “Using the same approach, we estimated the share of content that related to the work task, finding that, on average, 86 .6% of the chat content was task-related.” — Estimated average share of task-related chat content
- p. 13 ✓ “This share of work-related chats was significantly higher in the Human-AI treatment (96 .1%) than in the Human-Human treatment (81 .1%) (Proportion Test, z = 6 .828, p < 0.001).” — Comparison of task-related chat content between treatments
- p. 14 ✓ “A multivariate test ( F (11, 1089) = 0 .86, p = 0 .5802) confirms that we cannot reject the null hypothesis of joint covariates balance (see Appendix Section A.14 for a detailed description of scales).” — Multivariate test for joint covariate balance
- p. 15 ✓ “To encourage communication, our design required participants to chat during the first 90 seconds of the task, before response fields became available.” — Duration of mandatory chat phase
- p. 15 ✓ “Most teams participated in the chat, defined as exchanging at least one message (94.3%).” — Percentage of teams that participated in the chat
- p. 15 ✓ “Participants sent more messages in the Human-Human treatment ( mean = 8.0, SD = 6.0) than in the Human–AI treatment ( mean = 6 .3, SD = 4 .2; t = 5 .05, p < 0.001).” — Number of messages sent by treatment
- p. 15 ✓ “However, messages were substantially longer in the Human–AI treatment ( mean words per message = 19 .6 vs. 10 .0; t = 8 .93, p < 0.001).” — Average words per message by treatment
- p. 15 ✓ “As a result, participants in the Human–AI treatment sent, on average, 36.6% more words ( mean = 113.0, SD = 113.1 vs. mean = 82.7, SD = 77.0; t = 4.94, p < 0.001).” — Total words sent by treatment
- p. 15 ✗ “In the Human-AI treatment, GenAI and humans sent a similar number of messages ( t = 0 .77, p = 0 .443), but GenAI messages were approximately four times longer, averaging 77.7 words (t = 21.91, p < 0.001).” — Comparison of messages sent by GenAI vs humans in the HAI treatment
- p. 16 ✓ “First, about 73 .5% of the workers rated team climate as above neutral (see Figure B.5, first row, right panel).” — Percentage of workers rating team climate above neutral
- p. 16 ✓ “This positive pattern was more pronounced in Human-AI (83 .5%) than in Human-Human (67 .9%) (Proportion Test, z = 9 .644, p < 0.001).” — Percentage of positive team climate ratings by treatment
- p. 16 ✓ “Within-team answers are significantly more similar (43.8%) than answers from randomly matched participants (25.4%) ( t = 12.39, p < 0.001), confirming meaningful collaboration within teams.” — Similarity of answers within teams vs randomly matched participants
- p. 16 ✓ “For actual teams, the similarity scores were 59 .6%, 36.1%, and 35.8% for the title, genre, and background image, respectively; all substantially and significantly higher than the corresponding scores for randomly matched participants (26 .3%, 24.1%, and 25.8%; all p’s < 0.001 for the three pairwise t-tests).” — Component-specific similarity scores within teams vs randomly matched participants
- p. 17 ✓ “These two channels are of similar magnitude, as the indirect effect of Human-AI teams on job satisfaction is both statistically significant and equal to 0.06 (both p’s < 0.005, calculated with 10 , 000 bootstrapped samples, Hayes, 2015).” — Indirect effect of Human-AI teams on job satisfaction
- p. 17 ✓ “The direct effect of the treatment on job satisfaction (β3 = 0.06) is similar in magnitude to the indirect effects via perceived relatedness ( β1 × γ3 = 0 .06) and task orientation (β2 × δ3 = 0 .07), implying a total effect more than twice larger than the direct effect.” — Direct and indirect effects of treatment on job satisfaction
- p. 18 ✓ “The indirect effect of Human-AI teams on job satisfaction via team climate ( β2 × δ3 = 0.10, p < 0.001) was slightly larger than the indirect effect via core psychological needs (β1 × γ3 = 0.07, p = 0.001).” — Indirect effect of Human-AI teams on job satisfaction via mediators
- p. 18 ✓ “Second, effect sizes of Human-AI teams on core psychological needs, team climate, job satisfaction, and job interest were larger than those based on self-reported measures (Cohen’s d from 0.3 to 0.7 rather than Cohen’s d from 0.1 to 0.5).” — Effect sizes using chat-extracted vs self-reported measures
- p. 19 ✓ “Overall, the indirect effects of Human-AI teams account for 72.6% of the total effect, implying a direct effect not accounted for in our model equal to only 27.4% (see also Figure 4).” — Share of total effect accounted for by indirect vs direct effects
- p. 19 ✓ “In line with our hypotheses, the most important factors are perceived relatedness and task orientation account for almost 60% of the effect of Human-AI teams on job satisfaction.” — Share of effect explained by perceived relatedness and task orientation
- p. 20 ✓ “Despite the Human-AI coefficient being larger for the bottom quartile than for the top quartile, this difference is not statistically significant, whether we consider job interest (F (1, 1089) = 0.64, p = 0.426) or job satisfaction ( F (1, 1089) = 0.88, p = 0.349).” — Test for difference in treatment effects across quartiles
- p. 21 ✓ “Although we observe a significant effect of the Human–AI treatment on job interest and job satisfaction across quartiles, the interquartile spread is significantly reduced in the Human–AI treatment for job interest ( z = −2.11, p = 0.035), but not for job satisfaction (z = −0.79, p = 0.429).” — Effect of treatment on the interquartile spread of job interest and job satisfaction
- p. 21 ✓ “We first note that overall output quality, computed as the average rating across the three dimensions (title, genre, and background), was 5.80 ( SD = 1.22), corresponding to “Good: above average; meets most expectations with minor issues” (see Appendix A).” — Overall output quality rating
- p. 21 ✓ “Only 1.4% of tasks were rated 3 or below, corresponding to “Poor: numerous issues; substantial improvement required” or worse.” — Percentage of tasks with poor performance ratings
- p. 21 ✓ “In line with prior literature, working with AI increased performance, with an average overall output quality of 6.08 ( SD = 1.23) in Human-AI teams compared to 5.67 ( SD = 1.20) in Human-Human teams.” — Average overall output quality by treatment
- p. 22 ✓ “The motivational effects of AI are substantial and comparable in magnitude to its effects on team performance (Cohen’s d = 0.3).” — Comparison of AI effect size on motivation vs team performance
- p. 23 ✓ “Using the standard 100-item HEXACO inventory, ChatGPT-5.2 scored high on Agreeableness (4.4/5) and Conscientiousness (4.5/5), well above human norms (z-scores of 2.6 and 2.0, respectively; Lee and Ashton see 2018).” — Personality traits scores for ChatGPT-5.2
- p. 23 ✗ “ChatGPT-5.2 also scored higher than humans on openness and extraversion, but not significantly, and was significantly less neurotic ( M = 2.1 vs. M = 3.4, SD = 0.62).” — Additional personality trait scores for ChatGPT-5.2 vs humans
- p. 24 ✓ “It is thus not surprising that most participants (72.8%) reported a positive attitude toward teamwork in the team orientation scale, and 40.4% reported working in teams frequently or systematically.” — Participants' attitudes and frequency regarding teamwork

## c. The estimates mapped to the estimands

### E1 — In Book cover task, Human-AI team versus Human-Human team on Job Interest

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table B.3, col (3) Difference, row Interest | Raw difference in means | 698 | 5.3 | 1.43 | 393 | 5.55 | 1.38 | 1091 | -0.26*** | -0.26 | mean_difference | points | 0.09 |  |  | *** |  |  | p. 57 ✓ “Interest \| 5.30 \| 5.55 \| -0.26***” |  |
| est_2 | robustness | Table B.5, col Cohen’s d [95% CI], row Job Interest | Standardized mean difference (Cohen's d) |  |  |  |  |  |  |  | 0.182 [0.058, 0.306] | 0.182 | standardized_difference | SDs |  | [0.058, 0.306] |  |  |  |  | p. 59 ✓ “Job Interest \| 0.182 [0.058, 0.306]” |  |
| est_3 | robustness | Table B.6, panel Top Panel, col Coeff., row (4) HAI → Job Interest | Structural equation model controlling for mediators |  |  |  |  |  |  | 1091 | -0.033 | -0.033 | regression_coefficient | SDs | 0.023 | [-0.079, 0.013] | 0.156 |  | -1.42 | team level | p. 60 ✓ “(4) HAI → Job Interest \| -0.033 \| 0.023 \| -1.42 \| .156 \| [-0.079, 0.013]” |  |
| est_4 | robustness | Table B.9, col Job Interest, row Human-AI | OLS regression with standardized interactions |  | -0.068 |  |  |  |  | 1091 | 0.189*** | 0.189 | regression_coefficient | SDs | 0.058 |  |  | *** |  | team level | p. 62 ✓ “Human-AI \| 0.189***” |  |

*Why est_1 is the main estimate:* Raw difference between treatment and control groups reported in the main results section.

### E2 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table B.3, col (3) Difference, row Job Satisfaction | Raw difference in means | 698 | 4.39 | 1.22 | 393 | 4.77 | 1.16 | 1091 | -0.39*** | -0.39 | mean_difference | points | 0.08 |  |  | *** |  |  | p. 57 ✓ “Job Satisfaction \| 4.39 \| 4.77 \| -0.39***” |  |
| est_6 | robustness | Table B.6, panel Top Panel, col Coeff., row (3) HAI → Job Satisfaction | Structural equation model controlling for mediators |  |  |  |  |  |  | 1091 | 0.063 | 0.063 | regression_coefficient | SDs | 0.014 | [0.036, 0.091] |  | <.001 | 4.53 | team level | p. 60 ✓ “(3) HAI → Job Satisfaction \| 0.063 \| 0.014 \| 4.53 \| <.001 \| [0.036, 0.091]” |  |

*Why est_5 is the main estimate:* Raw difference between treatment and control groups reported in the main results section.

### E3 — In Book cover task, Human-AI team versus Human-Human team on Perceived Relatedness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table B.3, col (3) Difference, row Relatedness | Raw difference in means | 698 | 4.13 | 1.52 | 393 | 4.42 | 1.59 | 1091 | -0.29*** | -0.29 | mean_difference | points | 0.1 |  |  | *** |  |  | p. 57 ✓ “Relatedness \| 4.13 \| 4.42 \| -0.29***” |  |

*Why est_7 is the main estimate:* Raw difference between treatment and control groups reported in the main results section.

### E4 — In Book cover task, Human-AI team versus Human-Human team on Task Orientation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table B.3, col (3) Difference, row Task Orientation | Raw difference in means | 698 | 4.42 | 1.83 | 393 | 5.26 | 1.41 | 1091 | -0.84*** | -0.84 | mean_difference | points | 0.11 |  |  | *** |  |  | p. 57 ✓ “Task Orientation \| 4.42 \| 5.26 \| -0.84***” |  |

*Why est_8 is the main estimate:* Raw difference between treatment and control groups reported in the main results section.

### E5 — In Book cover task, Human-AI team versus Human-Human team on Perceived Competence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table B.5, col Cohen’s d [95% CI], row Competence | Standardized mean difference (Cohen's d) |  |  |  |  |  |  |  | 0.138 [0.014, 0.262] | 0.138 | standardized_difference | SDs |  | [0.014, 0.262] |  |  |  |  | p. 59 ✓ “Competence \| 0.138 [0.014, 0.262]” |  |

*Why est_9 is the main estimate:* The only standalone treatment effect estimate for perceived competence in the main tables.

### E6 — In Book cover task, Human-AI team versus Human-Human team on Perceived Autonomy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table B.5, col Cohen’s d [95% CI], row Autonomy | Standardized mean difference (Cohen's d) |  |  |  |  |  |  |  | 0.480 [0.354, 0.605] | 0.48 | standardized_difference | SDs |  | [0.354, 0.605] |  |  |  |  | p. 59 ✓ “Autonomy \| 0.480 [0.354, 0.605]” |  |

*Why est_10 is the main estimate:* The only standalone treatment effect estimate for perceived autonomy in the main tables.

### E7 — In Book cover task, Human-AI team versus Human-Human team on Psychological Safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table B.5, col Cohen’s d [95% CI], row Psychological Safety | Standardized mean difference (Cohen's d) |  |  |  |  |  |  |  | 0.249 [0.124, 0.373] | 0.249 | standardized_difference | SDs |  | [0.124, 0.373] |  |  |  |  | p. 59 ✓ “Psychological Safety \| 0.249 [0.124, 0.373]” |  |

*Why est_11 is the main estimate:* The only standalone treatment effect estimate for psychological safety in the main tables.

### E8 — In Book cover task, Human-AI team versus Human-Human team on Core Psychological Needs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table B.3, col (3) Difference, row Core Psychological Needs | Raw difference in means | 698 | 4.34 | 1.03 | 393 | 4.74 | 1.13 | 1091 | -0.39*** | -0.39 | mean_difference | points | 0.07 |  |  | *** |  |  | p. 57 ✓ “Core Psychological Needs \| 4.34 \| 4.74 \| -0.39***” |  |

*Why est_12 is the main estimate:* Raw difference between treatment and control groups reported in the main results section.

### E9 — In Book cover task, Human-AI team versus Human-Human team on Team Climate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table B.3, col (3) Difference, row Team Climate | Raw difference in means | 698 | 4.69 | 1.72 | 393 | 5.31 | 1.35 | 1091 | -0.62*** | -0.62 | mean_difference | points | 0.1 |  |  | *** |  |  | p. 57 ✓ “Team Climate \| 4.69 \| 5.31 \| -0.62***” |  |

*Why est_13 is the main estimate:* Raw difference between treatment and control groups reported in the main results section.

### E10 — In Book cover task, Human-AI team versus Human-Human team on Willingness to repeat task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table B.3, col (3) Difference, row Preference for book task | Raw difference in means | 698 | 4.63 | 3.54 | 393 | 4.66 | 3.5 | 1091 | -0.03 | -0.03 | mean_difference | points | 0.22 |  |  |  |  |  | p. 57 ✓ “Preference for book task \| 4.63 \| 4.66 \| -0.03” |  |

*Why est_14 is the main estimate:* Raw difference between treatment and control groups reported in the main results section.

### E11 — In Book cover task, Human-AI team versus Human-Human team on Overall Quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 2, col (1) Quality (overall), row Human-AI | OLS regression |  | 5.67 |  |  |  |  | 983 | 0.413*** | 0.413 | regression_coefficient | points | 0.081 |  |  | *** |  | team level | p. 22 ✓ “Human-AI \| 0.413***” | p. 21 ✓ “working with AI increased performance, with an average overall output quality of 6.08 ( SD = 1.23) in Human-AI teams compared to 5.67 ( SD = 1.20) in Human-Human teams.” |

*Why est_15 is the main estimate:* Main table for task performance outcomes.

### E12 — In Book cover task, Human-AI team versus Human-Human team on Title Quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 2, col (2) Title, row Human-AI | OLS regression |  | 5.696 |  |  |  |  | 1058 | 0.377*** | 0.377 | regression_coefficient | points | 0.113 |  |  | *** |  | team level | p. 22 ✓ “Human-AI \| 0.377***” |  |

*Why est_16 is the main estimate:* Main table for task performance outcomes.

### E13 — In Book cover task, Human-AI team versus Human-Human team on Genre Quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 2, col (3) Genre, row Human-AI | OLS regression |  | 5.331 |  |  |  |  | 1047 | 0.546*** | 0.546 | regression_coefficient | points | 0.124 |  |  | *** |  | team level | p. 22 ✓ “Human-AI \| 0.546***” |  |

*Why est_17 is the main estimate:* Main table for task performance outcomes.

### E14 — In Book cover task, Human-AI team versus Human-Human team on Background Quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 2, col (4) Background, row Human-AI | OLS regression |  | 5.989 |  |  |  |  | 1051 | 0.251** | 0.251 | regression_coefficient | points | 0.111 |  |  | ** |  | team level | p. 22 ✓ “Human-AI \| 0.251**” |  |

*Why est_18 is the main estimate:* Main table for task performance outcomes.

### E15 — In Book cover task, Human-AI team versus Human-Human team on Job Interest (Chat)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table B.5, col Cohen’s d [95% CI], row Job Interest (Chat) | Standardized mean difference (Cohen's d) |  |  |  |  |  |  |  | 0.528 [0.399, 0.657] | 0.528 | standardized_difference | SDs |  | [0.399, 0.657] |  |  |  |  | p. 59 ✓ “Job Interest (Chat) \| 0.528 [0.399, 0.657]” |  |

*Why est_19 is the main estimate:* The standalone treatment effect estimate for the chat-extracted measure.

### E16 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction (Chat)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table B.5, col Cohen’s d [95% CI], row Job Satisfaction (Chat) | Standardized mean difference (Cohen's d) |  |  |  |  |  |  |  | 0.669 [0.539, 0.799] | 0.669 | standardized_difference | SDs |  | [0.539, 0.799] |  |  |  |  | p. 59 ✓ “Job Satisfaction (Chat) \| 0.669 [0.539, 0.799]” |  |

*Why est_20 is the main estimate:* The standalone treatment effect estimate for the chat-extracted measure.

### E17 — In Book cover task, Human-AI team versus Human-Human team on Relatedness (Chat)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table B.5, col Cohen’s d [95% CI], row Relatedness (Chat) | Standardized mean difference (Cohen's d) |  |  |  |  |  |  |  | 0.378 | 0.378 | standardized_difference | SDs |  | [0.25, 0.506] |  |  |  |  | p. 59 ✓ “0.378 [0.250, 0.506]” |  |
| E17_2 | robustness | Table B.5, col Hedges’ g [95% CI], row Relatedness (Chat) | Standardized mean difference (Hedges' g) |  |  |  |  |  |  |  | 0.378 | 0.378 | standardized_difference | SDs |  | [0.25, 0.505] |  |  |  |  | p. 59 ✓ “0.378 [0.250, 0.505]” |  |
| E17_3 | robustness | Figure B.6, row β1 | Structural equation model (SEM) path coefficient using chat-extracted measures |  |  |  |  |  |  |  | 0.018 | 0.018 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 64 ✓ “β1: 0.018***” |  |
| E17_4 | robustness | Figure B.7, row β1 | SEM path coefficient using chat-extracted measures with a low-temperature model |  |  |  |  |  |  |  | 0.013 | 0.013 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 65 ✓ “β1: 0.013***” |  |

*Why E17_1 is the main estimate:* The main text emphasizes these standardized effect sizes.

### E18 — In Book cover task, Human-AI team versus Human-Human team on Task Orientation (Chat)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table B.5, col Cohen’s d [95% CI], row Task Orientation (Chat) | Standardized mean difference (Cohen's d) |  |  |  |  |  |  |  | 0.600 | 0.6 | standardized_difference | SDs |  | [0.47, 0.729] |  |  |  |  | p. 59 ✓ “0.600 [0.470, 0.729]” |  |
| E18_2 | robustness | Table B.5, col Hedges’ g [95% CI], row Task Orientation (Chat) | Standardized mean difference (Hedges' g) |  |  |  |  |  |  |  | 0.599 | 0.599 | standardized_difference | SDs |  | [0.47, 0.728] |  |  |  |  | p. 59 ✓ “0.599 [0.470, 0.728]” |  |
| E18_3 | robustness | Figure B.6, row β2 | SEM path coefficient using chat-extracted measures |  |  |  |  |  |  |  | 0.28 | 0.28 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 64 ✓ “β2: 0.28***” |  |
| E18_4 | robustness | Figure B.7, row β2 | SEM path coefficient using chat-extracted measures with a low-temperature model |  |  |  |  |  |  |  | 0.27 | 0.27 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 65 ✓ “β2: 0.27***” |  |

*Why E18_1 is the main estimate:* The main text emphasizes these standardized effect sizes.

### E19 — In Book cover task, Human-AI team versus Human-Human team on Autonomy (Chat)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table B.5, col Cohen’s d [95% CI], row Autonomy (Chat) | Standardized mean difference (Cohen's d) |  |  |  |  |  |  |  | 0.275 | 0.275 | standardized_difference | SDs |  | [0.148, 0.403] |  |  |  |  | p. 59 ✓ “0.275 [0.148, 0.403]” |  |
| E19_2 | robustness | Table B.5, col Hedges’ g [95% CI], row Autonomy (Chat) | Standardized mean difference (Hedges' g) |  |  |  |  |  |  |  | 0.275 | 0.275 | standardized_difference | SDs |  | [0.148, 0.402] |  |  |  |  | p. 59 ✓ “0.275 [0.148, 0.402]” |  |

*Why E19_1 is the main estimate:* The main text emphasizes these standardized effect sizes.

### E20 — In Book cover task, Human-AI team versus Human-Human team on Competence (Chat)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table B.5, col Cohen’s d [95% CI], row Competence (Chat) | Standardized mean difference (Cohen's d) |  |  |  |  |  |  |  | 0.353 | 0.353 | standardized_difference | SDs |  | [0.225, 0.48] |  |  |  |  | p. 59 ✓ “0.353 [0.225, 0.480]” |  |
| E20_2 | robustness | Table B.5, col Hedges’ g [95% CI], row Competence (Chat) | Standardized mean difference (Hedges' g) |  |  |  |  |  |  |  | 0.352 | 0.352 | standardized_difference | SDs |  | [0.225, 0.48] |  |  |  |  | p. 59 ✓ “0.352 [0.225, 0.480]” |  |

*Why E20_1 is the main estimate:* The main text emphasizes these standardized effect sizes.

### E21 — In Book cover task, Human-AI team versus Human-Human team on Psychological Safety (Chat)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table B.5, col Cohen’s d [95% CI], row Psychological Safety (Chat) | Standardized mean difference (Cohen's d) |  |  |  |  |  |  |  | 0.713 | 0.713 | standardized_difference | SDs |  | [0.583, 0.844] |  |  |  |  | p. 59 ✓ “0.713 [0.583, 0.844]” |  |
| E21_2 | robustness | Table B.5, col Hedges’ g [95% CI], row Psychological Safety (Chat) | Standardized mean difference (Hedges' g) |  |  |  |  |  |  |  | 0.713 | 0.713 | standardized_difference | SDs |  | [0.582, 0.843] |  |  |  |  | p. 59 ✓ “0.713 [0.582, 0.843]” |  |

*Why E21_1 is the main estimate:* The main text emphasizes these standardized effect sizes.

### E22 — In Book cover task, Human-AI team versus Human-Human team on Core Psychological Needs (Chat)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Figure B.6, panel Bottom Panel, row beta1 | Structural equation model using chat-extracted measures |  |  |  |  |  |  | 1029 | 0.17** | 0.17 | regression_coefficient | SDs |  |  |  | ** |  |  | p. 64 ✓ “- β1: 0.17**” |  |

*Why est_21 is the main estimate:* Structural equation model estimates based on chat data.

### E23 — In Book cover task, Human-AI team versus Human-Human team on Team Climate (Chat)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Figure B.6, panel Bottom Panel, row beta2 | Structural equation model using chat-extracted measures |  |  |  |  |  |  | 1029 | 0.30*** | 0.3 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 64 ✓ “- β2: 0.30***” |  |

*Why est_22 is the main estimate:* Structural equation model estimates based on chat data.

### E24 — In Book cover task, Human-AI team versus Human-Human team on Share of task-related content in chats

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | text | Proportion test comparing groups on chat content |  | 81.1 |  |  | 96.1 |  |  |  |  |  |  |  |  |  | <0.001 | z = 6.828 |  | p. 13 ✓ “This share of work-related chats was significantly higher in the Human-AI treatment (96 .1%) than in the Human-Human treatment (81 .1%) (Proportion Test, z = 6 .828, p < 0.001).” |  |

*Why est_23 is the main estimate:* The only estimate for this behavioral measure.

### E25 — In Book cover task, Human-AI team versus Human-Human team on Number of messages sent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | text | Descriptive comparison of means reported in the text |  | 8.0 | 6.0 |  | 6.3 | 4.2 |  |  |  |  | messages |  |  |  | < 0.001 | t = 5 .05 |  | p. 15 ✓ “Participants sent more messages in the Human-Human treatment ( mean = 8.0, SD = 6.0) than in the Human–AI treatment ( mean = 6 .3, SD = 4 .2; t = 5 .05, p < 0.001).” |  |

*Why E25_1 is the main estimate:* The only estimate reported for this outcome.

### E26 — In Book cover task, Human-AI team versus Human-Human team on Words per message

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | text | Descriptive comparison of means reported in the text |  | 10.0 |  |  | 19.6 |  |  |  |  |  | words |  |  |  | < 0.001 | t = 8 .93 |  | p. 15 ✓ “However, messages were substantially longer in the Human–AI treatment ( mean words per message = 19 .6 vs. 10 .0; t = 8 .93, p < 0.001).” |  |

*Why E26_1 is the main estimate:* The only estimate reported for this outcome.

### E27 — In Book cover task, Human-AI team versus Human-Human team on Total words sent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | text | Comparison of means (t-test) |  | 82.7 | 77.0 |  | 113.0 | 113.1 |  | 36.6% | 36.6 | percent_change | percent |  |  |  | <0.001 | t = 4.94 |  | p. 15 ✓ “As a result, participants in the Human–AI treatment sent, on average, 36.6% more words ( mean = 113.0, SD = 113.1 vs. mean = 82.7, SD = 77.0; t = 4.94, p < 0.001).” |  |

*Why est_24 is the main estimate:* The only estimate for total words sent.

### E28 — In Book cover task, Human-AI team versus Human-Human team on Proportion rating team climate above neutral

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | text | Proportion test reported in the text |  | 67.9 |  |  | 83.5 |  |  |  |  |  | percent |  |  |  | < 0.001 | z = 9 .644 |  | p. 16 ✓ “This positive pattern was more pronounced in Human-AI (83 .5%) than in Human-Human (67 .9%) (Proportion Test, z = 9 .644, p < 0.001).” |  |

*Why E28_1 is the main estimate:* The only estimate reported for this outcome.

### E29 — In Book cover task, Human-AI team versus Human-Human team on Interquartile spread of Job Interest

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | text | Test of interquartile spread differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.035 |  | z = -2.11 |  | p. 21 ✓ “Although we observe a significant effect of the Human–AI treatment on job interest and job satisfaction across quartiles, the interquartile spread is significantly reduced in the Human–AI treatment for job interest ( z = −2.11, p = 0.035)...” |  |

*Why est_25 is the main estimate:* The only estimate for the interquartile spread.

### E30 — In Book cover task, Human-AI team versus Human-Human team on Interquartile spread of Job Satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | text | Test for difference in interquartile spread reported in the text |  |  |  |  |  |  |  |  |  |  | points |  |  | 0.429 |  | z = −0.79 |  | p. 21 ✓ “Although we observe a significant effect of the Human–AI treatment on job interest and job satisfaction across quartiles, the interquartile spread is significantly reduced in the Human–AI treatment for job interest ( z = −2.11, p = 0.035), but not for job satisfaction (z = −0.79, p = 0.429).” |  |

*Why E30_1 is the main estimate:* The only estimate reported for this outcome.

### E31 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Team Experience vs lower Team Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table B.9, col Job Satisfaction, row Human-AI × Team Experience | OLS regression with standardized interactions |  |  |  |  |  |  | 1091 | -0.226*** | -0.226 | regression_coefficient | SDs | 0.068 |  |  | *** |  | team level | p. 62 ✓ “Human-AI × Team Experience \| -0.226***” |  |

*Why est_26 is the main estimate:* Main table for heterogeneous treatment effects.

### E32 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher English Proficiency vs lower English Proficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | Table B.9, col Job Satisfaction, row Human-AI × English Proficiency | OLS regression with interaction term and covariates, team clustered SEs |  | -0.153 |  |  |  |  | 1091 | -0.092* | -0.092 | interaction | SDs | 0.053 |  |  |  |  | team level | p. 62 ✓ “Human-AI × English Proficiency \| -0.092* \| -0.073” |  |

*Why E32_1 is the main estimate:* The only estimate reported for this interaction.

### E33 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Agreeableness vs lower Agreeableness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | Table B.9, col Job Satisfaction, row Human-AI × Agreeableness | OLS regression with interaction term and covariates, team clustered SEs |  | -0.153 |  |  |  |  | 1091 | -0.084 | -0.084 | interaction | SDs | 0.065 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Agreeableness \| -0.084 \| -0.118*” |  |

*Why E33_1 is the main estimate:* The only estimate reported for this interaction.

### E34 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Extraversion vs lower Extraversion

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table B.9, col Job Satisfaction, row Human-AI × Extraversion | OLS regression with interaction term and covariates, team clustered SEs |  | -0.153 |  |  |  |  | 1091 | -0.036 | -0.036 | interaction | SDs | 0.067 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Extraversion \| -0.036 \| -0.008” |  |

*Why E34_1 is the main estimate:* The only estimate reported for this interaction.

### E35 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Neuroticism vs lower Neuroticism

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table B.9, col Job Satisfaction, row Human-AI × Neuroticism | OLS regression with interaction term and covariates, team clustered SEs |  | -0.153 |  |  |  |  | 1091 | -0.026 | -0.026 | interaction | SDs | 0.075 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Neuroticism \| -0.026 \| -0.007” |  |

*Why E35_1 is the main estimate:* The only estimate reported for this interaction.

### E36 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Openness vs lower Openness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | Table B.9, col Job Satisfaction, row Human-AI × Openness | OLS regression with interaction term and covariates, team clustered SEs |  | -0.153 |  |  |  |  | 1091 | -0.000 | 0.0 | interaction | SDs | 0.058 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Openness \| -0.000 \| 0.009” |  |

*Why E36_1 is the main estimate:* The only estimate reported for this interaction.

### E37 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for older vs younger

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | Table B.9, col Job Satisfaction, row Human-AI × Age | OLS regression with interaction term and covariates, team clustered SEs |  | -0.153 |  |  |  |  | 1091 | 0.042 | 0.042 | interaction | SDs | 0.057 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Age \| 0.042 \| 0.007” |  |

*Why E37_1 is the main estimate:* The only estimate reported for this interaction.

### E38 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Team Working vs lower Team Working

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_1 | main | Table B.9, col Job Satisfaction, row Human-AI × Team Working | OLS regression with interaction term and covariates, team clustered SEs |  | -0.153 |  |  |  |  | 1091 | 0.023 | 0.023 | interaction | SDs | 0.07 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Team Working \| 0.023 \| -0.000” |  |

*Why E38_1 is the main estimate:* The only estimate reported for this interaction.

### E39 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher AI Use vs lower AI Use

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_1 | main | Table B.9, col Job Satisfaction, row Human-AI × AI Use | OLS regression with interaction term and covariates, team clustered SEs |  | -0.153 |  |  |  |  | 1091 | 0.347*** | 0.347 | interaction | SDs | 0.061 |  |  |  |  | team level | p. 62 ✓ “Human-AI × AI Use \| 0.347*** \| 0.039” |  |

*Why E39_1 is the main estimate:* The only estimate reported for this interaction.

### E40 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for Woman vs Man

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_1 | main | Table B.9, col Job Satisfaction, row Human-AI × Woman | OLS regression with interaction term and covariates, team clustered SEs |  | -0.153 |  |  |  |  | 1091 | 0.014 | 0.014 | interaction | SDs | 0.056 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Woman \| 0.014 \| -0.083” |  |

*Why E40_1 is the main estimate:* The only estimate reported for this interaction.

### E41 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Conscientiousness vs lower Conscientiousness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_1 | main | Table B.9, col Job Satisfaction, row Human-AI × Conscientiousness | OLS regression with interaction term and covariates, team clustered SEs |  | -0.153 |  |  |  |  | 1091 | 0.054 | 0.054 | interaction | SDs | 0.064 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Conscientiousness \| 0.054 \| 0.102” |  |

*Why E41_1 is the main estimate:* The only estimate reported for this interaction.

### E42 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Team Experience vs lower Team Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | Table B.9, col Job Interest, row Human-AI × Team Experience | OLS regression with interaction term and covariates, team clustered SEs |  | -0.068 |  |  |  |  | 1091 | -0.107 | -0.107 | interaction | SDs | 0.077 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Team Experience \| -0.226*** \| -0.107” |  |

*Why E42_1 is the main estimate:* The only estimate reported for this interaction.

### E43 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher English Proficiency vs lower English Proficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_1 | main | Table B.9, col Job Interest, row Human-AI × English Proficiency | OLS regression with interaction term and covariates, team clustered SEs |  | -0.068 |  |  |  |  | 1091 | -0.073 | -0.073 | interaction | SDs | 0.058 |  |  |  |  | team level | p. 62 ✓ “Human-AI × English Proficiency \| -0.092* \| -0.073” |  |

*Why E43_1 is the main estimate:* The only estimate reported for this interaction.

### E44 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Agreeableness vs lower Agreeableness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_1 | main | Table B.9, col Job Interest, row Human-AI × Agreeableness | OLS regression with interaction term and covariates, team clustered SEs |  | -0.068 |  |  |  |  | 1091 | -0.118* | -0.118 | interaction | SDs | 0.071 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Agreeableness \| -0.084 \| -0.118*” |  |

*Why E44_1 is the main estimate:* The only estimate reported for this interaction.

### E45 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Extraversion vs lower Extraversion

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_1 | main | Table B.9, col Job Interest, row Human-AI × Extraversion | OLS regression with interaction term and covariates, team clustered SEs |  | -0.068 |  |  |  |  | 1091 | -0.008 | -0.008 | interaction | SDs | 0.075 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Extraversion \| -0.036 \| -0.008” |  |

*Why E45_1 is the main estimate:* The only estimate reported for this interaction.

### E46 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Neuroticism vs lower Neuroticism

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_1 | main | Table B.9, col Job Interest, row Human-AI × Neuroticism | OLS regression with interaction term and covariates, team clustered SEs |  | -0.068 |  |  |  |  | 1091 | -0.007 | -0.007 | interaction | SDs | 0.079 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Neuroticism \| -0.026 \| -0.007” |  |

*Why E46_1 is the main estimate:* The only estimate reported for this interaction.

### E47 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Openness vs lower Openness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_1 | main | Table B.9, col Job Interest, row Human-AI × Openness | OLS regression with interaction term and covariates, team clustered SEs |  | -0.068 |  |  |  |  | 1091 | 0.009 | 0.009 | interaction | SDs | 0.067 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Openness \| -0.000 \| 0.009” |  |

*Why E47_1 is the main estimate:* The only estimate reported for this interaction.

### E48 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for older vs younger

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_1 | main | Table B.9, col Job Interest, row Human-AI × Age | OLS regression with interaction term and covariates, team clustered SEs |  | -0.068 |  |  |  |  | 1091 | 0.007 | 0.007 | interaction | SDs | 0.064 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Age \| 0.042 \| 0.007” |  |

*Why E48_1 is the main estimate:* The only estimate reported for this interaction.

### E49 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Team Working vs lower Team Working

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_1 | main | Table B.9, col Job Interest, row Human-AI × Team Working | OLS regression with interaction term and covariates, team clustered SEs |  | -0.068 |  |  |  |  | 1091 | -0.000 | 0.0 | interaction | SDs | 0.082 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Team Working \| 0.023 \| -0.000” |  |

*Why E49_1 is the main estimate:* The only estimate reported for this interaction.

### E50 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher AI Use vs lower AI Use

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_1 | main | Table B.9, col Job Interest, row Human-AI × AI Use | OLS regression with interaction term and covariates, team clustered SEs |  | -0.068 |  |  |  |  | 1091 | 0.039 | 0.039 | interaction | SDs | 0.066 |  |  |  |  | team level | p. 62 ✓ “Human-AI × AI Use \| 0.347*** \| 0.039” |  |

*Why E50_1 is the main estimate:* The only estimate reported for this interaction.

### E51 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for Woman vs Man

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | Table B.9, col Job Interest, row Human-AI × Woman | OLS regression with interaction term and covariates, team clustered SEs |  | -0.068 |  |  |  |  | 1091 | -0.083 | -0.083 | interaction | SDs | 0.06 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Woman \| 0.014 \| -0.083” |  |

*Why E51_1 is the main estimate:* The only estimate reported for this interaction.

### E52 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Conscientiousness vs lower Conscientiousness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | Table B.9, col Job Interest, row Human-AI × Conscientiousness | OLS regression with interaction term and covariates, team clustered SEs |  | -0.068 |  |  |  |  | 1091 | 0.102 | 0.102 | interaction | SDs | 0.069 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Conscientiousness \| 0.054 \| 0.102” |  |

*Why E52_1 is the main estimate:* The only estimate reported for this interaction.

### E53 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for bottom quartile of outcome distribution

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 1, col Q25, row Human-AI | Quartile regressions |  | 4.571 |  |  |  |  | 1091 | 0.429** | 0.429 | regression_coefficient | points | 0.149 |  |  | ** |  | team level | p. 21 ✓ “Human-AI \| 0.429**” |  |

*Why est_27 is the main estimate:* Main table for distributional effects.

### E54 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for median of outcome distribution

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_1 | main | Table 1, col Q50, row Human-AI | Quantile regression, team clustered SEs |  | 5.571 |  |  |  |  | 1091 | 0.286* | 0.286 | regression_coefficient | points | 0.111 |  |  |  |  | team level | p. 21 ✓ “Human-AI \| 0.429** \| 0.286* \| 0.286**” |  |

*Why E54_1 is the main estimate:* The only estimate reported for this subgroup.

### E55 — In Book cover task, Human-AI team versus Human-Human team on Job Interest, for top quartile of outcome distribution

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | Table 1, col Q75, row Human-AI | Quantile regression, team clustered SEs |  | 6.429 |  |  |  |  | 1091 | 0.286** | 0.286 | regression_coefficient | points | 0.109 |  |  |  |  | team level | p. 21 ✓ “Human-AI \| 0.429** \| 0.286* \| 0.286**” |  |

*Why E55_1 is the main estimate:* The only estimate reported for this subgroup.

### E56 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for bottom quartile of outcome distribution

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_1 | main | Table 1, col Q25, row Human-AI | Quantile regression, team clustered SEs |  | 3.571 |  |  |  |  | 1091 | 0.429** | 0.429 | regression_coefficient | points | 0.149 |  |  |  |  | team level | p. 21 ✓ “Human-AI \| 0.429** \| 0.429*** \| 0.286***” |  |

*Why E56_1 is the main estimate:* The only estimate reported for this subgroup.

### E57 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for median of outcome distribution

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_1 | main | Table 1, col Q50, row Human-AI | Quantile regression, team clustered SEs |  | 4.571 |  |  |  |  | 1091 | 0.429*** | 0.429 | regression_coefficient | points | 0.119 |  |  |  |  | team level | p. 21 ✓ “Human-AI \| 0.429** \| 0.429*** \| 0.286***” |  |

*Why E57_1 is the main estimate:* The only estimate reported for this subgroup.

### E58 — In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for top quartile of outcome distribution

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_1 | main | Table 1, col Q75, row Human-AI | Quantile regression, team clustered SEs |  | 5.429 |  |  |  |  | 1091 | 0.286*** | 0.286 | regression_coefficient | points | 0.079 |  |  |  |  | team level | p. 21 ✓ “Human-AI \| 0.429** \| 0.429*** \| 0.286***” |  |

*Why E58_1 is the main estimate:* The only estimate reported for this subgroup.

### Effect estimates in the exhibits that belong to no estimand

- Table B.6, (3) Relatedness → Job Satisfaction: Observational association between relatedness and job satisfaction
- Table B.9, Team Experience: Main effect of team experience covariate

*Pass c was asked in 2 request(s) of 58, 35 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 8 ✓) |
| identification_strategy | "random_assignment" (p. 8 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 8 ✓) |
| period_start_year | 2025 (p. 8 ✓) |
| period_start_month | 12 |
| period_end_year | 2026 (p. 8 ✓) |
| period_end_month | 1 |
| sample_size | 1091 (p. 8 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| preregistration_id | "AEARCTR-0016059" (p. 9 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 10 ✓) |
| focus_topic | "other" [proposed: work motivation] (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study evaluates the effects of replacing a human teammate with a GenAI teammate on work motivation and performance in a book cover design task." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Book cover task" |
| task_label | "thinking_creatively" (p. 9 ✓) |
| soc_major_group | "27" (p. 9 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Participants interacted via chat for at least 90 seconds before entering their answers for the book cover task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-Human team" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "U.S.-based participants" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 698 (p. 3 ✓) |
| arm_description | "Collaborating with another human participant via a real-time chat interface" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Human-AI team" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "U.S.-based participants" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 393 (p. 3 ✓) |
| arm_description | "Collaborating with a prompted GenAI system (ChatGPT-5.2) via a real-time chat interface" (p. 3 ✓) |
| arm_notes | "The GenAI was prompted to act as a coworker, not giving final answers but encouraging collaboration." |
| ai_model | "ChatGPT-5.2" (p. 10 ✓) |
| ai_role | "ai_as_counterpart" (p. 37 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 37 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 129 result row(s) (58 reference-arm rows, 116 marked main). Quotes found: 245/245.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Job Interest | full sample |  | reference | ✓ | 698 | 5.3 | 1.43 |  |  |  | Table B.3, col (3) Difference, row Interest |
| T1 | T1 | C | Job Interest | full sample |  | main | ✓ | 393 | 5.55 | 1.38 | -0.26*** | 0.09 | *** | Table B.3, col (3) Difference, row Interest |
| T1 | T1 | C | Job Interest | full sample |  | robustness |  |  |  |  | 0.182 [0.058, 0.306] |  |  | Table B.5, col Cohen’s d [95% CI], row Job Interest |
| T1 | T1 | C | Job Interest | full sample |  | robustness |  |  |  |  | -0.033 | 0.023 | 0.156 | Table B.6, panel Top Panel, col Coeff., row (4) HAI → Job Interest |
| T1 | T1 | C | Job Interest | full sample |  | robustness |  |  |  |  | 0.189*** | 0.058 | *** | Table B.9, col Job Interest, row Human-AI |
| T1 | C |  | Job Satisfaction | full sample |  | reference | ✓ | 698 | 4.39 | 1.22 |  |  |  | Table B.3, col (3) Difference, row Job Satisfaction |
| T1 | T1 | C | Job Satisfaction | full sample |  | main | ✓ | 393 | 4.77 | 1.16 | -0.39*** | 0.08 | *** | Table B.3, col (3) Difference, row Job Satisfaction |
| T1 | T1 | C | Job Satisfaction | full sample |  | robustness |  |  |  |  | 0.063 | 0.014 | <.001 | Table B.6, panel Top Panel, col Coeff., row (3) HAI → Job Satisfaction |
| T1 | C |  | Perceived Relatedness | full sample |  | reference | ✓ | 698 | 4.13 | 1.52 |  |  |  | Table B.3, col (3) Difference, row Relatedness |
| T1 | T1 | C | Perceived Relatedness | full sample |  | main | ✓ | 393 | 4.42 | 1.59 | -0.29*** | 0.1 | *** | Table B.3, col (3) Difference, row Relatedness |
| T1 | C |  | Task Orientation | full sample |  | reference | ✓ | 698 | 4.42 | 1.83 |  |  |  | Table B.3, col (3) Difference, row Task Orientation |
| T1 | T1 | C | Task Orientation | full sample |  | main | ✓ | 393 | 5.26 | 1.41 | -0.84*** | 0.11 | *** | Table B.3, col (3) Difference, row Task Orientation |
| T1 | C |  | Perceived Competence | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Competence |
| T1 | T1 | C | Perceived Competence | full sample |  | main | ✓ |  |  |  | 0.138 [0.014, 0.262] |  |  | Table B.5, col Cohen’s d [95% CI], row Competence |
| T1 | C |  | Perceived Autonomy | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Autonomy |
| T1 | T1 | C | Perceived Autonomy | full sample |  | main | ✓ |  |  |  | 0.480 [0.354, 0.605] |  |  | Table B.5, col Cohen’s d [95% CI], row Autonomy |
| T1 | C |  | Psychological Safety | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Psychological Safety |
| T1 | T1 | C | Psychological Safety | full sample |  | main | ✓ |  |  |  | 0.249 [0.124, 0.373] |  |  | Table B.5, col Cohen’s d [95% CI], row Psychological Safety |
| T1 | C |  | Core Psychological Needs | full sample |  | reference | ✓ | 698 | 4.34 | 1.03 |  |  |  | Table B.3, col (3) Difference, row Core Psychological Needs |
| T1 | T1 | C | Core Psychological Needs | full sample |  | main | ✓ | 393 | 4.74 | 1.13 | -0.39*** | 0.07 | *** | Table B.3, col (3) Difference, row Core Psychological Needs |
| T1 | C |  | Team Climate | full sample |  | reference | ✓ | 698 | 4.69 | 1.72 |  |  |  | Table B.3, col (3) Difference, row Team Climate |
| T1 | T1 | C | Team Climate | full sample |  | main | ✓ | 393 | 5.31 | 1.35 | -0.62*** | 0.1 | *** | Table B.3, col (3) Difference, row Team Climate |
| T1 | C |  | Willingness to repeat task | full sample |  | reference | ✓ | 698 | 4.63 | 3.54 |  |  |  | Table B.3, col (3) Difference, row Preference for book task |
| T1 | T1 | C | Willingness to repeat task | full sample |  | main | ✓ | 393 | 4.66 | 3.5 | -0.03 | 0.22 |  | Table B.3, col (3) Difference, row Preference for book task |
| T1 | C |  | Overall Quality | full sample |  | reference | ✓ |  | 5.67 |  |  |  |  | Table 2, col (1) Quality (overall), row Human-AI |
| T1 | T1 | C | Overall Quality | full sample |  | main | ✓ |  |  |  | 0.413*** | 0.081 | *** | Table 2, col (1) Quality (overall), row Human-AI |
| T1 | C |  | Title Quality | full sample |  | reference | ✓ |  | 5.696 |  |  |  |  | Table 2, col (2) Title, row Human-AI |
| T1 | T1 | C | Title Quality | full sample |  | main | ✓ |  |  |  | 0.377*** | 0.113 | *** | Table 2, col (2) Title, row Human-AI |
| T1 | C |  | Genre Quality | full sample |  | reference | ✓ |  | 5.331 |  |  |  |  | Table 2, col (3) Genre, row Human-AI |
| T1 | T1 | C | Genre Quality | full sample |  | main | ✓ |  |  |  | 0.546*** | 0.124 | *** | Table 2, col (3) Genre, row Human-AI |
| T1 | C |  | Background Quality | full sample |  | reference | ✓ |  | 5.989 |  |  |  |  | Table 2, col (4) Background, row Human-AI |
| T1 | T1 | C | Background Quality | full sample |  | main | ✓ |  |  |  | 0.251** | 0.111 | ** | Table 2, col (4) Background, row Human-AI |
| T1 | C |  | Job Interest (Chat) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Job Interest (Chat) |
| T1 | T1 | C | Job Interest (Chat) | full sample |  | main | ✓ |  |  |  | 0.528 [0.399, 0.657] |  |  | Table B.5, col Cohen’s d [95% CI], row Job Interest (Chat) |
| T1 | C |  | Job Satisfaction (Chat) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Job Satisfaction (Chat) |
| T1 | T1 | C | Job Satisfaction (Chat) | full sample |  | main | ✓ |  |  |  | 0.669 [0.539, 0.799] |  |  | Table B.5, col Cohen’s d [95% CI], row Job Satisfaction (Chat) |
| T1 | C |  | Core Psychological Needs (Chat) | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure B.6, panel Bottom Panel, row beta1 |
| T1 | T1 | C | Core Psychological Needs (Chat) | full sample |  | main | ✓ |  |  |  | 0.17** |  | ** | Figure B.6, panel Bottom Panel, row beta1 |
| T1 | C |  | Team Climate (Chat) | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure B.6, panel Bottom Panel, row beta2 |
| T1 | T1 | C | Team Climate (Chat) | full sample |  | main | ✓ |  |  |  | 0.30*** |  | *** | Figure B.6, panel Bottom Panel, row beta2 |
| T1 | C |  | Share of task-related content in chats | full sample |  | reference | ✓ |  | 81.1 |  |  |  |  | text |
| T1 | T1 | C | Share of task-related content in chats | full sample |  | main | ✓ |  | 96.1 |  |  |  | <0.001 | text |
| T1 | C |  | Total words sent | full sample |  | reference | ✓ |  | 82.7 | 77.0 |  |  |  | text |
| T1 | T1 | C | Total words sent | full sample |  | main | ✓ |  | 113.0 | 113.1 | 36.6% |  | <0.001 | text |
| T1 | C |  | Interquartile spread of Job Interest | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Interquartile spread of Job Interest | full sample |  | main | ✓ |  |  |  |  |  | 0.035 | text |
| T1 | C |  | Job Satisfaction | higher Team Experience vs lower Team Experience |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Team Experience |
| T1 | T1 | C | Job Satisfaction | higher Team Experience vs lower Team Experience |  | main | ✓ |  |  |  | -0.226*** | 0.068 | *** | Table B.9, col Job Satisfaction, row Human-AI × Team Experience |
| T1 | C |  | Job Interest | bottom quartile of outcome distribution |  | reference | ✓ |  | 4.571 |  |  |  |  | Table 1, col Q25, row Human-AI |
| T1 | T1 | C | Job Interest | bottom quartile of outcome distribution |  | main | ✓ |  |  |  | 0.429** | 0.149 | ** | Table 1, col Q25, row Human-AI |
| T1 | C |  | Relatedness (Chat) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Relatedness (Chat) |
| T1 | T1 | C | Relatedness (Chat) | full sample |  | main | ✓ |  |  |  | 0.378 |  |  | Table B.5, col Cohen’s d [95% CI], row Relatedness (Chat) |
| T1 | T1 | C | Relatedness (Chat) | full sample |  | robustness |  |  |  |  | 0.378 |  |  | Table B.5, col Hedges’ g [95% CI], row Relatedness (Chat) |
| T1 | T1 | C | Relatedness (Chat) | full sample |  | robustness |  |  |  |  | 0.018 |  | *** | Figure B.6, row β1 |
| T1 | T1 | C | Relatedness (Chat) | full sample |  | robustness |  |  |  |  | 0.013 |  | *** | Figure B.7, row β1 |
| T1 | C |  | Task Orientation (Chat) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Task Orientation (Chat) |
| T1 | T1 | C | Task Orientation (Chat) | full sample |  | main | ✓ |  |  |  | 0.600 |  |  | Table B.5, col Cohen’s d [95% CI], row Task Orientation (Chat) |
| T1 | T1 | C | Task Orientation (Chat) | full sample |  | robustness |  |  |  |  | 0.599 |  |  | Table B.5, col Hedges’ g [95% CI], row Task Orientation (Chat) |
| T1 | T1 | C | Task Orientation (Chat) | full sample |  | robustness |  |  |  |  | 0.28 |  | *** | Figure B.6, row β2 |
| T1 | T1 | C | Task Orientation (Chat) | full sample |  | robustness |  |  |  |  | 0.27 |  | *** | Figure B.7, row β2 |
| T1 | C |  | Autonomy (Chat) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Autonomy (Chat) |
| T1 | T1 | C | Autonomy (Chat) | full sample |  | main | ✓ |  |  |  | 0.275 |  |  | Table B.5, col Cohen’s d [95% CI], row Autonomy (Chat) |
| T1 | T1 | C | Autonomy (Chat) | full sample |  | robustness |  |  |  |  | 0.275 |  |  | Table B.5, col Hedges’ g [95% CI], row Autonomy (Chat) |
| T1 | C |  | Competence (Chat) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Competence (Chat) |
| T1 | T1 | C | Competence (Chat) | full sample |  | main | ✓ |  |  |  | 0.353 |  |  | Table B.5, col Cohen’s d [95% CI], row Competence (Chat) |
| T1 | T1 | C | Competence (Chat) | full sample |  | robustness |  |  |  |  | 0.352 |  |  | Table B.5, col Hedges’ g [95% CI], row Competence (Chat) |
| T1 | C |  | Psychological Safety (Chat) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Psychological Safety (Chat) |
| T1 | T1 | C | Psychological Safety (Chat) | full sample |  | main | ✓ |  |  |  | 0.713 |  |  | Table B.5, col Cohen’s d [95% CI], row Psychological Safety (Chat) |
| T1 | T1 | C | Psychological Safety (Chat) | full sample |  | robustness |  |  |  |  | 0.713 |  |  | Table B.5, col Hedges’ g [95% CI], row Psychological Safety (Chat) |
| T1 | C |  | Number of messages sent | full sample |  | reference | ✓ |  | 8.0 | 6.0 |  |  |  | text |
| T1 | T1 | C | Number of messages sent | full sample |  | main | ✓ |  | 6.3 | 4.2 |  |  | < 0.001 | text |
| T1 | C |  | Words per message | full sample |  | reference | ✓ |  | 10.0 |  |  |  |  | text |
| T1 | T1 | C | Words per message | full sample |  | main | ✓ |  | 19.6 |  |  |  | < 0.001 | text |
| T1 | C |  | Proportion rating team climate above neutral | full sample |  | reference | ✓ |  | 67.9 |  |  |  |  | text |
| T1 | T1 | C | Proportion rating team climate above neutral | full sample |  | main | ✓ |  | 83.5 |  |  |  | < 0.001 | text |
| T1 | C |  | Interquartile spread of Job Satisfaction | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Interquartile spread of Job Satisfaction | full sample |  | main | ✓ |  |  |  |  |  | 0.429 | text |
| T1 | C |  | Job Satisfaction | higher English Proficiency vs lower English Proficiency |  | reference | ✓ |  | -0.153 |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × English Proficiency |
| T1 | T1 | C | Job Satisfaction | higher English Proficiency vs lower English Proficiency |  | main | ✓ |  |  |  | -0.092* | 0.053 |  | Table B.9, col Job Satisfaction, row Human-AI × English Proficiency |
| T1 | C |  | Job Satisfaction | higher Agreeableness vs lower Agreeableness |  | reference | ✓ |  | -0.153 |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Agreeableness |
| T1 | T1 | C | Job Satisfaction | higher Agreeableness vs lower Agreeableness |  | main | ✓ |  |  |  | -0.084 | 0.065 |  | Table B.9, col Job Satisfaction, row Human-AI × Agreeableness |
| T1 | C |  | Job Satisfaction | higher Extraversion vs lower Extraversion |  | reference | ✓ |  | -0.153 |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Extraversion |
| T1 | T1 | C | Job Satisfaction | higher Extraversion vs lower Extraversion |  | main | ✓ |  |  |  | -0.036 | 0.067 |  | Table B.9, col Job Satisfaction, row Human-AI × Extraversion |
| T1 | C |  | Job Satisfaction | higher Neuroticism vs lower Neuroticism |  | reference | ✓ |  | -0.153 |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Neuroticism |
| T1 | T1 | C | Job Satisfaction | higher Neuroticism vs lower Neuroticism |  | main | ✓ |  |  |  | -0.026 | 0.075 |  | Table B.9, col Job Satisfaction, row Human-AI × Neuroticism |
| T1 | C |  | Job Satisfaction | higher Openness vs lower Openness |  | reference | ✓ |  | -0.153 |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Openness |
| T1 | T1 | C | Job Satisfaction | higher Openness vs lower Openness |  | main | ✓ |  |  |  | -0.000 | 0.058 |  | Table B.9, col Job Satisfaction, row Human-AI × Openness |
| T1 | C |  | Job Satisfaction | older vs younger |  | reference | ✓ |  | -0.153 |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Age |
| T1 | T1 | C | Job Satisfaction | older vs younger |  | main | ✓ |  |  |  | 0.042 | 0.057 |  | Table B.9, col Job Satisfaction, row Human-AI × Age |
| T1 | C |  | Job Satisfaction | higher Team Working vs lower Team Working |  | reference | ✓ |  | -0.153 |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Team Working |
| T1 | T1 | C | Job Satisfaction | higher Team Working vs lower Team Working |  | main | ✓ |  |  |  | 0.023 | 0.07 |  | Table B.9, col Job Satisfaction, row Human-AI × Team Working |
| T1 | C |  | Job Satisfaction | higher AI Use vs lower AI Use |  | reference | ✓ |  | -0.153 |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × AI Use |
| T1 | T1 | C | Job Satisfaction | higher AI Use vs lower AI Use |  | main | ✓ |  |  |  | 0.347*** | 0.061 |  | Table B.9, col Job Satisfaction, row Human-AI × AI Use |
| T1 | C |  | Job Satisfaction | Woman vs Man |  | reference | ✓ |  | -0.153 |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Woman |
| T1 | T1 | C | Job Satisfaction | Woman vs Man |  | main | ✓ |  |  |  | 0.014 | 0.056 |  | Table B.9, col Job Satisfaction, row Human-AI × Woman |
| T1 | C |  | Job Satisfaction | higher Conscientiousness vs lower Conscientiousness |  | reference | ✓ |  | -0.153 |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Conscientiousness |
| T1 | T1 | C | Job Satisfaction | higher Conscientiousness vs lower Conscientiousness |  | main | ✓ |  |  |  | 0.054 | 0.064 |  | Table B.9, col Job Satisfaction, row Human-AI × Conscientiousness |
| T1 | C |  | Job Interest | higher Team Experience vs lower Team Experience |  | reference | ✓ |  | -0.068 |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Team Experience |
| T1 | T1 | C | Job Interest | higher Team Experience vs lower Team Experience |  | main | ✓ |  |  |  | -0.107 | 0.077 |  | Table B.9, col Job Interest, row Human-AI × Team Experience |
| T1 | C |  | Job Interest | higher English Proficiency vs lower English Proficiency |  | reference | ✓ |  | -0.068 |  |  |  |  | Table B.9, col Job Interest, row Human-AI × English Proficiency |
| T1 | T1 | C | Job Interest | higher English Proficiency vs lower English Proficiency |  | main | ✓ |  |  |  | -0.073 | 0.058 |  | Table B.9, col Job Interest, row Human-AI × English Proficiency |
| T1 | C |  | Job Interest | higher Agreeableness vs lower Agreeableness |  | reference | ✓ |  | -0.068 |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Agreeableness |
| T1 | T1 | C | Job Interest | higher Agreeableness vs lower Agreeableness |  | main | ✓ |  |  |  | -0.118* | 0.071 |  | Table B.9, col Job Interest, row Human-AI × Agreeableness |
| T1 | C |  | Job Interest | higher Extraversion vs lower Extraversion |  | reference | ✓ |  | -0.068 |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Extraversion |
| T1 | T1 | C | Job Interest | higher Extraversion vs lower Extraversion |  | main | ✓ |  |  |  | -0.008 | 0.075 |  | Table B.9, col Job Interest, row Human-AI × Extraversion |
| T1 | C |  | Job Interest | higher Neuroticism vs lower Neuroticism |  | reference | ✓ |  | -0.068 |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Neuroticism |
| T1 | T1 | C | Job Interest | higher Neuroticism vs lower Neuroticism |  | main | ✓ |  |  |  | -0.007 | 0.079 |  | Table B.9, col Job Interest, row Human-AI × Neuroticism |
| T1 | C |  | Job Interest | higher Openness vs lower Openness |  | reference | ✓ |  | -0.068 |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Openness |
| T1 | T1 | C | Job Interest | higher Openness vs lower Openness |  | main | ✓ |  |  |  | 0.009 | 0.067 |  | Table B.9, col Job Interest, row Human-AI × Openness |
| T1 | C |  | Job Interest | older vs younger |  | reference | ✓ |  | -0.068 |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Age |
| T1 | T1 | C | Job Interest | older vs younger |  | main | ✓ |  |  |  | 0.007 | 0.064 |  | Table B.9, col Job Interest, row Human-AI × Age |
| T1 | C |  | Job Interest | higher Team Working vs lower Team Working |  | reference | ✓ |  | -0.068 |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Team Working |
| T1 | T1 | C | Job Interest | higher Team Working vs lower Team Working |  | main | ✓ |  |  |  | -0.000 | 0.082 |  | Table B.9, col Job Interest, row Human-AI × Team Working |
| T1 | C |  | Job Interest | higher AI Use vs lower AI Use |  | reference | ✓ |  | -0.068 |  |  |  |  | Table B.9, col Job Interest, row Human-AI × AI Use |
| T1 | T1 | C | Job Interest | higher AI Use vs lower AI Use |  | main | ✓ |  |  |  | 0.039 | 0.066 |  | Table B.9, col Job Interest, row Human-AI × AI Use |
| T1 | C |  | Job Interest | Woman vs Man |  | reference | ✓ |  | -0.068 |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Woman |
| T1 | T1 | C | Job Interest | Woman vs Man |  | main | ✓ |  |  |  | -0.083 | 0.06 |  | Table B.9, col Job Interest, row Human-AI × Woman |
| T1 | C |  | Job Interest | higher Conscientiousness vs lower Conscientiousness |  | reference | ✓ |  | -0.068 |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Conscientiousness |
| T1 | T1 | C | Job Interest | higher Conscientiousness vs lower Conscientiousness |  | main | ✓ |  |  |  | 0.102 | 0.069 |  | Table B.9, col Job Interest, row Human-AI × Conscientiousness |
| T1 | C |  | Job Interest | median of outcome distribution |  | reference | ✓ |  | 5.571 |  |  |  |  | Table 1, col Q50, row Human-AI |
| T1 | T1 | C | Job Interest | median of outcome distribution |  | main | ✓ |  |  |  | 0.286* | 0.111 |  | Table 1, col Q50, row Human-AI |
| T1 | C |  | Job Interest | top quartile of outcome distribution |  | reference | ✓ |  | 6.429 |  |  |  |  | Table 1, col Q75, row Human-AI |
| T1 | T1 | C | Job Interest | top quartile of outcome distribution |  | main | ✓ |  |  |  | 0.286** | 0.109 |  | Table 1, col Q75, row Human-AI |
| T1 | C |  | Job Satisfaction | bottom quartile of outcome distribution |  | reference | ✓ |  | 3.571 |  |  |  |  | Table 1, col Q25, row Human-AI |
| T1 | T1 | C | Job Satisfaction | bottom quartile of outcome distribution |  | main | ✓ |  |  |  | 0.429** | 0.149 |  | Table 1, col Q25, row Human-AI |
| T1 | C |  | Job Satisfaction | median of outcome distribution |  | reference | ✓ |  | 4.571 |  |  |  |  | Table 1, col Q50, row Human-AI |
| T1 | T1 | C | Job Satisfaction | median of outcome distribution |  | main | ✓ |  |  |  | 0.429*** | 0.119 |  | Table 1, col Q50, row Human-AI |
| T1 | C |  | Job Satisfaction | top quartile of outcome distribution |  | reference | ✓ |  | 5.429 |  |  |  |  | Table 1, col Q75, row Human-AI |
| T1 | T1 | C | Job Satisfaction | top quartile of outcome distribution |  | main | ✓ |  |  |  | 0.286*** | 0.079 |  | Table 1, col Q75, row Human-AI |

### Checks: 64 failing, 181 warnings

- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 1.43 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 1.38 does not appear in its quote
- **fail** `tasks[0].results[5].stats:sd` number_not_in_quote: sd = 1.22 does not appear in its quote
- **fail** `tasks[0].results[6].stats:sd` number_not_in_quote: sd = 1.16 does not appear in its quote
- **fail** `tasks[0].results[8].stats:sd` number_not_in_quote: sd = 1.52 does not appear in its quote
- **fail** `tasks[0].results[9].stats:sd` number_not_in_quote: sd = 1.59 does not appear in its quote
- **fail** `tasks[0].results[10].stats:sd` number_not_in_quote: sd = 1.83 does not appear in its quote
- **fail** `tasks[0].results[11].stats:sd` number_not_in_quote: sd = 1.41 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 1.03 does not appear in its quote
- **fail** `tasks[0].results[19].stats:sd` number_not_in_quote: sd = 1.13 does not appear in its quote
- **fail** `tasks[0].results[20].stats:sd` number_not_in_quote: sd = 1.72 does not appear in its quote
- **fail** `tasks[0].results[21].stats:sd` number_not_in_quote: sd = 1.35 does not appear in its quote
- **fail** `tasks[0].results[22].stats:sd` number_not_in_quote: sd = 3.54 does not appear in its quote
- **fail** `tasks[0].results[23].stats:sd` number_not_in_quote: sd = 3.5 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 5.696 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 5.331 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 5.989 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = 81.1 does not appear in its quote
- **fail** `tasks[0].results[41].stats:mean` number_not_in_quote: mean = 96.1 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 4.571 does not appear in its quote
- **fail** `tasks[0].results[70].stats:mean` number_not_in_quote: mean = 6.3 does not appear in its quote
- **fail** `tasks[0].results[70].stats:sd` number_not_in_quote: sd = 4.2 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 19.6 does not appear in its quote
- **fail** `tasks[0].results[73].stats:mean` number_not_in_quote: mean = 67.9 does not appear in its quote
- **fail** `tasks[0].results[74].stats:mean` number_not_in_quote: mean = 83.5 does not appear in its quote
- **fail** `tasks[0].results[77].stats:mean` number_not_in_quote: mean = -0.153 does not appear in its quote
- **fail** `tasks[0].results[79].stats:mean` number_not_in_quote: mean = -0.153 does not appear in its quote
- **fail** `tasks[0].results[81].stats:mean` number_not_in_quote: mean = -0.153 does not appear in its quote
- **fail** `tasks[0].results[83].stats:mean` number_not_in_quote: mean = -0.153 does not appear in its quote
- **fail** `tasks[0].results[85].stats:mean` number_not_in_quote: mean = -0.153 does not appear in its quote
- **fail** `tasks[0].results[87].stats:mean` number_not_in_quote: mean = -0.153 does not appear in its quote
- **fail** `tasks[0].results[89].stats:mean` number_not_in_quote: mean = -0.153 does not appear in its quote
- **fail** `tasks[0].results[91].stats:mean` number_not_in_quote: mean = -0.153 does not appear in its quote
- **fail** `tasks[0].results[93].stats:mean` number_not_in_quote: mean = -0.153 does not appear in its quote
- **fail** `tasks[0].results[95].stats:mean` number_not_in_quote: mean = -0.153 does not appear in its quote
- **fail** `tasks[0].results[97].stats:mean` number_not_in_quote: mean = -0.068 does not appear in its quote
- **fail** `tasks[0].results[99].stats:mean` number_not_in_quote: mean = -0.068 does not appear in its quote
- **fail** `tasks[0].results[101].stats:mean` number_not_in_quote: mean = -0.068 does not appear in its quote
- **fail** `tasks[0].results[103].stats:mean` number_not_in_quote: mean = -0.068 does not appear in its quote
- **fail** `tasks[0].results[105].stats:mean` number_not_in_quote: mean = -0.068 does not appear in its quote
- **fail** `tasks[0].results[107].stats:mean` number_not_in_quote: mean = -0.068 does not appear in its quote
- **fail** `tasks[0].results[109].stats:mean` number_not_in_quote: mean = -0.068 does not appear in its quote
- **fail** `tasks[0].results[111].stats:mean` number_not_in_quote: mean = -0.068 does not appear in its quote
- **fail** `tasks[0].results[113].stats:mean` number_not_in_quote: mean = -0.068 does not appear in its quote
- **fail** `tasks[0].results[115].stats:mean` number_not_in_quote: mean = -0.068 does not appear in its quote
- **fail** `tasks[0].results[117].stats:mean` number_not_in_quote: mean = -0.068 does not appear in its quote
- **fail** `tasks[0].results[119].stats:mean` number_not_in_quote: mean = 5.571 does not appear in its quote
- **fail** `tasks[0].results[121].stats:mean` number_not_in_quote: mean = 6.429 does not appear in its quote
- **fail** `tasks[0].results[123].stats:mean` number_not_in_quote: mean = 3.571 does not appear in its quote
- **fail** `tasks[0].results[125].stats:mean` number_not_in_quote: mean = 4.571 does not appear in its quote
- **fail** `tasks[0].results[127].stats:mean` number_not_in_quote: mean = 5.429 does not appear in its quote
- **fail** `tasks[0].results[1]` sign_disagrees: effect_value -0.26 has the opposite sign of mean difference 0.25
- **fail** `tasks[0].results[6]` sign_disagrees: effect_value -0.39 has the opposite sign of mean difference 0.38
- **fail** `tasks[0].results[9]` sign_disagrees: effect_value -0.29 has the opposite sign of mean difference 0.29
- **fail** `tasks[0].results[11]` sign_disagrees: effect_value -0.84 has the opposite sign of mean difference 0.84
- **fail** `tasks[0].results[19]` sign_disagrees: effect_value -0.39 has the opposite sign of mean difference 0.4
- **fail** `tasks[0].results[21]` sign_disagrees: effect_value -0.62 has the opposite sign of mean difference 0.62
- **fail** `tasks[0].results[23]` sign_disagrees: effect_value -0.03 has the opposite sign of mean difference 0.03
- **fail** `estimates[E57_1]` source_cell_mismatch: effect 0.429 is not printed in the cited cell “0.286*” (Table 1, row “Human-AI”, column “Q50”)
- **fail** `estimates[est_27]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 0, column 1): est_27, E56_1
- **fail** `estimates[E54_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 0, column 2): E54_1, E57_1
- **fail** `estimates[E55_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 0, column 3): E55_1, E58_1
- **fail** `estimates[E57_1]` se_differs_from_table: se 0.119 but the table prints “(0.111)”
- **fail** `estimates[E58_1]` se_differs_from_table: se 0.079 but the table prints “(0.109)”
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 698 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 393 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.09 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 698 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 393 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 698 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 393 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.1 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 698 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 393 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 698 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 393 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].stats:n` number_on_page_not_in_quote: n = 698 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 393 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.1 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 698 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 393 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.22 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 983 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.081 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 1058 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.113 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 1047 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.124 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 1051 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.111 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 1029 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 1029 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.068 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.149 is on the cited page but not in the quote
- **warn** `tasks[0].results[78].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[78].effect:se` number_on_page_not_in_quote: se = 0.053 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].effect:se` number_on_page_not_in_quote: se = 0.067 is on the cited page but not in the quote
- **warn** `tasks[0].results[84].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[84].effect:se` number_on_page_not_in_quote: se = 0.075 is on the cited page but not in the quote
- **warn** `tasks[0].results[86].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[86].effect:se` number_on_page_not_in_quote: se = 0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[88].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[88].effect:se` number_on_page_not_in_quote: se = 0.057 is on the cited page but not in the quote
- **warn** `tasks[0].results[90].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[90].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 30 of 30
- estimands: 58 in both runs, 0 only here, 0 only in r2
- estimates: 71 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 33 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('productivity', 'substitute_complement') (1)
