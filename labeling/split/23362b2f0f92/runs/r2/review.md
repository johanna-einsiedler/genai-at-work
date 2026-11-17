# Split extraction, a trial — Collaborating with AI Agents: Field Experiments on Teamwork, Productivity, and Performance (23362b2f0f92)

Four passes run 2026-11-17 05:15 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 155,012 input and 121,193 output tokens, about $1.76. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Ad creation task | Participants collaborated with another participant or an AI agent to produce ads in a real-time collaborative workspace, including generating images and writing ad copy. | 2,234 participants recruited through Prolific | p. 4 ✓ “A total of 2,234 participants, representative of the U.S. population, were recruited through Prolific and randomly assigned to human-human or human-AI teams using the Pairit platform.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-Human | Collaborating with another human participant | Human-human teams | 976 | p. 15 ✓ “yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” | p. 11 ✓ “In the human-human condition, the participant collaborates with another human participant.” |
| T1 | T1 |  |  | Human-AI | Collaborating with an AI agent with full context of the user interface | Human-AI teams | 1258 | p. 15 ✓ “yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” | p. 11 ✓ “In the human-AI condition, the participant collaborates with an AI agent.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| prod_indiv | individual productivity | ads submitted | up | performance | output_count | productivity_time | worker | system logs of ad submissions per participant | p. 22 ✓ “Productivity is the number of submissions by participants.” |
| prod_team | team productivity | ads submitted | up | performance | output_count | productivity_time | worker | system logs of ad submissions per team | p. 46 ✓ “Table B reports the full regression results for productivity outcomes at both team and individual levels.” |
| text_human | human rating of text quality | 1-7 scale | up | performance | rating | productivity_quality | output | human evaluator ratings | p. 18 ✓ “For each ad, we asked participants to provide three ratings regarding the quality of the text, the image, and the estimated click through rate.” |
| image_human | human rating of image quality | 1-7 scale | up | performance | rating | productivity_quality | output | human evaluator ratings | p. 18 ✓ “the second on “The image is visually appealing”” |
| click_human | human rating of click likelihood | 1-7 scale | up | performance | rating | productivity_quality | output | human evaluator ratings | p. 18 ✓ “the third on “I am likely to click on this ad.”” |
| output_div | output diversity | cosine distance | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | cosine distance to treatment centroid using text embeddings | p. 21 ✓ “To measure output diversity, we embed each submission’s ad copy... and calculate the cosine distance from each submission to its own treatment’s centroid.” |
| cpc | cost-per-click | dollars | down | performance | other | other | recipient | ad platform metrics | p. 18 ✓ “We use the following as outcome variables: click-through rate (CTR), cost-per-click (CPC), view-through rate (VTR; as a fraction of document viewed), and view-through duration (VTD; in seconds).” |
| ctr | click-through rate | percentage | up | performance | pass_rate | productivity_quality | recipient | ad platform metrics | p. 18 ✓ “We use the following as outcome variables: click-through rate (CTR), cost-per-click (CPC), view-through rate (VTR; as a fraction of document viewed), and view-through duration (VTD; in seconds).” |
| vtd | view-through duration | log-seconds | up | performance | other | other | recipient | DocSend view metrics | p. 18 ✓ “We use the following as outcome variables: click-through rate (CTR), cost-per-click (CPC), view-through rate (VTR; as a fraction of document viewed), and view-through duration (VTD; in seconds).” |
| vtr | view-through rate | fraction | up | performance | pass_rate | productivity_quality | recipient | DocSend view metrics | p. 18 ✓ “We use the following as outcome variables: click-through rate (CTR), cost-per-click (CPC), view-through rate (VTR; as a fraction of document viewed), and view-through duration (VTD; in seconds).” |
| msg_count | communication volume | messages | neutral | behaviour |  | other | worker | system logs of messages sent | p. 26 ✓ “Count is the number of messages sent by a participant.” |
| msg_task | task-oriented communication | fraction | neutral | behaviour |  | other | worker | AI classification of messages | p. 26 ✓ “Task-oriented is the fraction of messages labeled as content or process.” |
| msg_inter | interpersonal communication | fraction | neutral | behaviour |  | other | worker | AI classification of messages | p. 26 ✓ “Interpersonal is the fraction of messages labeled as emotional or social.” |
| copy_edits | copy edits | count | neutral | behaviour |  | other | worker | system logs of text changes | p. 26 ✓ “Copy edits are counts of text changes (i.e., text input events).” |
| delegation | delegation | fraction | neutral | behaviour |  | other | worker | fraction of characters contributed by partner | p. 26 ✓ “Delegation is fraction of text work performed by partner.” |
| img_edits | image edits | count | neutral | behaviour |  | other | worker | system logs of image changes | p. 46 ✓ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI” |
| ai_imgs | AI image generations | count | neutral | behaviour |  | other | worker | system logs of API calls for images | p. 46 ✓ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI” |
| msg_content | content messages | fraction | neutral | behaviour |  | other | worker | AI classification of messages | p. 47 ✓ “Messages were classified into content, process, social, emotional, feedback, and other categories using GPT-4o-mini.” |
| msg_process | process messages | fraction | neutral | behaviour |  | other | worker | AI classification of messages | p. 47 ✓ “Messages were classified into content, process, social, emotional, feedback, and other categories using GPT-4o-mini.” |
| msg_emotional | emotional messages | fraction | neutral | behaviour |  | other | worker | AI classification of messages | p. 47 ✓ “Messages were classified into content, process, social, emotional, feedback, and other categories using GPT-4o-mini.” |
| msg_social | social messages | fraction | neutral | behaviour |  | other | worker | AI classification of messages | p. 47 ✓ “Messages were classified into content, process, social, emotional, feedback, and other categories using GPT-4o-mini.” |
| msg_feedback | feedback messages | fraction | neutral | behaviour |  | other | worker | AI classification of messages | p. 47 ✓ “Messages were classified into content, process, social, emotional, feedback, and other categories using GPT-4o-mini.” |
| comp_headline | headline completion | fraction | up | performance | completion_share | productivity_time | output | ad copy elements completion rate | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| comp_primary | primary text completion | fraction | up | performance | completion_share | productivity_time | output | ad copy elements completion rate | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| comp_desc | description completion | fraction | up | performance | completion_share | productivity_time | output | ad copy elements completion rate | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| text_ai | AI rating of text quality | 1-7 scale | up | performance | rating | productivity_quality | output | AI evaluator ratings (gpt-4o-mini) | p. 49 ✓ “To obtain AI ratings of ad quality, we prompt OpenAI’s multimodal gpt-4o-mini-2024-07-18, which supports image input and structured outputs.” |
| image_ai | AI rating of image quality | 1-7 scale | up | performance | rating | productivity_quality | output | AI evaluator ratings (gpt-4o-mini) | p. 49 ✓ “To obtain AI ratings of ad quality, we prompt OpenAI’s multimodal gpt-4o-mini-2024-07-18, which supports image input and structured outputs.” |
| click_ai | AI rating of click likelihood | 1-7 scale | up | performance | rating | productivity_quality | output | AI evaluator ratings (gpt-4o-mini) | p. 49 ✓ “To obtain AI ratings of ad quality, we prompt OpenAI’s multimodal gpt-4o-mini-2024-07-18, which supports image input and structured outputs.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | prod_indiv | full sample |  | ai_vs_no_ai |  | Table 2, Table B | In Ad creation task, Human-AI versus Human-Human on individual productivity, for full sample. | p. 22 ✓ “teams submitted 50% more ads per worker, per unit time than their counterparts in human-human teams, with results consistent when demographic controls are added (Table 2).” |
| E2 | T1 | T1 vs C | prod_team | full sample |  | ai_vs_no_ai |  | Table B | In Ad creation task, Human-AI versus Human-Human on team productivity, for full sample. | p. 46 ✓ “At the team level, human-AI teams produced fewer total submissions” |
| E3 | T1 | T1 vs C | text_human | full sample |  | ai_vs_no_ai |  | Table 2, Table G | In Ad creation task, Human-AI versus Human-Human on human rating of text quality, for full sample. | p. 23 ✓ “human-AI teams produced higher quality ad text but lower quality ad images compared to human-human teams” |
| E4 | T1 | T1 vs C | image_human | full sample |  | ai_vs_no_ai |  | Table 2, Table G | In Ad creation task, Human-AI versus Human-Human on human rating of image quality, for full sample. | p. 23 ✓ “human-AI teams produced higher quality ad text but lower quality ad images compared to human-human teams” |
| E5 | T1 | T1 vs C | click_human | full sample |  | ai_vs_no_ai |  | Table 2, Table G | In Ad creation task, Human-AI versus Human-Human on human rating of click likelihood, for full sample. | p. 23 ✓ “The estimated likelihood of clicking on the ad was indistinguishable between the two groups.” |
| E6 | T1 | T1 vs C | output_div | full sample |  | ai_vs_no_ai |  | Table 2 | In Ad creation task, Human-AI versus Human-Human on output diversity, for full sample. | p. 23 ✓ “human-AI teams produce outputs that are closer to their condition centroid than human-human teams” |
| E7 | T1 | T1 vs C | cpc | full sample |  | ai_vs_no_ai |  | Table 3 | In Ad creation task, Human-AI versus Human-Human on cost-per-click, for full sample. | p. 24 ✓ “For CPC, measured in dollars, our analysis reveals no significant effect of collaboration type.” |
| E8 | T1 | T1 vs C | ctr | full sample |  | ai_vs_no_ai |  | Table 3 | In Ad creation task, Human-AI versus Human-Human on click-through rate, for full sample. | p. 24 ✓ “For CTR, expressed as a percentage, there was no direct human-AI effect.” |
| E9 | T1 | T1 vs C | vtd | full sample |  | ai_vs_no_ai |  | Table 3, Table I | In Ad creation task, Human-AI versus Human-Human on view-through duration, for full sample. | p. 24 ✓ “Our analysis of VTD followed a similar pattern as observed in the click metrics. While there was no direct human-AI effect...” |
| E10 | T1 | T1 vs C | vtr | full sample |  | ai_vs_no_ai |  | Table I | In Ad creation task, Human-AI versus Human-Human on view-through rate, for full sample. | p. 25 ✓ “Our analysis of VTR showed no significant effects for collaboration type or quality.” |
| E11 | T1 | T1 vs C | msg_count | full sample |  | ai_vs_no_ai |  | Table 4 | In Ad creation task, Human-AI versus Human-Human on communication volume, for full sample. | p. 26 ✓ “Participants in human-AI teams sent 62% more messages than those in human-human teams” |
| E12 | T1 | T1 vs C | msg_task | full sample |  | ai_vs_no_ai |  | Table 4 | In Ad creation task, Human-AI versus Human-Human on task-oriented communication, for full sample. | p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages, while human-human teams” |
| E13 | T1 | T1 vs C | msg_inter | full sample |  | ai_vs_no_ai |  | Table 4 | In Ad creation task, Human-AI versus Human-Human on interpersonal communication, for full sample. | p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages, while human-human teams” |
| E14 | T1 | T1 vs C | copy_edits | full sample |  | ai_vs_no_ai |  | Table 4, Table C | In Ad creation task, Human-AI versus Human-Human on copy edits, for full sample. | p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” |
| E15 | T1 | T1 vs C | delegation | full sample |  | ai_vs_no_ai |  | Table 4 | In Ad creation task, Human-AI versus Human-Human on delegation, for full sample. | p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams” |
| E16 | T1 | T1 vs C | img_edits | full sample |  | ai_vs_no_ai |  | Table C | In Ad creation task, Human-AI versus Human-Human on image edits, for full sample. | p. 46 ✓ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI” |
| E17 | T1 | T1 vs C | ai_imgs | full sample |  | ai_vs_no_ai |  | Table C | In Ad creation task, Human-AI versus Human-Human on AI image generations, for full sample. | p. 46 ✓ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI” |
| E18 | T1 | T1 vs C | msg_content | full sample |  | ai_vs_no_ai |  | Table D | In Ad creation task, Human-AI versus Human-Human on content messages, for full sample. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E19 | T1 | T1 vs C | msg_process | full sample |  | ai_vs_no_ai |  | Table D | In Ad creation task, Human-AI versus Human-Human on process messages, for full sample. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E20 | T1 | T1 vs C | msg_emotional | full sample |  | ai_vs_no_ai |  | Table D | In Ad creation task, Human-AI versus Human-Human on emotional messages, for full sample. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E21 | T1 | T1 vs C | msg_social | full sample |  | ai_vs_no_ai |  | Table D | In Ad creation task, Human-AI versus Human-Human on social messages, for full sample. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E22 | T1 | T1 vs C | msg_feedback | full sample |  | ai_vs_no_ai |  | Table D | In Ad creation task, Human-AI versus Human-Human on feedback messages, for full sample. | p. 47 ✓ “Table D reports the distribution of message categories across experimental conditions.” |
| E23 | T1 | T1 vs C | comp_headline | full sample |  | ai_vs_no_ai |  | Table E | In Ad creation task, Human-AI versus Human-Human on headline completion, for full sample. | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| E24 | T1 | T1 vs C | comp_primary | full sample |  | ai_vs_no_ai |  | Table E | In Ad creation task, Human-AI versus Human-Human on primary text completion, for full sample. | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| E25 | T1 | T1 vs C | comp_desc | full sample |  | ai_vs_no_ai |  | Table E | In Ad creation task, Human-AI versus Human-Human on description completion, for full sample. | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| E26 | T1 | T1 vs C | text_ai | full sample |  | ai_vs_no_ai |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of text quality, for full sample. | p. 49 ✓ “Table H presents the complete regression results for AI quality ratings, using the same evaluation criteria as human raters.” |
| E27 | T1 | T1 vs C | image_ai | full sample |  | ai_vs_no_ai |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of image quality, for full sample. | p. 49 ✓ “Table H presents the complete regression results for AI quality ratings, using the same evaluation criteria as human raters.” |
| E28 | T1 | T1 vs C | click_ai | full sample |  | ai_vs_no_ai |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of click likelihood, for full sample. | p. 49 ✓ “Table H presents the complete regression results for AI quality ratings, using the same evaluation criteria as human raters.” |
| E29 | T1 | T1 vs C | msg_count | by correct recognition of partner type |  | interaction |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on communication volume, by correct recognition of partner type. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior (Equation 3) we found that correct identification predicts communication volume, style, and task execution” |
| E30 | T1 | T1 vs C | msg_task | by correct recognition of partner type |  | interaction |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on task-oriented communication, by correct recognition of partner type. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior (Equation 3) we found that correct identification predicts communication volume, style, and task execution” |
| E31 | T1 | T1 vs C | msg_inter | by correct recognition of partner type |  | interaction |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on interpersonal communication, by correct recognition of partner type. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior (Equation 3) we found that correct identification predicts communication volume, style, and task execution” |
| E32 | T1 | T1 vs C | copy_edits | by correct recognition of partner type |  | interaction |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on copy edits, by correct recognition of partner type. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior (Equation 3) we found that correct identification predicts communication volume, style, and task execution” |
| E33 | T1 | T1 vs C | delegation | by correct recognition of partner type |  | interaction |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on delegation, by correct recognition of partner type. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior (Equation 3) we found that correct identification predicts communication volume, style, and task execution” |
| E34 | T1 | T1 vs C | prod_indiv | by task-oriented communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on individual productivity, by task-oriented communication. | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E35 | T1 | T1 vs C | text_human | by task-oriented communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on human rating of text quality, by task-oriented communication. | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E36 | T1 | T1 vs C | image_human | by task-oriented communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on human rating of image quality, by task-oriented communication. | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E37 | T1 | T1 vs C | click_human | by task-oriented communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on human rating of click likelihood, by task-oriented communication. | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E38 | T1 | T1 vs C | output_div | by task-oriented communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on output diversity, by task-oriented communication. | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E39 | T1 | T1 vs C | prod_indiv | by interpersonal communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on individual productivity, by interpersonal communication. | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E40 | T1 | T1 vs C | text_human | by interpersonal communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on human rating of text quality, by interpersonal communication. | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E41 | T1 | T1 vs C | image_human | by interpersonal communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on human rating of image quality, by interpersonal communication. | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E42 | T1 | T1 vs C | click_human | by interpersonal communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on human rating of click likelihood, by interpersonal communication. | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E43 | T1 | T1 vs C | output_div | by interpersonal communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on output diversity, by interpersonal communication. | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E44 | T1 | T1 vs C | text_human | by number of human copy edits |  | interaction |  | Table G | In Ad creation task, Human-AI versus Human-Human on human rating of text quality, by number of human copy edits. | p. 48 ✓ “Table G presents the complete regression results for human quality ratings, including demographic controls and work process covariates.” |
| E45 | T1 | T1 vs C | image_human | by number of human copy edits |  | interaction |  | Table G | In Ad creation task, Human-AI versus Human-Human on human rating of image quality, by number of human copy edits. | p. 48 ✓ “Table G presents the complete regression results for human quality ratings, including demographic controls and work process covariates.” |
| E46 | T1 | T1 vs C | click_human | by number of human copy edits |  | interaction |  | Table G | In Ad creation task, Human-AI versus Human-Human on human rating of click likelihood, by number of human copy edits. | p. 48 ✓ “Table G presents the complete regression results for human quality ratings, including demographic controls and work process covariates.” |
| E47 | T1 | T1 vs C | text_human | by number of human image edits |  | interaction |  | Table G | In Ad creation task, Human-AI versus Human-Human on human rating of text quality, by number of human image edits. | p. 48 ✓ “Table G presents the complete regression results for human quality ratings, including demographic controls and work process covariates.” |
| E48 | T1 | T1 vs C | image_human | by number of human image edits |  | interaction |  | Table G | In Ad creation task, Human-AI versus Human-Human on human rating of image quality, by number of human image edits. | p. 48 ✓ “Table G presents the complete regression results for human quality ratings, including demographic controls and work process covariates.” |
| E49 | T1 | T1 vs C | click_human | by number of human image edits |  | interaction |  | Table G | In Ad creation task, Human-AI versus Human-Human on human rating of click likelihood, by number of human image edits. | p. 48 ✓ “Table G presents the complete regression results for human quality ratings, including demographic controls and work process covariates.” |
| E50 | T1 | T1 vs C | text_ai | by number of human copy edits |  | interaction |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of text quality, by number of human copy edits. | p. 49 ✓ “Table H presents the complete regression results for AI quality ratings, using the same evaluation criteria as human raters.” |
| E51 | T1 | T1 vs C | image_ai | by number of human copy edits |  | interaction |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of image quality, by number of human copy edits. | p. 49 ✓ “Table H presents the complete regression results for AI quality ratings, using the same evaluation criteria as human raters.” |
| E52 | T1 | T1 vs C | click_ai | by number of human copy edits |  | interaction |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of click likelihood, by number of human copy edits. | p. 49 ✓ “Table H presents the complete regression results for AI quality ratings, using the same evaluation criteria as human raters.” |
| E53 | T1 | T1 vs C | text_ai | by number of human image edits |  | interaction |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of text quality, by number of human image edits. | p. 49 ✓ “Table H presents the complete regression results for AI quality ratings, using the same evaluation criteria as human raters.” |
| E54 | T1 | T1 vs C | image_ai | by number of human image edits |  | interaction |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of image quality, by number of human image edits. | p. 49 ✓ “Table H presents the complete regression results for AI quality ratings, using the same evaluation criteria as human raters.” |
| E55 | T1 | T1 vs C | click_ai | by number of human image edits |  | interaction |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of click likelihood, by number of human image edits. | p. 49 ✓ “Table H presents the complete regression results for AI quality ratings, using the same evaluation criteria as human raters.” |

## b. The exhibits as printed

### Table 1 (p. 16) — Randomization checks

Cells found on the page: 30/30 (table_cells).

| Variables | All | Human-AI | Human-Human | t-statistic (SE) | p-value |
|---|---|---|---|---|---|
| Individuals | 2234 | 1258 | 976 | – | – |
| Teams | 1751 | 1258 | 493 | – | – |
| Gender (% Male) | 50.8% | 50.4% | 51.3% | -0.438 | 0.661 |
| Gender (% Male) (SE) |  |  |  | (0.021) |  |
| Age | 42±14 | 43±15 | 42±14 | 1.296 | 0.195 |
| Age (SE) |  |  |  | (0.608) |  |
| Full-Time | 47.7% | 48.5% | 46.7% | 0.830 | 0.407 |
| Full-Time (SE) |  |  |  | (0.021) |  |
| Part-Time | 14.6% | 13.4% | 16.2% | -1.883 | 0.060 |
| Part-Time (SE) |  |  |  | (0.015) |  |

*Notes:* Notes: *p<0.05, **p<0.01, ***p<0.001. For t-statistics, gender is coded as 1 for male and 0 for female, and employment status is 1 for the listed category. Balance checks for Big Five personality traits appear in Table A.

### Table 2 (p. 22) — Collaborating with AI agents improves productivity and text quality but lowers image quality (i.e., a jagged frontier), and decreases output diversity.

Cells found on the page: 25/25 (table_cells).

|  | Productivity | Text | Image | Click | Output Diversity |
|---|---|---|---|---|---|
| Intercept | 4.601*** | 5.011*** | 4.666*** | 3.698*** | 0.303*** |
| Intercept (SE) | (0.346) | (0.038) | (0.034) | (0.035) | (0.010) |
| Human-AI | 1.954*** | 0.327*** | -0.133*** | -0.013 | -0.094*** |
| Human-AI (SE) | (0.197) | (0.024) | (0.021) | (0.021) | (0.006) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2234 | 45803 | 45803 | 45803 | 2034 |

*Notes:* Notes: *p<0.05, **p<0.01, ***p<0.001. Productivity is the number of submissions by participants. Text, Image, Click are human ratings (7-point scale) with standard errors clustered at the ad level. Output Diversity is cosine distance to treatment centroid (higher is more diverse). Robust standard errors account for heteroskedasticity. Full ratings model with covariates appears in Table G.

### Table 3 (p. 25) — In the field experiment, higher image quality reduces cost-per-click while higher text quality increases click-through rate and view-through duration.

Cells found on the page: 33/33 (table_cells).

|  | CPC ($) | CTR (%) | VTD (log-sec) |
|---|---|---|---|
| Intercept | 11.628*** | -0.028* | 0.000 |
| Intercept (SE) | (0.705) | (0.013) | (0.121) |
| Human-AI | 0.122 | -0.000 | 0.002 |
| Human-AI (SE) | (0.213) | (0.004) | (0.038) |
| Image | -0.290* | 0.002 | -0.002 |
| Image (SE) | (0.132) | (0.003) | (0.023) |
| Text | -0.149 | 0.007*** | 0.037† |
| Text (SE) | (0.116) | (0.002) | (0.019) |
| Click | 0.209 | -0.002 | -0.008 |
| Click (SE) | (0.148) | (0.003) | (0.027) |
| Spend | Yes | Yes | Yes |
| Campaign RE | Yes | Yes | Yes |
| Observations | 1822 | 1962 | 4997 |

*Notes:* Notes: †p<0.1, *p<0.05, **p<0.01, ***p<0.001. Spend is controlled to account for auto-bidding. Campaign RE represents campaign random effects. CPC excludes ads with zero clicks. Robust standard errors account for heteroskedasticity.

### Table 4 (p. 26) — Collaborating with AI agents increases communication, with more task-oriented and less interpersonal messages. It also decreases direct edits to the ad copy while increasing the delegation to the AI agents.

Cells found on the page: 25/25 (table_cells).

|  | Count | Task-Oriented | Interpersonal | Copy Edits | Delegation |
|---|---|---|---|---|---|
| Intercept | 20.296*** | 0.362*** | 0.580*** | 1676.458*** | 0.478*** |
| Intercept (SE) | (1.450) | (0.014) | (0.015) | (57.646) | (0.018) |
| Human-AI | 12.580*** | 0.090*** | -0.107*** | -1032.406*** | 0.083*** |
| Human-AI (SE) | (0.843) | (0.008) | (0.008) | (33.588) | (0.010) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2234 | 2234 | 2234 | 2234 | 2233 |

*Notes:* Notes: *p<0.05, **p<0.01, ***p<0.001. Count is the number of messages sent by a participant. Task-oriented is the fraction of messages labeled as content or process. Interpersonal is the fraction of messages labeled as emotional or social. Copy edits are counts of text changes (i.e., text input events). Delegation is fraction of text work performed by partner. Robust standard errors account for heteroskedasticity.

### Table 5 (p. 29) — Recognition of AI partner moderates communication and task execution.

Cells found on the page: 45/45 (table_cells).

|  | Count | Task-Oriented | Interpersonal | Copy Edits | Delegation |
|---|---|---|---|---|---|
| Intercept | 17.069*** | 0.371*** | 0.584*** | 1632.538*** | 0.483*** |
| Intercept (SE) | (1.552) | (0.017) | (0.017) | (69.997) | (0.020) |
| Human-AI×Recognition | 11.453*** | 0.061*** | -0.059** | 150.632* | 0.056* |
| Human-AI×Recognition (SE) | (1.676) | (0.018) | (0.019) | (66.080) | (0.023) |
| Human-AI | 3.280* | 0.044** | -0.066*** | -1155.053*** | 0.043* |
| Human-AI (SE) | (1.317) | (0.016) | (0.016) | (48.054) | (0.020) |
| Recognition | 3.904*** | -0.011 | 0.007 | 53.490 | -0.012 |
| Recognition (SE) | (0.997) | (0.013) | (0.013) | (61.577) | (0.011) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2234 | 2228 | 2228 | 2234 | 2233 |

*Notes:* Notes: *p<0.05, **p<0.01, ***p<0.001. Recognition indicates whether the participant correctly identified their partner type. Count is the number of messages sent by a participant. Task-oriented is the fraction of messages labeled as content or process. Interpersonal is the fraction of messages labeled as emotional or social. Copy edits are counts of text changes (i.e., text input events). Delegation is fraction of text work performed by partner. Robust standard errors account for heteroskedasticity.

### Table 6 (p. 30) — Communication style and task execution predicts performance differently in human-AI vs. human-human teams.

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Communication**

**Panel A: Communication**
|  | Productivity | Text | Image | Click | Output Diversity |
|---|---|---|---|---|---|
| Task-Oriented | -4.187*** | -0.416* | -0.267* | -0.286* | 0.011 |
| Task-Oriented (SE) | (0.847) | (0.166) | (0.126) | (0.124) | (0.027) |
| Task-Oriented×H-AI | 4.693*** | 0.746*** | 0.506** | 0.584*** | -0.035 |
| Task-Oriented×H-AI (SE) | (1.242) | (0.206) | (0.173) | (0.166) | (0.035) |
| Interpersonal | 4.247*** | 0.269 | 0.211 | 0.194 | 0.014 |
| Interpersonal (SE) | (0.754) | (0.156) | (0.118) | (0.119) | (0.026) |
| Interpersonal×H-AI | -4.799*** | -0.685*** | -0.581*** | -0.599*** | 0.030 |
| Interpersonal×H-AI (SE) | (1.141) | (0.195) | (0.168) | (0.161) | (0.034) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2041 | 2041 | 2041 | 2041 | 2030 |

**Panel Panel B: Task Execution**

**Panel B: Task Execution**
|  | Productivity | Text | Image | Click | Output Diversity |
|---|---|---|---|---|---|
| Delegation | -1.382* | 0.302*** | 0.132 | 0.178** | -0.083*** |
| Delegation (SE) | (0.586) | (0.071) | (0.069) | (0.065) | (0.012) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 1222 | 1222 | 1222 | 1222 | 1222 |

*Notes:* Notes: *p<0.05, **p<0.01, ***p<0.001. Panel A: both treatments; base coefficients are H-H. Panel B: H-AI only. Task-oriented is the fraction of messages labeled as content or process. Interpersonal is the fraction of messages labeled as emotional or social. Delegation is fraction of text work performed by partner. Productivity is the number of submissions by participants. Text, Image, Click are human ratings (7-point scale) with standard errors clustered at the ad level. Output Diversity is cosine distance to treatment centroid (higher is more diverse). Robust standard errors account for heteroskedasticity.

### Table A (p. 46) — Big Five personality trait balance checks

Cells found on the page: 25/25 (table_cells).

| Trait | All | Human-AI | Human-Human | t-statistic (SE) | p-value |
|---|---|---|---|---|---|
| Openness | 0.71±0.20 | 0.71±0.21 | 0.72±0.19 | -0.869 (0.009) | 0.385 |
| Conscientiousness | 0.79±0.18 | 0.78±0.18 | 0.79±0.17 | -1.039 (0.008) | 0.299 |
| Extraversion | 0.56±0.21 | 0.55±0.21 | 0.56±0.21 | -0.949 (0.009) | 0.343 |
| Agreeableness | 0.70±0.22 | 0.70±0.21 | 0.69±0.23 | 0.473 (0.010) | 0.636 |
| Neuroticism | 0.48±0.23 | 0.49±0.24 | 0.47±0.22 | 1.589 (0.010) | 0.112 |

*Notes:* Notes: *p<0.05, **p<0.01, ***p<0.001. Personality traits are normalized from a 7-point Likert scale.

### Table B (p. 47) — Productivity of human-AI and human-human teams.

Cells found on the page: 15/15 (table_cells).

|  | Team | Individual |
|---|---|---|
| Intercept | 7.623*** | 3.850*** | 4.601*** |
| Intercept (SE) | (0.277) | (0.129) | (0.346) |
| Human-AI | -1.847*** | 1.925*** | 1.954*** |
| Human-AI (SE) | (0.315) | (0.197) | (0.197) |
| Demographics | No | No | Yes |
| Observations | 1751 | 2234 | 2234 |

*Notes:* Notes: *p<0.05, **p<0.01, ***p<0.001. Robust standard errors account for heteroskedasticity.

### Table C (p. 47) — Collaborating with AI reduces copy edits but increases image edits and AI image generations at the individual level.

Cells found on the page: 15/15 (table_cells).

|  | Copy Edits | Image Edits | AI Images |
|---|---|---|---|
| Intercept | 1676.458*** | 28.397*** | 6.067*** |
| Intercept (SE) | (57.646) | (1.559) | (0.390) |
| Human-AI | -1032.406*** | 6.592*** | 0.328 |
| Human-AI (SE) | (33.588) | (0.931) | (0.219) |
| Demographics | Yes | Yes | Yes |
| Observations | 2234 | 2234 | 2234 |

*Notes:* Notes: *p<0.05, **p<0.01, ***p<0.001. Robust standard errors account for heteroskedasticity.

### Table D (p. 48) — Collaborating with AI increases content-, process-, and feedback-related messages while decreasing social and emotional messages.

Cells found on the page: 25/25 (table_cells).

|  | Content | Process | Emotional | Social | Feedback |
|---|---|---|---|---|---|
| Intercept | 0.179*** | 0.187*** | 0.195*** | 0.391*** | 0.048*** |
| Intercept (SE) | (0.012) | (0.010) | (0.010) | (0.013) | (0.005) |
| Human-AI | 0.048*** | 0.040*** | -0.044*** | -0.067*** | 0.022*** |
| Human-AI (SE) | (0.006) | (0.006) | (0.005) | (0.007) | (0.003) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2228 | 2228 | 2228 | 2228 | 2228 |

*Notes:* Notes: *p<0.05, **p<0.01, ***p<0.001. Robust standard errors account for heteroskedasticity.

### Table E (p. 49) — Individuals in Human-AI teams submit ads with more copy completed.

Cells found on the page: 15/15 (table_cells).

|  | Headline | Primary Text | Description |
|---|---|---|---|
| Intercept | 0.808*** | 0.769*** | 0.719*** |
| Intercept (SE) | (0.025) | (0.026) | (0.027) |
| Human-AI | 0.150*** | 0.169*** | 0.161*** |
| Human-AI (SE) | (0.014) | (0.014) | (0.015) |
| Demographics | Yes | Yes | Yes |
| Observations | 2234 | 2234 | 2234 |

*Notes:* Notes: *p<0.05, **p<0.01, ***p<0.001. Robust standard errors account for heteroskedasticity.

### Table G (p. 51) — Human ratings of ads with full covariates.

Cells found on the page: 60/60 (table_cells).

|  | Text | Text | Image | Image | Click | Click |
|---|---|---|---|---|---|---|
| Intercept | 5.011*** | 5.045*** | 4.666*** | 4.413*** | 3.698*** | 3.539*** |
| Intercept (SE) | (0.038) | (0.048) | (0.034) | (0.045) | (0.035) | (0.044) |
| Human-AI | 0.327*** | 0.432*** | -0.133*** | -0.165*** | -0.013 | 0.027 |
| Human-AI (SE) | (0.024) | (0.052) | (0.021) | (0.044) | (0.021) | (0.044) |
| # Submissions |  | -0.028*** |  | -0.012*** |  | -0.018*** |
| # Submissions (SE) |  | (0.002) |  | (0.001) |  | (0.001) |
| # AI Images Generated |  | 0.008*** |  | 0.029*** |  | 0.023*** |
| # AI Images Generated (SE) |  | (0.002) |  | (0.002) |  | (0.002) |
| # Human Messages |  | 0.004*** |  | 0.002*** |  | 0.002*** |
| # Human Messages (SE) |  | (0.000) |  | (0.000) |  | (0.000) |
| # Human Copy Edits |  | 0.140*** |  | 0.042** |  | 0.080*** |
| # Human Copy Edits (SE) |  | (0.017) |  | (0.014) |  | (0.015) |
| # Human Copy Edits×(H-AI) |  | -0.032 |  | -0.001 |  | -0.019 |
| # Human Copy Edits×(H-AI) (SE) |  | (0.027) |  | (0.027) |  | (0.026) |
| # Human Image Edits |  | -2.165* |  | -1.054 |  | -0.664 |
| # Human Image Edits (SE) |  | (0.893) |  | (0.704) |  | (0.722) |
| # Human Image Edits×(H-AI) |  | 2.255* |  | 2.072* |  | 1.832* |
| # Human Image Edits×(H-AI) (SE) |  | (1.004) |  | (0.822) |  | (0.827) |
| Demographics | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 45803 | 45803 | 45803 | 45803 | 45803 | 45803 |

*Notes:* Notes: *p<0.05, **p<0.01, ***p<0.001. Standard errors are clustered at the ad level. Copy and image edits are per thousand.

### Table H (p. 52) — AI ratings of ads with full covariates.

Cells found on the page: 60/60 (table_cells).

|  | Text | Text | Image | Image | Click | Click |
|---|---|---|---|---|---|---|
| Intercept | 5.463*** | 5.396*** | 6.494*** | 6.369*** | 5.281*** | 5.253*** |
| Intercept (SE) | (0.026) | (0.038) | (0.026) | (0.034) | (0.022) | (0.032) |
| Human-AI | 0.128*** | 0.120*** | -0.011 | -0.114*** | 0.071*** | 0.040 |
| Human-AI (SE) | (0.015) | (0.031) | (0.015) | (0.030) | (0.013) | (0.027) |
| # Submissions |  | -0.013*** |  | -0.010*** |  | -0.008*** |
| # Submissions (SE) |  | (0.001) |  | (0.001) |  | (0.001) |
| # AI Images Generated |  | 0.024*** |  | 0.029*** |  | 0.020*** |
| # AI Images Generated (SE) |  | (0.001) |  | (0.001) |  | (0.001) |
| # Human Messages |  | 0.003*** |  | 0.002*** |  | 0.001*** |
| # Human Messages (SE) |  | (0.000) |  | (0.000) |  | (0.000) |
| # Human Copy Edits |  | -0.004 |  | -0.005 |  | -0.025* |
| # Human Copy Edits (SE) |  | (0.011) |  | (0.010) |  | (0.010) |
| # Human Copy Edits×(H-AI) |  | -0.038* |  | 0.004 |  | -0.061*** |
| # Human Copy Edits×(H-AI) (SE) |  | (0.018) |  | (0.018) |  | (0.016) |
| # Human Image Edits |  | -1.460** |  | -1.909*** |  | -1.259** |
| # Human Image Edits (SE) |  | (0.527) |  | (0.446) |  | (0.425) |
| # Human Image Edits×(H-AI) |  | 0.342 |  | 2.381*** |  | 0.999* |
| # Human Image Edits×(H-AI) (SE) |  | (0.581) |  | (0.507) |  | (0.477) |
| Demographics | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 11024 | 11024 | 11024 | 11024 | 11024 | 11024 |

*Notes:* Notes: *p<0.05, **p<0.01, ***p<0.001. Standard errors are clustered at the ad level. Copy and image edits are per thousand.

### Table I (p. 53) — Effects on view-through rate (VTR) and view-through duration (VTD) from the field study.

Cells found on the page: 60/60 (table_cells).

|  | VTR | VTR | VTR | VTD (log-sec) | VTD (log-sec) | VTD (log-sec) |
|---|---|---|---|---|---|---|
| Intercept | 0.000 | -0.000 | -0.000 | 0.518*** | 0.000 | 0.000 |
| Intercept (SE) | (0.006) | (0.012) | (0.012) | (0.053) | (0.119) | (0.121) |
| Human-AI | 0.001 | -0.000 |  | 0.012 | 0.002 |  |
| Human-AI (SE) | (0.004) | (0.004) |  | (0.037) | (0.038) |  |
| Click | -0.000 | -0.000 |  | -0.008 | -0.008 |  |
| Click (SE) | (0.003) | (0.003) |  | (0.027) | (0.027) |  |
| Image | -0.003 | -0.003 |  | -0.002 | -0.002 |  |
| Image (SE) | (0.002) | (0.002) |  | (0.023) | (0.023) |  |
| Text | 0.002 | 0.002 |  | 0.037† | 0.037† |  |
| Text (SE) | (0.002) | (0.002) |  | (0.019) | (0.019) |  |
| Spend | 0.001*** | 0.001*** | 0.001*** | -0.001 | 0.004* | 0.004* |
| Spend (SE) | (0.000) | (0.000) | (0.000) | (0.002) | (0.002) | (0.002) |
| Campaign RE | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 4997 | 4997 | 4997 | 4997 | 4997 | 4997 |

*Notes:* Notes: †p<0.1, *p<0.05, **p<0.01, ***p<0.001. Campaign RE represents campaign random effects.

### Figure 1 (p. 13) — The Pairit platform. On the left is the task panel, and on the right is the chat panel. In the human-human condition, chat messages and edits on the task panel (including text edits, image selections, and AI image generations) are synchronized in real-time. In the human-AI condition, the participant chats with an AI agent with full context of the user interface (UI; see Section 3.2), and the AI can edit text, select images, and generate AI images.

Screenshot of the experimental platform user interface.

### Figure 2 (p. 14) — Overview of methods. (A) Participants are randomized into collaborating with another participant or an AI agent. (B) Participants collaborate with another participant or an AI agent to produce ads in a real-time collaborative workspace.

Diagram illustrating the study design and experimental conditions.

### Figure F (p. 50) — The user interface for the ad quality survey.

Screenshot showing how participants evaluated the advertisements.

### Numbers stated in the text

- p. 2 ✓ “For example, large language models (LLMs) decreased the average time taken for mid-level professional writing tasks by 40% and increased output quality by 18% (Noy and Zhang, 2023).” — LLM productivity gains (prior work)
- p. 2 ✓ “For job seekers, AI assistance with resumes increased job hiring by an average of 8% (Wiles et al., 2023), and for customer support workers, AI assistance increased productivity by an average of 14% (Brynjolfsson et al., 2023).” — AI assistance gains in hiring and support (prior work)
- p. 2 ✓ “In a study reviewing over 106 papers, Vaccaro et al. (2024) showed that human-AI groups outperformed humans alone in 85% of the studies.” — Performance of human-AI groups in literature
- p. 4 ✓ “A total of 2,234 participants, representative of the U.S. population, were recruited through Prolific and randomly assigned to human-human or human-AI teams using the Pairit platform.” — Sample size and recruitment
- p. 4 ✓ “This process was fully recorded, resulting in a dataset including 11,024 ads, 182,607 messages, 1,889,559 text edits, 62,119 image edits, and 10,074 AI-generated images, offering an unprecedented level of detail with which to understand work processes, communication, productivity and output quality.” — Dataset size and composition
- p. 4 ✓ “We found evidence of all three effects in our agentic setting: human-AI teams produced 50% more ads per worker, higher-quality text, and more homogeneous outputs, while human-human teams produced higher-quality images.” — Human-AI team productivity and output quality effects
- p. 5 ✓ “In mining the rich collaboration data produced by Pairit, we found individuals in human-AI teams sent 62% more messages than those in human-human teams.” — Communication volume in human-AI teams
- p. 5 ✓ “Furthermore, human-AI teams sent 25% more content- and process-oriented messages, especially messages containing suggestions, instructions, prioritization, and planning.” — Task-oriented messaging increase
- p. 5 ✓ “Conversely, human-human teams sent 18% more social and emotional messages, including messages that expressed rapport building, self-assessment, and concern.” — Interpersonal messaging in human teams
- p. 5 ✓ “We also tracked work process changes: human-AI teams made 62% fewer direct edits to the copy and delegated 17% more work to their AI partners.” — Work process and delegation changes
- p. 15 ✓ “We pre-registered a sample of 2,500 participants from Prolific (www.prolific.com) based in the US, with representative stratification across gender and ethnicity.” — Pre-registered sample size
- p. 15 ✓ “Of the 2,500 participants who entered, 23 did not enter the matching queue (see Section 3.3 for details) and were removed from the study.” — Participants removed before queue
- p. 15 ✓ “A further 167 participants quit the study or were timed out before they were matched to a partner.” — Participants dropping out before matching
- p. 15 ✓ “In 83 human-human sessions (14% of HH teams), the matched partner did not complete the task due to dropout or timeout.” — Human-human session dropouts
- p. 15 ✓ “Because these sessions do not represent collaborative work and submissions required confirmation by both participants, we exclude them from all analyses, yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” — Final sample size breakdown
- p. 15 ✓ “The study was conducted from October 15 to 18, 2024, and took a median of 46.32 minutes to complete.” — Study duration and median completion time
- p. 16 ✓ “In total, the dataset includes 2,234 participants, 1,751 teams, 11,024 display ad submissions, 182,607 messages, 62,119 edits on images, 1,889,559 edits on ad copy, and 10,074 AI-generated images.” — Final dataset summary
- p. 17 ✓ “To obtain human ratings of ad quality, we recruited a separate sample of 1,995 participants from Prolific based in the US, with representative stratification across gender, age, and ethnicity.” — Evaluator sample size
- p. 17 ✓ “Of these participants, 5 dropped out before submitting their surveys, resulting in a dropout rate of 0.42%.” — Survey dropout rate
- p. 17 ✓ “This evaluation was conducted from November 7 to 9, 2024, and took a median of 16.47 minutes to complete.” — Evaluation completion time
- p. 17 ✓ “To obtain ratings for all ads while avoiding survey fatigue, we created a random sample, with random order, of 40 ads per participant.” — Ads sampled per participant
- p. 17 ✓ “To ensure that each ad received at least 3 ratings, we produced a set of 1,300 samples.” — Sample sets produced
- p. 18 ✓ “We obtained a sample of 2,000 ads from a total of 11,138 ads, sampling between one and two ads from each of the 1,751 teams.” — Sample sizes for field evaluation
- p. 19 ✓ “removed 8 ads that potentially violated moderation policies (due to the inclusion ofe.g.violence, sexual, or drug content” — Ads removed for policy violations
- p. 19 ✓ “Consistent with other analyses, field analyses exclude 37 ads from human-human sessions where one partner did not complete the collaboration.” — Ads excluded due to incomplete collaboration
- p. 19 ✓ “To prevent overlapping audience targeting, we assigned five unique ads to each of 400 campaigns, structuring them as 5-ad split tests within individual campaigns (noting the platform’s limit of five split tests per campaign).” — Campaign and ad grouping for field experiment
- p. 19 ✓ “To further ensure no overlap across campaigns, we allocated a random set of 133 ZIP codes to each campaign, selecting ZIP codes with populations between 10,000 and 100,000.” — Geographic targeting for campaigns
- p. 19 ✓ “We tested the robustness of this allocation across ZIP codes by conducting one-way ANOVA on population and income, yielding non-significant results: F(399,53199) = 0.954, p=0.734 for population, and F(399,53199) = 0.973, p=0.636 for income.” — Robustness checks for ZIP code allocation
- p. 19 ✓ “Due to platform limits in running separate ad campaigns, we ran 50 ad campaigns for two days at a time.” — Ad campaign pacing
- p. 21 ✓ “This analysis is restricted to users who submitted at least one ad with text content (N=2,034 of 2,234 participants).” — Sample size for output diversity analysis
- p. 23 ✓ “Using cosine distance to treatment centroids as a measure of output diversity (Table 2), human-AI teams produce outputs that are closer to their condition centroid than human-human teams (β=−0.094, p<0.001), indicating a homogenization of teams outputs (Chen and Chan, 2024; Padmakumar and He, 2024).” — Effect on output diversity
- p. 24 ✓ “Our ad campaigns generated 4,932,373 impressions and 7,546 clicks over 20 days.” — Campaign impressions and clicks
- p. 24 ✓ “Ads with stronger image quality significantly reduced CPC by $0.29 or 2.5%.” — Effect of image quality on CPC
- p. 24 ✓ “Text quality increased CTR by a small but statistically significant 0.007%.” — Effect of text quality on CTR
- p. 25 ✓ “one point higher text quality ratings were associated with approximately 4% longer view-through duration” — Effect of text quality on view-through duration
- p. 26 ✓ “Participants in human-AI teams sent 62% more messages than those in human-human teams, with consistent results when demographic covariates were included (Table 4).” — Communication volume effect
- p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages, while human-human teams sent 18% more interpersonal messages (Table 4).” — Effect on message types
- p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” — Effect on manual copy editing
- p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams (β=0.084, p<0.001), a 17% increase.” — Delegation to AI partners
- p. 28 ✓ “First, participants in the human-AI treatment group were highly accurate in identifying their partner as AI (94.5%), while human-human group participants were relatively less accurate (57.6%).” — Partner identification accuracy
- p. 28 ✓ “Participants who correctly identified their partner as an AI agent sent more messages (β3 =11.453, p<0.001), with a higher proportion of task-oriented messages (β3 =0.061, p<0.001) and a lower proportion of interpersonal messages (β3 =−0.059, p<0.01).” — Effects of correct partner identification on messaging
- p. 28 ✓ “They also delegated more (β3 =0.056, p<0.05) and, despite making far fewer direct copy edits overall in human-AI teams (β1 =−1155, p<0.001), made slightly more edits than participants who did not correctly identify their partner (β3 =150.6, p<0.05), suggesting that recognition may prompt greater oversight of AI-generated content.” — Effects of recognition on delegation and editing
- p. 28 ✓ “In human-human teams, task-oriented communication is negatively associated with productivity (β=−4.19, p<0.001), text quality (β=−0.416, p<0.05), and image quality (β=−0.267, p<0.05).” — Task-oriented communication effects in human-human teams
- p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity (β=4.69, p<0.001) and ad quality when working with AI (β=0.746, p<0.001 for text; β=0.506, p<0.01 for image; β=0.584, p<0.001 for click).” — Task-oriented communication effects in human-AI teams
- p. 28 ✓ “In contrast, while interpersonal communication is positively associated with productivity in human-human teams (β=4.25, p<0.001), it is negatively associated with productivity (β=−4.80, p<0.001) and ad quality in human-AI teams (β=−0.685, p<0.001 for text; β=−0.581, p<0.001 for image; β=−0.599, p<0.001 for click).” — Interpersonal communication effects across team types
- p. 29 ✓ “Delegation also reduces output diversity (β=−0.083, p<0.001), explaining the diversity collapse observed in human-AI teams.” — Effect of delegation on output diversity
- p. 29 ✓ “Notably, delegation is associated with lower productivity (β=−1.38, p<0.05), perhaps because excessive delegators are less engaged overall.” — Effect of delegation on productivity
- p. 32 ✓ “The asymmetry in recognition accuracy (94.5% in human-AI teams versus 57.6% in human-human teams) suggests that AI communication patterns are distinctive and detectable, which may itself shape how humans calibrate their collaborative strategies.” — Difference in recognition accuracy between team types
- p. 34 ✓ “Although human-AI teams produce fewer total submissions than human-human teams, the 50% increase in individual productivity suggests that AI can serve as a partial substitute for additional personnel in certain contexts.” — Individual productivity increase context
- p. 34 ✓ “In our experiment, this capability allowed us to analyze 182,607 messages, 1,889,559 text edits, 62,119 image edits, and 10,074 AI-generated images, revealing nuanced patterns such as how AI-driven suggestions shifted human effort from direct text editing to instructional messaging.” — Analysis metrics dataset size
- p. 38 ✓ “First, human-AI teams achieved 50% higher productivity per worker, suggesting that AI agents can substitute for human collaborators.” — Summary of productivity increase

## c. The estimates mapped to the estimands

### E1 — In Ad creation task, Human-AI versus Human-Human on individual productivity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 2, col Productivity, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2234 | 1.954*** | 1.954 | regression_coefficient | ads | 0.197 |  |  | <0.001 |  |  | p. 22 ✓ “\| Human-AI \| 1.954*** \| 0.327*** \| -0.133*** \| -0.013 \| -0.094*** \|” | p. 34 ✓ “the 50% increase in individual productivity suggests that AI can serve as a partial substitute” |
| E1_2 | robustness | Table B, col Individual, row Human-AI | Linear regression without demographic controls |  |  |  |  |  |  | 2234 | 1.925*** | 1.925 | regression_coefficient | ads | 0.197 |  |  | <0.001 |  |  | p. 47 ✓ “\| Human-AI \| -1.847*** \| 1.925*** \| 1.954*** \|” |  |

*Why E1_1 is the main estimate:* Main text table that carries the paper's preferred controls.

### E2 — In Ad creation task, Human-AI versus Human-Human on team productivity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table B, col Team, row Human-AI | Linear regression without demographic controls |  |  |  |  |  |  | 1751 | -1.847*** | -1.847 | regression_coefficient | ads | 0.315 |  |  | <0.001 |  |  | p. 47 ✓ “\| Human-AI \| -1.847*** \| 1.925*** \| 1.954*** \|” | p. 34 ✓ “Although human-AI teams produce fewer total submissions than human-human teams” |

*Why E2_1 is the main estimate:* Only estimate provided for team productivity.

### E3 — In Ad creation task, Human-AI versus Human-Human on human rating of text quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 2, col Text, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 45803 | 0.327*** | 0.327 | regression_coefficient | points | 0.024 |  |  | <0.001 |  | ad | p. 22 ✓ “\| Human-AI \| 1.954*** \| 0.327*** \| -0.133*** \| -0.013 \| -0.094*** \|” | p. 23 ✓ “collaborating with LLM-based agents improves text quality” |
| E3_2 | robustness | Table G, col Text (2), row Human-AI | Linear regression with full covariates including work process controls |  |  |  |  |  |  | 45803 | 0.432*** | 0.432 | regression_coefficient | points | 0.052 |  |  | <0.001 |  | ad | p. 51 ✓ “\| Human-AI \| 0.327*** \| 0.432*** \| -0.133*** \| -0.165*** \| -0.013 \| 0.027 \|” |  |

*Why E3_1 is the main estimate:* Main text table that carries the paper's preferred controls.

### E4 — In Ad creation task, Human-AI versus Human-Human on human rating of image quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 2, col Image, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 45803 | -0.133*** | -0.133 | regression_coefficient | points | 0.021 |  |  | <0.001 |  | ad | p. 22 ✓ “\| Human-AI \| 1.954*** \| 0.327*** \| -0.133*** \| -0.013 \| -0.094*** \|” | p. 23 ✓ “lowers image quality (i.e., a jagged frontier)” |
| E4_2 | robustness | Table G, col Image (2), row Human-AI | Linear regression with full covariates including work process controls |  |  |  |  |  |  | 45803 | -0.165*** | -0.165 | regression_coefficient | points | 0.044 |  |  | <0.001 |  | ad | p. 51 ✓ “\| Human-AI \| 0.327*** \| 0.432*** \| -0.133*** \| -0.165*** \| -0.013 \| 0.027 \|” |  |

*Why E4_1 is the main estimate:* Main text table that carries the paper's preferred controls.

### E5 — In Ad creation task, Human-AI versus Human-Human on human rating of click likelihood, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 2, col Click, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 45803 | -0.013 | -0.013 | regression_coefficient | points | 0.021 |  |  |  |  | ad | p. 22 ✓ “\| Human-AI \| 1.954*** \| 0.327*** \| -0.133*** \| -0.013 \| -0.094*** \|” | p. 23 ✓ “estimated likelihood of clicking on the ad was indistinguishable between the two groups” |
| E5_2 | robustness | Table G, col Click (2), row Human-AI | Linear regression with full covariates including work process controls |  |  |  |  |  |  | 45803 | 0.027 | 0.027 | regression_coefficient | points | 0.044 |  |  |  |  | ad | p. 51 ✓ “\| Human-AI \| 0.327*** \| 0.432*** \| -0.133*** \| -0.165*** \| -0.013 \| 0.027 \|” |  |

*Why E5_1 is the main estimate:* Main text table that carries the paper's preferred controls.

### E6 — In Ad creation task, Human-AI versus Human-Human on output diversity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 2, col Output Diversity, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2034 | -0.094*** | -0.094 | regression_coefficient | cosine distance | 0.006 |  |  | <0.001 |  |  | p. 22 ✓ “\| Human-AI \| 1.954*** \| 0.327*** \| -0.133*** \| -0.013 \| -0.094*** \|” | p. 23 ✓ “produce outputs that are closer to their condition centroid than human-human teams (β=−0.094, p<0.001)” |

*Why E6_1 is the main estimate:* Main text table that carries the paper's preferred controls.

### E7 — In Ad creation task, Human-AI versus Human-Human on cost-per-click, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 3, col CPC ($), row Human-AI | Mixed effects model with campaign random effects and spend control |  |  |  |  |  |  | 1822 | 0.122 | 0.122 | regression_coefficient | dollars | 0.213 |  |  |  |  |  | p. 25 ✓ “\| Human-AI \| 0.122 \| -0.000 \| 0.002 \|” | p. 24 ✓ “For CPC, measured in dollars, our analysis reveals no significant effect of collaboration type.” |

*Why E7_1 is the main estimate:* Main text table that carries the paper's preferred controls.

### E8 — In Ad creation task, Human-AI versus Human-Human on click-through rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 3, col CTR (%), row Human-AI | Mixed effects model with campaign random effects and spend control |  |  |  |  |  |  | 1962 | -0.000 | 0.0 | regression_coefficient | percent | 0.004 |  |  |  |  |  | p. 25 ✓ “\| Human-AI \| 0.122 \| -0.000 \| 0.002 \|” | p. 24 ✓ “For CTR, expressed as a percentage, there was no direct human-AI effect.” |

*Why E8_1 is the main estimate:* Main text table that carries the paper's preferred controls.

### E9 — In Ad creation task, Human-AI versus Human-Human on view-through duration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 3, col VTD (log-sec), row Human-AI | Mixed effects model with campaign random effects and spend control |  |  |  |  |  |  | 4997 | 0.002 | 0.002 | regression_coefficient | log-seconds | 0.038 |  |  |  |  |  | p. 25 ✓ “\| Human-AI \| 0.122 \| -0.000 \| 0.002 \|” | p. 24 ✓ “Our analysis of VTD followed a similar pattern... While there was no direct human-AI effect” |
| E9_2 | robustness | Table I, col VTD (log-sec), row Human-AI | Mixed effects model with campaign random effects without quality controls |  |  |  |  |  |  | 4997 | 0.012 | 0.012 | regression_coefficient | log-seconds | 0.037 |  |  |  |  |  | p. 53 ✓ “\| Human-AI \| 0.001 \| -0.000 \| \| 0.012 \| 0.002 \| \|” |  |

*Why E9_1 is the main estimate:* Main text table that carries the paper's preferred controls.

### E10 — In Ad creation task, Human-AI versus Human-Human on view-through rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table I, col VTR, row Human-AI | Mixed effects model with campaign random effects and spend control without quality controls |  |  |  |  |  |  | 4997 | 0.001 | 0.001 | regression_coefficient | fraction | 0.004 |  |  |  |  |  | p. 53 ✓ “\| Human-AI \| 0.001 \| -0.000 \| \| 0.012 \| 0.002 \| \|” | p. 25 ✓ “Our analysis of VTR showed no significant effects for collaboration type or quality.” |
| E10_2 | robustness | Table I, col VTR, row Human-AI | Mixed effects model with campaign random effects and spend control with quality controls |  |  |  |  |  |  | 4997 | -0.000 | 0.0 | regression_coefficient | fraction | 0.004 |  |  |  |  |  | p. 53 ✓ “\| Human-AI \| 0.001 \| -0.000 \| \| 0.012 \| 0.002 \| \|” |  |

*Why E10_1 is the main estimate:* Primary estimate of view-through rate provided in appendix.

### E11 — In Ad creation task, Human-AI versus Human-Human on communication volume, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 4, col Count, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2234 | 12.580*** | 12.58 | regression_coefficient | messages | 0.843 |  |  | <0.001 |  |  | p. 26 ✓ “\| Human-AI \| 12.580*** \| 0.090*** \| -0.107*** \| -1032.406*** \| 0.083*** \|” | p. 26 ✓ “Participants in human-AI teams sent 62% more messages than those in human-human teams, with consistent results when demographic covariates were included (Table 4).” |

*Why E11_1 is the main estimate:* Main text table that carries the paper's preferred controls.

### E12 — In Ad creation task, Human-AI versus Human-Human on task-oriented communication, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 4, col Task-Oriented, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2234 | 0.090*** | 0.09 | regression_coefficient | fraction | 0.008 |  |  | <0.001 |  |  | p. 26 ✓ “\| Human-AI \| 12.580*** \| 0.090*** \| -0.107*** \| -1032.406*** \| 0.083*** \|” | p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages” |

*Why E12_1 is the main estimate:* Main text table that carries the paper's preferred controls.

### E13 — In Ad creation task, Human-AI versus Human-Human on interpersonal communication, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 4, col Interpersonal, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2234 | -0.107*** | -0.107 | regression_coefficient | fraction | 0.008 |  |  | <0.001 |  |  | p. 26 ✓ “\| Human-AI \| 12.580*** \| 0.090*** \| -0.107*** \| -1032.406*** \| 0.083*** \|” | p. 26 ✓ “while human-human teams sent 18% more interpersonal messages (Table 4).” |

*Why E13_1 is the main estimate:* Main text table that carries the paper's preferred controls.

### E14 — In Ad creation task, Human-AI versus Human-Human on copy edits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 4, col Copy Edits, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2234 | -1032.406*** | -1032.406 | regression_coefficient | count | 33.588 |  |  | <0.001 |  |  | p. 26 ✓ “\| Human-AI \| 12.580*** \| 0.090*** \| -0.107*** \| -1032.406*** \| 0.083*** \|” | p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” |

*Why E14_1 is the main estimate:* Main text table that carries the paper's preferred controls.

### E15 — In Ad creation task, Human-AI versus Human-Human on delegation, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 4, col Delegation, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2233 | 0.083*** | 0.083 | regression_coefficient | fraction | 0.01 |  |  | <0.001 |  |  | p. 26 ✓ “\| Human-AI \| 12.580*** \| 0.090*** \| -0.107*** \| -1032.406*** \| 0.083*** \|” | p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams (β=0.084, p<0.001)” |

*Why E15_1 is the main estimate:* Main text table that carries the paper's preferred controls.

### E16 — In Ad creation task, Human-AI versus Human-Human on image edits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table C, col Image Edits, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2234 | 6.592*** | 6.592 | regression_coefficient | count | 0.931 |  |  | <0.001 |  |  | p. 47 ✓ “\| Human-AI \| -1032.406*** \| 6.592*** \| 0.328 \|” |  |

*Why E16_1 is the main estimate:* Primary estimate provided in appendix table.

### E17 — In Ad creation task, Human-AI versus Human-Human on AI image generations, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table C, col AI Images, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2234 | 0.328 | 0.328 | regression_coefficient | count | 0.219 |  |  |  |  |  | p. 47 ✓ “\| Human-AI \| -1032.406*** \| 6.592*** \| 0.328 \|” |  |

*Why E17_1 is the main estimate:* Primary estimate provided in appendix table.

### E18 — In Ad creation task, Human-AI versus Human-Human on content messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table D, col Content, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2228 | 0.048*** | 0.048 | regression_coefficient | fraction | 0.006 |  |  | <0.001 |  |  | p. 48 ✓ “\| Human-AI \| 0.048*** \| 0.040*** \| -0.044*** \| -0.067*** \| 0.022*** \|” |  |

*Why E18_1 is the main estimate:* Primary estimate provided in appendix table.

### E19 — In Ad creation task, Human-AI versus Human-Human on process messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table D, col Process, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2228 | 0.040*** | 0.04 | regression_coefficient | fraction | 0.006 |  |  | <0.001 |  |  | p. 48 ✓ “\| Human-AI \| 0.048*** \| 0.040*** \| -0.044*** \| -0.067*** \| 0.022*** \|” |  |

*Why E19_1 is the main estimate:* Primary estimate provided in appendix table.

### E20 — In Ad creation task, Human-AI versus Human-Human on emotional messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table D, col Emotional, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2228 | -0.044*** | -0.044 | regression_coefficient | fraction | 0.005 |  |  | <0.001 |  |  | p. 48 ✓ “\| Human-AI \| 0.048*** \| 0.040*** \| -0.044*** \| -0.067*** \| 0.022*** \|” |  |

*Why E20_1 is the main estimate:* Primary estimate provided in appendix table.

### E21 — In Ad creation task, Human-AI versus Human-Human on social messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table D, col Social, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2228 | -0.067*** | -0.067 | regression_coefficient | fraction | 0.007 |  |  | <0.001 |  |  | p. 48 ✓ “\| Human-AI \| 0.048*** \| 0.040*** \| -0.044*** \| -0.067*** \| 0.022*** \|” |  |

*Why E21_1 is the main estimate:* Primary estimate provided in appendix table.

### E22 — In Ad creation task, Human-AI versus Human-Human on feedback messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table D, col Feedback, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2228 | 0.022*** | 0.022 | regression_coefficient | fraction | 0.003 |  |  | <0.001 |  |  | p. 48 ✓ “\| Human-AI \| 0.048*** \| 0.040*** \| -0.044*** \| -0.067*** \| 0.022*** \|” |  |

*Why E22_1 is the main estimate:* Primary estimate provided in appendix table.

### E23 — In Ad creation task, Human-AI versus Human-Human on headline completion, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table E, col Headline, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2234 | 0.150*** | 0.15 | regression_coefficient | fraction | 0.014 |  |  | <0.001 |  |  | p. 49 ✓ “\| Human-AI \| 0.150*** \| 0.169*** \| 0.161*** \|” |  |

*Why E23_1 is the main estimate:* Primary estimate provided in appendix table.

### E24 — In Ad creation task, Human-AI versus Human-Human on primary text completion, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table E, col Primary Text, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2234 | 0.169*** | 0.169 | regression_coefficient | fraction | 0.014 |  |  | <0.001 |  |  | p. 49 ✓ “\| Human-AI \| 0.150*** \| 0.169*** \| 0.161*** \|” |  |

*Why E24_1 is the main estimate:* Primary estimate provided in appendix table.

### E25 — In Ad creation task, Human-AI versus Human-Human on description completion, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table E, col Description, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 2234 | 0.161*** | 0.161 | regression_coefficient | fraction | 0.015 |  |  | <0.001 |  |  | p. 49 ✓ “\| Human-AI \| 0.150*** \| 0.169*** \| 0.161*** \|” |  |

*Why E25_1 is the main estimate:* Primary estimate provided in appendix table.

### E26 — In Ad creation task, Human-AI versus Human-Human on AI rating of text quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table H, col Text, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 11024 | 0.128*** | 0.128 | regression_coefficient | points | 0.015 |  |  | <0.001 |  | ad | p. 52 ✓ “\| Human-AI \| 0.128*** \| 0.120*** \| -0.011 \| -0.114*** \| 0.071*** \| 0.040 \|” |  |
| E26_2 | robustness | Table H, col Text (2), row Human-AI | Linear regression with full covariates including work process controls |  |  |  |  |  |  | 11024 | 0.120*** | 0.12 | regression_coefficient | points | 0.031 |  |  | <0.001 |  | ad | p. 52 ✓ “\| Human-AI \| 0.128*** \| 0.120*** \| -0.011 \| -0.114*** \| 0.071*** \| 0.040 \|” |  |

*Why E26_1 is the main estimate:* Primary estimate without extended work process controls.

### E27 — In Ad creation task, Human-AI versus Human-Human on AI rating of image quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table H, col Image, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 11024 | -0.011 | -0.011 | regression_coefficient | points | 0.015 |  |  |  |  | ad | p. 52 ✓ “\| Human-AI \| 0.128*** \| 0.120*** \| -0.011 \| -0.114*** \| 0.071*** \| 0.040 \|” |  |
| E27_2 | robustness | Table H, col Image (2), row Human-AI | Linear regression with full covariates including work process controls |  |  |  |  |  |  | 11024 | -0.114*** | -0.114 | regression_coefficient | points | 0.03 |  |  | <0.001 |  | ad | p. 52 ✓ “\| Human-AI \| 0.128*** \| 0.120*** \| -0.011 \| -0.114*** \| 0.071*** \| 0.040 \|” |  |

*Why E27_1 is the main estimate:* Primary estimate without extended work process controls.

### E28 — In Ad creation task, Human-AI versus Human-Human on AI rating of click likelihood, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | Table H, col Click, row Human-AI | Linear regression with demographic controls |  |  |  |  |  |  | 11024 | 0.071*** | 0.071 | regression_coefficient | points | 0.013 |  |  | <0.001 |  | ad | p. 52 ✓ “\| Human-AI \| 0.128*** \| 0.120*** \| -0.011 \| -0.114*** \| 0.071*** \| 0.040 \|” |  |
| E28_2 | robustness | Table H, col Click (2), row Human-AI | Linear regression with full covariates including work process controls |  |  |  |  |  |  | 11024 | 0.040 | 0.04 | regression_coefficient | points | 0.027 |  |  |  |  | ad | p. 52 ✓ “\| Human-AI \| 0.128*** \| 0.120*** \| -0.011 \| -0.114*** \| 0.071*** \| 0.040 \|” |  |

*Why E28_1 is the main estimate:* Primary estimate without extended work process controls.

### E29 — In Ad creation task, Human-AI versus Human-Human on communication volume, by correct recognition of partner type.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table 5, col Count, row Human-AI×Recognition | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2234 | 11.453*** | 11.453 | interaction | messages | 1.676 |  |  | <0.001 |  |  | p. 29 ✓ “Human-AI×11.453 ∗∗∗ 0.061∗∗∗ -0.059∗∗ 150.632∗ 0.056” | p. 28 ✓ “Participants who correctly identified their partner as an AI agent sent more messages (β3 =11.453, p<0.001)” |

*Why E29_1 is the main estimate:* Main table showing the interaction effect.

### E30 — In Ad creation task, Human-AI versus Human-Human on task-oriented communication, by correct recognition of partner type.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table 5, col Task-Oriented, row Human-AI×Recognition | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2228 | 0.061*** | 0.061 | interaction | fraction | 0.018 |  |  | <0.001 |  |  | p. 29 ✓ “Human-AI×11.453 ∗∗∗ 0.061∗∗∗ -0.059∗∗ 150.632∗ 0.056” | p. 28 ✓ “with a higher proportion of task-oriented messages (β3 =0.061, p<0.001)” |

*Why E30_1 is the main estimate:* Main table showing the interaction effect.

### E31 — In Ad creation task, Human-AI versus Human-Human on interpersonal communication, by correct recognition of partner type.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | Table 5, col Interpersonal, row Human-AI×Recognition | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2228 | -0.059** | -0.059 | interaction | fraction | 0.019 |  |  | <0.01 |  |  | p. 29 ✓ “Human-AI×11.453 ∗∗∗ 0.061∗∗∗ -0.059∗∗ 150.632∗ 0.056” | p. 28 ✓ “and a lower proportion of interpersonal messages (β3 =−0.059, p<0.01).” |

*Why E31_1 is the main estimate:* Main table showing the interaction effect.

### E32 — In Ad creation task, Human-AI versus Human-Human on copy edits, by correct recognition of partner type.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | Table 5, col Copy Edits, row Human-AI×Recognition | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2234 | 150.632* | 150.632 | interaction | count | 66.08 |  |  | <0.05 |  |  | p. 29 ✓ “Human-AI×11.453 ∗∗∗ 0.061∗∗∗ -0.059∗∗ 150.632∗ 0.056” | p. 28 ✓ “made slightly more edits than participants who did not correctly identify their partner (β3 =150.6, p<0.05)” |

*Why E32_1 is the main estimate:* Main table showing the interaction effect.

### E33 — In Ad creation task, Human-AI versus Human-Human on delegation, by correct recognition of partner type.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | Table 5, col Delegation, row Human-AI×Recognition | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2233 | 0.056* | 0.056 | interaction | fraction | 0.023 |  |  | <0.05 |  |  | p. 29 ✓ “Human-AI×11.453 ∗∗∗ 0.061∗∗∗ -0.059∗∗ 150.632∗ 0.056” | p. 28 ✓ “They also delegated more (β3 =0.056, p<0.05)” |

*Why E33_1 is the main estimate:* Main table showing the interaction effect.

### E34 — In Ad creation task, Human-AI versus Human-Human on individual productivity, by task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2041 | 4.693*** | 4.693 | interaction | ads | 1.242 |  |  | <0.001 |  |  | p. 30 ✓ “\| Task-Oriented×H-AI \| 4.693*** \| 0.746*** \| 0.506** \| 0.584*** \| -0.035 \|” | p. 28 ✓ “task-oriented communication improves productivity (β=4.69, p<0.001)” |

*Why E34_1 is the main estimate:* Main table showing the interaction effect.

### E35 — In Ad creation task, Human-AI versus Human-Human on human rating of text quality, by task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2041 | 0.746*** | 0.746 | interaction | points | 0.206 |  |  | <0.001 |  | ad | p. 30 ✓ “\| Task-Oriented×H-AI \| 4.693*** \| 0.746*** \| 0.506** \| 0.584*** \| -0.035 \|” | p. 28 ✓ “and ad quality when working with AI (β=0.746, p<0.001 for text” |

*Why E35_1 is the main estimate:* Main table showing the interaction effect.

### E36 — In Ad creation task, Human-AI versus Human-Human on human rating of image quality, by task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2041 | 0.506** | 0.506 | interaction | points | 0.173 |  |  | <0.01 |  | ad | p. 30 ✓ “\| Task-Oriented×H-AI \| 4.693*** \| 0.746*** \| 0.506** \| 0.584*** \| -0.035 \|” | p. 28 ✓ “β=0.506, p<0.01 for image” |

*Why E36_1 is the main estimate:* Main table showing the interaction effect.

### E37 — In Ad creation task, Human-AI versus Human-Human on human rating of click likelihood, by task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2041 | 0.584*** | 0.584 | interaction | points | 0.166 |  |  | <0.001 |  | ad | p. 30 ✓ “\| Task-Oriented×H-AI \| 4.693*** \| 0.746*** \| 0.506** \| 0.584*** \| -0.035 \|” | p. 28 ✓ “β=0.584, p<0.001 for click” |

*Why E37_1 is the main estimate:* Main table showing the interaction effect.

### E38 — In Ad creation task, Human-AI versus Human-Human on output diversity, by task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_1 | main | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2030 | -0.035 | -0.035 | interaction | cosine distance | 0.035 |  |  |  |  |  | p. 30 ✓ “\| Task-Oriented×H-AI \| 4.693*** \| 0.746*** \| 0.506** \| 0.584*** \| -0.035 \|” |  |

*Why E38_1 is the main estimate:* Main table showing the interaction effect.

### E39 — In Ad creation task, Human-AI versus Human-Human on individual productivity, by interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_1 | main | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2041 | -4.799*** | -4.799 | interaction | ads | 1.141 |  |  | <0.001 |  |  | p. 30 ✓ “\| Interpersonal×H-AI \| -4.799*** \| -0.685*** \| -0.581*** \| -0.599*** \| 0.030 \|” | p. 28 ✓ “it is negatively associated with productivity (β=−4.80, p<0.001)” |

*Why E39_1 is the main estimate:* Main table showing the interaction effect.

### E40 — In Ad creation task, Human-AI versus Human-Human on human rating of text quality, by interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_1 | main | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2041 | -0.685*** | -0.685 | interaction | points | 0.195 |  |  | <0.001 |  | ad | p. 30 ✓ “\| Interpersonal×H-AI \| -4.799*** \| -0.685*** \| -0.581*** \| -0.599*** \| 0.030 \|” | p. 28 ✓ “ad quality in human-AI teams (β=−0.685, p<0.001 for text” |

*Why E40_1 is the main estimate:* Main table showing the interaction effect.

### E41 — In Ad creation task, Human-AI versus Human-Human on human rating of image quality, by interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_1 | main | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2041 | -0.581*** | -0.581 | interaction | points | 0.168 |  |  | <0.001 |  | ad | p. 30 ✓ “\| Interpersonal×H-AI \| -4.799*** \| -0.685*** \| -0.581*** \| -0.599*** \| 0.030 \|” | p. 28 ✓ “β=−0.581, p<0.001 for image” |

*Why E41_1 is the main estimate:* Main table showing the interaction effect.

### E42 — In Ad creation task, Human-AI versus Human-Human on human rating of click likelihood, by interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2041 | -0.599*** | -0.599 | interaction | points | 0.161 |  |  | <0.001 |  | ad | p. 30 ✓ “\| Interpersonal×H-AI \| -4.799*** \| -0.685*** \| -0.581*** \| -0.599*** \| 0.030 \|” | p. 28 ✓ “β=−0.599, p<0.001 for click” |

*Why E42_1 is the main estimate:* Main table showing the interaction effect.

### E43 — In Ad creation task, Human-AI versus Human-Human on output diversity, by interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_1 | main | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI | Linear regression with interaction term and demographic controls |  |  |  |  |  |  | 2030 | 0.030 | 0.03 | interaction | cosine distance | 0.034 |  |  |  |  |  | p. 30 ✓ “\| Interpersonal×H-AI \| -4.799*** \| -0.685*** \| -0.581*** \| -0.599*** \| 0.030 \|” |  |

*Why E43_1 is the main estimate:* Main table showing the interaction effect.

### E44 — In Ad creation task, Human-AI versus Human-Human on human rating of text quality, by number of human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_1 | main | Table G, col Text, row # Human Copy Edits×(H-AI) | Linear regression with interaction term and full covariates |  |  |  |  |  |  | 45803 | -0.032 | -0.032 | interaction | points | 0.027 |  |  |  |  | ad | p. 51 ✓ “\| # Human Copy Edits×(H-AI) \| \| -0.032 \| \| -0.001 \| \| -0.019 \|” |  |

*Why E44_1 is the main estimate:* Primary estimate provided in appendix table.

### E45 — In Ad creation task, Human-AI versus Human-Human on human rating of image quality, by number of human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_1 | main | Table G, col Image, row # Human Copy Edits×(H-AI) | Linear regression with interaction term and full covariates |  |  |  |  |  |  | 45803 | -0.001 | -0.001 | interaction | points | 0.027 |  |  |  |  | ad | p. 51 ✓ “\| # Human Copy Edits×(H-AI) \| \| -0.032 \| \| -0.001 \| \| -0.019 \|” |  |

*Why E45_1 is the main estimate:* Primary estimate provided in appendix table.

### E46 — In Ad creation task, Human-AI versus Human-Human on human rating of click likelihood, by number of human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_1 | main | Table G, col Click, row # Human Copy Edits×(H-AI) | Linear regression with interaction term and full covariates |  |  |  |  |  |  | 45803 | -0.019 | -0.019 | interaction | points | 0.026 |  |  |  |  | ad | p. 51 ✓ “\| # Human Copy Edits×(H-AI) \| \| -0.032 \| \| -0.001 \| \| -0.019 \|” |  |

*Why E46_1 is the main estimate:* Primary estimate provided in appendix table.

### E47 — In Ad creation task, Human-AI versus Human-Human on human rating of text quality, by number of human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_1 | main | Table G, col Text, row # Human Image Edits×(H-AI) | Linear regression with interaction term and full covariates |  |  |  |  |  |  | 45803 | 2.255* | 2.255 | interaction | points | 1.004 |  |  | <0.05 |  | ad | p. 51 ✓ “\| # Human Image Edits×(H-AI) \| \| 2.255* \| \| 2.072* \| \| 1.832* \|” |  |

*Why E47_1 is the main estimate:* Primary estimate provided in appendix table.

### E48 — In Ad creation task, Human-AI versus Human-Human on human rating of image quality, by number of human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_1 | main | Table G, col Image, row # Human Image Edits×(H-AI) | Linear regression with interaction term and full covariates |  |  |  |  |  |  | 45803 | 2.072* | 2.072 | interaction | points | 0.822 |  |  | <0.05 |  | ad | p. 51 ✓ “\| # Human Image Edits×(H-AI) \| \| 2.255* \| \| 2.072* \| \| 1.832* \|” |  |

*Why E48_1 is the main estimate:* Primary estimate provided in appendix table.

### E49 — In Ad creation task, Human-AI versus Human-Human on human rating of click likelihood, by number of human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_1 | main | Table G, col Click, row # Human Image Edits×(H-AI) | Linear regression with interaction term and full covariates |  |  |  |  |  |  | 45803 | 1.832* | 1.832 | interaction | points | 0.827 |  |  | <0.05 |  | ad | p. 51 ✓ “\| # Human Image Edits×(H-AI) \| \| 2.255* \| \| 2.072* \| \| 1.832* \|” |  |

*Why E49_1 is the main estimate:* Primary estimate provided in appendix table.

### E50 — In Ad creation task, Human-AI versus Human-Human on AI rating of text quality, by number of human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_1 | main | Table H, col Text, row # Human Copy Edits×(H-AI) | Linear regression with interaction term and full covariates |  |  |  |  |  |  | 11024 | -0.038* | -0.038 | interaction | points | 0.018 |  |  | <0.05 |  | ad | p. 52 ✓ “\| # Human Copy Edits×(H-AI) \| \| -0.038* \| \| 0.004 \| \| -0.061*** \|” |  |

*Why E50_1 is the main estimate:* Primary estimate provided in appendix table.

### E51 — In Ad creation task, Human-AI versus Human-Human on AI rating of image quality, by number of human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | Table H, col Image, row # Human Copy Edits×(H-AI) | Linear regression with interaction term and full covariates |  |  |  |  |  |  | 11024 | 0.004 | 0.004 | interaction | points | 0.018 |  |  |  |  | ad | p. 52 ✓ “\| # Human Copy Edits×(H-AI) \| \| -0.038* \| \| 0.004 \| \| -0.061*** \|” |  |

*Why E51_1 is the main estimate:* Primary estimate provided in appendix table.

### E52 — In Ad creation task, Human-AI versus Human-Human on AI rating of click likelihood, by number of human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | Table H, col Click, row # Human Copy Edits×(H-AI) | Linear regression with interaction term and full covariates |  |  |  |  |  |  | 11024 | -0.061*** | -0.061 | interaction | points | 0.016 |  |  | <0.001 |  | ad | p. 52 ✓ “\| # Human Copy Edits×(H-AI) \| \| -0.038* \| \| 0.004 \| \| -0.061*** \|” |  |

*Why E52_1 is the main estimate:* Primary estimate provided in appendix table.

### E53 — In Ad creation task, Human-AI versus Human-Human on AI rating of text quality, by number of human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_1 | main | Table H, col Text, row # Human Image Edits×(H-AI) | Linear regression with interaction term and full covariates |  |  |  |  |  |  | 11024 | 0.342 | 0.342 | interaction | points | 0.581 |  |  |  |  | ad | p. 52 ✓ “\| # Human Image Edits×(H-AI) \| \| 0.342 \| \| 2.381*** \| \| 0.999* \|” |  |

*Why E53_1 is the main estimate:* Primary estimate provided in appendix table.

### E54 — In Ad creation task, Human-AI versus Human-Human on AI rating of image quality, by number of human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_1 | main | Table H, col Image, row # Human Image Edits×(H-AI) | Linear regression with interaction term and full covariates |  |  |  |  |  |  | 11024 | 2.381*** | 2.381 | interaction | points | 0.507 |  |  | <0.001 |  | ad | p. 52 ✓ “\| # Human Image Edits×(H-AI) \| \| 0.342 \| \| 2.381*** \| \| 0.999* \|” |  |

*Why E54_1 is the main estimate:* Primary estimate provided in appendix table.

### E55 — In Ad creation task, Human-AI versus Human-Human on AI rating of click likelihood, by number of human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | Table H, col Click, row # Human Image Edits×(H-AI) | Linear regression with interaction term and full covariates |  |  |  |  |  |  | 11024 | 0.999* | 0.999 | interaction | points | 0.477 |  |  | <0.05 |  | ad | p. 52 ✓ “\| # Human Image Edits×(H-AI) \| \| 0.342 \| \| 2.381*** \| \| 0.999* \|” |  |

*Why E55_1 is the main estimate:* Primary estimate provided in appendix table.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Image row: Effect of human-rated image quality on ad performance metrics (CPC, CTR, VTD)
- Table 3, Text row: Effect of human-rated text quality on ad performance metrics (CPC, CTR, VTD)
- Table 3, Click row: Effect of human-rated click likelihood on ad performance metrics (CPC, CTR, VTD)
- Table 6, Panel A, Task-Oriented row: Effect of task-oriented communication on team productivity and ad quality in Human-Human teams
- Table 6, Panel A, Interpersonal row: Effect of interpersonal communication on team productivity and ad quality in Human-Human teams
- Table 6, Panel B, Delegation row: Effect of delegation to AI on team productivity and ad quality in Human-AI teams

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 19 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2024 (p. 15 ✓) |
| period_start_month | 10 |
| period_end_year | 2025 (p. 19 ✓) |
| period_end_month | 2 |
| sample_size | 2234 (p. 15 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| incentivized | "yes" (p. 16 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 22 ✓) |
| focus_dimension | ["supply"] (p. 46 ✓) |
| study_notes | "The paper includes both a lab experiment examining work processes and productivity, as well as a field experiment on X testing the real-world performance of the created ads." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Ad creation task" |
| task_label | "other" [proposed: multimodal ad creation] (p. 4 ✓) |
| soc_major_group | "27" (p. 4 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "participants, representative of the U.S. population, were recruited through Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 15 ✓) |
| n_arm | 976 (p. 15 ✓) |
| arm_description | "Collaborating with another human participant" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Human-AI" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "participants, representative of the U.S. population, were recruited through Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 15 ✓) |
| n_arm | 1258 (p. 15 ✓) |
| arm_description | "Collaborating with an AI agent with full context of the user interface" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s multimodal gpt-4o model (specifically gpt-4o-2024-08-06)" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | true (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 119 result row(s) (55 reference-arm rows, 110 marked main). Quotes found: 226/226.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | individual productivity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Productivity, row Human-AI |
| T1 | T1 | C | individual productivity | full sample |  | main | ✓ |  |  |  | 1.954*** | 0.197 | <0.001 | Table 2, col Productivity, row Human-AI |
| T1 | T1 | C | individual productivity | full sample |  | robustness |  |  |  |  | 1.925*** | 0.197 | <0.001 | Table B, col Individual, row Human-AI |
| T1 | C |  | team productivity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B, col Team, row Human-AI |
| T1 | T1 | C | team productivity | full sample |  | main | ✓ |  |  |  | -1.847*** | 0.315 | <0.001 | Table B, col Team, row Human-AI |
| T1 | C |  | human rating of text quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Text, row Human-AI |
| T1 | T1 | C | human rating of text quality | full sample |  | main | ✓ |  |  |  | 0.327*** | 0.024 | <0.001 | Table 2, col Text, row Human-AI |
| T1 | T1 | C | human rating of text quality | full sample |  | robustness |  |  |  |  | 0.432*** | 0.052 | <0.001 | Table G, col Text (2), row Human-AI |
| T1 | C |  | human rating of image quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Image, row Human-AI |
| T1 | T1 | C | human rating of image quality | full sample |  | main | ✓ |  |  |  | -0.133*** | 0.021 | <0.001 | Table 2, col Image, row Human-AI |
| T1 | T1 | C | human rating of image quality | full sample |  | robustness |  |  |  |  | -0.165*** | 0.044 | <0.001 | Table G, col Image (2), row Human-AI |
| T1 | C |  | human rating of click likelihood | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Click, row Human-AI |
| T1 | T1 | C | human rating of click likelihood | full sample |  | main | ✓ |  |  |  | -0.013 | 0.021 |  | Table 2, col Click, row Human-AI |
| T1 | T1 | C | human rating of click likelihood | full sample |  | robustness |  |  |  |  | 0.027 | 0.044 |  | Table G, col Click (2), row Human-AI |
| T1 | C |  | output diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Output Diversity, row Human-AI |
| T1 | T1 | C | output diversity | full sample |  | main | ✓ |  |  |  | -0.094*** | 0.006 | <0.001 | Table 2, col Output Diversity, row Human-AI |
| T1 | C |  | cost-per-click | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col CPC ($), row Human-AI |
| T1 | T1 | C | cost-per-click | full sample |  | main | ✓ |  |  |  | 0.122 | 0.213 |  | Table 3, col CPC ($), row Human-AI |
| T1 | C |  | click-through rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col CTR (%), row Human-AI |
| T1 | T1 | C | click-through rate | full sample |  | main | ✓ |  |  |  | -0.000 | 0.004 |  | Table 3, col CTR (%), row Human-AI |
| T1 | C |  | view-through duration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col VTD (log-sec), row Human-AI |
| T1 | T1 | C | view-through duration | full sample |  | main | ✓ |  |  |  | 0.002 | 0.038 |  | Table 3, col VTD (log-sec), row Human-AI |
| T1 | T1 | C | view-through duration | full sample |  | robustness |  |  |  |  | 0.012 | 0.037 |  | Table I, col VTD (log-sec), row Human-AI |
| T1 | C |  | view-through rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table I, col VTR, row Human-AI |
| T1 | T1 | C | view-through rate | full sample |  | main | ✓ |  |  |  | 0.001 | 0.004 |  | Table I, col VTR, row Human-AI |
| T1 | T1 | C | view-through rate | full sample |  | robustness |  |  |  |  | -0.000 | 0.004 |  | Table I, col VTR, row Human-AI |
| T1 | C |  | communication volume | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Count, row Human-AI |
| T1 | T1 | C | communication volume | full sample |  | main | ✓ |  |  |  | 12.580*** | 0.843 | <0.001 | Table 4, col Count, row Human-AI |
| T1 | C |  | task-oriented communication | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Task-Oriented, row Human-AI |
| T1 | T1 | C | task-oriented communication | full sample |  | main | ✓ |  |  |  | 0.090*** | 0.008 | <0.001 | Table 4, col Task-Oriented, row Human-AI |
| T1 | C |  | interpersonal communication | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Interpersonal, row Human-AI |
| T1 | T1 | C | interpersonal communication | full sample |  | main | ✓ |  |  |  | -0.107*** | 0.008 | <0.001 | Table 4, col Interpersonal, row Human-AI |
| T1 | C |  | copy edits | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Copy Edits, row Human-AI |
| T1 | T1 | C | copy edits | full sample |  | main | ✓ |  |  |  | -1032.406*** | 33.588 | <0.001 | Table 4, col Copy Edits, row Human-AI |
| T1 | C |  | delegation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Delegation, row Human-AI |
| T1 | T1 | C | delegation | full sample |  | main | ✓ |  |  |  | 0.083*** | 0.01 | <0.001 | Table 4, col Delegation, row Human-AI |
| T1 | C |  | image edits | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C, col Image Edits, row Human-AI |
| T1 | T1 | C | image edits | full sample |  | main | ✓ |  |  |  | 6.592*** | 0.931 | <0.001 | Table C, col Image Edits, row Human-AI |
| T1 | C |  | AI image generations | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C, col AI Images, row Human-AI |
| T1 | T1 | C | AI image generations | full sample |  | main | ✓ |  |  |  | 0.328 | 0.219 |  | Table C, col AI Images, row Human-AI |
| T1 | C |  | content messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Content, row Human-AI |
| T1 | T1 | C | content messages | full sample |  | main | ✓ |  |  |  | 0.048*** | 0.006 | <0.001 | Table D, col Content, row Human-AI |
| T1 | C |  | process messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Process, row Human-AI |
| T1 | T1 | C | process messages | full sample |  | main | ✓ |  |  |  | 0.040*** | 0.006 | <0.001 | Table D, col Process, row Human-AI |
| T1 | C |  | emotional messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Emotional, row Human-AI |
| T1 | T1 | C | emotional messages | full sample |  | main | ✓ |  |  |  | -0.044*** | 0.005 | <0.001 | Table D, col Emotional, row Human-AI |
| T1 | C |  | social messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Social, row Human-AI |
| T1 | T1 | C | social messages | full sample |  | main | ✓ |  |  |  | -0.067*** | 0.007 | <0.001 | Table D, col Social, row Human-AI |
| T1 | C |  | feedback messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Feedback, row Human-AI |
| T1 | T1 | C | feedback messages | full sample |  | main | ✓ |  |  |  | 0.022*** | 0.003 | <0.001 | Table D, col Feedback, row Human-AI |
| T1 | C |  | headline completion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E, col Headline, row Human-AI |
| T1 | T1 | C | headline completion | full sample |  | main | ✓ |  |  |  | 0.150*** | 0.014 | <0.001 | Table E, col Headline, row Human-AI |
| T1 | C |  | primary text completion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E, col Primary Text, row Human-AI |
| T1 | T1 | C | primary text completion | full sample |  | main | ✓ |  |  |  | 0.169*** | 0.014 | <0.001 | Table E, col Primary Text, row Human-AI |
| T1 | C |  | description completion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E, col Description, row Human-AI |
| T1 | T1 | C | description completion | full sample |  | main | ✓ |  |  |  | 0.161*** | 0.015 | <0.001 | Table E, col Description, row Human-AI |
| T1 | C |  | AI rating of text quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table H, col Text, row Human-AI |
| T1 | T1 | C | AI rating of text quality | full sample |  | main | ✓ |  |  |  | 0.128*** | 0.015 | <0.001 | Table H, col Text, row Human-AI |
| T1 | T1 | C | AI rating of text quality | full sample |  | robustness |  |  |  |  | 0.120*** | 0.031 | <0.001 | Table H, col Text (2), row Human-AI |
| T1 | C |  | AI rating of image quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table H, col Image, row Human-AI |
| T1 | T1 | C | AI rating of image quality | full sample |  | main | ✓ |  |  |  | -0.011 | 0.015 |  | Table H, col Image, row Human-AI |
| T1 | T1 | C | AI rating of image quality | full sample |  | robustness |  |  |  |  | -0.114*** | 0.03 | <0.001 | Table H, col Image (2), row Human-AI |
| T1 | C |  | AI rating of click likelihood | full sample |  | reference | ✓ |  |  |  |  |  |  | Table H, col Click, row Human-AI |
| T1 | T1 | C | AI rating of click likelihood | full sample |  | main | ✓ |  |  |  | 0.071*** | 0.013 | <0.001 | Table H, col Click, row Human-AI |
| T1 | T1 | C | AI rating of click likelihood | full sample |  | robustness |  |  |  |  | 0.040 | 0.027 |  | Table H, col Click (2), row Human-AI |
| T1 | C |  | communication volume | by correct recognition of partner type |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Count, row Human-AI×Recognition |
| T1 | T1 | C | communication volume | by correct recognition of partner type |  | main | ✓ |  |  |  | 11.453*** | 1.676 | <0.001 | Table 5, col Count, row Human-AI×Recognition |
| T1 | C |  | task-oriented communication | by correct recognition of partner type |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Task-Oriented, row Human-AI×Recognition |
| T1 | T1 | C | task-oriented communication | by correct recognition of partner type |  | main | ✓ |  |  |  | 0.061*** | 0.018 | <0.001 | Table 5, col Task-Oriented, row Human-AI×Recognition |
| T1 | C |  | interpersonal communication | by correct recognition of partner type |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Interpersonal, row Human-AI×Recognition |
| T1 | T1 | C | interpersonal communication | by correct recognition of partner type |  | main | ✓ |  |  |  | -0.059** | 0.019 | <0.01 | Table 5, col Interpersonal, row Human-AI×Recognition |
| T1 | C |  | copy edits | by correct recognition of partner type |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Copy Edits, row Human-AI×Recognition |
| T1 | T1 | C | copy edits | by correct recognition of partner type |  | main | ✓ |  |  |  | 150.632* | 66.08 | <0.05 | Table 5, col Copy Edits, row Human-AI×Recognition |
| T1 | C |  | delegation | by correct recognition of partner type |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Delegation, row Human-AI×Recognition |
| T1 | T1 | C | delegation | by correct recognition of partner type |  | main | ✓ |  |  |  | 0.056* | 0.023 | <0.05 | Table 5, col Delegation, row Human-AI×Recognition |
| T1 | C |  | individual productivity | by task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI |
| T1 | T1 | C | individual productivity | by task-oriented communication |  | main | ✓ |  |  |  | 4.693*** | 1.242 | <0.001 | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI |
| T1 | C |  | human rating of text quality | by task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI |
| T1 | T1 | C | human rating of text quality | by task-oriented communication |  | main | ✓ |  |  |  | 0.746*** | 0.206 | <0.001 | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI |
| T1 | C |  | human rating of image quality | by task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI |
| T1 | T1 | C | human rating of image quality | by task-oriented communication |  | main | ✓ |  |  |  | 0.506** | 0.173 | <0.01 | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI |
| T1 | C |  | human rating of click likelihood | by task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI |
| T1 | T1 | C | human rating of click likelihood | by task-oriented communication |  | main | ✓ |  |  |  | 0.584*** | 0.166 | <0.001 | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI |
| T1 | C |  | output diversity | by task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI |
| T1 | T1 | C | output diversity | by task-oriented communication |  | main | ✓ |  |  |  | -0.035 | 0.035 |  | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI |
| T1 | C |  | individual productivity | by interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI |
| T1 | T1 | C | individual productivity | by interpersonal communication |  | main | ✓ |  |  |  | -4.799*** | 1.141 | <0.001 | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI |
| T1 | C |  | human rating of text quality | by interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI |
| T1 | T1 | C | human rating of text quality | by interpersonal communication |  | main | ✓ |  |  |  | -0.685*** | 0.195 | <0.001 | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI |
| T1 | C |  | human rating of image quality | by interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI |
| T1 | T1 | C | human rating of image quality | by interpersonal communication |  | main | ✓ |  |  |  | -0.581*** | 0.168 | <0.001 | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI |
| T1 | C |  | human rating of click likelihood | by interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI |
| T1 | T1 | C | human rating of click likelihood | by interpersonal communication |  | main | ✓ |  |  |  | -0.599*** | 0.161 | <0.001 | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI |
| T1 | C |  | output diversity | by interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI |
| T1 | T1 | C | output diversity | by interpersonal communication |  | main | ✓ |  |  |  | 0.030 | 0.034 |  | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI |
| T1 | C |  | human rating of text quality | by number of human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Text, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | human rating of text quality | by number of human copy edits |  | main | ✓ |  |  |  | -0.032 | 0.027 |  | Table G, col Text, row # Human Copy Edits×(H-AI) |
| T1 | C |  | human rating of image quality | by number of human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Image, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | human rating of image quality | by number of human copy edits |  | main | ✓ |  |  |  | -0.001 | 0.027 |  | Table G, col Image, row # Human Copy Edits×(H-AI) |
| T1 | C |  | human rating of click likelihood | by number of human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Click, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | human rating of click likelihood | by number of human copy edits |  | main | ✓ |  |  |  | -0.019 | 0.026 |  | Table G, col Click, row # Human Copy Edits×(H-AI) |
| T1 | C |  | human rating of text quality | by number of human image edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Text, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | human rating of text quality | by number of human image edits |  | main | ✓ |  |  |  | 2.255* | 1.004 | <0.05 | Table G, col Text, row # Human Image Edits×(H-AI) |
| T1 | C |  | human rating of image quality | by number of human image edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Image, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | human rating of image quality | by number of human image edits |  | main | ✓ |  |  |  | 2.072* | 0.822 | <0.05 | Table G, col Image, row # Human Image Edits×(H-AI) |
| T1 | C |  | human rating of click likelihood | by number of human image edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Click, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | human rating of click likelihood | by number of human image edits |  | main | ✓ |  |  |  | 1.832* | 0.827 | <0.05 | Table G, col Click, row # Human Image Edits×(H-AI) |
| T1 | C |  | AI rating of text quality | by number of human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Text, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | AI rating of text quality | by number of human copy edits |  | main | ✓ |  |  |  | -0.038* | 0.018 | <0.05 | Table H, col Text, row # Human Copy Edits×(H-AI) |
| T1 | C |  | AI rating of image quality | by number of human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Image, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | AI rating of image quality | by number of human copy edits |  | main | ✓ |  |  |  | 0.004 | 0.018 |  | Table H, col Image, row # Human Copy Edits×(H-AI) |
| T1 | C |  | AI rating of click likelihood | by number of human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Click, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | AI rating of click likelihood | by number of human copy edits |  | main | ✓ |  |  |  | -0.061*** | 0.016 | <0.001 | Table H, col Click, row # Human Copy Edits×(H-AI) |
| T1 | C |  | AI rating of text quality | by number of human image edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Text, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | AI rating of text quality | by number of human image edits |  | main | ✓ |  |  |  | 0.342 | 0.581 |  | Table H, col Text, row # Human Image Edits×(H-AI) |
| T1 | C |  | AI rating of image quality | by number of human image edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Image, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | AI rating of image quality | by number of human image edits |  | main | ✓ |  |  |  | 2.381*** | 0.507 | <0.001 | Table H, col Image, row # Human Image Edits×(H-AI) |
| T1 | C |  | AI rating of click likelihood | by number of human image edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Click, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | AI rating of click likelihood | by number of human image edits |  | main | ✓ |  |  |  | 0.999* | 0.477 | <0.05 | Table H, col Click, row # Human Image Edits×(H-AI) |

### Checks: 24 failing, 193 warnings

- **fail** `estimates[E3_2]` source_cell_mismatch: effect 0.432 is not printed in the cited cell “0.327***” (Table G, row “Human-AI”, column “Text (2)”)
- **fail** `estimates[E4_2]` source_cell_mismatch: effect -0.165 is not printed in the cited cell “-0.133***” (Table G, row “Human-AI”, column “Image (2)”)
- **fail** `estimates[E5_2]` source_cell_mismatch: effect 0.027 is not printed in the cited cell “-0.013” (Table G, row “Human-AI”, column “Click (2)”)
- **fail** `estimates[E26_2]` source_cell_mismatch: effect 0.12 is not printed in the cited cell “0.128***” (Table H, row “Human-AI”, column “Text (2)”)
- **fail** `estimates[E27_2]` source_cell_mismatch: effect -0.114 is not printed in the cited cell “-0.011” (Table H, row “Human-AI”, column “Image (2)”)
- **fail** `estimates[E28_2]` source_cell_mismatch: effect 0.04 is not printed in the cited cell “0.071***” (Table H, row “Human-AI”, column “Click (2)”)
- **fail** `estimates[E44_1]` source_cell_mismatch: effect -0.032 is not printed in the cited cell “” (Table G, row “# Human Copy Edits×(H-AI)”, column “Text”)
- **fail** `estimates[E45_1]` source_cell_mismatch: effect -0.001 is not printed in the cited cell “” (Table G, row “# Human Copy Edits×(H-AI)”, column “Image”)
- **fail** `estimates[E46_1]` source_cell_mismatch: effect -0.019 is not printed in the cited cell “” (Table G, row “# Human Copy Edits×(H-AI)”, column “Click”)
- **fail** `estimates[E47_1]` source_cell_mismatch: effect 2.255 is not printed in the cited cell “” (Table G, row “# Human Image Edits×(H-AI)”, column “Text”)
- **fail** `estimates[E48_1]` source_cell_mismatch: effect 2.072 is not printed in the cited cell “” (Table G, row “# Human Image Edits×(H-AI)”, column “Image”)
- **fail** `estimates[E49_1]` source_cell_mismatch: effect 1.832 is not printed in the cited cell “” (Table G, row “# Human Image Edits×(H-AI)”, column “Click”)
- **fail** `estimates[E50_1]` source_cell_mismatch: effect -0.038 is not printed in the cited cell “” (Table H, row “# Human Copy Edits×(H-AI)”, column “Text”)
- **fail** `estimates[E51_1]` source_cell_mismatch: effect 0.004 is not printed in the cited cell “” (Table H, row “# Human Copy Edits×(H-AI)”, column “Image”)
- **fail** `estimates[E52_1]` source_cell_mismatch: effect -0.061 is not printed in the cited cell “” (Table H, row “# Human Copy Edits×(H-AI)”, column “Click”)
- **fail** `estimates[E53_1]` source_cell_mismatch: effect 0.342 is not printed in the cited cell “” (Table H, row “# Human Image Edits×(H-AI)”, column “Text”)
- **fail** `estimates[E54_1]` source_cell_mismatch: effect 2.381 is not printed in the cited cell “” (Table H, row “# Human Image Edits×(H-AI)”, column “Image”)
- **fail** `estimates[E55_1]` source_cell_mismatch: effect 0.999 is not printed in the cited cell “” (Table H, row “# Human Image Edits×(H-AI)”, column “Click”)
- **fail** `estimates[E3_2]` se_differs_from_table: se 0.052 but the table prints “(0.024)”
- **fail** `estimates[E4_2]` se_differs_from_table: se 0.044 but the table prints “(0.021)”
- **fail** `estimates[E5_2]` se_differs_from_table: se 0.044 but the table prints “(0.021)”
- **fail** `estimates[E26_2]` se_differs_from_table: se 0.031 but the table prints “(0.015)”
- **fail** `estimates[E27_2]` se_differs_from_table: se 0.03 but the table prints “(0.015)”
- **fail** `estimates[E28_2]` se_differs_from_table: se 0.027 but the table prints “(0.013)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.197 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.197 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 1751 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.315 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.024 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 2034 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1822 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.213 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1962 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.037 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.843 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 33.588 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 2233 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.931 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.219 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.014 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.014 is on the cited page but not in the quote
- …
