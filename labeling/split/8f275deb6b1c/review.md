# Split extraction, a trial — Beyond Performance: Replacing a Human Coworker with AI Enhances Motivation (8f275deb6b1c)

Four passes run 2026-11-17 23:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 168,411 input and 105,986 output tokens, about $1.61. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Collaborative book cover creation | Participants worked in pairs (either Human-Human or Human-AI) via a chat interface to propose a book title, a genre description, and a background image description for a book cover based on a summary. | Online workers based in the U.S. from Prolific | p. 9 ✓ “The cooperative task consisted of proposing a book title, a genre description, and a background image description based on a short book summary.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-Human team | Participants collaborated with another human participant via a real-time chat interface. | Online workers based in the U.S. from Prolific | 698 | p. 3 ✓ “In the Human–Human treatment ( n = 698), participants collaborated with another participant via a real-time chat interface” | p. 3 ✓ “In the Human–Human treatment ( n = 698), participants collaborated with another participant via a real-time chat interface” |
| T1 | T1 |  |  | Human-AI team | Participants collaborated with a prompted GenAI system (ChatGPT-5.2) using a real-time chat interface. | Online workers based in the U.S. from Prolific | 393 | p. 3 ✓ “and in the Human–AI treatment (n = 393), they collaborated with a prompted GenAI system using the same interface.” | p. 3 ✓ “and in the Human–AI treatment (n = 393), they collaborated with a prompted GenAI system using the same interface.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| job_satisfaction | Job Satisfaction | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 10 ✓ “After completing the cooperative task, participants completed validated psychological scales assessing core psychological needs, job satisfaction, and job interest” |
| job_interest | Job Interest | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 10 ✓ “After completing the cooperative task, participants completed validated psychological scales assessing core psychological needs, job satisfaction, and job interest” |
| relatedness | Relatedness | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 3 ✓ “We measured the conjectured mechanisms underlying workers’ motivation using validated psychological scales capturing both core needs (relatedness, competence, and autonomy)” |
| task_orientation | Task Orientation | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 3 ✓ “and team climate (task orientation and psychological safety)” |
| autonomy | Autonomy | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 3 ✓ “We measured the conjectured mechanisms underlying workers’ motivation using validated psychological scales capturing both core needs (relatedness, competence, and autonomy)” |
| competence | Competence | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 3 ✓ “We measured the conjectured mechanisms underlying workers’ motivation using validated psychological scales capturing both core needs (relatedness, competence, and autonomy)” |
| psych_safety | Psychological Safety | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 3 ✓ “and team climate (task orientation and psychological safety)” |
| core_needs | Core Psychological Needs | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 14 ✓ “We define core psychological needs as the average of relatedness, autonomy, and competence scores” |
| team_climate | Team Climate | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 14 ✓ “whereas team climate is defined as the average of task orientation and psychological safety scores” |
| team_climate_bin | Team Climate above neutral | Percentage | up | subjective |  | secondary_outcome | worker | Self-reported scale (binarized) | p. 16 ✓ “about 73 .5% of the workers rated team climate as above neutral” |
| willingness_to_repeat | Willingness to repeat task | Switching point (1-10) | up | behaviour |  | secondary_outcome | worker | Multiple price list choice task | p. 11 ✓ “The switching point identifies the minimum duration of the clicking task at which a participant prefers the book task.” |
| job_interest_chat | Job Interest (Chat) | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Inferred from team chats using a language model | p. 12 ✓ “In particular, we prompted a large language model to infer each participant’s most likely responses on the psychological scales administered at the end of the main task” |
| job_satisfaction_chat | Job Satisfaction (Chat) | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Inferred from team chats using a language model | p. 12 ✓ “In particular, we prompted a large language model to infer each participant’s most likely responses on the psychological scales administered at the end of the main task” |
| relatedness_chat | Relatedness (Chat) | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Inferred from team chats using a language model | p. 12 ✓ “In particular, we prompted a large language model to infer each participant’s most likely responses on the psychological scales administered at the end of the main task” |
| task_orientation_chat | Task Orientation (Chat) | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Inferred from team chats using a language model | p. 12 ✓ “In particular, we prompted a large language model to infer each participant’s most likely responses on the psychological scales administered at the end of the main task” |
| autonomy_chat | Autonomy (Chat) | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Inferred from team chats using a language model | p. 12 ✓ “In particular, we prompted a large language model to infer each participant’s most likely responses on the psychological scales administered at the end of the main task” |
| competence_chat | Competence (Chat) | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Inferred from team chats using a language model | p. 12 ✓ “In particular, we prompted a large language model to infer each participant’s most likely responses on the psychological scales administered at the end of the main task” |
| psych_safety_chat | Psychological Safety (Chat) | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Inferred from team chats using a language model | p. 12 ✓ “In particular, we prompted a large language model to infer each participant’s most likely responses on the psychological scales administered at the end of the main task” |
| core_needs_chat | Core Psychological Needs (Chat) | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Inferred from team chats using a language model | p. 12 ✓ “In particular, we prompted a large language model to infer each participant’s most likely responses on the psychological scales administered at the end of the main task” |
| team_climate_chat | Team Climate (Chat) | Scale (1-7) | up | subjective |  | secondary_outcome | worker | Inferred from team chats using a language model | p. 12 ✓ “In particular, we prompted a large language model to infer each participant’s most likely responses on the psychological scales administered at the end of the main task” |
| quality_overall | Quality (overall) | Rating (1-10) | up | performance | rating | productivity_quality | output | Averaged ratings from independent raters | p. 21 ✓ “overall output quality, computed as the average rating across the three dimensions (title, genre, and background), was 5.80” |
| quality_title | Title quality | Rating (1-10) | up | performance | rating | productivity_quality | output | Evaluated by independent raters | p. 11 ✓ “Raters scored each component across five dimensions (relevance, clarity, creativity, effort, and appeal) on a 1–10 scale.” |
| quality_genre | Genre quality | Rating (1-10) | up | performance | rating | productivity_quality | output | Evaluated by independent raters | p. 11 ✓ “Raters scored each component across five dimensions (relevance, clarity, creativity, effort, and appeal) on a 1–10 scale.” |
| quality_background | Background quality | Rating (1-10) | up | performance | rating | productivity_quality | output | Evaluated by independent raters | p. 11 ✓ “Raters scored each component across five dimensions (relevance, clarity, creativity, effort, and appeal) on a 1–10 scale.” |
| chat_task_share | Share of work-related chats | Percentage | up | behaviour |  | other | worker | Estimated from team chats using a language model | p. 13 ✓ “Using the same approach, we estimated the share of content that related to the work task” |
| messages_sent | Messages sent | Count | neutral | behaviour |  | other | worker | System logs | p. 15 ✓ “Participants sent more messages in the Human-Human treatment ( mean = 8.0, SD = 6.0) than in the Human–AI treatment” |
| words_per_message | Words per message | Count | neutral | behaviour |  | other | worker | System logs | p. 15 ✓ “However, messages were substantially longer in the Human–AI treatment ( mean words per message = 19 .6 vs. 10 .0” |
| total_words | Total words | Count | neutral | behaviour |  | other | worker | System logs | p. 15 ✓ “As a result, participants in the Human–AI treatment sent, on average, 36.6% more words” |
| job_interest_iqr | Interquartile spread of Job Interest | Scale points | neutral | subjective |  | other | worker | Interquartile range | p. 21 ✓ “the interquartile spread is significantly reduced in the Human–AI treatment for job interest (z = −2.11, p = 0.035), but not for job satisfaction” |
| job_satisfaction_iqr | Interquartile spread of Job Satisfaction | Scale points | neutral | subjective |  | other | worker | Interquartile range | p. 21 ✓ “the interquartile spread is significantly reduced in the Human–AI treatment for job interest (z = −2.11, p = 0.035), but not for job satisfaction” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_job_interest_full | T1 | T1 vs C | job_interest | Full sample |  | ai_vs_no_ai |  | Table B.3, Table B.5, Table B.6, Table B.7, Figure 2, Figure 3, Figure B.5, Figure B.9 | In T1, T1 versus C on Job Interest, for Full sample | p. 14 ✓ “Figure 2 shows that mean values are consistently and significantly higher in the Human–AI treatment across all self-reported variables.” |
| est_job_satisfaction_full | T1 | T1 vs C | job_satisfaction | Full sample |  | ai_vs_no_ai |  | Table B.3, Table B.5, Table B.6, Table B.7, Figure 2, Figure 3, Figure B.5, Figure B.9 | In T1, T1 versus C on Job Satisfaction, for Full sample | p. 14 ✓ “Figure 2 shows that mean values are consistently and significantly higher in the Human–AI treatment across all self-reported variables.” |
| est_relatedness_full | T1 | T1 vs C | relatedness | Full sample |  | ai_vs_no_ai |  | Table B.3, Table B.5, Table B.6, Figure 2, Figure 3, Figure B.5, Figure B.8 | In T1, T1 versus C on Relatedness, for Full sample | p. 14 ✓ “Figure 2 shows that mean values are consistently and significantly higher in the Human–AI treatment across all self-reported variables.” |
| est_task_orientation_full | T1 | T1 vs C | task_orientation | Full sample |  | ai_vs_no_ai |  | Table B.3, Table B.5, Table B.6, Figure 2, Figure 3, Figure B.5, Figure B.8 | In T1, T1 versus C on Task Orientation, for Full sample | p. 14 ✓ “Figure 2 shows that mean values are consistently and significantly higher in the Human–AI treatment across all self-reported variables.” |
| est_autonomy_full | T1 | T1 vs C | autonomy | Full sample |  | ai_vs_no_ai |  | Table B.5, Figure 2, Figure B.8 | In T1, T1 versus C on Autonomy, for Full sample | p. 14 ✓ “Figure 2 shows that mean values are consistently and significantly higher in the Human–AI treatment across all self-reported variables.” |
| est_competence_full | T1 | T1 vs C | competence | Full sample |  | ai_vs_no_ai |  | Table B.5, Figure 2, Figure B.8 | In T1, T1 versus C on Competence, for Full sample | p. 14 ✓ “Figure 2 shows that mean values are consistently and significantly higher in the Human–AI treatment across all self-reported variables.” |
| est_psych_safety_full | T1 | T1 vs C | psych_safety | Full sample |  | ai_vs_no_ai |  | Table B.5, Figure 2, Figure B.8 | In T1, T1 versus C on Psychological Safety, for Full sample | p. 14 ✓ “Figure 2 shows that mean values are consistently and significantly higher in the Human–AI treatment across all self-reported variables.” |
| est_core_needs_full | T1 | T1 vs C | core_needs | Full sample |  | ai_vs_no_ai |  | Table B.3, Table B.7, Figure 2, Figure 3, Figure B.5 | In T1, T1 versus C on Core Psychological Needs, for Full sample | p. 14 ✓ “Figure 2 shows that mean values are consistently and significantly higher in the Human–AI treatment across all self-reported variables.” |
| est_team_climate_full | T1 | T1 vs C | team_climate | Full sample |  | ai_vs_no_ai |  | Table B.3, Table B.7, Figure 2, Figure 3, Figure B.5 | In T1, T1 versus C on Team Climate, for Full sample | p. 14 ✓ “Figure 2 shows that mean values are consistently and significantly higher in the Human–AI treatment across all self-reported variables.” |
| est_willingness_to_repeat_full | T1 | T1 vs C | willingness_to_repeat | Full sample |  | ai_vs_no_ai |  | Table B.3, Table B.6, Table B.7, Figure 2, Figure 3, Figure B.5, Figure B.6, Figure B.7 | In T1, T1 versus C on Willingness to repeat task, for Full sample | p. 14 ✓ “The difference in the willingness to repeat the book task is negligible.” |
| est_team_climate_bin | T1 | T1 vs C | team_climate_bin | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Team Climate above neutral, for Full sample | p. 16 ✓ “This positive pattern was more pronounced in Human-AI (83 .5%) than in Human-Human (67 .9%) (Proportion Test, z = 9 .644, p < 0.001).” |
| est_job_interest_chat_full | T1 | T1 vs C | job_interest_chat | Full sample |  | ai_vs_no_ai |  | Table B.5, Figure B.6, Figure B.7 | In T1, T1 versus C on Job Interest (Chat), for Full sample | p. 18 ✓ “The same pattern of results was replicated using the chat-extracted measures in both the preregistered and comprehensive models” |
| est_job_satisfaction_chat_full | T1 | T1 vs C | job_satisfaction_chat | Full sample |  | ai_vs_no_ai |  | Table B.5, Figure B.6, Figure B.7 | In T1, T1 versus C on Job Satisfaction (Chat), for Full sample | p. 18 ✓ “The same pattern of results was replicated using the chat-extracted measures in both the preregistered and comprehensive models” |
| est_relatedness_chat_full | T1 | T1 vs C | relatedness_chat | Full sample |  | ai_vs_no_ai |  | Table B.5, Figure B.6, Figure B.7 | In T1, T1 versus C on Relatedness (Chat), for Full sample | p. 18 ✓ “The same pattern of results was replicated using the chat-extracted measures in both the preregistered and comprehensive models” |
| est_task_orientation_chat_full | T1 | T1 vs C | task_orientation_chat | Full sample |  | ai_vs_no_ai |  | Table B.5, Figure B.6, Figure B.7 | In T1, T1 versus C on Task Orientation (Chat), for Full sample | p. 18 ✓ “The same pattern of results was replicated using the chat-extracted measures in both the preregistered and comprehensive models” |
| est_autonomy_chat_full | T1 | T1 vs C | autonomy_chat | Full sample |  | ai_vs_no_ai |  | Table B.5 | In T1, T1 versus C on Autonomy (Chat), for Full sample | p. 18 ✓ “The same pattern of results was replicated using the chat-extracted measures in both the preregistered and comprehensive models” |
| est_competence_chat_full | T1 | T1 vs C | competence_chat | Full sample |  | ai_vs_no_ai |  | Table B.5 | In T1, T1 versus C on Competence (Chat), for Full sample | p. 18 ✓ “The same pattern of results was replicated using the chat-extracted measures in both the preregistered and comprehensive models” |
| est_psych_safety_chat_full | T1 | T1 vs C | psych_safety_chat | Full sample |  | ai_vs_no_ai |  | Table B.5 | In T1, T1 versus C on Psychological Safety (Chat), for Full sample | p. 18 ✓ “The same pattern of results was replicated using the chat-extracted measures in both the preregistered and comprehensive models” |
| est_core_needs_chat_full | T1 | T1 vs C | core_needs_chat | Full sample |  | ai_vs_no_ai |  | Figure B.6, Figure B.7 | In T1, T1 versus C on Core Psychological Needs (Chat), for Full sample | p. 18 ✓ “The same pattern of results was replicated using the chat-extracted measures in both the preregistered and comprehensive models” |
| est_team_climate_chat_full | T1 | T1 vs C | team_climate_chat | Full sample |  | ai_vs_no_ai |  | Figure B.6, Figure B.7 | In T1, T1 versus C on Team Climate (Chat), for Full sample | p. 18 ✓ “The same pattern of results was replicated using the chat-extracted measures in both the preregistered and comprehensive models” |
| est_quality_overall | T1 | T1 vs C | quality_overall | Full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Quality (overall), for Full sample | p. 21 ✓ “Table 2 reports OLS estimates of the effect of Human–AI assignment on output quality.” |
| est_quality_title | T1 | T1 vs C | quality_title | Full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Title quality, for Full sample | p. 21 ✓ “Table 2 reports OLS estimates of the effect of Human–AI assignment on output quality.” |
| est_quality_genre | T1 | T1 vs C | quality_genre | Full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Genre quality, for Full sample | p. 21 ✓ “Table 2 reports OLS estimates of the effect of Human–AI assignment on output quality.” |
| est_quality_background | T1 | T1 vs C | quality_background | Full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Background quality, for Full sample | p. 21 ✓ “Table 2 reports OLS estimates of the effect of Human–AI assignment on output quality.” |
| est_chat_task_share | T1 | T1 vs C | chat_task_share | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Share of work-related chats, for Full sample | p. 13 ✓ “This share of work-related chats was significantly higher in the Human-AI treatment (96 .1%) than in the Human-Human treatment (81 .1%)” |
| est_messages_sent | T1 | T1 vs C | messages_sent | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Messages sent, for Full sample | p. 15 ✓ “Participants sent more messages in the Human-Human treatment ( mean = 8.0, SD = 6.0) than in the Human–AI treatment” |
| est_words_per_message | T1 | T1 vs C | words_per_message | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Words per message, for Full sample | p. 15 ✓ “However, messages were substantially longer in the Human–AI treatment ( mean words per message = 19 .6 vs. 10 .0” |
| est_total_words | T1 | T1 vs C | total_words | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Total words, for Full sample | p. 15 ✓ “As a result, participants in the Human–AI treatment sent, on average, 36.6% more words” |
| est_job_interest_q25 | T1 | T1 vs C | job_interest | Q25 |  | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on Job Interest, for Q25 | p. 20 ✓ “We examine this possibility using quantile regressions, focusing on the first, second, and third quartiles.” |
| est_job_interest_q50 | T1 | T1 vs C | job_interest | Q50 |  | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on Job Interest, for Q50 | p. 20 ✓ “We examine this possibility using quantile regressions, focusing on the first, second, and third quartiles.” |
| est_job_interest_q75 | T1 | T1 vs C | job_interest | Q75 |  | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on Job Interest, for Q75 | p. 20 ✓ “We examine this possibility using quantile regressions, focusing on the first, second, and third quartiles.” |
| est_job_satisfaction_q25 | T1 | T1 vs C | job_satisfaction | Q25 |  | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on Job Satisfaction, for Q25 | p. 20 ✓ “We examine this possibility using quantile regressions, focusing on the first, second, and third quartiles.” |
| est_job_satisfaction_q50 | T1 | T1 vs C | job_satisfaction | Q50 |  | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on Job Satisfaction, for Q50 | p. 20 ✓ “We examine this possibility using quantile regressions, focusing on the first, second, and third quartiles.” |
| est_job_satisfaction_q75 | T1 | T1 vs C | job_satisfaction | Q75 |  | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on Job Satisfaction, for Q75 | p. 20 ✓ “We examine this possibility using quantile regressions, focusing on the first, second, and third quartiles.” |
| est_ji_team_exp | T1 | T1 vs C | job_interest | by Team Experience |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Interest, for by Team Experience | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_ji_english | T1 | T1 vs C | job_interest | by English Proficiency |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Interest, for by English Proficiency | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_ji_agree | T1 | T1 vs C | job_interest | by Agreeableness |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Interest, for by Agreeableness | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_ji_extra | T1 | T1 vs C | job_interest | by Extraversion |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Interest, for by Extraversion | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_ji_neuro | T1 | T1 vs C | job_interest | by Neuroticism |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Interest, for by Neuroticism | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_ji_open | T1 | T1 vs C | job_interest | by Openness |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Interest, for by Openness | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_ji_age | T1 | T1 vs C | job_interest | by Age |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Interest, for by Age | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_ji_team_work | T1 | T1 vs C | job_interest | by Team Working |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Interest, for by Team Working | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_ji_ai_use | T1 | T1 vs C | job_interest | by AI Use |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Interest, for by AI Use | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_ji_woman | T1 | T1 vs C | job_interest | by Woman |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Interest, for by Woman | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_ji_consc | T1 | T1 vs C | job_interest | by Conscientiousness |  | interaction |  | Table B.9 | In T1, T1 versus C on Job Interest, for by Conscientiousness | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_js_team_exp | T1 | T1 vs C | job_satisfaction | by Team Experience |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Satisfaction, for by Team Experience | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_js_english | T1 | T1 vs C | job_satisfaction | by English Proficiency |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Satisfaction, for by English Proficiency | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_js_agree | T1 | T1 vs C | job_satisfaction | by Agreeableness |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Satisfaction, for by Agreeableness | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_js_extra | T1 | T1 vs C | job_satisfaction | by Extraversion |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Satisfaction, for by Extraversion | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_js_neuro | T1 | T1 vs C | job_satisfaction | by Neuroticism |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Satisfaction, for by Neuroticism | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_js_open | T1 | T1 vs C | job_satisfaction | by Openness |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Satisfaction, for by Openness | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_js_age | T1 | T1 vs C | job_satisfaction | by Age |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Satisfaction, for by Age | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_js_team_work | T1 | T1 vs C | job_satisfaction | by Team Working |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Satisfaction, for by Team Working | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_js_ai_use | T1 | T1 vs C | job_satisfaction | by AI Use |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Satisfaction, for by AI Use | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_js_woman | T1 | T1 vs C | job_satisfaction | by Woman |  | interaction |  | Table B.9, Figure 5 | In T1, T1 versus C on Job Satisfaction, for by Woman | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_js_consc | T1 | T1 vs C | job_satisfaction | by Conscientiousness |  | interaction |  | Table B.9 | In T1, T1 versus C on Job Satisfaction, for by Conscientiousness | p. 19 ✓ “To study these moderation effects, we regress job satisfaction and job interest on the treatment, along with our full set of individual characteristics and their interactions with the treatment.” |
| est_job_interest_iqr_full | T1 | T1 vs C | job_interest_iqr | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Interquartile spread of Job Interest, for Full sample | p. 21 ✓ “the interquartile spread is significantly reduced in the Human–AI treatment for job interest (z = −2.11, p = 0.035), but not for job satisfaction” |
| est_job_satisfaction_iqr_full | T1 | T1 vs C | job_satisfaction_iqr | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Interquartile spread of Job Satisfaction, for Full sample | p. 21 ✓ “the interquartile spread is significantly reduced in the Human–AI treatment for job interest (z = −2.11, p = 0.035), but not for job satisfaction (z = −0.79, p = 0.429).” |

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

### est_job_interest_full — In T1, T1 versus C on Job Interest, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_interest_full_main | main | Table B.5, col Cohen’s d [95% CI], row Job Interest | Cohen's d |  |  |  |  |  |  |  | 0.182 | 0.182 | standardized_difference | standard deviations |  | [0.058, 0.306] |  |  |  |  | p. 59 ✓ “Job Interest 0.182 [0.058, 0.306] 0.182 [0.058, 0.306]” |  |

*Why est_job_interest_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_job_satisfaction_full — In T1, T1 versus C on Job Satisfaction, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_satisfaction_full_main | main | Table B.5, col Cohen’s d [95% CI], row Job Satisfaction | Cohen's d |  |  |  |  |  |  |  | 0.323 | 0.323 | standardized_difference | standard deviations |  | [0.199, 0.448] |  |  |  |  | p. 59 ✓ “Job Satisfaction 0.323 [0.199, 0.448] 0.323 [0.199, 0.447]” | p. 22 ✓ “The motivational effects of AI are substantial and comparable in magnitude to its effects on team performance (Cohen’s d = 0.3).” |

*Why est_job_satisfaction_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_relatedness_full — In T1, T1 versus C on Relatedness, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_relatedness_full_main | main | Table B.5, col Cohen’s d [95% CI], row Relatedness | Cohen's d |  |  |  |  |  |  |  | 0.189 | 0.189 | standardized_difference | standard deviations |  | [0.066, 0.313] |  |  |  |  | p. 59 ✓ “Relatedness 0.189 [0.066, 0.313] 0.189 [0.066, 0.313]” |  |

*Why est_relatedness_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_task_orientation_full — In T1, T1 versus C on Task Orientation, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_task_orientation_full_main | main | Table B.5, col Cohen’s d [95% CI], row Task Orientation | Cohen's d |  |  |  |  |  |  |  | 0.498 | 0.498 | standardized_difference | standard deviations |  | [0.372, 0.623] |  |  |  |  | p. 59 ✓ “Task Orientation 0.498 [0.372, 0.623] 0.497 [0.372, 0.622]” |  |

*Why est_task_orientation_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_autonomy_full — In T1, T1 versus C on Autonomy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_autonomy_full_main | main | Table B.5, col Cohen’s d [95% CI], row Autonomy | Cohen's d |  |  |  |  |  |  |  | 0.480 | 0.48 | standardized_difference | standard deviations |  | [0.354, 0.605] |  |  |  |  | p. 59 ✓ “Autonomy 0.480 [0.354, 0.605] 0.479 [0.354, 0.604]” |  |

*Why est_autonomy_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_competence_full — In T1, T1 versus C on Competence, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_competence_full_main | main | Table B.5, col Cohen’s d [95% CI], row Competence | Cohen's d |  |  |  |  |  |  |  | 0.138 | 0.138 | standardized_difference | standard deviations |  | [0.014, 0.262] |  |  |  |  | p. 59 ✓ “Competence 0.138 [0.014, 0.262] 0.138 [0.014, 0.262]” |  |

*Why est_competence_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_psych_safety_full — In T1, T1 versus C on Psychological Safety, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_psych_safety_full_main | main | Table B.5, col Cohen’s d [95% CI], row Psychological Safety | Cohen's d |  |  |  |  |  |  |  | 0.249 | 0.249 | standardized_difference | standard deviations |  | [0.124, 0.373] |  |  |  |  | p. 59 ✓ “Psychological Safety 0.249 [0.124, 0.373] 0.248 [0.124, 0.373]” |  |

*Why est_psych_safety_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_core_needs_full — In T1, T1 versus C on Core Psychological Needs, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_core_needs_full_main | main | Table B.3, col (3) Difference, row Core Psychological Needs | Difference of means | 698 | 4.34 |  | 393 | 4.74 |  | 1091 | -0.39*** | -0.39 | mean_difference | scale points | 0.07 |  |  |  |  |  | p. 57 ✓ “Core Psychological Needs 4.34 4.74 -0.39***” | p. 3 ✓ “Quantitatively, the overall effect sizes of GenAI on core psychological needs and team climate (Cohen’s d ranging from 0.1 to 0.5) were at least as large as those observed for work performance” |

*Why est_core_needs_full_main is the main estimate:* The table reports the averages of the main variables of interest, by treatment.

### est_team_climate_full — In T1, T1 versus C on Team Climate, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_team_climate_full_main | main | Table B.3, col (3) Difference, row Team Climate | Difference of means | 698 | 4.69 |  | 393 | 5.31 |  | 1091 | -0.62*** | -0.62 | mean_difference | scale points | 0.1 |  |  |  |  |  | p. 57 ✓ “Team Climate 4.69 5.31 -0.62***” | p. 3 ✓ “Quantitatively, the overall effect sizes of GenAI on core psychological needs and team climate (Cohen’s d ranging from 0.1 to 0.5) were at least as large as those observed for work performance” |

*Why est_team_climate_full_main is the main estimate:* The table reports the averages of the main variables of interest, by treatment.

### est_willingness_to_repeat_full — In T1, T1 versus C on Willingness to repeat task, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_willingness_to_repeat_full_main | main | Table B.3, col (3) Difference, row Preference for book task | Difference of means | 698 | 4.63 |  | 393 | 4.66 |  | 1091 | -0.03 | -0.03 | mean_difference | scale points | 0.22 |  |  |  |  |  | p. 57 ✓ “Preference for book task 4.63 4.66 -0.03” |  |

*Why est_willingness_to_repeat_full_main is the main estimate:* The table reports the averages of the main variables of interest, by treatment.

### est_team_climate_bin — In T1, T1 versus C on Team Climate above neutral, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_team_climate_bin_main | main | text | Difference of proportions |  | 67.9 |  |  | 83.5 |  |  |  |  | mean_difference | percentage points |  |  |  | < 0.001 | z = 9 .644 |  | p. 16 ✓ “This positive pattern was more pronounced in Human-AI (83 .5%) than in Human-Human (67 .9%) (Proportion Test, z = 9 .644, p < 0.001).” |  |

*Why est_team_climate_bin_main is the main estimate:* This estimate is reported only in the text.

### est_job_interest_chat_full — In T1, T1 versus C on Job Interest (Chat), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_interest_chat_full_main | main | Table B.5, col Cohen’s d [95% CI], row Job Interest (Chat) | Cohen's d |  |  |  |  |  |  |  | 0.528 | 0.528 | standardized_difference | standard deviations |  | [0.399, 0.657] |  |  |  |  | p. 59 ✓ “Job Interest (Chat) 0.528 [0.399, 0.657] 0.528 [0.399, 0.656]” |  |

*Why est_job_interest_chat_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_job_satisfaction_chat_full — In T1, T1 versus C on Job Satisfaction (Chat), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_satisfaction_chat_full_main | main | Table B.5, col Cohen’s d [95% CI], row Job Satisfaction (Chat) | Cohen's d |  |  |  |  |  |  |  | 0.669 | 0.669 | standardized_difference | standard deviations |  | [0.539, 0.799] |  |  |  |  | p. 59 ✓ “Job Satisfaction (Chat) 0.669 [0.539, 0.799] 0.669 [0.538, 0.798]” |  |

*Why est_job_satisfaction_chat_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_relatedness_chat_full — In T1, T1 versus C on Relatedness (Chat), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_relatedness_chat_full_main | main | Table B.5, col Cohen’s d [95% CI], row Relatedness (Chat) | Cohen's d |  |  |  |  |  |  |  | 0.378 | 0.378 | standardized_difference | standard deviations |  | [0.25, 0.506] |  |  |  |  | p. 59 ✓ “Relatedness (Chat) 0.378 [0.250, 0.506] 0.378 [0.250, 0.505]” |  |

*Why est_relatedness_chat_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_task_orientation_chat_full — In T1, T1 versus C on Task Orientation (Chat), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_task_orientation_chat_full_main | main | Table B.5, col Cohen’s d [95% CI], row Task Orientation (Chat) | Cohen's d |  |  |  |  |  |  |  | 0.600 | 0.6 | standardized_difference | standard deviations |  | [0.47, 0.729] |  |  |  |  | p. 59 ✓ “Task Orientation (Chat) 0.600 [0.470, 0.729] 0.599 [0.470, 0.728]” |  |

*Why est_task_orientation_chat_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_autonomy_chat_full — In T1, T1 versus C on Autonomy (Chat), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_autonomy_chat_full_main | main | Table B.5, col Cohen’s d [95% CI], row Autonomy (Chat) | Cohen's d |  |  |  |  |  |  |  | 0.275 | 0.275 | standardized_difference | standard deviations |  | [0.148, 0.403] |  |  |  |  | p. 59 ✓ “Autonomy (Chat) 0.275 [0.148, 0.403] 0.275 [0.148, 0.402]” |  |

*Why est_autonomy_chat_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_competence_chat_full — In T1, T1 versus C on Competence (Chat), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_competence_chat_full_main | main | Table B.5, col Cohen’s d [95% CI], row Competence (Chat) | Cohen's d |  |  |  |  |  |  |  | 0.353 | 0.353 | standardized_difference | standard deviations |  | [0.225, 0.48] |  |  |  |  | p. 59 ✓ “Competence (Chat) 0.353 [0.225, 0.480] 0.352 [0.225, 0.480]” |  |

*Why est_competence_chat_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_psych_safety_chat_full — In T1, T1 versus C on Psychological Safety (Chat), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_psych_safety_chat_full_main | main | Table B.5, col Cohen’s d [95% CI], row Psychological Safety (Chat) | Cohen's d |  |  |  |  |  |  |  | 0.713 | 0.713 | standardized_difference | standard deviations |  | [0.583, 0.844] |  |  |  |  | p. 59 ✓ “Psychological Safety (Chat) 0.713 [0.583, 0.844] 0.713 [0.582, 0.843]” |  |

*Why est_psych_safety_chat_full_main is the main estimate:* The table reports the effect sizes comparing Human-AI and Human-Human treatments.

### est_core_needs_chat_full — In T1, T1 versus C on Core Psychological Needs (Chat), for Full sample

*No estimate mapped.*

### est_team_climate_chat_full — In T1, T1 versus C on Team Climate (Chat), for Full sample

*No estimate mapped.*

### est_quality_overall — In T1, T1 versus C on Quality (overall), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_quality_overall_main | main | Table 2, col (1) Quality (overall), row Human-AI | OLS |  |  |  |  |  |  | 983 | 0.413*** | 0.413 | regression_coefficient | rating points | 0.081 |  |  |  |  | team level | p. 22 ✓ “Human-AI 0.413*** 0.377*** 0.546*** 0.251**” |  |

*Why est_quality_overall_main is the main estimate:* The table reports the main effects on performance.

### est_quality_title — In T1, T1 versus C on Title quality, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_quality_title_main | main | Table 2, col (2) Title, row Human-AI | OLS |  |  |  |  |  |  | 1058 | 0.377*** | 0.377 | regression_coefficient | rating points | 0.113 |  |  |  |  | team level | p. 22 ✓ “Human-AI 0.413*** 0.377*** 0.546*** 0.251**” |  |

*Why est_quality_title_main is the main estimate:* The table reports the main effects on performance.

### est_quality_genre — In T1, T1 versus C on Genre quality, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_quality_genre_main | main | Table 2, col (3) Genre, row Human-AI | OLS |  |  |  |  |  |  | 1047 | 0.546*** | 0.546 | regression_coefficient | rating points | 0.124 |  |  |  |  | team level | p. 22 ✓ “Human-AI 0.413*** 0.377*** 0.546*** 0.251**” |  |

*Why est_quality_genre_main is the main estimate:* The table reports the main effects on performance.

### est_quality_background — In T1, T1 versus C on Background quality, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_quality_background_main | main | Table 2, col (4) Background, row Human-AI | OLS |  |  |  |  |  |  | 1051 | 0.251** | 0.251 | regression_coefficient | rating points | 0.111 |  |  |  |  | team level | p. 22 ✓ “Human-AI 0.413*** 0.377*** 0.546*** 0.251**” |  |

*Why est_quality_background_main is the main estimate:* The table reports the main effects on performance.

### est_chat_task_share — In T1, T1 versus C on Share of work-related chats, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_chat_task_share_main | main | text | Difference of proportions |  | 81.1 |  |  | 96.1 |  |  |  |  | mean_difference | percentage points |  |  |  | < 0.001 | z = 6 .828 |  | p. 13 ✓ “This share of work-related chats was significantly higher in the Human-AI treatment (96 .1%) than in the Human-Human treatment (81 .1%) (Proportion Test, z = 6 .828, p < 0.001).” |  |

*Why est_chat_task_share_main is the main estimate:* This estimate is reported only in the text.

### est_messages_sent — In T1, T1 versus C on Messages sent, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_messages_sent_main | main | text | Difference of means |  | 8.0 | 6.0 |  | 6.3 | 4.2 |  |  |  | mean_difference | messages |  |  |  | < 0.001 | t = 5 .05 |  | p. 15 ✓ “Participants sent more messages in the Human-Human treatment ( mean = 8.0, SD = 6.0) than in the Human–AI treatment ( mean = 6 .3, SD = 4 .2; t = 5 .05, p < 0.001).” |  |

*Why est_messages_sent_main is the main estimate:* This estimate is reported only in the text.

### est_words_per_message — In T1, T1 versus C on Words per message, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_words_per_message_main | main | text | Difference of means |  | 10.0 |  |  | 19.6 |  |  |  |  | mean_difference | words |  |  |  | < 0.001 | t = 8 .93 |  | p. 15 ✓ “However, messages were substantially longer in the Human–AI treatment ( mean words per message = 19 .6 vs. 10 .0; t = 8 .93, p < 0.001).” |  |

*Why est_words_per_message_main is the main estimate:* This estimate is reported only in the text.

### est_total_words — In T1, T1 versus C on Total words, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_total_words_main | main | text | Difference of means |  | 82.7 | 77.0 |  | 113.0 | 113.1 |  |  |  | percent_change | percent |  |  |  | < 0.001 | t = 4.94 |  | p. 15 ✓ “As a result, participants in the Human–AI treatment sent, on average, 36.6% more words ( mean = 113.0, SD = 113.1 vs. mean = 82.7, SD = 77.0; t = 4.94, p < 0.001).” |  |

*Why est_total_words_main is the main estimate:* This estimate is reported only in the text.

### est_job_interest_q25 — In T1, T1 versus C on Job Interest, for Q25

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_interest_q25_main | main | Table 1, panel Job Interest, col Q25, row Human-AI | Quantile regression |  |  |  |  |  |  | 1091 | 0.429** | 0.429 | regression_coefficient | scale points | 0.149 |  |  |  |  | team level | p. 21 ✓ “Human-AI 0.429** 0.286* 0.286** 0.429** 0.429*** 0.286***” |  |

*Why est_job_interest_q25_main is the main estimate:* The table reports the quantile regressions for Job Interest.

### est_job_interest_q50 — In T1, T1 versus C on Job Interest, for Q50

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_interest_q50_main | main | Table 1, panel Job Interest, col Q50, row Human-AI | Quantile regression |  |  |  |  |  |  | 1091 | 0.286* | 0.286 | regression_coefficient | scale points | 0.111 |  |  |  |  | team level | p. 21 ✓ “Human-AI 0.429** 0.286* 0.286** 0.429** 0.429*** 0.286***” |  |

*Why est_job_interest_q50_main is the main estimate:* The table reports the quantile regressions for Job Interest.

### est_job_interest_q75 — In T1, T1 versus C on Job Interest, for Q75

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_interest_q75_main | main | Table 1, panel Job Interest, col Q75, row Human-AI | Quantile regression |  |  |  |  |  |  | 1091 | 0.286** | 0.286 | regression_coefficient | scale points | 0.109 |  |  |  |  | team level | p. 21 ✓ “Human-AI 0.429** 0.286* 0.286** 0.429** 0.429*** 0.286***” |  |

*Why est_job_interest_q75_main is the main estimate:* The table reports the quantile regressions for Job Interest.

### est_job_satisfaction_q25 — In T1, T1 versus C on Job Satisfaction, for Q25

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_satisfaction_q25_main | main | Table 1, panel Job Satisfaction, col Q25, row Human-AI | Quantile regression |  |  |  |  |  |  | 1091 | 0.429** | 0.429 | regression_coefficient | scale points | 0.149 |  |  |  |  | team level | p. 21 ✓ “Human-AI 0.429** 0.286* 0.286** 0.429** 0.429*** 0.286***” |  |

*Why est_job_satisfaction_q25_main is the main estimate:* The table reports the quantile regressions for Job Satisfaction.

### est_job_satisfaction_q50 — In T1, T1 versus C on Job Satisfaction, for Q50

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_satisfaction_q50_main | main | Table 1, panel Job Satisfaction, col Q50, row Human-AI | Quantile regression |  |  |  |  |  |  | 1091 | 0.429*** | 0.429 | regression_coefficient | scale points | 0.119 |  |  |  |  | team level | p. 21 ✓ “Human-AI 0.429** 0.286* 0.286** 0.429** 0.429*** 0.286***” |  |

*Why est_job_satisfaction_q50_main is the main estimate:* The table reports the quantile regressions for Job Satisfaction.

### est_job_satisfaction_q75 — In T1, T1 versus C on Job Satisfaction, for Q75

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_satisfaction_q75_main | main | Table 1, panel Job Satisfaction, col Q75, row Human-AI | Quantile regression |  |  |  |  |  |  | 1091 | 0.286*** | 0.286 | regression_coefficient | scale points | 0.079 |  |  |  |  | team level | p. 21 ✓ “Human-AI 0.429** 0.286* 0.286** 0.429** 0.429*** 0.286***” |  |

*Why est_job_satisfaction_q75_main is the main estimate:* The table reports the quantile regressions for Job Satisfaction.

### est_ji_team_exp — In T1, T1 versus C on Job Interest, for by Team Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ji_team_exp_robustness | main | Table B.9, col Job Interest, row Human-AI × Team Experience | OLS with interactions |  |  |  |  |  |  | 1091 | -0.107 | -0.107 | interaction | scale points | 0.077 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Team Experience -0.226*** -0.107” |  |

*Why est_ji_team_exp_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_ji_english — In T1, T1 versus C on Job Interest, for by English Proficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ji_english_robustness | main | Table B.9, col Job Interest, row Human-AI × English Proficiency | OLS with interactions |  |  |  |  |  |  | 1091 | -0.073 | -0.073 | interaction | scale points | 0.058 |  |  |  |  | team level | p. 62 ✓ “Human-AI × English Proficiency -0.092* -0.073” |  |

*Why est_ji_english_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_ji_agree — In T1, T1 versus C on Job Interest, for by Agreeableness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ji_agree_robustness | main | Table B.9, col Job Interest, row Human-AI × Agreeableness | OLS with interactions |  |  |  |  |  |  | 1091 | -0.118* | -0.118 | interaction | scale points | 0.071 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Agreeableness -0.084 -0.118*” |  |

*Why est_ji_agree_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_ji_extra — In T1, T1 versus C on Job Interest, for by Extraversion

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ji_extra_robustness | main | Table B.9, col Job Interest, row Human-AI × Extraversion | OLS with interactions |  |  |  |  |  |  | 1091 | -0.008 | -0.008 | interaction | scale points | 0.075 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Extraversion -0.036 -0.008” |  |

*Why est_ji_extra_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_ji_neuro — In T1, T1 versus C on Job Interest, for by Neuroticism

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ji_neuro_robustness | main | Table B.9, col Job Interest, row Human-AI × Neuroticism | OLS with interactions |  |  |  |  |  |  | 1091 | -0.007 | -0.007 | interaction | scale points | 0.079 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Neuroticism -0.026 -0.007” |  |

*Why est_ji_neuro_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_ji_open — In T1, T1 versus C on Job Interest, for by Openness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ji_open_robustness | main | Table B.9, col Job Interest, row Human-AI × Openness | OLS with interactions |  |  |  |  |  |  | 1091 | 0.009 | 0.009 | interaction | scale points | 0.067 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Openness -0.000 0.009” |  |

*Why est_ji_open_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_ji_age — In T1, T1 versus C on Job Interest, for by Age

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ji_age_robustness | main | Table B.9, col Job Interest, row Human-AI × Age | OLS with interactions |  |  |  |  |  |  | 1091 | 0.007 | 0.007 | interaction | scale points | 0.064 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Age 0.042 0.007” |  |

*Why est_ji_age_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_ji_team_work — In T1, T1 versus C on Job Interest, for by Team Working

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ji_team_work_robustness | main | Table B.9, col Job Interest, row Human-AI × Team Working | OLS with interactions |  |  |  |  |  |  | 1091 | -0.000 | 0.0 | interaction | scale points | 0.082 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Team Working 0.023 -0.000” |  |

*Why est_ji_team_work_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_ji_ai_use — In T1, T1 versus C on Job Interest, for by AI Use

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ji_ai_use_robustness | main | Table B.9, col Job Interest, row Human-AI × AI Use | OLS with interactions |  |  |  |  |  |  | 1091 | 0.039 | 0.039 | interaction | scale points | 0.066 |  |  |  |  | team level | p. 62 ✓ “Human-AI × AI Use 0.347*** 0.039” |  |

*Why est_ji_ai_use_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_ji_woman — In T1, T1 versus C on Job Interest, for by Woman

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ji_woman_robustness | main | Table B.9, col Job Interest, row Human-AI × Woman | OLS with interactions |  |  |  |  |  |  | 1091 | -0.083 | -0.083 | interaction | scale points | 0.06 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Woman 0.014 -0.083” |  |

*Why est_ji_woman_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_ji_consc — In T1, T1 versus C on Job Interest, for by Conscientiousness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ji_consc_robustness | main | Table B.9, col Job Interest, row Human-AI × Conscientiousness | OLS with interactions |  |  |  |  |  |  | 1091 | 0.102 | 0.102 | interaction | scale points | 0.069 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Conscientiousness 0.054 0.102” |  |

*Why est_ji_consc_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_js_team_exp — In T1, T1 versus C on Job Satisfaction, for by Team Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_js_team_exp_robustness | main | Table B.9, col Job Satisfaction, row Human-AI × Team Experience | OLS with interactions |  |  |  |  |  |  | 1091 | -0.226*** | -0.226 | interaction | scale points | 0.068 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Team Experience -0.226*** -0.107” |  |

*Why est_js_team_exp_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_js_english — In T1, T1 versus C on Job Satisfaction, for by English Proficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_js_english_robustness | main | Table B.9, col Job Satisfaction, row Human-AI × English Proficiency | OLS with interactions |  |  |  |  |  |  | 1091 | -0.092* | -0.092 | interaction | scale points | 0.053 |  |  |  |  | team level | p. 62 ✓ “Human-AI × English Proficiency -0.092* -0.073” |  |

*Why est_js_english_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_js_agree — In T1, T1 versus C on Job Satisfaction, for by Agreeableness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_js_agree_robustness | main | Table B.9, col Job Satisfaction, row Human-AI × Agreeableness | OLS with interactions |  |  |  |  |  |  | 1091 | -0.084 | -0.084 | interaction | scale points | 0.065 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Agreeableness -0.084 -0.118*” |  |

*Why est_js_agree_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_js_extra — In T1, T1 versus C on Job Satisfaction, for by Extraversion

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_js_extra_robustness | main | Table B.9, col Job Satisfaction, row Human-AI × Extraversion | OLS with interactions |  |  |  |  |  |  | 1091 | -0.036 | -0.036 | interaction | scale points | 0.067 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Extraversion -0.036 -0.008” |  |

*Why est_js_extra_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_js_neuro — In T1, T1 versus C on Job Satisfaction, for by Neuroticism

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_js_neuro_robustness | main | Table B.9, col Job Satisfaction, row Human-AI × Neuroticism | OLS with interactions |  |  |  |  |  |  | 1091 | -0.026 | -0.026 | interaction | scale points | 0.075 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Neuroticism -0.026 -0.007” |  |

*Why est_js_neuro_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_js_open — In T1, T1 versus C on Job Satisfaction, for by Openness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_js_open_robustness | main | Table B.9, col Job Satisfaction, row Human-AI × Openness | OLS with interactions |  |  |  |  |  |  | 1091 | -0.000 | 0.0 | interaction | scale points | 0.058 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Openness -0.000 0.009” |  |

*Why est_js_open_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_js_age — In T1, T1 versus C on Job Satisfaction, for by Age

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_js_age_robustness | main | Table B.9, col Job Satisfaction, row Human-AI × Age | OLS with interactions |  |  |  |  |  |  | 1091 | 0.042 | 0.042 | interaction | scale points | 0.057 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Age 0.042 0.007” |  |

*Why est_js_age_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_js_team_work — In T1, T1 versus C on Job Satisfaction, for by Team Working

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_js_team_work_robustness | main | Table B.9, col Job Satisfaction, row Human-AI × Team Working | OLS with interactions |  |  |  |  |  |  | 1091 | 0.023 | 0.023 | interaction | scale points | 0.07 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Team Working 0.023 -0.000” |  |

*Why est_js_team_work_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_js_ai_use — In T1, T1 versus C on Job Satisfaction, for by AI Use

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_js_ai_use_robustness | main | Table B.9, col Job Satisfaction, row Human-AI × AI Use | OLS with interactions |  |  |  |  |  |  | 1091 | 0.347*** | 0.347 | interaction | scale points | 0.061 |  |  |  |  | team level | p. 62 ✓ “Human-AI × AI Use 0.347*** 0.039” |  |

*Why est_js_ai_use_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_js_woman — In T1, T1 versus C on Job Satisfaction, for by Woman

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_js_woman_robustness | main | Table B.9, col Job Satisfaction, row Human-AI × Woman | OLS with interactions |  |  |  |  |  |  | 1091 | 0.014 | 0.014 | interaction | scale points | 0.056 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Woman 0.014 -0.083” |  |

*Why est_js_woman_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_js_consc — In T1, T1 versus C on Job Satisfaction, for by Conscientiousness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_js_consc_robustness | main | Table B.9, col Job Satisfaction, row Human-AI × Conscientiousness | OLS with interactions |  |  |  |  |  |  | 1091 | 0.054 | 0.054 | interaction | scale points | 0.064 |  |  |  |  | team level | p. 62 ✓ “Human-AI × Conscientiousness 0.054 0.102” |  |

*Why est_js_consc_robustness is the main estimate:* This is a secondary moderation analysis presented in the appendix.

### est_job_interest_iqr_full — In T1, T1 versus C on Interquartile spread of Job Interest, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_interest_iqr_full_main | main | text | Difference of interquartile ranges |  |  |  |  |  |  |  |  |  | mean_difference | scale points |  |  | 0.035 |  | z = −2.11 |  | p. 21 ✓ “Although we observe a significant effect of the Human–AI treatment on job interest and job satisfaction across quartiles, the interquartile spread is significantly reduced in the Human–AI treatment for job interest ( z = −2.11, p = 0.035)” |  |

*Why est_job_interest_iqr_full_main is the main estimate:* This estimate is reported only in the text.

### est_job_satisfaction_iqr_full — In T1, T1 versus C on Interquartile spread of Job Satisfaction, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_satisfaction_iqr_full_main | main | text | Difference of interquartile ranges |  |  |  |  |  |  |  |  |  | mean_difference | scale points |  |  | 0.429 |  | z = −0.79 |  | p. 21 ✓ “but not for job satisfaction (z = −0.79, p = 0.429).” |  |

*Why est_job_satisfaction_iqr_full_main is the main estimate:* This estimate is reported only in the text.

### Effect estimates in the exhibits that belong to no estimand

- Table B.1, Balance tests: Baseline balance tests for various covariates.
- Table B.2, Correlations Among Study Variables: Correlations between various study variables.
- Table B.3, Rows Job Satisfaction, Interest: Mean differences between Human-AI and Human-Human for Job Satisfaction and Interest.
- Table B.4, Internal reliability: Cronbach's alpha coefficients for internal consistency.
- Table B.6, Structural equation model estimates: Path coefficients in a structural equation model.
- Table B.7, Structural equation model estimates: Path coefficients in a comprehensive structural equation model.
- Table B.8, Internal reliability for Chat-extracted measures: Cronbach's alpha coefficients for chat-extracted measures.
- Table B.9, Main effects of Human-AI: Main effects of Human-AI on Job Satisfaction and Job Interest from regressions with controls.
- Figure 3, Structural estimates: Path coefficients in structural equation models.
- Figure B.6, Structural estimates using Chat-extracted measures: Path coefficients in structural equation models using chat-extracted measures.
- Figure B.7, Structural estimates using Chat-extracted measures with low temperature: Path coefficients in structural equation models using chat-extracted measures with a specific model parameter.
- Figure B.8, Structural equation model estimates for all 5 mediator paths: Path coefficients in a structural equation model including all five mediators.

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
| incentivized | "no" (p. 3 ✓) |
| focus_topic | "other" [proposed: motivation] (p. 2 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study evaluates intrinsic motivation and performance when replacing a human coworker with AI." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Collaborative book cover creation" |
| task_label | "writing" (p. 9 ✓) |
| soc_major_group | "27" (p. 3 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | null |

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
| arm_description | "Participants collaborated with another human participant via a real-time chat interface." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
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
| arm_description | "Participants collaborated with a prompted GenAI system (ChatGPT-5.2) using a real-time chat interface." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-5.2" (p. 37 ✓) |
| ai_role | "open_ended_assistance" (p. 37 ✓) |
| is_agentic | false (p. 66 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 112 result row(s) (56 reference-arm rows, 112 marked main). Quotes found: 211/211.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Job Interest | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Job Interest |
| T1 | T1 | C | Job Interest | Full sample |  | main | ✓ |  |  |  | 0.182 |  |  | Table B.5, col Cohen’s d [95% CI], row Job Interest |
| T1 | C |  | Job Satisfaction | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Job Satisfaction |
| T1 | T1 | C | Job Satisfaction | Full sample |  | main | ✓ |  |  |  | 0.323 |  |  | Table B.5, col Cohen’s d [95% CI], row Job Satisfaction |
| T1 | C |  | Relatedness | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Relatedness |
| T1 | T1 | C | Relatedness | Full sample |  | main | ✓ |  |  |  | 0.189 |  |  | Table B.5, col Cohen’s d [95% CI], row Relatedness |
| T1 | C |  | Task Orientation | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Task Orientation |
| T1 | T1 | C | Task Orientation | Full sample |  | main | ✓ |  |  |  | 0.498 |  |  | Table B.5, col Cohen’s d [95% CI], row Task Orientation |
| T1 | C |  | Autonomy | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Autonomy |
| T1 | T1 | C | Autonomy | Full sample |  | main | ✓ |  |  |  | 0.480 |  |  | Table B.5, col Cohen’s d [95% CI], row Autonomy |
| T1 | C |  | Competence | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Competence |
| T1 | T1 | C | Competence | Full sample |  | main | ✓ |  |  |  | 0.138 |  |  | Table B.5, col Cohen’s d [95% CI], row Competence |
| T1 | C |  | Psychological Safety | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Psychological Safety |
| T1 | T1 | C | Psychological Safety | Full sample |  | main | ✓ |  |  |  | 0.249 |  |  | Table B.5, col Cohen’s d [95% CI], row Psychological Safety |
| T1 | C |  | Core Psychological Needs | Full sample |  | reference | ✓ | 698 | 4.34 |  |  |  |  | Table B.3, col (3) Difference, row Core Psychological Needs |
| T1 | T1 | C | Core Psychological Needs | Full sample |  | main | ✓ | 393 | 4.74 |  | -0.39*** | 0.07 |  | Table B.3, col (3) Difference, row Core Psychological Needs |
| T1 | C |  | Team Climate | Full sample |  | reference | ✓ | 698 | 4.69 |  |  |  |  | Table B.3, col (3) Difference, row Team Climate |
| T1 | T1 | C | Team Climate | Full sample |  | main | ✓ | 393 | 5.31 |  | -0.62*** | 0.1 |  | Table B.3, col (3) Difference, row Team Climate |
| T1 | C |  | Willingness to repeat task | Full sample |  | reference | ✓ | 698 | 4.63 |  |  |  |  | Table B.3, col (3) Difference, row Preference for book task |
| T1 | T1 | C | Willingness to repeat task | Full sample |  | main | ✓ | 393 | 4.66 |  | -0.03 | 0.22 |  | Table B.3, col (3) Difference, row Preference for book task |
| T1 | C |  | Team Climate above neutral | Full sample |  | reference | ✓ |  | 67.9 |  |  |  |  | text |
| T1 | T1 | C | Team Climate above neutral | Full sample |  | main | ✓ |  | 83.5 |  |  |  | < 0.001 | text |
| T1 | C |  | Job Interest (Chat) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Job Interest (Chat) |
| T1 | T1 | C | Job Interest (Chat) | Full sample |  | main | ✓ |  |  |  | 0.528 |  |  | Table B.5, col Cohen’s d [95% CI], row Job Interest (Chat) |
| T1 | C |  | Job Satisfaction (Chat) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Job Satisfaction (Chat) |
| T1 | T1 | C | Job Satisfaction (Chat) | Full sample |  | main | ✓ |  |  |  | 0.669 |  |  | Table B.5, col Cohen’s d [95% CI], row Job Satisfaction (Chat) |
| T1 | C |  | Relatedness (Chat) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Relatedness (Chat) |
| T1 | T1 | C | Relatedness (Chat) | Full sample |  | main | ✓ |  |  |  | 0.378 |  |  | Table B.5, col Cohen’s d [95% CI], row Relatedness (Chat) |
| T1 | C |  | Task Orientation (Chat) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Task Orientation (Chat) |
| T1 | T1 | C | Task Orientation (Chat) | Full sample |  | main | ✓ |  |  |  | 0.600 |  |  | Table B.5, col Cohen’s d [95% CI], row Task Orientation (Chat) |
| T1 | C |  | Autonomy (Chat) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Autonomy (Chat) |
| T1 | T1 | C | Autonomy (Chat) | Full sample |  | main | ✓ |  |  |  | 0.275 |  |  | Table B.5, col Cohen’s d [95% CI], row Autonomy (Chat) |
| T1 | C |  | Competence (Chat) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Competence (Chat) |
| T1 | T1 | C | Competence (Chat) | Full sample |  | main | ✓ |  |  |  | 0.353 |  |  | Table B.5, col Cohen’s d [95% CI], row Competence (Chat) |
| T1 | C |  | Psychological Safety (Chat) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.5, col Cohen’s d [95% CI], row Psychological Safety (Chat) |
| T1 | T1 | C | Psychological Safety (Chat) | Full sample |  | main | ✓ |  |  |  | 0.713 |  |  | Table B.5, col Cohen’s d [95% CI], row Psychological Safety (Chat) |
| T1 | C |  | Quality (overall) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1) Quality (overall), row Human-AI |
| T1 | T1 | C | Quality (overall) | Full sample |  | main | ✓ |  |  |  | 0.413*** | 0.081 |  | Table 2, col (1) Quality (overall), row Human-AI |
| T1 | C |  | Title quality | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2) Title, row Human-AI |
| T1 | T1 | C | Title quality | Full sample |  | main | ✓ |  |  |  | 0.377*** | 0.113 |  | Table 2, col (2) Title, row Human-AI |
| T1 | C |  | Genre quality | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (3) Genre, row Human-AI |
| T1 | T1 | C | Genre quality | Full sample |  | main | ✓ |  |  |  | 0.546*** | 0.124 |  | Table 2, col (3) Genre, row Human-AI |
| T1 | C |  | Background quality | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (4) Background, row Human-AI |
| T1 | T1 | C | Background quality | Full sample |  | main | ✓ |  |  |  | 0.251** | 0.111 |  | Table 2, col (4) Background, row Human-AI |
| T1 | C |  | Share of work-related chats | Full sample |  | reference | ✓ |  | 81.1 |  |  |  |  | text |
| T1 | T1 | C | Share of work-related chats | Full sample |  | main | ✓ |  | 96.1 |  |  |  | < 0.001 | text |
| T1 | C |  | Messages sent | Full sample |  | reference | ✓ |  | 8.0 | 6.0 |  |  |  | text |
| T1 | T1 | C | Messages sent | Full sample |  | main | ✓ |  | 6.3 | 4.2 |  |  | < 0.001 | text |
| T1 | C |  | Words per message | Full sample |  | reference | ✓ |  | 10.0 |  |  |  |  | text |
| T1 | T1 | C | Words per message | Full sample |  | main | ✓ |  | 19.6 |  |  |  | < 0.001 | text |
| T1 | C |  | Total words | Full sample |  | reference | ✓ |  | 82.7 | 77.0 |  |  |  | text |
| T1 | T1 | C | Total words | Full sample |  | main | ✓ |  | 113.0 | 113.1 |  |  | < 0.001 | text |
| T1 | C |  | Job Interest | Q25 |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Job Interest, col Q25, row Human-AI |
| T1 | T1 | C | Job Interest | Q25 |  | main | ✓ |  |  |  | 0.429** | 0.149 |  | Table 1, panel Job Interest, col Q25, row Human-AI |
| T1 | C |  | Job Interest | Q50 |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Job Interest, col Q50, row Human-AI |
| T1 | T1 | C | Job Interest | Q50 |  | main | ✓ |  |  |  | 0.286* | 0.111 |  | Table 1, panel Job Interest, col Q50, row Human-AI |
| T1 | C |  | Job Interest | Q75 |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Job Interest, col Q75, row Human-AI |
| T1 | T1 | C | Job Interest | Q75 |  | main | ✓ |  |  |  | 0.286** | 0.109 |  | Table 1, panel Job Interest, col Q75, row Human-AI |
| T1 | C |  | Job Satisfaction | Q25 |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Job Satisfaction, col Q25, row Human-AI |
| T1 | T1 | C | Job Satisfaction | Q25 |  | main | ✓ |  |  |  | 0.429** | 0.149 |  | Table 1, panel Job Satisfaction, col Q25, row Human-AI |
| T1 | C |  | Job Satisfaction | Q50 |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Job Satisfaction, col Q50, row Human-AI |
| T1 | T1 | C | Job Satisfaction | Q50 |  | main | ✓ |  |  |  | 0.429*** | 0.119 |  | Table 1, panel Job Satisfaction, col Q50, row Human-AI |
| T1 | C |  | Job Satisfaction | Q75 |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Job Satisfaction, col Q75, row Human-AI |
| T1 | T1 | C | Job Satisfaction | Q75 |  | main | ✓ |  |  |  | 0.286*** | 0.079 |  | Table 1, panel Job Satisfaction, col Q75, row Human-AI |
| T1 | C |  | Job Interest | by Team Experience |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Team Experience |
| T1 | T1 | C | Job Interest | by Team Experience |  | main | ✓ |  |  |  | -0.107 | 0.077 |  | Table B.9, col Job Interest, row Human-AI × Team Experience |
| T1 | C |  | Job Interest | by English Proficiency |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Interest, row Human-AI × English Proficiency |
| T1 | T1 | C | Job Interest | by English Proficiency |  | main | ✓ |  |  |  | -0.073 | 0.058 |  | Table B.9, col Job Interest, row Human-AI × English Proficiency |
| T1 | C |  | Job Interest | by Agreeableness |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Agreeableness |
| T1 | T1 | C | Job Interest | by Agreeableness |  | main | ✓ |  |  |  | -0.118* | 0.071 |  | Table B.9, col Job Interest, row Human-AI × Agreeableness |
| T1 | C |  | Job Interest | by Extraversion |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Extraversion |
| T1 | T1 | C | Job Interest | by Extraversion |  | main | ✓ |  |  |  | -0.008 | 0.075 |  | Table B.9, col Job Interest, row Human-AI × Extraversion |
| T1 | C |  | Job Interest | by Neuroticism |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Neuroticism |
| T1 | T1 | C | Job Interest | by Neuroticism |  | main | ✓ |  |  |  | -0.007 | 0.079 |  | Table B.9, col Job Interest, row Human-AI × Neuroticism |
| T1 | C |  | Job Interest | by Openness |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Openness |
| T1 | T1 | C | Job Interest | by Openness |  | main | ✓ |  |  |  | 0.009 | 0.067 |  | Table B.9, col Job Interest, row Human-AI × Openness |
| T1 | C |  | Job Interest | by Age |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Age |
| T1 | T1 | C | Job Interest | by Age |  | main | ✓ |  |  |  | 0.007 | 0.064 |  | Table B.9, col Job Interest, row Human-AI × Age |
| T1 | C |  | Job Interest | by Team Working |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Team Working |
| T1 | T1 | C | Job Interest | by Team Working |  | main | ✓ |  |  |  | -0.000 | 0.082 |  | Table B.9, col Job Interest, row Human-AI × Team Working |
| T1 | C |  | Job Interest | by AI Use |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Interest, row Human-AI × AI Use |
| T1 | T1 | C | Job Interest | by AI Use |  | main | ✓ |  |  |  | 0.039 | 0.066 |  | Table B.9, col Job Interest, row Human-AI × AI Use |
| T1 | C |  | Job Interest | by Woman |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Woman |
| T1 | T1 | C | Job Interest | by Woman |  | main | ✓ |  |  |  | -0.083 | 0.06 |  | Table B.9, col Job Interest, row Human-AI × Woman |
| T1 | C |  | Job Interest | by Conscientiousness |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Interest, row Human-AI × Conscientiousness |
| T1 | T1 | C | Job Interest | by Conscientiousness |  | main | ✓ |  |  |  | 0.102 | 0.069 |  | Table B.9, col Job Interest, row Human-AI × Conscientiousness |
| T1 | C |  | Job Satisfaction | by Team Experience |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Team Experience |
| T1 | T1 | C | Job Satisfaction | by Team Experience |  | main | ✓ |  |  |  | -0.226*** | 0.068 |  | Table B.9, col Job Satisfaction, row Human-AI × Team Experience |
| T1 | C |  | Job Satisfaction | by English Proficiency |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × English Proficiency |
| T1 | T1 | C | Job Satisfaction | by English Proficiency |  | main | ✓ |  |  |  | -0.092* | 0.053 |  | Table B.9, col Job Satisfaction, row Human-AI × English Proficiency |
| T1 | C |  | Job Satisfaction | by Agreeableness |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Agreeableness |
| T1 | T1 | C | Job Satisfaction | by Agreeableness |  | main | ✓ |  |  |  | -0.084 | 0.065 |  | Table B.9, col Job Satisfaction, row Human-AI × Agreeableness |
| T1 | C |  | Job Satisfaction | by Extraversion |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Extraversion |
| T1 | T1 | C | Job Satisfaction | by Extraversion |  | main | ✓ |  |  |  | -0.036 | 0.067 |  | Table B.9, col Job Satisfaction, row Human-AI × Extraversion |
| T1 | C |  | Job Satisfaction | by Neuroticism |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Neuroticism |
| T1 | T1 | C | Job Satisfaction | by Neuroticism |  | main | ✓ |  |  |  | -0.026 | 0.075 |  | Table B.9, col Job Satisfaction, row Human-AI × Neuroticism |
| T1 | C |  | Job Satisfaction | by Openness |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Openness |
| T1 | T1 | C | Job Satisfaction | by Openness |  | main | ✓ |  |  |  | -0.000 | 0.058 |  | Table B.9, col Job Satisfaction, row Human-AI × Openness |
| T1 | C |  | Job Satisfaction | by Age |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Age |
| T1 | T1 | C | Job Satisfaction | by Age |  | main | ✓ |  |  |  | 0.042 | 0.057 |  | Table B.9, col Job Satisfaction, row Human-AI × Age |
| T1 | C |  | Job Satisfaction | by Team Working |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Team Working |
| T1 | T1 | C | Job Satisfaction | by Team Working |  | main | ✓ |  |  |  | 0.023 | 0.07 |  | Table B.9, col Job Satisfaction, row Human-AI × Team Working |
| T1 | C |  | Job Satisfaction | by AI Use |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × AI Use |
| T1 | T1 | C | Job Satisfaction | by AI Use |  | main | ✓ |  |  |  | 0.347*** | 0.061 |  | Table B.9, col Job Satisfaction, row Human-AI × AI Use |
| T1 | C |  | Job Satisfaction | by Woman |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Woman |
| T1 | T1 | C | Job Satisfaction | by Woman |  | main | ✓ |  |  |  | 0.014 | 0.056 |  | Table B.9, col Job Satisfaction, row Human-AI × Woman |
| T1 | C |  | Job Satisfaction | by Conscientiousness |  | reference | ✓ |  |  |  |  |  |  | Table B.9, col Job Satisfaction, row Human-AI × Conscientiousness |
| T1 | T1 | C | Job Satisfaction | by Conscientiousness |  | main | ✓ |  |  |  | 0.054 | 0.064 |  | Table B.9, col Job Satisfaction, row Human-AI × Conscientiousness |
| T1 | C |  | Interquartile spread of Job Interest | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Interquartile spread of Job Interest | Full sample |  | main | ✓ |  |  |  |  |  | 0.035 | text |
| T1 | C |  | Interquartile spread of Job Satisfaction | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Interquartile spread of Job Satisfaction | Full sample |  | main | ✓ |  |  |  |  |  | 0.429 | text |

### Checks: 16 failing, 102 warnings

- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 67.9 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 83.5 does not appear in its quote
- **fail** `tasks[0].results[44].stats:mean` number_not_in_quote: mean = 81.1 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 96.1 does not appear in its quote
- **fail** `tasks[0].results[47].stats:mean` number_not_in_quote: mean = 6.3 does not appear in its quote
- **fail** `tasks[0].results[47].stats:sd` number_not_in_quote: sd = 4.2 does not appear in its quote
- **fail** `tasks[0].results[49].stats:mean` number_not_in_quote: mean = 19.6 does not appear in its quote
- **fail** `tasks[0].results[15]` sign_disagrees: effect_value -0.39 has the opposite sign of mean difference 0.4
- **fail** `tasks[0].results[17]` sign_disagrees: effect_value -0.62 has the opposite sign of mean difference 0.62
- **fail** `tasks[0].results[19]` sign_disagrees: effect_value -0.03 has the opposite sign of mean difference 0.03
- **fail** `estimates[est_job_satisfaction_q50_main]` source_cell_mismatch: effect 0.429 is not printed in the cited cell “0.286*” (Table 1, row “Human-AI”, column “Q50”)
- **fail** `estimates[est_job_interest_q25_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 0, column 1): est_job_interest_q25_main, est_job_satisfaction_q25_main
- **fail** `estimates[est_job_interest_q50_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 0, column 2): est_job_interest_q50_main, est_job_satisfaction_q50_main
- **fail** `estimates[est_job_interest_q75_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 0, column 3): est_job_interest_q75_main, est_job_satisfaction_q75_main
- **fail** `estimates[est_job_satisfaction_q50_main]` se_differs_from_table: se 0.119 but the table prints “(0.111)”
- **fail** `estimates[est_job_satisfaction_q75_main]` se_differs_from_table: se 0.079 but the table prints “(0.109)”
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 698 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 393 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 698 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 393 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 698 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 393 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.22 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 983 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.081 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 1058 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.113 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 1047 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.124 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 1051 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.111 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.149 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.111 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.109 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.149 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 0.119 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:se` number_on_page_not_in_quote: se = 0.079 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:se` number_on_page_not_in_quote: se = 0.077 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:se` number_on_page_not_in_quote: se = 0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:se` number_on_page_not_in_quote: se = 0.071 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:se` number_on_page_not_in_quote: se = 0.075 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:se` number_on_page_not_in_quote: se = 0.079 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].effect:se` number_on_page_not_in_quote: se = 0.067 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].effect:se` number_on_page_not_in_quote: se = 0.064 is on the cited page but not in the quote
- **warn** `tasks[0].results[79].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[79].effect:se` number_on_page_not_in_quote: se = 0.082 is on the cited page but not in the quote
- **warn** `tasks[0].results[81].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[81].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[83].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[83].effect:se` number_on_page_not_in_quote: se = 0.06 is on the cited page but not in the quote
- **warn** `tasks[0].results[85].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[85].effect:se` number_on_page_not_in_quote: se = 0.069 is on the cited page but not in the quote
- **warn** `tasks[0].results[87].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[87].effect:se` number_on_page_not_in_quote: se = 0.068 is on the cited page but not in the quote
- **warn** `tasks[0].results[89].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[89].effect:se` number_on_page_not_in_quote: se = 0.053 is on the cited page but not in the quote
- **warn** `tasks[0].results[91].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[91].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[93].effect:n_obs` number_on_page_not_in_quote: n_obs = 1091 is on the cited page but not in the quote
- **warn** `tasks[0].results[93].effect:se` number_on_page_not_in_quote: se = 0.067 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 30 of 30
- estimands: 58 in both runs, 0 only here, 0 only in r2
- estimates: 56 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 3/4, arms 15/16
- design cells over 0 runs and the primary: 32 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].task_label`: 'ideation' by 2 of 3 readings; also writing (1)
- `tasks[0].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also other (1)
