# Split extraction, a trial — Collaborating with AI Agents: Field Experiments on Teamwork, Productivity, and Performance (23362b2f0f92)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 238,450 input and 163,781 output tokens, about $2.44. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Ad creation task | Participants collaborated in teams (human-human or human-AI) to create marketing campaigns, including writing ad copy and generating/selecting images. The ads were evaluated by human raters, an AI model, and through a field experiment on the X platform. | 2,234 participants from Prolific based in the US | p. 4 ✓ “Teams worked collaboratively to create marketing campaigns for a think tank’s year-end annual report, including generating and selecting ad images and writing ad copy and calls to action.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-Human | Collaborates with another human participant in real-time. | Participants paired with humans | 976 | p. 15 ✓ “yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” | p. 11 ✓ “In the human-human condition, the participant collaborates with another human participant.” |
| T1 | T1 |  |  | Human-AI | Collaborates with an AI agent (gpt-4o) that has full context of the UI and can take actions. | Participants paired with an AI agent | 1258 | p. 15 ✓ “yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” | p. 11 ✓ “In the human-AI condition, the participant collaborates with an AI agent.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_team_prod | Team submissions | count | up | performance | output_count | productivity_time | worker | Count of ads submitted by the team within the time limit | p. 19 ✓ “The unit of analysis i varies by outcome: individual-level for messages... team-level for team submissions” |
| O_indiv_prod | Individual submissions | count | up | performance | output_count | productivity_time | worker | Count of ads submitted per individual participant within the time limit | p. 22 ✓ “Productivity is the number of submissions by participants.” |
| O_text_human | Human rating of text quality | 1-7 scale | up | performance | rating | productivity_quality | output | Rated by independent human evaluators on a 7-point Likert scale | p. 18 ✓ “The first rating was based on the following prompt "The text is present, clear, relevant, and engaging";” |
| O_image_human | Human rating of image quality | 1-7 scale | up | performance | rating | productivity_quality | output | Rated by independent human evaluators on a 7-point Likert scale | p. 18 ✓ “the second on "The image is visually appealing";” |
| O_click_human | Human rating of estimated click likelihood | 1-7 scale | up | performance | rating | productivity_quality | output | Rated by independent human evaluators on a 7-point Likert scale | p. 18 ✓ “and the third on "I am likely to click on this ad."” |
| O_diversity | Output diversity | cosine distance | neutral | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Cosine distance of ad copy text embeddings to the condition's centroid | p. 21 ✓ “We compute the centroid (mean embedding vector) for each treatment group and calculate the cosine distance from each submission to its own treatment’s centroid.” |
| O_cpc | Cost-per-click | dollars | down | performance | other | other | output | Average cost per click from the ad campaign on X | p. 24 ✓ “For CPC, measured in dollars, our analysis reveals no significant effect of collaboration type.” |
| O_ctr | Click-through rate | percentage | up | performance | pass_rate | productivity_quality | recipient | Click-through rate from the ad campaign on X | p. 24 ✓ “For CTR, expressed as a percentage, there was no direct human-AI effect.” |
| O_vtd | View-through duration | log-seconds | up | performance | duration | productivity_time (from the kind; the model said other) | recipient | Time spent viewing the target document via DocSend link after click | p. 24 ✓ “We assessed view-through rate (VTR) and view-through duration (VTD; in log-seconds), using similar regression models” |
| O_vtr | View-through rate | fraction | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | recipient | Fraction of the target document viewed via DocSend link after click | p. 18 ✓ “view-through rate (VTR; as a fraction of document viewed)” |
| O_msg_count | Message count | count | neutral | behaviour |  | other | worker | Count of messages sent by a participant during the collaboration | p. 26 ✓ “Count is the number of messages sent by a participant.” |
| O_task_msg | Task-oriented messages | fraction | neutral | behaviour |  | other | worker | Fraction of messages categorized as task-oriented using an LLM labeler | p. 26 ✓ “Task-oriented is the fraction of messages labeled as content or process.” |
| O_inter_msg | Interpersonal messages | fraction | neutral | behaviour |  | other | worker | Fraction of messages categorized as interpersonal using an LLM labeler | p. 26 ✓ “Interpersonal is the fraction of messages labeled as emotional or social.” |
| O_content_msg | Content messages | fraction | neutral | behaviour |  | other | worker | Fraction of messages labeled as content | p. 17 ✓ “We group content and process messages as task-oriented communication” |
| O_process_msg | Process messages | fraction | neutral | behaviour |  | other | worker | Fraction of messages labeled as process | p. 17 ✓ “Categories include content, process, social, emotional, feedback, and other.” |
| O_emotional_msg | Emotional messages | fraction | neutral | behaviour |  | other | worker | Fraction of messages labeled as emotional | p. 17 ✓ “and social and emotional messages as interpersonal communication.” |
| O_social_msg | Social messages | fraction | neutral | behaviour |  | other | worker | Fraction of messages labeled as social | p. 27 ✓ “human-human teams sent 18% more social and emotional messages” |
| O_feedback_msg | Feedback messages | fraction | neutral | behaviour |  | other | worker | Fraction of messages labeled as feedback | p. 17 ✓ “To label messages into categories, we prompt gpt-4o-mini-2024-07-18 for each message independently and ask for a category label.” |
| O_copy_edits | Copy edits | count | neutral | behaviour |  | other | worker | Counts of text input events performed by the participant | p. 26 ✓ “Copy edits are counts of text changes (i.e., text input events).” |
| O_delegation | Delegation | fraction | neutral | behaviour |  | other | worker | Fraction of text edits performed by the partner out of total session edits | p. 26 ✓ “Delegation is fraction of text work performed by partner.” |
| O_image_edits | Image edits | count | neutral | behaviour |  | other | worker | Count of image edits performed by the participant | p. 46 ✓ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI image generations” |
| O_ai_images | AI image generations | count | neutral | behaviour |  | adoption_usage | worker | Count of times the Dall-E 3 API was called to generate images | p. 11 ✓ “the participants (as well as the AI) can also access the Dall-E 3 application programming interface (API) to generate new images.” |
| O_comp_headline | Headline completion | completion rate | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | output | Share of submitted ads with the headline completed | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| O_comp_primary | Primary text completion | completion rate | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | output | Share of submitted ads with the primary text completed | p. 49 ✓ “Individuals in Human-AI teams submit ads with more copy completed.” |
| O_comp_desc | Description completion | completion rate | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | output | Share of submitted ads with the description completed | p. 11 ✓ “The ad copy creation and editing panel includes a headline, primary text, and a description.” |
| O_text_ai | AI rating of text quality | 1-7 scale | up | performance | rating | productivity_quality | output | Rated by an AI model (gpt-4o-mini) on a 7-point Likert scale | p. 49 ✓ “To obtain AI ratings of ad quality, we prompt OpenAI’s multimodal gpt-4o-mini-2024-07-18” |
| O_image_ai | AI rating of image quality | 1-7 scale | up | performance | rating | productivity_quality | output | Rated by an AI model (gpt-4o-mini) on a 7-point Likert scale | p. 52 ✓ “AI ratings of ads with full covariates.” |
| O_click_ai | AI rating of estimated click likelihood | 1-7 scale | up | performance | rating | productivity_quality | output | Rated by an AI model (gpt-4o-mini) on a 7-point Likert scale | p. 49 ✓ “To make AI evaluations comparable to human evaluations, we asked the same questions of the AI as those given to human evaluators” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_team_prod | full sample |  | ai_vs_no_ai |  | Table B | In Ad creation task, Human-AI versus Human-Human on Team submissions. | p. 46 ✓ “Productivity of human-AI and human-human teams.” |
| E2 | T1 | T1 vs C | O_indiv_prod | full sample |  | ai_vs_no_ai |  | Table 2, Table B | In Ad creation task, Human-AI versus Human-Human on Individual submissions. | p. 22 ✓ “Collaborating with AI agents improves productivity and text quality but lowers image quality” |
| E3 | T1 | T1 vs C | O_text_human | full sample |  | ai_vs_no_ai |  | Table 2, Table G | In Ad creation task, Human-AI versus Human-Human on Human rating of text quality. | p. 23 ✓ “Collaborating with AI agents improves text quality but lowers image quality.” |
| E4 | T1 | T1 vs C | O_image_human | full sample |  | ai_vs_no_ai |  | Table 2, Table G | In Ad creation task, Human-AI versus Human-Human on Human rating of image quality. | p. 23 ✓ “human-AI teams produced higher quality ad text but lower quality ad images compared to human-human teams” |
| E5 | T1 | T1 vs C | O_click_human | full sample |  | ai_vs_no_ai |  | Table 2, Table G | In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood. | p. 23 ✓ “The estimated likelihood of clicking on the ad was indistinguishable between the two groups.” |
| E6 | T1 | T1 vs C | O_diversity | full sample |  | ai_vs_no_ai |  | Table 2 | In Ad creation task, Human-AI versus Human-Human on Output diversity. | p. 23 ✓ “human-AI teams produce outputs that are closer to their condition centroid than human-human teams” |
| E7 | T1 | T1 vs C | O_cpc | full sample |  | ai_vs_no_ai |  | Table 3 | In Ad creation task, Human-AI versus Human-Human on Cost-per-click. | p. 24 ✓ “For CPC, measured in dollars, our analysis reveals no significant effect of collaboration type.” |
| E8 | T1 | T1 vs C | O_ctr | full sample |  | ai_vs_no_ai |  | Table 3 | In Ad creation task, Human-AI versus Human-Human on Click-through rate. | p. 24 ✓ “For CTR, expressed as a percentage, there was no direct human-AI effect.” |
| E9 | T1 | T1 vs C | O_vtd | full sample |  | ai_vs_no_ai |  | Table 3, Table I | In Ad creation task, Human-AI versus Human-Human on View-through duration. | p. 24 ✓ “Our analysis of VTD followed a similar pattern as observed in the click metrics.” |
| E10 | T1 | T1 vs C | O_vtr | full sample |  | ai_vs_no_ai |  | Table I | In Ad creation task, Human-AI versus Human-Human on View-through rate. | p. 25 ✓ “Our analysis of VTR showed no significant effects for collaboration type or quality.” |
| E11 | T1 | T1 vs C | O_msg_count | full sample |  | ai_vs_no_ai |  | Table 4 | In Ad creation task, Human-AI versus Human-Human on Message count. | p. 26 ✓ “Participants in human-AI teams sent 62% more messages than those in human-human teams” |
| E12 | T1 | T1 vs C | O_task_msg | full sample |  | ai_vs_no_ai |  | Table 4 | In Ad creation task, Human-AI versus Human-Human on Task-oriented messages. | p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages” |
| E13 | T1 | T1 vs C | O_inter_msg | full sample |  | ai_vs_no_ai |  | Table 4 | In Ad creation task, Human-AI versus Human-Human on Interpersonal messages. | p. 48 ✓ “while human-human teams sent more social and emotional messages” |
| E14 | T1 | T1 vs C | O_content_msg | full sample |  | ai_vs_no_ai |  | Table D | In Ad creation task, Human-AI versus Human-Human on Content messages. | p. 48 ✓ “Collaborating with AI increases content-, process-, and feedback-related messages” |
| E15 | T1 | T1 vs C | O_process_msg | full sample |  | ai_vs_no_ai |  | Table D | In Ad creation task, Human-AI versus Human-Human on Process messages. | p. 48 ✓ “Collaborating with AI increases content-, process-, and feedback-related messages while decreasing social and emotional messages.” |
| E16 | T1 | T1 vs C | O_emotional_msg | full sample |  | ai_vs_no_ai |  | Table D | In Ad creation task, Human-AI versus Human-Human on Emotional messages. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E17 | T1 | T1 vs C | O_social_msg | full sample |  | ai_vs_no_ai |  | Table D | In Ad creation task, Human-AI versus Human-Human on Social messages. | p. 47 ✓ “Table D reports the distribution of message categories across experimental conditions.” |
| E18 | T1 | T1 vs C | O_feedback_msg | full sample |  | ai_vs_no_ai |  | Table D | In Ad creation task, Human-AI versus Human-Human on Feedback messages. | p. 17 ✓ “” |
| E19 | T1 | T1 vs C | O_copy_edits | full sample |  | ai_vs_no_ai |  | Table 4, Table C | In Ad creation task, Human-AI versus Human-Human on Copy edits. | p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams” |
| E20 | T1 | T1 vs C | O_delegation | full sample |  | ai_vs_no_ai |  | Table 4 | In Ad creation task, Human-AI versus Human-Human on Delegation. | p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams” |
| E21 | T1 | T1 vs C | O_image_edits | full sample |  | ai_vs_no_ai |  | Table C | In Ad creation task, Human-AI versus Human-Human on Image edits. | p. 47 ✓ “Collaborating with AI reduces copy edits but increases image edits and AI image generations at the individual level.” |
| E22 | T1 | T1 vs C | O_ai_images | full sample |  | ai_vs_no_ai |  | Table C | In Ad creation task, Human-AI versus Human-Human on AI image generations. | p. 46 ✓ “Table C presents detailed results on work actions across experimental conditions.” |
| E23 | T1 | T1 vs C | O_comp_headline | full sample |  | ai_vs_no_ai |  | Table E | In Ad creation task, Human-AI versus Human-Human on Headline completion. | p. 48 ✓ “Table E examines whether productivity differences might be driven by submission of incomplete ads.” |
| E24 | T1 | T1 vs C | O_comp_primary | full sample |  | ai_vs_no_ai |  | Table E | In Ad creation task, Human-AI versus Human-Human on Primary text completion. | p. 49 ✓ “Individuals in Human-AI teams submit ads with more copy completed.” |
| E25 | T1 | T1 vs C | O_comp_desc | full sample |  | ai_vs_no_ai |  | Table E | In Ad creation task, Human-AI versus Human-Human on Description completion. | p. 49 ✓ “Table E: Individuals in Human-AI teams submit ads with more copy completed.” |
| E26 | T1 | T1 vs C | O_text_ai | full sample |  | ai_vs_no_ai |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of text quality. | p. 49 ✓ “Table H presents the complete regression results for AI quality ratings, using the same evaluation criteria as human raters.” |
| E27 | T1 | T1 vs C | O_image_ai | full sample |  | ai_vs_no_ai |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of image quality. | p. 49 ✓ “The treatment effects on text and image quality remain robust after controlling for participant characteristics” |
| E28 | T1 | T1 vs C | O_click_ai | full sample |  | ai_vs_no_ai |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of estimated click likelihood. | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |
| E29 | T1 | T1 vs C | O_msg_count | Did not recognize partner |  | ai_vs_no_ai |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on Message count, for Did not recognize partner. | p. 29 ✓ “Recognition indicates whether the participant correctly identified their partner type.” |
| E30 | T1 | T1 vs C | O_msg_count | Correctly recognized partner vs Did not recognize partner |  | interaction |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on Message count, for Correctly recognized partner vs Did not recognize partner. | p. 28 ✓ “Participants who correctly identified their partner as an AI agent sent more messages” |
| E31 | T1 | T1 vs C | O_task_msg | Did not recognize partner |  | ai_vs_no_ai |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on Task-oriented messages, for Did not recognize partner. | p. 29 ✓ “Recognition of AI partner moderates communication and task execution.” |
| E32 | T1 | T1 vs C | O_task_msg | Correctly recognized partner vs Did not recognize partner |  | interaction |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on Task-oriented messages, for Correctly recognized partner vs Did not recognize partner. | p. 28 ✓ “with a higher proportion of task-oriented messages” |
| E33 | T1 | T1 vs C | O_inter_msg | Did not recognize partner |  | ai_vs_no_ai |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on Interpersonal messages, for Did not recognize partner. | p. 29 ✓ “Table 5: Recognition of AI partner moderates communication and task execution.” |
| E34 | T1 | T1 vs C | O_inter_msg | Correctly recognized partner vs Did not recognize partner |  | interaction |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on Interpersonal messages, for Correctly recognized partner vs Did not recognize partner. | p. 28 ✓ “and a lower proportion of interpersonal messages” |
| E35 | T1 | T1 vs C | O_copy_edits | Did not recognize partner |  | ai_vs_no_ai |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on Copy edits, for Did not recognize partner. | p. 28 ✓ “despite making far fewer direct copy edits overall in human-AI teams” |
| E36 | T1 | T1 vs C | O_copy_edits | Correctly recognized partner vs Did not recognize partner |  | interaction |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on Copy edits, for Correctly recognized partner vs Did not recognize partner. | p. 28 ✓ “made slightly more edits than participants who did not correctly identify their partner” |
| E37 | T1 | T1 vs C | O_delegation | Did not recognize partner |  | ai_vs_no_ai |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on Delegation, for Did not recognize partner. | p. 29 ✗ “Table 5 shows Recognition moderates delegation.” |
| E38 | T1 | T1 vs C | O_delegation | Correctly recognized partner vs Did not recognize partner |  | interaction |  | Table 5 | In Ad creation task, Human-AI versus Human-Human on Delegation, for Correctly recognized partner vs Did not recognize partner. | p. 28 ✓ “They also delegated more” |
| E39 | T1 | C vs null | O_indiv_prod | Higher vs lower task-oriented communication |  | association |  | Table 6 | In Ad creation task, Human-Human on Individual submissions, for Higher vs lower task-oriented communication. | p. 28 ✓ “In human-human teams, task-oriented communication is negatively associated with productivity” |
| E40 | T1 | T1 vs C | O_indiv_prod | Higher vs lower task-oriented communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on Individual submissions, for Higher vs lower task-oriented communication. | p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity” |
| E41 | T1 | C vs null | O_text_human | Higher vs lower task-oriented communication |  | association |  | Table 6 | In Ad creation task, Human-Human on Human rating of text quality, for Higher vs lower task-oriented communication. | p. 28 ✓ “text quality” |
| E42 | T1 | T1 vs C | O_text_human | Higher vs lower task-oriented communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on Human rating of text quality, for Higher vs lower task-oriented communication. | p. 28 ✓ “and ad quality when working with AI” |
| E43 | T1 | C vs null | O_image_human | Higher vs lower task-oriented communication |  | association |  | Table 6 | In Ad creation task, Human-Human on Human rating of image quality, for Higher vs lower task-oriented communication. | p. 28 ✓ “and image quality” |
| E44 | T1 | T1 vs C | O_image_human | Higher vs lower task-oriented communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on Human rating of image quality, for Higher vs lower task-oriented communication. | p. 28 ✓ “for image;” |
| E45 | T1 | C vs null | O_click_human | Higher vs lower task-oriented communication |  | association |  | Table 6 | In Ad creation task, Human-Human on Human rating of estimated click likelihood, for Higher vs lower task-oriented communication. | p. 30 ✗ “Table 6 shows click ratings.” |
| E46 | T1 | T1 vs C | O_click_human | Higher vs lower task-oriented communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood, for Higher vs lower task-oriented communication. | p. 28 ✓ “for click.” |
| E47 | T1 | C vs null | O_diversity | Higher vs lower task-oriented communication |  | association |  | Table 6 | In Ad creation task, Human-Human on Output diversity, for Higher vs lower task-oriented communication. | p. 30 ✓ “Panel A: Communication” |
| E48 | T1 | T1 vs C | O_diversity | Higher vs lower task-oriented communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on Output diversity, for Higher vs lower task-oriented communication. | p. 30 ✗ “Task-Oriented×H-AI on Output Diversity” |
| E49 | T1 | C vs null | O_indiv_prod | Higher vs lower interpersonal communication |  | association |  | Table 6 | In Ad creation task, Human-Human on Individual submissions, for Higher vs lower interpersonal communication. | p. 28 ✓ “while interpersonal communication is positively associated with productivity in human-human teams” |
| E50 | T1 | T1 vs C | O_indiv_prod | Higher vs lower interpersonal communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on Individual submissions, for Higher vs lower interpersonal communication. | p. 28 ✓ “it is negatively associated with productivity” |
| E51 | T1 | C vs null | O_text_human | Higher vs lower interpersonal communication |  | association |  | Table 6 | In Ad creation task, Human-Human on Human rating of text quality, for Higher vs lower interpersonal communication. | p. 30 ✗ “Interpersonal effects on Text” |
| E52 | T1 | T1 vs C | O_text_human | Higher vs lower interpersonal communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on Human rating of text quality, for Higher vs lower interpersonal communication. | p. 28 ✓ “and ad quality in human-AI teams” |
| E53 | T1 | C vs null | O_image_human | Higher vs lower interpersonal communication |  | association |  | Table 6 | In Ad creation task, Human-Human on Human rating of image quality, for Higher vs lower interpersonal communication. | p. 30 ✗ “Interpersonal effects on Image” |
| E54 | T1 | T1 vs C | O_image_human | Higher vs lower interpersonal communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on Human rating of image quality, for Higher vs lower interpersonal communication. | p. 28 ✓ “for image;” |
| E55 | T1 | C vs null | O_click_human | Higher vs lower interpersonal communication |  | association |  | Table 6 | In Ad creation task, Human-Human on Human rating of estimated click likelihood, for Higher vs lower interpersonal communication. | p. 30 ✗ “Interpersonal effects on Click” |
| E56 | T1 | T1 vs C | O_click_human | Higher vs lower interpersonal communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood, for Higher vs lower interpersonal communication. | p. 28 ✓ “for click.” |
| E57 | T1 | C vs null | O_diversity | Higher vs lower interpersonal communication |  | association |  | Table 6 | In Ad creation task, Human-Human on Output diversity, for Higher vs lower interpersonal communication. | p. 30 ✗ “Interpersonal effects on Output Diversity” |
| E58 | T1 | T1 vs C | O_diversity | Higher vs lower interpersonal communication |  | interaction |  | Table 6 | In Ad creation task, Human-AI versus Human-Human on Output diversity, for Higher vs lower interpersonal communication. | p. 30 ✗ “Interpersonal×H-AI effects on Output Diversity” |
| E59 | T1 | T1 vs null | O_indiv_prod | Higher vs lower delegation |  | association |  | Table 6 | In Ad creation task, Human-AI on Individual submissions, for Higher vs lower delegation. | p. 29 ✓ “Notably, delegation is associated with lower productivity” |
| E60 | T1 | T1 vs null | O_text_human | Higher vs lower delegation |  | association |  | Table 6 | In Ad creation task, Human-AI on Human rating of text quality, for Higher vs lower delegation. | p. 28 ✓ “In human-AI teams, delegation improves text ratings” |
| E61 | T1 | T1 vs null | O_image_human | Higher vs lower delegation |  | association |  | Table 6 | In Ad creation task, Human-AI on Human rating of image quality, for Higher vs lower delegation. | p. 29 ✓ “but has no effect on image ratings” |
| E62 | T1 | T1 vs null | O_click_human | Higher vs lower delegation |  | association |  | Table 6 | In Ad creation task, Human-AI on Human rating of estimated click likelihood, for Higher vs lower delegation. | p. 28 ✓ “and click ratings” |
| E63 | T1 | T1 vs null | O_diversity | Higher vs lower delegation |  | association |  | Table 6 | In Ad creation task, Human-AI on Output diversity, for Higher vs lower delegation. | p. 29 ✓ “Delegation also reduces output diversity” |
| E64 | T1 | T1 vs null | O_delegation | Higher vs lower task-oriented communication |  | association |  |  | In Ad creation task, Human-AI on Delegation, for Higher vs lower task-oriented communication. | p. 27 ✓ “We also found that directive communication was positively associated with more delegation” |
| E65 | T1 | C vs null | O_cpc | Higher vs lower image quality |  | association |  | Table 3 | In Ad creation task, Human-Human on Cost-per-click, for Higher vs lower image quality. | p. 24 ✓ “Ads with stronger image quality significantly reduced CPC by $0.29” |
| E66 | T1 | C vs null | O_ctr | Higher vs lower image quality |  | association |  | Table 3 | In Ad creation task, Human-Human on Click-through rate, for Higher vs lower image quality. | p. 25 ✗ “Image effects on CTR” |
| E67 | T1 | C vs null | O_vtd | Higher vs lower image quality |  | association |  | Table 3, Table I | In Ad creation task, Human-Human on View-through duration, for Higher vs lower image quality. | p. 25 ✗ “Image effects on VTD” |
| E68 | T1 | C vs null | O_vtr | Higher vs lower image quality |  | association |  | Table I | In Ad creation task, Human-Human on View-through rate, for Higher vs lower image quality. | p. 53 ✗ “Image effects on VTR” |
| E69 | T1 | C vs null | O_cpc | Higher vs lower text quality |  | association |  | Table 3 | In Ad creation task, Human-Human on Cost-per-click, for Higher vs lower text quality. | p. 25 ✗ “Text effects on CPC” |
| E70 | T1 | C vs null | O_ctr | Higher vs lower text quality |  | association |  | Table 3 | In Ad creation task, Human-Human on Click-through rate, for Higher vs lower text quality. | p. 24 ✓ “Text quality increased CTR by a small but statistically significant 0.007%.” |
| E71 | T1 | C vs null | O_vtd | Higher vs lower text quality |  | association |  | Table 3, Table I | In Ad creation task, Human-Human on View-through duration, for Higher vs lower text quality. | p. 24 ✓ “text quality was associated with longer viewing duration” |
| E72 | T1 | C vs null | O_vtr | Higher vs lower text quality |  | association |  | Table I | In Ad creation task, Human-Human on View-through rate, for Higher vs lower text quality. | p. 53 ✗ “Text effects on VTR” |
| E73 | T1 | C vs null | O_cpc | Higher vs lower estimated click likelihood |  | association |  | Table 3 | In Ad creation task, Human-Human on Cost-per-click, for Higher vs lower estimated click likelihood. | p. 25 ✗ “Click effects on CPC” |
| E74 | T1 | C vs null | O_ctr | Higher vs lower estimated click likelihood |  | association |  | Table 3 | In Ad creation task, Human-Human on Click-through rate, for Higher vs lower estimated click likelihood. | p. 25 ✗ “Click effects on CTR” |
| E75 | T1 | C vs null | O_vtd | Higher vs lower estimated click likelihood |  | association |  | Table 3, Table I | In Ad creation task, Human-Human on View-through duration, for Higher vs lower estimated click likelihood. | p. 25 ✗ “Click effects on VTD” |
| E76 | T1 | C vs null | O_vtr | Higher vs lower estimated click likelihood |  | association |  | Table I | In Ad creation task, Human-Human on View-through rate, for Higher vs lower estimated click likelihood. | p. 53 ✗ “Click effects on VTR” |
| E77 | T1 | C vs null | O_text_human | Higher vs lower human copy edits |  | association |  | Table G | In Ad creation task, Human-Human on Human rating of text quality, for Higher vs lower human copy edits. | p. 51 ✗ “Human Copy Edits effects on Text” |
| E78 | T1 | T1 vs C | O_text_human | Higher vs lower human copy edits |  | interaction |  | Table G | In Ad creation task, Human-AI versus Human-Human on Human rating of text quality, for Higher vs lower human copy edits. | p. 51 ✗ “Human Copy Edits×(H-AI) effects on Text” |
| E79 | T1 | C vs null | O_image_human | Higher vs lower human copy edits |  | association |  | Table G | In Ad creation task, Human-Human on Human rating of image quality, for Higher vs lower human copy edits. | p. 51 ✗ “Human Copy Edits effects on Image” |
| E80 | T1 | T1 vs C | O_image_human | Higher vs lower human copy edits |  | interaction |  | Table G | In Ad creation task, Human-AI versus Human-Human on Human rating of image quality, for Higher vs lower human copy edits. | p. 51 ✗ “Human Copy Edits×(H-AI) effects on Image” |
| E81 | T1 | C vs null | O_click_human | Higher vs lower human copy edits |  | association |  | Table G | In Ad creation task, Human-Human on Human rating of estimated click likelihood, for Higher vs lower human copy edits. | p. 51 ✗ “Human Copy Edits effects on Click” |
| E82 | T1 | T1 vs C | O_click_human | Higher vs lower human copy edits |  | interaction |  | Table G | In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood, for Higher vs lower human copy edits. | p. 51 ✗ “Human Copy Edits×(H-AI) effects on Click” |
| E83 | T1 | C vs null | O_text_human | Higher vs lower human image edits |  | association |  | Table G | In Ad creation task, Human-Human on Human rating of text quality, for Higher vs lower human image edits. | p. 51 ✗ “Human Image Edits effects on Text” |
| E84 | T1 | T1 vs C | O_text_human | Higher vs lower human image edits |  | interaction |  | Table G | In Ad creation task, Human-AI versus Human-Human on Human rating of text quality, for Higher vs lower human image edits. | p. 51 ✗ “Human Image Edits×(H-AI) effects on Text” |
| E85 | T1 | C vs null | O_image_human | Higher vs lower human image edits |  | association |  | Table G | In Ad creation task, Human-Human on Human rating of image quality, for Higher vs lower human image edits. | p. 51 ✗ “Human Image Edits effects on Image” |
| E86 | T1 | T1 vs C | O_image_human | Higher vs lower human image edits |  | interaction |  | Table G | In Ad creation task, Human-AI versus Human-Human on Human rating of image quality, for Higher vs lower human image edits. | p. 51 ✗ “Human Image Edits×(H-AI) effects on Image” |
| E87 | T1 | C vs null | O_click_human | Higher vs lower human image edits |  | association |  | Table G | In Ad creation task, Human-Human on Human rating of estimated click likelihood, for Higher vs lower human image edits. | p. 51 ✗ “Human Image Edits effects on Click” |
| E88 | T1 | T1 vs C | O_click_human | Higher vs lower human image edits |  | interaction |  | Table G | In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood, for Higher vs lower human image edits. | p. 51 ✗ “Human Image Edits×(H-AI) effects on Click” |
| E89 | T1 | C vs null | O_text_ai | Higher vs lower human copy edits |  | association |  | Table H | In Ad creation task, Human-Human on AI rating of text quality, for Higher vs lower human copy edits. | p. 52 ✗ “Human Copy Edits effects on Text AI” |
| E90 | T1 | T1 vs C | O_text_ai | Higher vs lower human copy edits |  | interaction |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of text quality, for Higher vs lower human copy edits. | p. 52 ✗ “Human Copy Edits×(H-AI) effects on Text AI” |
| E91 | T1 | C vs null | O_image_ai | Higher vs lower human copy edits |  | association |  | Table H | In Ad creation task, Human-Human on AI rating of image quality, for Higher vs lower human copy edits. | p. 52 ✗ “Human Copy Edits effects on Image AI” |
| E92 | T1 | T1 vs C | O_image_ai | Higher vs lower human copy edits |  | interaction |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of image quality, for Higher vs lower human copy edits. | p. 52 ✗ “Human Copy Edits×(H-AI) effects on Image AI” |
| E93 | T1 | C vs null | O_click_ai | Higher vs lower human copy edits |  | association |  | Table H | In Ad creation task, Human-Human on AI rating of estimated click likelihood, for Higher vs lower human copy edits. | p. 52 ✗ “Human Copy Edits effects on Click AI” |
| E94 | T1 | T1 vs C | O_click_ai | Higher vs lower human copy edits |  | interaction |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of estimated click likelihood, for Higher vs lower human copy edits. | p. 52 ✗ “Human Copy Edits×(H-AI) effects on Click AI” |
| E95 | T1 | C vs null | O_text_ai | Higher vs lower human image edits |  | association |  | Table H | In Ad creation task, Human-Human on AI rating of text quality, for Higher vs lower human image edits. | p. 52 ✗ “Human Image Edits effects on Text AI” |
| E96 | T1 | T1 vs C | O_text_ai | Higher vs lower human image edits |  | interaction |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of text quality, for Higher vs lower human image edits. | p. 52 ✗ “Human Image Edits×(H-AI) effects on Text AI” |
| E97 | T1 | C vs null | O_image_ai | Higher vs lower human image edits |  | association |  | Table H | In Ad creation task, Human-Human on AI rating of image quality, for Higher vs lower human image edits. | p. 52 ✗ “Human Image Edits effects on Image AI” |
| E98 | T1 | T1 vs C | O_image_ai | Higher vs lower human image edits |  | interaction |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of image quality, for Higher vs lower human image edits. | p. 52 ✗ “Human Image Edits×(H-AI) effects on Image AI” |
| E99 | T1 | C vs null | O_click_ai | Higher vs lower human image edits |  | association |  | Table H | In Ad creation task, Human-Human on AI rating of estimated click likelihood, for Higher vs lower human image edits. | p. 52 ✗ “Human Image Edits effects on Click AI” |
| E100 | T1 | T1 vs C | O_click_ai | Higher vs lower human image edits |  | interaction |  | Table H | In Ad creation task, Human-AI versus Human-Human on AI rating of estimated click likelihood, for Higher vs lower human image edits. | p. 52 ✗ “Human Image Edits×(H-AI) effects on Click AI” |

## b. The exhibits as printed

### Table 1 (p. 16) — Randomization checks

Cells found on the page: 26/26 (table_cells).

| Variables | All | Human-AI | Human-Human | t-statistic (SE) | p-value |
|---|---|---|---|---|---|
| Individuals | 2234 | 1258 | 976 | – | – |
| Teams | 1751 | 1258 | 493 | – | – |
| Gender (% Male) | 50.8% | 50.4% | 51.3% | -0.438 (0.021) | 0.661 |
| Age | 42±14 | 43±15 | 42±14 | 1.296 (0.608) | 0.195 |
| Full-Time | 47.7% | 48.5% | 46.7% | 0.830 (0.021) | 0.407 |
| Part-Time | 14.6% | 13.4% | 16.2% | -1.883 (0.015) | 0.060 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. For t-statistics, gender is coded as 1 for male and 0 for female, and employment status is 1 for the listed category. Balance checks for Big Five personality traits appear in Table A.

### Table 2 (p. 22) — Collaborating with AI agents improves productivity and text quality but lowers image quality (i.e., ajagged frontier), and decreases output diversity.

Cells found on the page: 25/25 (table_cells).

|  | Productivity | Text | Image | Click | Output Diversity |
|---|---|---|---|---|---|
| Intercept | 4.601 ∗∗∗ | 5.011∗∗∗ | 4.666∗∗∗ | 3.698∗∗∗ | 0.303∗∗∗ |
| Intercept (SE) | (0.346) | (0.038) | (0.034) | (0.035) | (0.010) |
| Human-AI | 1.954 ∗∗∗ | 0.327∗∗∗ | -0.133∗∗∗ | -0.013 | -0.094 ∗∗∗ |
| Human-AI (SE) | (0.197) | (0.024) | (0.021) | (0.021) | (0.006) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2234 | 45803 | 45803 | 45803 | 2034 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001.Productivityis the number of submissions by participants.Text,Image,Clickare human ratings (7-point scale) with standard errors clustered at the ad level.Output Diversityis cosine distance to treatment centroid (higher is more diverse). Robust standard errors account for heteroskedasticity. Full ratings model with covariates appears in Table G.

### Table 3 (p. 25) — In the field experiment, higher image quality reduces cost-per-click while higher text quality increases click-through rate and view-through duration.

Cells found on the page: 33/33 (table_cells).

|  | CPC ($) | CTR (%) | VTD (log-sec) |
|---|---|---|---|
| Intercept | 11.628 ∗∗∗ | -0.028∗ | 0.000 |
| Intercept (SE) | (0.705) | (0.013) | (0.121) |
| Human-AI | 0.122 | -0.000 | 0.002 |
| Human-AI (SE) | (0.213) | (0.004) | (0.038) |
| Image | -0.290 ∗ | 0.002 | -0.002 |
| Image (SE) | (0.132) | (0.003) | (0.023) |
| Text | -0.149 | 0.007 ∗∗∗ | 0.037† |
| Text (SE) | (0.116) | (0.002) | (0.019) |
| Click | 0.209 | -0.002 | -0.008 |
| Click (SE) | (0.148) | (0.003) | (0.027) |
| Spend | Yes | Yes | Yes |
| Campaign RE | Yes | Yes | Yes |
| Observations | 1822 | 1962 | 4997 |

*Notes:* Notes: †p<0.1, ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001.Spendis controlled to account for auto-bidding.Campaign RErepresents campaign random effects.CPCexcludes ads with zero clicks. Robust standard errors account for heteroskedasticity.

### Table 4 (p. 26) — Collaborating with AI agents increases communication, with more task-oriented and less interpersonal messages. It also decreases direct edits to the ad copy while increasing the delegation to the AI agents.

Cells found on the page: 25/25 (table_cells).

|  | Count | Task-Oriented | Interpersonal | Copy Edits | Delegation |
|---|---|---|---|---|---|
| Intercept | 20.296 ∗∗∗ | 0.362∗∗∗ | 0.580∗∗∗ | 1676.458∗∗∗ | 0.478∗∗∗ |
| Intercept (SE) | (1.450) | (0.014) | (0.015) | (57.646) | (0.018) |
| Human-AI | 12.580 ∗∗∗ | 0.090∗∗∗ | -0.107∗∗∗ | -1032.406∗∗∗ | 0.083∗∗∗ |
| Human-AI (SE) | (0.843) | (0.008) | (0.008) | (33.588) | (0.010) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2234 | 2234 | 2234 | 2234 | 2233 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001.Countis the number of messages sent by a participant. Task-orientedis the fraction of messages labeled ascontentorprocess.Interpersonalis the fraction of messages labeled asemotionalorsocial.Copy editsare counts of text changes (i.e., text input events).Delegationis fraction of text work performed by partner. Robust standard errors account for heteroskedasticity.

### Table 5 (p. 29) — Recognition of AI partner moderates communication and task execution.

Cells found on the page: 45/45 (table_cells).

|  | Count | Task-Oriented | Interpersonal | Copy Edits | Delegation |
|---|---|---|---|---|---|
| Intercept | 17.069 ∗∗∗ | 0.371∗∗∗ | 0.584∗∗∗ | 1632.538∗∗∗ | 0.483∗∗∗ |
| Intercept (SE) | (1.552) | (0.017) | (0.017) | (69.997) | (0.020) |
| Human-AI×Recognition | 11.453 ∗∗∗ | 0.061∗∗∗ | -0.059∗∗ | 150.632∗ | 0.056∗ |
| Human-AI×Recognition (SE) | (1.676) | (0.018) | (0.019) | (66.080) | (0.023) |
| Human-AI | 3.280 ∗ | 0.044∗∗ | -0.066∗∗∗ | -1155.053∗∗∗ | 0.043∗ |
| Human-AI (SE) | (1.317) | (0.016) | (0.016) | (48.054) | (0.020) |
| Recognition | 3.904 ∗∗∗ | -0.011 | 0.007 | 53.490 | -0.012 |
| Recognition (SE) | (0.997) | (0.013) | (0.013) | (61.577) | (0.011) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2234 | 2228 | 2228 | 2234 | 2233 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001.Recognitionindicates whether the participant correctly identified their partner type.Countis the number of messages sent by a participant.Task-orientedis the fraction of messages labeled ascontentorprocess.Interpersonalis the fraction of messages labeled asemotionalorsocial.Copy editsare counts of text changes (i.e., text input events).Delegationis fraction of text work performed by partner. Robust standard errors account for heteroskedasticity.

### Table 6 (p. 30) — Communication style and task execution predicts performance differently in human-AI vs. human-human teams.

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Communication**

**Panel A: Communication**
|  | Productivity | Text | Image | Click | Output Diversity |
|---|---|---|---|---|---|
| Task-Oriented | -4.187 ∗∗∗ | -0.416∗ | -0.267∗ | -0.286∗ | 0.011 |
| Task-Oriented (SE) | (0.847) | (0.166) | (0.126) | (0.124) | (0.027) |
| Task-Oriented×H-AI | 4.693 ∗∗∗ | 0.746∗∗∗ | 0.506∗∗ | 0.584∗∗∗ | -0.035 |
| Task-Oriented×H-AI (SE) | (1.242) | (0.206) | (0.173) | (0.166) | (0.035) |
| Interpersonal | 4.247 ∗∗∗ | 0.269 | 0.211 | 0.194 | 0.014 |
| Interpersonal (SE) | (0.754) | (0.156) | (0.118) | (0.119) | (0.026) |
| Interpersonal×H-AI | -4.799 ∗∗∗ | -0.685∗∗∗ | -0.581∗∗∗ | -0.599∗∗∗ | 0.030 |
| Interpersonal×H-AI (SE) | (1.141) | (0.195) | (0.168) | (0.161) | (0.034) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2041 | 2041 | 2041 | 2041 | 2030 |

**Panel Panel B: Task Execution**

**Panel B: Task Execution**
|  | Productivity | Text | Image | Click | Output Diversity |
|---|---|---|---|---|---|
| Delegation | -1.382 ∗ | 0.302∗∗∗ | 0.132 | 0.178 ∗∗ | -0.083∗∗∗ |
| Delegation (SE) | (0.586) | (0.071) | (0.069) | (0.065) | (0.012) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 1222 | 1222 | 1222 | 1222 | 1222 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Panel A: both treatments; base coefficients are H-H. Panel B: H-AI only.Task-orientedis the fraction of messages labeled ascontentorprocess.Interpersonal is the fraction of messages labeled asemotionalorsocial.Delegationis fraction of text work performed by partner.Productivityis the number of submissions by participants.Text,Image,Click are human ratings (7-point scale) with standard errors clustered at the ad level.Output Diversityis cosine distance to treatment centroid (higher is more diverse). Robust standard errors account for heteroskedasticity.

### Table A (p. 46) — Big Five personality trait balance checks

Cells found on the page: 25/25 (table_cells).

| Trait | All | Human-AI | Human-Human | t-statistic (SE) | p-value |
|---|---|---|---|---|---|
| Openness | 0.71±0.20 | 0.71±0.21 | 0.72±0.19 | -0.869 (0.009) | 0.385 |
| Conscientiousness | 0.79±0.18 | 0.78±0.18 | 0.79±0.17 | -1.039 (0.008) | 0.299 |
| Extraversion | 0.56±0.21 | 0.55±0.21 | 0.56±0.21 | -0.949 (0.009) | 0.343 |
| Agreeableness | 0.70±0.22 | 0.70±0.21 | 0.69±0.23 | 0.473 (0.010) | 0.636 |
| Neuroticism | 0.48±0.23 | 0.49±0.24 | 0.47±0.22 | 1.589 (0.010) | 0.112 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Personality traits are normalized from a 7-point Likert scale.

### Table B (p. 47) — Productivity of human-AI and human-human teams.

Cells found on the page: 15/15 (table_cells).

|  | Team | Individual | Individual |
|---|---|---|---|
| Intercept | 7.623 ∗∗∗ | 3.850∗∗∗ | 4.601∗∗∗ |
| Intercept (SE) | (0.277) | (0.129) | (0.346) |
| Human-AI | -1.847 ∗∗∗ | 1.925∗∗∗ | 1.954∗∗∗ |
| Human-AI (SE) | (0.315) | (0.197) | (0.197) |
| Demographics | No | No | Yes |
| Observations | 1751 | 2234 | 2234 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Robust standard errors account for heteroskedasticity.

### Table C (p. 47) — Collaborating with AI reduces copy edits but increases image edits and AI image generations at the individual level.

Cells found on the page: 15/15 (table_cells).

|  | Copy Edits | Image Edits | AI Images |
|---|---|---|---|
| Intercept | 1676.458 ∗∗∗ | 28.397∗∗∗ | 6.067∗∗∗ |
| Intercept (SE) | (57.646) | (1.559) | (0.390) |
| Human-AI | -1032.406 ∗∗∗ | 6.592∗∗∗ | 0.328 |
| Human-AI (SE) | (33.588) | (0.931) | (0.219) |
| Demographics | Yes | Yes | Yes |
| Observations | 2234 | 2234 | 2234 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Robust standard errors account for heteroskedasticity.

### Table D (p. 48) — Collaborating with AI increases content-, process-, and feedback-related messages while decreasing social and emotional messages.

Cells found on the page: 25/25 (table_cells).

|  | Content | Process | Emotional | Social | Feedback |
|---|---|---|---|---|---|
| Intercept | 0.179 ∗∗∗ | 0.187∗∗∗ | 0.195∗∗∗ | 0.391∗∗∗ | 0.048∗∗∗ |
| Intercept (SE) | (0.012) | (0.010) | (0.010) | (0.013) | (0.005) |
| Human-AI | 0.048 ∗∗∗ | 0.040∗∗∗ | -0.044∗∗∗ | -0.067∗∗∗ | 0.022∗∗∗ |
| Human-AI (SE) | (0.006) | (0.006) | (0.005) | (0.007) | (0.003) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2228 | 2228 | 2228 | 2228 | 2228 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Robust standard errors account for heteroskedasticity.

### Table E (p. 49) — Individuals in Human-AI teams submit ads with more copy completed.

Cells found on the page: 15/15 (table_cells).

|  | Headline | Primary Text | Description |
|---|---|---|---|
| Intercept | 0.808 ∗∗∗ | 0.769∗∗∗ | 0.719∗∗∗ |
| Intercept (SE) | (0.025) | (0.026) | (0.027) |
| Human-AI | 0.150 ∗∗∗ | 0.169∗∗∗ | 0.161∗∗∗ |
| Human-AI (SE) | (0.014) | (0.014) | (0.015) |
| Demographics | Yes | Yes | Yes |
| Observations | 2234 | 2234 | 2234 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Robust standard errors account for heteroskedasticity.

### Table G (p. 51) — Human ratings of ads with full covariates.

Cells found on the page: 60/60 (table_cells).

|  | Text | Text | Image | Image | Click | Click |
|---|---|---|---|---|---|---|
| Intercept | 5.011 ∗∗∗ | 5.045∗∗∗ | 4.666∗∗∗ | 4.413∗∗∗ | 3.698∗∗∗ | 3.539∗∗∗ |
| Intercept (SE) | (0.038) | (0.048) | (0.034) | (0.045) | (0.035) | (0.044) |
| Human-AI | 0.327 ∗∗∗ | 0.432∗∗∗ | -0.133∗∗∗ | -0.165∗∗∗ | -0.013 | 0.027 |
| Human-AI (SE) | (0.024) | (0.052) | (0.021) | (0.044) | (0.021) | (0.044) |
| # Submissions |  | -0.028 ∗∗∗ |  | -0.012∗∗∗ |  | -0.018∗∗∗ |
| # Submissions (SE) |  | (0.002) |  | (0.001) |  | (0.001) |
| # AI Images Generated |  | 0.008 ∗∗∗ |  | 0.029∗∗∗ |  | 0.023∗∗∗ |
| # AI Images Generated (SE) |  | (0.002) |  | (0.002) |  | (0.002) |
| # Human Messages |  | 0.004 ∗∗∗ |  | 0.002∗∗∗ |  | 0.002∗∗∗ |
| # Human Messages (SE) |  | (0.000) |  | (0.000) |  | (0.000) |
| # Human Copy Edits |  | 0.140 ∗∗∗ |  | 0.042∗∗ |  | 0.080∗∗∗ |
| # Human Copy Edits (SE) |  | (0.017) |  | (0.014) |  | (0.015) |
| # Human Copy Edits×(H-AI) |  | -0.032 |  | -0.001 |  | -0.019 |
| # Human Copy Edits×(H-AI) (SE) |  | (0.027) |  | (0.027) |  | (0.026) |
| # Human Image Edits |  | -2.165 ∗ |  | -1.054 |  | -0.664 |
| # Human Image Edits (SE) |  | (0.893) |  | (0.704) |  | (0.722) |
| # Human Image Edits×(H-AI) |  | 2.255 ∗ |  | 2.072∗ |  | 1.832∗ |
| # Human Image Edits×(H-AI) (SE) |  | (1.004) |  | (0.822) |  | (0.827) |
| Demographics | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 45803 | 45803 | 45803 | 45803 | 45803 | 45803 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Standard errors are clustered at the ad level. Copy and image edits are per thousand.

### Table H (p. 52) — AI ratings of ads with full covariates.

Cells found on the page: 60/60 (table_cells).

|  | Text | Text | Image | Image | Click | Click |
|---|---|---|---|---|---|---|
| Intercept | 5.463 ∗∗∗ | 5.396∗∗∗ | 6.494∗∗∗ | 6.369∗∗∗ | 5.281∗∗∗ | 5.253∗∗∗ |
| Intercept (SE) | (0.026) | (0.038) | (0.026) | (0.034) | (0.022) | (0.032) |
| Human-AI | 0.128 ∗∗∗ | 0.120∗∗∗ | -0.011 | -0.114 ∗∗∗ | 0.071∗∗∗ | 0.040 |
| Human-AI (SE) | (0.015) | (0.031) | (0.015) | (0.030) | (0.013) | (0.027) |
| # Submissions |  | -0.013 ∗∗∗ |  | -0.010∗∗∗ |  | -0.008∗∗∗ |
| # Submissions (SE) |  | (0.001) |  | (0.001) |  | (0.001) |
| # AI Images Generated |  | 0.024 ∗∗∗ |  | 0.029∗∗∗ |  | 0.020∗∗∗ |
| # AI Images Generated (SE) |  | (0.001) |  | (0.001) |  | (0.001) |
| # Human Messages |  | 0.003 ∗∗∗ |  | 0.002∗∗∗ |  | 0.001∗∗∗ |
| # Human Messages (SE) |  | (0.000) |  | (0.000) |  | (0.000) |
| # Human Copy Edits |  | -0.004 |  | -0.005 |  | -0.025 ∗ |
| # Human Copy Edits (SE) |  | (0.011) |  | (0.010) |  | (0.010) |
| # Human Copy Edits×(H-AI) |  | -0.038 ∗ |  | 0.004 |  | -0.061 ∗∗∗ |
| # Human Copy Edits×(H-AI) (SE) |  | (0.018) |  | (0.018) |  | (0.016) |
| # Human Image Edits |  | -1.460 ∗∗ |  | -1.909∗∗∗ |  | -1.259∗∗ |
| # Human Image Edits (SE) |  | (0.527) |  | (0.446) |  | (0.425) |
| # Human Image Edits×(H-AI) |  | 0.342 |  | 2.381 ∗∗∗ |  | 0.999∗ |
| # Human Image Edits×(H-AI) (SE) |  | (0.581) |  | (0.507) |  | (0.477) |
| Demographics | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 11024 | 11024 | 11024 | 11024 | 11024 | 11024 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Standard errors are clustered at the ad level. Copy and image edits are per thousand.

### Table I (p. 53) — Effects on view-through rate (VTR) and view-through duration (VTD) from the field study.

Cells found on the page: 60/60 (table_cells).

|  | VTR | VTR | VTR | VTD (log-sec) | VTD (log-sec) | VTD (log-sec) |
|---|---|---|---|---|---|---|
| Intercept | 0.000 | -0.000 | -0.000 | 0.518 ∗∗∗ | 0.000 | 0.000 |
| Intercept (SE) | (0.006) | (0.012) | (0.012) | (0.053) | (0.119) | (0.121) |
| Human-AI | 0.001 | -0.000 |  | 0.012 | 0.002 |  |
| Human-AI (SE) | (0.004) | (0.004) |  | (0.037) | (0.038) |  |
| Click |  | -0.000 | -0.000 |  | -0.008 | -0.008 |
| Click (SE) |  | (0.003) | (0.003) |  | (0.027) | (0.027) |
| Image |  | -0.003 | -0.003 |  | -0.002 | -0.002 |
| Image (SE) |  | (0.002) | (0.002) |  | (0.023) | (0.023) |
| Text |  | 0.002 | 0.002 |  | 0.037 † | 0.037† |
| Text (SE) |  | (0.002) | (0.002) |  | (0.019) | (0.019) |
| Spend | 0.001 ∗∗∗ | 0.001∗∗∗ | 0.001∗∗∗ | -0.001 | 0.004 ∗ | 0.004∗ |
| Spend (SE) | (0.000) | (0.000) | (0.000) | (0.002) | (0.002) | (0.002) |
| Campaign RE | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 4997 | 4997 | 4997 | 4997 | 4997 | 4997 |

*Notes:* Notes: †p<0.1, ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Campaign RE represents campaign random effects.

### Figure 1 (p. 13) — The Pairit platform. On the left is the task panel, and on the right is the chat panel. In the human-human condition, chat messages and edits on the task panel (including text edits, image selections, and AI image generations) are synchronized in real-time. In the human-AI condition, the participant chats with an AI agent with full context of the user interface (UI; see Section 3.2), and the AI can edit text, select images, and generate AI images.

Screenshot of the experimental platform's user interface.

### Figure 2 (p. 14) — Overview of methods. (A) Participants are randomized into collaborating with another participant or an AI agent. (B) Participants collaborate with another participant or an AI agent to produce ads in a real-time collaborative workspace.

Diagram showing study design and workflow.

### Figure F (p. 50) — The user interface for the ad quality survey.

Screenshot of the ad quality survey interface.

### Numbers stated in the text

- p. 2 ✓ “For example, large language models (LLMs) decreased the average time taken for mid-level professional writing tasks by 40% and increased output quality by 18% (Noy and Zhang, 2023).” — Impact of LLMs on professional writing tasks
- p. 2 ✓ “For job seekers, AI assistance with resumes increased job hiring by an average of 8% (Wiles et al., 2023), and for customer support workers, AI assistance increased productivity by an average of 14% (Brynjolfsson et al., 2023).” — Effect of AI assistance on job hiring and productivity
- p. 2 ✓ “In a study reviewing over 106 papers, Vaccaro et al. (2024) showed that human-AI groups outperformed humans alone in 85% of the studies.” — Proportion of studies where human-AI groups outperformed humans
- p. 4 ✓ “A total of 2,234 participants, representative of the U.S. population, were recruited through Prolific and randomly assigned to human-human or human-AI teams using the Pairit platform.” — Total number of recruited participants
- p. 4 ✓ “This process was fully recorded, resulting in a dataset including 11,024 ads, 182,607 messages, 1,889,559 text edits, 62,119 image edits, and 10,074 AI-generated images, offering an unprecedented level of detail with which to understand work processes, communication, productivity and output quality.” — Dataset statistics from the experiment
- p. 4 ✓ “We found evidence of all three effects in our agentic setting: human-AI teams produced 50% more ads per worker, higher-quality text, and more homogeneous outputs, while human-human teams produced higher-quality images.” — Effect of human-AI collaboration on productivity
- p. 5 ✓ “In mining the rich collaboration data produced byPairit, we found individuals in human-AI teams sent 62% more messages than those in human-human teams.” — Increase in messages sent by human-AI teams
- p. 5 ✓ “Furthermore, human-AI teams sent 25% morecontent-andprocess-oriented messages, especially messages containing suggestions, instructions, prioritization, and planning.” — Increase in task-oriented messages in human-AI teams
- p. 5 ✓ “Conversely, human-human teams sent 18% moresocialandemotionalmessages, including messages that expressed rapport building, self-assessment, and concern.” — Increase in social and emotional messages in human-human teams
- p. 5 ✓ “We also tracked work process changes: human-AI teams made 62% fewer direct edits to the copy and delegated 17% more work to their AI partners.” — Changes in edit counts and delegation in human-AI teams
- p. 12 ✓ “The agent is prompted every 10 seconds whether to engage in action.” — Frequency of AI agent prompt for action
- p. 14 ✓ “In the human-AI condition, a participant joined a simulated queue, in which they waited for a random amount of time between 1 and 5 seconds, after which they were paired with an AI agent.” — Queue wait time for human-AI condition
- p. 14 ✓ “After participants were paired with each other, they answered a 10-item survey, on a 7-point Likert scale, to measure their Big Five personality traits (Rammstedt and John, 2007).” — Survey structure for pre-task assessment
- p. 14 ✓ “The participants had 40 minutes to submit as many ads as they could produce.” — Time allotted for the ad creation task
- p. 15 ✓ “We pre-registered a sample of 2,500 participants from Prolific (www.prolific.com) based in the US, with representative stratification across gender and ethnicity.” — Pre-registered sample size
- p. 15 ✓ “Of the 2,500 participants who entered, 23 did not enter the matching queue (see Section 3.3 for details) and were removed from the study.” — Number of participants excluded for not entering the matching queue
- p. 15 ✓ “A further 167 participants quit the study or were timed out before they were matched to a partner.” — Number of participants who quit or timed out
- p. 15 ✓ “In 83 human-human sessions (14% of HH teams), the matched partner did not complete the task due to dropout or timeout.” — Number of sessions excluded due to partner dropout
- p. 15 ✓ “Because these sessions do not represent collaborative work and submissions required confirmation by both participants, we exclude them from all analyses, yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” — Final sample size after exclusions
- p. 15 ✓ “The study was conducted from October 15 to 18, 2024, and took a median of 46.32 minutes to complete.” — Median completion time of the study
- p. 16 ✓ “In total, the dataset includes 2,234 participants, 1,751 teams, 11,024 display ad submissions, 182,607 messages, 62,119 edits on images, 1,889,559 edits on ad copy, and 10,074 AI-generated images.” — Summary statistics of the collected dataset
- p. 16 ✓ “To incentivize participants to create high-quality ads, we informed them that they were eligible for additional $100 prizes based on the quantity and quality of the ads they submitted, as well as the performance of the ads in the marketing field experiment.” — Incentive prize amount
- p. 17 ✓ “To obtain human ratings of ad quality, we recruited a separate sample of 1,995 participants from Prolific based in the US, with representative stratification across gender, age, and ethnicity.” — Sample size for human ratings of ad quality
- p. 17 ✓ “Of these participants, 5 dropped out before submitting their surveys, resulting in a dropout rate of 0.42%.” — Dropout rate in the quality rating survey
- p. 17 ✓ “This evaluation was conducted from November 7 to 9, 2024, and took a median of 16.47 minutes to complete.” — Median completion time for the quality rating survey
- p. 17 ✓ “To obtain ratings for all ads while avoiding survey fatigue, we created a random sample, with random order, of 40 ads per participant.” — Number of ads rated per participant
- p. 17 ✓ “To ensure that each ad received at least 3 ratings, we produced a set of 1,300 samples.” — Number of samples produced for quality ratings
- p. 18 ✓ “We obtained a sample of 2,000 ads from a total of 11,138 ads, sampling between one and two ads from each of the 1,751 teams.” — Sample size of ads for the field evaluation
- p. 18 ✓ “We removed 8 ads that potentially violated moderation policies (due to the inclusion ofe.g.violence, sexual, or drug content).” — Number of ads removed for policy violations
- p. 18 ✓ “Consistent with other analyses, field analyses exclude 37 ads from human-human sessions where one partner did not complete the collaboration.” — Number of ads excluded from human-human sessions
- p. 19 ✓ “To prevent overlapping audience targeting, we assigned five unique ads to each of 400 campaigns, structuring them as 5-ad split tests within individual campaigns (noting the platform’s limit of five split tests per campaign).” — Ad allocation in the field experiment campaigns
- p. 19 ✓ “To further ensure no overlap across campaigns, we allocated a random set of 133 ZIP codes to each campaign, selecting ZIP codes with populations between 10,000 and 100,000.” — Number of ZIP codes allocated per campaign
- p. 19 ✓ “We tested the robustness of this allocation across ZIP codes by conducting one-way ANOV A on population and income, yielding non-significant results:F(399,53199) =0.954 , p=0.734 for population, andF(399,53199) =0.973,p=0.636 for income.” — ANOVA test results for ZIP code allocation robustness
- p. 19 ✓ “Due to platform limits in running separate ad campaigns, we ran 50 ad campaigns for two days at a time.” — Number of campaigns run simultaneously and duration
- p. 21 ✓ “For human-AI teams, we detect AI-generated content by identifying large text jumps (simultaneous edits of more than 10 characters), which is how the AI produced the content compared to the human editing incrementally.” — Threshold for detecting AI-generated text edits
- p. 21 ✓ “This analysis is restricted to users who submitted at least one ad with text content ( N=2,034 of 2,234 participants).” — Number of users included in the output diversity analysis
- p. 23 ✓ “Using cosine distance to treatment centroids as a measure of output diversity (Table 2), human-AI teams produce outputs that are closer to their condition centroid than human-human teams (β=−0.094 , p<0.001 ), indicating a homogenization of teams outputs (Chen and Chan, 2024; Padmakumar and He, 2024).” — Effect of human-AI collaboration on output diversity
- p. 24 ✓ “Our ad campaigns generated 4,932,373 impressions and 7,546 clicks over 20 days.” — Total impressions and clicks from the field experiment
- p. 24 ✓ “Ads with stronger image quality significantly reduced CPC by $0.29 or 2.5%.” — Effect of image quality on cost-per-click
- p. 24 ✓ “Text quality increased CTR by a small but statistically significant 0.007%.” — Effect of text quality on click-through rate
- p. 25 ✓ “On average, one point higher text quality ratings were associated with approximately 4% longer view-through duration.” — Effect of text quality on view-through duration
- p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” — Difference in manual edit counts for human-AI teams
- p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams (β=0.084 , p<0.001 ), a 17% increase.” — Delegation rate in human-AI compared to human-human teams
- p. 28 ✓ “First, participants in the human-AI treatment group were highly accurate in identifying their partner as AI (94.5%), while human-human group participants were relatively less accurate (57.6%).” — Accuracy of recognizing AI vs human partners
- p. 28 ✓ “Participants who correctly identified their partner as an AI agent sent more messages (β3 =11.453 , p<0.001 ), with a higher proportion of task-oriented messages ( β3 =0.061 , p<0.001 ) and a lower proportion of interpersonal messages (β3 =−0.059 , p<0.01 ).” — Effect of partner recognition on communication style
- p. 28 ✓ “They also delegated more (β3 =0.056 , p<0.05 ) and, despite making far fewer direct copy edits overall in human-AI teams (β1 =−1155 , p<0.001 ), made slightly more edits than participants who did not correctly identify their partner (β3 =150.6 , p<0.05 ), suggesting that recognition may prompt greater oversight of AI-generated content.” — Effect of partner recognition on delegation and edits
- p. 28 ✓ “In human-human teams, task-oriented communication is negatively associated with productivity (β=−4.19 , p<0.001 ), text quality ( β=−0.416 , p<0.05 ), and image quality ( β=−0.267 , p<0.05 ).” — Negative effects of task-oriented communication in human-human teams
- p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity (β=4.69 , p<0.001 ) and ad quality when working with AI (β=0.746 , p<0.001 for text; β=0.506 , p<0.01 for image; β=0.584 , p<0.001 for click).” — Positive effects of task-oriented communication in human-AI teams
- p. 28 ✓ “In contrast, while interpersonal communication is positively associated with productivity in human-human teams (β=4.25 , p<0.001 ), it is negatively associated with productivity (β=−4.80 , p<0.001 ) and ad quality in human-AI teams ( β=−0.685 , p<0.001 for text; β=−0.581 , p<0.001 for image; β=−0.599 , p<0.001 for click).” — Contrasting effects of interpersonal communication across team types
- p. 29 ✓ “Delegation also reduces output diversity ( β=−0.083 , p<0.001 ), explaining the diversity collapse observed in human-AI teams.” — Effect of delegation on output diversity
- p. 29 ✓ “Notably, delegation is associated with lower productivity (β=−1.38 , p<0.05 ), perhaps because excessive delegators are less engaged overall.” — Effect of delegation on productivity
- p. 32 ✓ “The asymmetry in recognition accuracy (94.5% in human-AI teams versus 57.6% in human-human teams) suggests that AI communication patterns are distinctive and detectable, which may itself shape how humans calibrate their collaborative strategies.” — Asymmetry in partner recognition accuracy
- p. 34 ✓ “In our experiment, this capability allowed us to analyze 182,607 messages, 1,889,559 text edits, 62,119 image edits, and 10,074 AI-generated images, revealing nuanced patterns such as how AI-driven suggestions shifted human effort from direct text editing to instructional messaging.” — Scale of collaboration data analyzed
- p. 34 ✓ “Although human-AI teams produce fewer total submissions than human-human teams, the 50% increase in individual productivity suggests that AI can serve as a partial substitute for additional personnel in certain contexts.” — Increase in individual productivity in human-AI teams
- p. 38 ✓ “First, human-AI teams achieved 50% higher productivity per worker, suggesting that AI agents can substitute for human collaborators.” — Individual productivity gains in human-AI teams

## c. The estimates mapped to the estimands

### E1 — In Ad creation task, Human-AI versus Human-Human on Team submissions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table B, col Team, row Human-AI | Linear regression without demographics. |  | 7.623 |  |  |  |  | 1751 | -1.847 *** | -1.847 | regression_coefficient | submissions | 0.315 |  |  |  |  |  | p. 47 ✓ “Human-AI -1.847 ∗∗∗ (0.315)” | p. 34 ✓ “Although human-AI teams produce fewer total submissions than human-human teams, the 50% increase in individual productivity suggests that AI can serve as a partial substitute for additional personnel in certain contexts.” |

*Why E1_main is the main estimate:* Main estimate of team productivity in the text and appendix.

### E2 — In Ad creation task, Human-AI versus Human-Human on Individual submissions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 2, col Productivity, row Human-AI | Linear regression with demographic controls. |  | 4.601 |  |  |  |  | 2234 | 1.954 *** | 1.954 | regression_coefficient | submissions | 0.197 |  |  |  |  |  | p. 22 ✓ “Human-AI 1.954 ∗∗∗ (0.197)” | p. 21 ✓ “Participants in human-AI teams submitted 50% more ads per worker, per unit time than their counterparts in human-human teams, with results consistent when demographic controls are added (Table 2).” |
| E2_supporting | supporting | Table B, col Individual, row Human-AI | Linear regression without demographics. |  | 3.85 |  |  |  |  | 2234 | 1.925*** | 1.925 | regression_coefficient | submissions | 0.197 |  |  |  |  |  | p. 47 ✓ “Human-AI 1.925∗∗∗ (0.197)” | p. 38 ✓ “First, human-AI teams achieved 50% higher productivity per worker, suggesting that AI agents can substitute for human collaborators.” |

*Why E2_main is the main estimate:* Main table with preferred controls.

### E3 — In Ad creation task, Human-AI versus Human-Human on Human rating of text quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 2, col Text, row Human-AI | Linear regression with demographic controls. |  | 5.011 |  |  |  |  | 45803 | 0.327*** | 0.327 | regression_coefficient | points | 0.024 |  |  |  |  | ad | p. 22 ✓ “Human-AI 0.327∗∗∗ (0.024)” |  |
| E3_robustness | robustness | Table G, col Text, row Human-AI | Linear regression with full covariates including work process. |  | 5.045 |  |  |  |  | 45803 | 0.432*** | 0.432 | regression_coefficient | points | 0.052 |  |  |  |  | ad | p. 51 ✓ “Human-AI 0.432∗∗∗ (0.052)” |  |

*Why E3_main is the main estimate:* Main table with preferred controls.

### E4 — In Ad creation task, Human-AI versus Human-Human on Human rating of image quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 2, col Image, row Human-AI | Linear regression with demographic controls. |  | 4.666 |  |  |  |  | 45803 | -0.133*** | -0.133 | regression_coefficient | points | 0.021 |  |  |  |  | ad | p. 22 ✓ “Human-AI -0.133∗∗∗ (0.021)” |  |
| E4_robustness | robustness | Table G, col Image, row Human-AI | Linear regression with full covariates including work process. |  | 4.413 |  |  |  |  | 45803 | -0.165*** | -0.165 | regression_coefficient | points | 0.044 |  |  |  |  | ad | p. 51 ✓ “Human-AI -0.165∗∗∗ (0.044)” |  |

*Why E4_main is the main estimate:* Main table with preferred controls.

### E5 — In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 2, col Click, row Human-AI | Linear regression with demographic controls. |  | 3.698 |  |  |  |  | 45803 | -0.013 | -0.013 | regression_coefficient | points | 0.021 |  |  |  |  | ad | p. 22 ✓ “Human-AI -0.013 (0.021)” |  |
| E5_robustness | robustness | Table G, col Click, row Human-AI | Linear regression with full covariates including work process. |  | 3.539 |  |  |  |  | 45803 | 0.027 | 0.027 | regression_coefficient | points | 0.044 |  |  |  |  | ad | p. 51 ✓ “Human-AI 0.027 (0.044)” |  |

*Why E5_main is the main estimate:* Main table with preferred controls.

### E6 — In Ad creation task, Human-AI versus Human-Human on Output diversity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 2, col Output Diversity, row Human-AI | Linear regression with demographic controls. |  | 0.303 |  |  |  |  | 2034 | -0.094 *** | -0.094 | regression_coefficient | outcome_units | 0.006 |  |  | <0.001 |  |  | p. 22 ✓ “Human-AI -0.094 ∗∗∗ (0.006)” | p. 23 ✓ “Using cosine distance to treatment centroids as a measure of output diversity (Table 2), human-AI teams produce outputs that are closer to their condition centroid than human-human teams (β=−0.094 , p<0.001 )” |

*Why E6_main is the main estimate:* Main table with preferred controls.

### E7 — In Ad creation task, Human-AI versus Human-Human on Cost-per-click.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 3, col CPC ($), row Human-AI | Linear regression with covariates and campaign random effects. |  | 11.628 |  |  |  |  | 1822 | 0.122 | 0.122 | regression_coefficient | dollars | 0.213 |  |  |  |  |  | p. 25 ✓ “Human-AI 0.122 (0.213)” |  |

*Why E7_main is the main estimate:* Main table with preferred controls.

### E8 — In Ad creation task, Human-AI versus Human-Human on Click-through rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 3, col CTR (%), row Human-AI | Linear regression with covariates and campaign random effects. |  | -0.028 |  |  |  |  | 1962 | -0.000 | 0.0 | regression_coefficient | percentage points | 0.004 |  |  |  |  |  | p. 25 ✓ “Human-AI -0.000 (0.004)” |  |

*Why E8_main is the main estimate:* Main table with preferred controls.

### E9 — In Ad creation task, Human-AI versus Human-Human on View-through duration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 3, col VTD (log-sec), row Human-AI | Linear regression with full covariates, ln(y). |  | 0.0 |  |  |  |  | 4997 | 0.002 | 0.002 | regression_coefficient | log points | 0.038 |  |  |  |  |  | p. 25 ✓ “Human-AI 0.002 (0.038)” |  |
| E9_robustness | robustness | Table I, col VTD (log-sec), row Human-AI | Linear regression without image and text controls, ln(y). |  | 0.518 |  |  |  |  | 4997 | 0.012 | 0.012 | regression_coefficient | log points | 0.037 |  |  |  |  |  | p. 53 ✓ “Human-AI 0.012 (0.037)” |  |

*Why E9_main is the main estimate:* Main table with full covariates.

### E10 — In Ad creation task, Human-AI versus Human-Human on View-through rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table I, col VTR, row Human-AI | Linear regression without image and text controls. |  | 0.0 |  |  |  |  | 4997 | 0.001 | 0.001 | regression_coefficient | outcome_units | 0.004 |  |  |  |  |  | p. 53 ✓ “Human-AI 0.001 (0.004)” |  |
| E10_supporting | supporting | Table I, col VTR, row Human-AI | Linear regression with full covariates including image, click, and text. |  | 0.0 |  |  |  |  | 4997 | -0.000 | 0.0 | regression_coefficient | outcome_units | 0.004 |  |  |  |  |  | p. 53 ✓ “Human-AI -0.000 (0.004)” |  |

*Why E10_main is the main estimate:* Model with fewer endogenous covariates as main.

### E11 — In Ad creation task, Human-AI versus Human-Human on Message count.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 4, col Count, row Human-AI | Linear regression with demographic controls. |  | 20.296 |  |  |  |  | 2234 | 12.580 *** | 12.58 | regression_coefficient | messages | 0.843 |  |  |  |  |  | p. 26 ✓ “Human-AI 12.580 ∗∗∗ (0.843)” | p. 5 ✓ “In mining the rich collaboration data produced byPairit, we found individuals in human-AI teams sent 62% more messages than those in human-human teams.” |

*Why E11_main is the main estimate:* Main table with preferred controls.

### E12 — In Ad creation task, Human-AI versus Human-Human on Task-oriented messages.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 4, col Task-Oriented, row Human-AI | Linear regression with demographic controls. |  | 0.362 |  |  |  |  | 2234 | 0.090*** | 0.09 | regression_coefficient | outcome_units | 0.008 |  |  |  |  |  | p. 26 ✓ “Human-AI 0.090∗∗∗ (0.008)” | p. 5 ✓ “Furthermore, human-AI teams sent 25% morecontent-andprocess-oriented messages, especially messages containing suggestions, instructions, prioritization, and planning.” |

*Why E12_main is the main estimate:* Main table with preferred controls.

### E13 — In Ad creation task, Human-AI versus Human-Human on Interpersonal messages.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 4, col Interpersonal, row Human-AI | Linear regression with demographic controls. |  | 0.58 |  |  |  |  | 2234 | -0.107*** | -0.107 | regression_coefficient | outcome_units | 0.008 |  |  |  |  |  | p. 26 ✓ “Human-AI -0.107∗∗∗ (0.008)” | p. 5 ✓ “Conversely, human-human teams sent 18% moresocialandemotionalmessages, including messages that expressed rapport building, self-assessment, and concern.” |

*Why E13_main is the main estimate:* Main table with preferred controls.

### E14 — In Ad creation task, Human-AI versus Human-Human on Content messages.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table D, col Content, row Human-AI | Linear regression with demographic controls. |  | 0.179 |  |  |  |  | 2228 | 0.048 *** | 0.048 | regression_coefficient | outcome_units | 0.006 |  |  |  |  |  | p. 48 ✓ “Human-AI 0.048 ∗∗∗ (0.006)” |  |

*Why E14_main is the main estimate:* Main table with preferred controls.

### E15 — In Ad creation task, Human-AI versus Human-Human on Process messages.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table D, col Process, row Human-AI | Linear regression with demographic controls. |  | 0.187 |  |  |  |  | 2228 | 0.040*** | 0.04 | regression_coefficient | outcome_units | 0.006 |  |  |  |  |  | p. 48 ✓ “Human-AI 0.040∗∗∗ (0.006)” |  |

*Why E15_main is the main estimate:* Main table with preferred controls.

### E16 — In Ad creation task, Human-AI versus Human-Human on Emotional messages.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table D, col Emotional, row Human-AI | Linear regression with demographic controls. |  | 0.195 |  |  |  |  | 2228 | -0.044*** | -0.044 | regression_coefficient | outcome_units | 0.005 |  |  |  |  |  | p. 48 ✓ “Human-AI -0.044∗∗∗ (0.005)” |  |

*Why E16_main is the main estimate:* Main table with preferred controls.

### E17 — In Ad creation task, Human-AI versus Human-Human on Social messages.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table D, col Social, row Human-AI | Linear regression with demographic controls. |  | 0.391 |  |  |  |  | 2228 | -0.067*** | -0.067 | regression_coefficient | outcome_units | 0.007 |  |  |  |  |  | p. 48 ✓ “Human-AI -0.067∗∗∗ (0.007)” |  |

*Why E17_main is the main estimate:* Main table with preferred controls.

### E18 — In Ad creation task, Human-AI versus Human-Human on Feedback messages.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table D, col Feedback, row Human-AI | Linear regression with demographic controls. |  | 0.048 |  |  |  |  | 2228 | 0.022*** | 0.022 | regression_coefficient | outcome_units | 0.003 |  |  |  |  |  | p. 48 ✓ “Human-AI 0.022∗∗∗ (0.003)” |  |

*Why E18_main is the main estimate:* Main table with preferred controls.

### E19 — In Ad creation task, Human-AI versus Human-Human on Copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table 4, col Copy Edits, row Human-AI | Linear regression with demographic controls. |  | 1676.458 |  |  |  |  | 2234 | -1032.406*** | -1032.406 | regression_coefficient | edits | 33.588 |  |  |  |  |  | p. 26 ✓ “Human-AI -1032.406∗∗∗ (33.588)” | p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” |

*Why E19_main is the main estimate:* Main table with preferred controls.

### E20 — In Ad creation task, Human-AI versus Human-Human on Delegation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table 4, col Delegation, row Human-AI | Linear regression with demographic controls. |  | 0.478 |  |  |  |  | 2233 | 0.083*** | 0.083 | regression_coefficient | outcome_units | 0.01 |  |  | <0.001 |  |  | p. 26 ✓ “Human-AI 0.083∗∗∗ (0.010)” | p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams (β=0.084 , p<0.001 ), a 17% increase.” |

*Why E20_main is the main estimate:* Main table with preferred controls.

### E21 — In Ad creation task, Human-AI versus Human-Human on Image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table C, col Image Edits, row Human-AI | Linear regression with demographic controls. |  | 28.397 |  |  |  |  | 2234 | 6.592*** | 6.592 | regression_coefficient | edits | 0.931 |  |  |  |  |  | p. 47 ✓ “Human-AI 6.592∗∗∗ (0.931)” | p. 46 ✗ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI image generations, suggesting a shift from direct text manipulation to delegation and visual content creation.” |

*Why E21_main is the main estimate:* Main table with preferred controls.

### E22 — In Ad creation task, Human-AI versus Human-Human on AI image generations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table C, col AI Images, row Human-AI | Linear regression with demographic controls. |  | 6.067 |  |  |  |  | 2234 | 0.328 | 0.328 | regression_coefficient | images | 0.219 |  |  |  |  |  | p. 47 ✓ “Human-AI 0.328 (0.219)” | p. 46 ✗ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI image generations, suggesting a shift from direct text manipulation to delegation and visual content creation.” |

*Why E22_main is the main estimate:* Main table with preferred controls.

### E23 — In Ad creation task, Human-AI versus Human-Human on Headline completion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table E, col Headline, row Human-AI | Linear regression with demographic controls. |  | 0.808 |  |  |  |  | 2234 | 0.150 *** | 0.15 | regression_coefficient | outcome_units | 0.014 |  |  |  |  |  | p. 49 ✓ “Human-AI 0.150 ∗∗∗ (0.014)” | p. 22 ✓ “Participants in human-AI teams had consistently higher completion rates for ad copy elements compared to participants in human-human teams” |

*Why E23_main is the main estimate:* Main table with preferred controls.

### E24 — In Ad creation task, Human-AI versus Human-Human on Primary text completion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table E, col Primary Text, row Human-AI | Linear regression with demographic controls. |  | 0.769 |  |  |  |  | 2234 | 0.169*** | 0.169 | regression_coefficient | outcome_units | 0.014 |  |  |  |  |  | p. 49 ✓ “Human-AI 0.169∗∗∗ (0.014)” | p. 22 ✓ “Participants in human-AI teams had consistently higher completion rates for ad copy elements compared to participants in human-human teams” |

*Why E24_main is the main estimate:* Main table with preferred controls.

### E25 — In Ad creation task, Human-AI versus Human-Human on Description completion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table E, col Description, row Human-AI | Linear regression with demographic controls. |  | 0.719 |  |  |  |  | 2234 | 0.161*** | 0.161 | regression_coefficient | outcome_units | 0.015 |  |  |  |  |  | p. 49 ✓ “Human-AI 0.161∗∗∗ (0.015)” | p. 22 ✓ “Participants in human-AI teams had consistently higher completion rates for ad copy elements compared to participants in human-human teams” |

*Why E25_main is the main estimate:* Main table with preferred controls.

### E26 — In Ad creation task, Human-AI versus Human-Human on AI rating of text quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table H, col Text, row Human-AI | Linear regression with demographic controls. |  | 5.463 |  |  |  |  | 11024 | 0.128 *** | 0.128 | regression_coefficient | points | 0.015 |  |  |  |  | ad | p. 52 ✓ “Human-AI 0.128 ∗∗∗ (0.015)” |  |
| E26_robustness | robustness | Table H, col Text, row Human-AI | Linear regression with full covariates including work process. |  | 5.396 |  |  |  |  | 11024 | 0.120*** | 0.12 | regression_coefficient | points | 0.031 |  |  |  |  | ad | p. 52 ✓ “Human-AI 0.120∗∗∗ (0.031)” |  |

*Why E26_main is the main estimate:* Model without work process covariates.

### E27 — In Ad creation task, Human-AI versus Human-Human on AI rating of image quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table H, col Image, row Human-AI | Linear regression with demographic controls. |  | 6.494 |  |  |  |  | 11024 | -0.011 | -0.011 | regression_coefficient | points | 0.015 |  |  |  |  | ad | p. 52 ✓ “Human-AI -0.011 (0.015)” |  |
| E27_robustness | robustness | Table H, col Image, row Human-AI | Linear regression with full covariates including work process. |  | 6.369 |  |  |  |  | 11024 | -0.114 *** | -0.114 | regression_coefficient | points | 0.03 |  |  |  |  | ad | p. 52 ✓ “Human-AI -0.114 ∗∗∗ (0.030)” |  |

*Why E27_main is the main estimate:* Model without work process covariates.

### E28 — In Ad creation task, Human-AI versus Human-Human on AI rating of estimated click likelihood.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table H, col Click, row Human-AI | Linear regression with demographic controls. |  | 5.281 |  |  |  |  | 11024 | 0.071*** | 0.071 | regression_coefficient | points | 0.013 |  |  |  |  | ad | p. 52 ✓ “Human-AI 0.071∗∗∗ (0.013)” |  |
| E28_robustness | robustness | Table H, col Click, row Human-AI | Linear regression with full covariates including work process. |  | 5.253 |  |  |  |  | 11024 | 0.040 | 0.04 | regression_coefficient | points | 0.027 |  |  |  |  | ad | p. 52 ✓ “Human-AI 0.040 (0.027)” |  |

*Why E28_main is the main estimate:* Model without work process covariates.

### E29 — In Ad creation task, Human-AI versus Human-Human on Message count, for Did not recognize partner.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Table 5, col Count, row Human-AI | Linear regression with demographic controls and interaction term. |  | 17.069 |  |  |  |  | 2234 | 3.280 * | 3.28 | regression_coefficient | messages | 1.317 |  |  |  |  |  | p. 29 ✓ “Human-AI 3.280 ∗ (1.317)” |  |

*Why E29_main is the main estimate:* Main table with preferred controls.

### E30 — In Ad creation task, Human-AI versus Human-Human on Message count, for Correctly recognized partner vs Did not recognize partner.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table 5, col Count, row Human-AI×Recognition | Linear regression with demographic controls and interaction term. |  |  |  |  |  |  | 2234 | 11.453 *** | 11.453 | regression_coefficient | messages | 1.676 |  |  | <0.001 |  |  | p. 29 ✓ “Human-AI×Recognition 11.453 ∗∗∗ (1.676)” | p. 28 ✓ “Participants who correctly identified their partner as an AI agent sent more messages (β3 =11.453 , p<0.001 )” |

*Why E30_main is the main estimate:* Main table with preferred controls.

### E31 — In Ad creation task, Human-AI versus Human-Human on Task-oriented messages, for Did not recognize partner.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | Table 5, col Task-Oriented, row Human-AI | Linear regression with demographic controls and interaction term. |  | 0.371 |  |  |  |  | 2228 | 0.044** | 0.044 | regression_coefficient | outcome_units | 0.016 |  |  |  |  |  | p. 29 ✓ “Human-AI 0.044∗∗ (0.016)” |  |

*Why E31_main is the main estimate:* Main table with preferred controls.

### E32 — In Ad creation task, Human-AI versus Human-Human on Task-oriented messages, for Correctly recognized partner vs Did not recognize partner.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | Table 5, col Task-Oriented, row Human-AI×Recognition | Linear regression with demographic controls and interaction term. |  |  |  |  |  |  | 2228 | 0.061*** | 0.061 | regression_coefficient | outcome_units | 0.018 |  |  | <0.001 |  |  | p. 29 ✓ “Human-AI×Recognition 0.061∗∗∗ (0.018)” | p. 28 ✓ “with a higher proportion of task-oriented messages ( β3 =0.061 , p<0.001 )” |

*Why E32_main is the main estimate:* Main table with preferred controls.

### E33 — In Ad creation task, Human-AI versus Human-Human on Interpersonal messages, for Did not recognize partner.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | Table 5, col Interpersonal, row Human-AI | Linear regression with demographic controls and interaction term. |  | 0.584 |  |  |  |  | 2228 | -0.066*** | -0.066 | regression_coefficient | outcome_units | 0.016 |  |  |  |  |  | p. 29 ✓ “Human-AI -0.066∗∗∗ (0.016)” |  |

*Why E33_main is the main estimate:* Main table with preferred controls.

### E34 — In Ad creation task, Human-AI versus Human-Human on Interpersonal messages, for Correctly recognized partner vs Did not recognize partner.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | Table 5, col Interpersonal, row Human-AI×Recognition | Linear regression with demographic controls and interaction term. |  |  |  |  |  |  | 2228 | -0.059** | -0.059 | regression_coefficient | outcome_units | 0.019 |  |  | <0.01 |  |  | p. 29 ✓ “Human-AI×Recognition -0.059∗∗ (0.019)” | p. 28 ✓ “and a lower proportion of interpersonal messages (β3 =−0.059 , p<0.01 ).” |

*Why E34_main is the main estimate:* Main table with preferred controls.

### E35 — In Ad creation task, Human-AI versus Human-Human on Copy edits, for Did not recognize partner.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | Table 5, col Copy Edits, row Human-AI | Linear regression with demographic controls and interaction term. |  | 1632.538 |  |  |  |  | 2234 | -1155.053*** | -1155.053 | regression_coefficient | edits | 48.054 |  |  | <0.001 |  |  | p. 29 ✓ “Human-AI -1155.053∗∗∗ (48.054)” | p. 28 ✓ “despite making far fewer direct copy edits overall in human-AI teams (β1 =−1155 , p<0.001 )” |

*Why E35_main is the main estimate:* Main table with preferred controls.

### E36 — In Ad creation task, Human-AI versus Human-Human on Copy edits, for Correctly recognized partner vs Did not recognize partner.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | Table 5, col Copy Edits, row Human-AI×Recognition | Linear regression with demographic controls and interaction term. |  |  |  |  |  |  | 2234 | 150.632* | 150.632 | regression_coefficient | edits | 66.08 |  |  | <0.05 |  |  | p. 29 ✓ “Human-AI×Recognition 150.632∗ (66.080)” | p. 28 ✓ “made slightly more edits than participants who did not correctly identify their partner (β3 =150.6 , p<0.05 )” |

*Why E36_main is the main estimate:* Main table with preferred controls.

### E37 — In Ad creation task, Human-AI versus Human-Human on Delegation, for Did not recognize partner.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_main | main | Table 5, col Delegation, row Human-AI | Linear regression with demographic controls and interaction term. |  | 0.483 |  |  |  |  | 2233 | 0.043* | 0.043 | regression_coefficient | outcome_units | 0.02 |  |  |  |  |  | p. 29 ✓ “Human-AI 0.043∗ (0.020)” |  |

*Why E37_main is the main estimate:* Main table with preferred controls.

### E38 — In Ad creation task, Human-AI versus Human-Human on Delegation, for Correctly recognized partner vs Did not recognize partner.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_main | main | Table 5, col Delegation, row Human-AI×Recognition | Linear regression with demographic controls and interaction term. |  |  |  |  |  |  | 2233 | 0.056* | 0.056 | regression_coefficient | outcome_units | 0.023 |  |  | <0.05 |  |  | p. 29 ✓ “Human-AI×Recognition 0.056∗ (0.023)” | p. 28 ✓ “They also delegated more (β3 =0.056 , p<0.05 )” |

*Why E38_main is the main estimate:* Main table with preferred controls.

### E39 — In Ad creation task, Human-Human on Individual submissions, for Higher vs lower task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_main | main | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented | Linear regression with demographic controls and interaction term. |  |  |  |  |  |  | 2041 | -4.187 *** | -4.187 | regression_coefficient | submissions | 0.847 |  |  | <0.001 |  |  | p. 30 ✓ “Task-Oriented-4.187 ∗∗∗ -0.416∗ -0.267” | p. 28 ✓ “In human-human teams, task-oriented communication is negatively associated with productivity (β=−4.19 , p<0.001 )” |

*Why E39_main is the main estimate:* Main table with preferred controls.

### E40 — In Ad creation task, Human-AI versus Human-Human on Individual submissions, for Higher vs lower task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_main | main | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI | Linear regression with demographic controls and interaction term. |  |  |  |  |  |  | 2041 | 4.693 *** | 4.693 | regression_coefficient | submissions | 1.242 |  |  | <0.001 |  |  | p. 30 ✓ “Task-Oriented×H-AI4.693 ∗∗∗ 0.746” | p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity (β=4.69 , p<0.001 )” |

*Why E40_main is the main estimate:* Main table with preferred controls.

### E41 — In Ad creation task, Human-Human on Human rating of text quality, for Higher vs lower task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_1 | main | Table 6, panel Panel A: Communication, col Text, row Task-Oriented | Linear regression predicting text quality with demographic controls, evaluating the association with task-oriented communication in human-human teams. |  |  |  |  |  |  | 2041 | -0.416∗ | -0.416 | regression_coefficient | outcome_units | 0.166 |  |  | <0.05 |  | ad | p. 30 ✓ “Task-Oriented \| -4.187 ∗∗∗ \| -0.416∗ \| -0.267∗ \| -0.286∗ \| 0.011” | p. 28 ✓ “In human-human teams, task-oriented communication is negatively associated with productivity (β=−4.19 , p<0.001 ), text quality ( β=−0.416 , p<0.05 ), and image quality ( β=−0.267 , p<0.05 ).” |

*Why E41_1 is the main estimate:* The specification presented in the main results section and table.

### E42 — In Ad creation task, Human-AI versus Human-Human on Human rating of text quality, for Higher vs lower task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI | Linear regression predicting text quality with demographic controls, evaluating the interaction of treatment with task-oriented communication. |  |  |  |  |  |  | 2041 | 0.746∗∗∗ | 0.746 | regression_coefficient | outcome_units | 0.206 |  |  | <0.001 |  | ad | p. 30 ✓ “Task-Oriented×H-AI \| 4.693 ∗∗∗ \| 0.746∗∗∗ \| 0.506∗∗ \| 0.584∗∗∗ \| -0.035” | p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity (β=4.69 , p<0.001 ) and ad quality when working with AI (β=0.746 , p<0.001 for text; β=0.506 , p<0.01 for image; β=0.584 , p<0.001 for click).” |

*Why E42_1 is the main estimate:* The specification presented in the main results section and table.

### E43 — In Ad creation task, Human-Human on Human rating of image quality, for Higher vs lower task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_1 | main | Table 6, panel Panel A: Communication, col Image, row Task-Oriented | Linear regression predicting image quality with demographic controls, evaluating the association with task-oriented communication in human-human teams. |  |  |  |  |  |  | 2041 | -0.267∗ | -0.267 | regression_coefficient | outcome_units | 0.126 |  |  | <0.05 |  | ad | p. 30 ✓ “Task-Oriented \| -4.187 ∗∗∗ \| -0.416∗ \| -0.267∗ \| -0.286∗ \| 0.011” | p. 28 ✓ “In human-human teams, task-oriented communication is negatively associated with productivity (β=−4.19 , p<0.001 ), text quality ( β=−0.416 , p<0.05 ), and image quality ( β=−0.267 , p<0.05 ).” |

*Why E43_1 is the main estimate:* The specification presented in the main results section and table.

### E44 — In Ad creation task, Human-AI versus Human-Human on Human rating of image quality, for Higher vs lower task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_1 | main | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI | Linear regression predicting image quality with demographic controls, evaluating the interaction of treatment with task-oriented communication. |  |  |  |  |  |  | 2041 | 0.506∗∗ | 0.506 | regression_coefficient | outcome_units | 0.173 |  |  | <0.01 |  | ad | p. 30 ✓ “Task-Oriented×H-AI \| 4.693 ∗∗∗ \| 0.746∗∗∗ \| 0.506∗∗ \| 0.584∗∗∗ \| -0.035” | p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity (β=4.69 , p<0.001 ) and ad quality when working with AI (β=0.746 , p<0.001 for text; β=0.506 , p<0.01 for image; β=0.584 , p<0.001 for click).” |

*Why E44_1 is the main estimate:* The specification presented in the main results section and table.

### E45 — In Ad creation task, Human-Human on Human rating of estimated click likelihood, for Higher vs lower task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_1 | main | Table 6, panel Panel A: Communication, col Click, row Task-Oriented | Linear regression predicting estimated click likelihood with demographic controls, evaluating the association with task-oriented communication in human-human teams. |  |  |  |  |  |  | 2041 | -0.286∗ | -0.286 | regression_coefficient | outcome_units | 0.124 |  |  |  |  | ad | p. 30 ✓ “Task-Oriented \| -4.187 ∗∗∗ \| -0.416∗ \| -0.267∗ \| -0.286∗ \| 0.011” |  |

*Why E45_1 is the main estimate:* The specification presented in the main table.

### E46 — In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood, for Higher vs lower task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_1 | main | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI | Linear regression predicting estimated click likelihood with demographic controls, evaluating the interaction of treatment with task-oriented communication. |  |  |  |  |  |  | 2041 | 0.584∗∗∗ | 0.584 | regression_coefficient | outcome_units | 0.166 |  |  | <0.001 |  | ad | p. 30 ✓ “Task-Oriented×H-AI \| 4.693 ∗∗∗ \| 0.746∗∗∗ \| 0.506∗∗ \| 0.584∗∗∗ \| -0.035” | p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity (β=4.69 , p<0.001 ) and ad quality when working with AI (β=0.746 , p<0.001 for text; β=0.506 , p<0.01 for image; β=0.584 , p<0.001 for click).” |

*Why E46_1 is the main estimate:* The specification presented in the main results section and table.

### E47 — In Ad creation task, Human-Human on Output diversity, for Higher vs lower task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_1 | main | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented | Linear regression predicting output diversity (cosine distance) with demographic controls, evaluating the association with task-oriented communication in human-human teams. |  |  |  |  |  |  | 2030 | 0.011 | 0.011 | regression_coefficient | outcome_units | 0.027 |  |  |  |  |  | p. 30 ✓ “Task-Oriented \| -4.187 ∗∗∗ \| -0.416∗ \| -0.267∗ \| -0.286∗ \| 0.011” |  |

*Why E47_1 is the main estimate:* The specification presented in the main table.

### E48 — In Ad creation task, Human-AI versus Human-Human on Output diversity, for Higher vs lower task-oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_1 | main | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI | Linear regression predicting output diversity with demographic controls, evaluating the interaction of treatment with task-oriented communication. |  |  |  |  |  |  | 2030 | -0.035 | -0.035 | regression_coefficient | outcome_units | 0.035 |  |  |  |  |  | p. 30 ✓ “Task-Oriented×H-AI \| 4.693 ∗∗∗ \| 0.746∗∗∗ \| 0.506∗∗ \| 0.584∗∗∗ \| -0.035” |  |

*Why E48_1 is the main estimate:* The specification presented in the main table.

### E49 — In Ad creation task, Human-Human on Individual submissions, for Higher vs lower interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_1 | main | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal | Linear regression predicting individual productivity with demographic controls, evaluating the association with interpersonal communication in human-human teams. |  |  |  |  |  |  | 2041 | 4.247∗∗∗ | 4.247 | regression_coefficient | outcome_units | 0.754 |  |  | <0.001 |  |  | p. 30 ✓ “Interpersonal \| 4.247 ∗∗∗ \| 0.269 \| 0.211 \| 0.194 \| 0.014” | p. 28 ✓ “while interpersonal communication is positively associated with productivity in human-human teams (β=4.25 , p<0.001 )” |

*Why E49_1 is the main estimate:* The specification presented in the main results section and table.

### E50 — In Ad creation task, Human-AI versus Human-Human on Individual submissions, for Higher vs lower interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_1 | main | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI | Linear regression predicting individual productivity with demographic controls, evaluating the interaction of treatment with interpersonal communication. |  |  |  |  |  |  | 2041 | -4.799∗∗∗ | -4.799 | regression_coefficient | outcome_units | 1.141 |  |  | <0.001 |  |  | p. 30 ✓ “Interpersonal×H-AI \| -4.799 ∗∗∗ \| -0.685∗∗∗ \| -0.581∗∗∗ \| -0.599∗∗∗ \| 0.030” | p. 28 ✓ “it is negatively associated with productivity (β=−4.80 , p<0.001 )” |

*Why E50_1 is the main estimate:* The specification presented in the main results section and table.

### E51 — In Ad creation task, Human-Human on Human rating of text quality, for Higher vs lower interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | Table 6, panel Panel A: Communication, col Text, row Interpersonal | Linear regression predicting text quality with demographic controls, evaluating the association with interpersonal communication in human-human teams. |  |  |  |  |  |  | 2041 | 0.269 | 0.269 | regression_coefficient | outcome_units | 0.156 |  |  |  |  | ad | p. 30 ✓ “Interpersonal \| 4.247 ∗∗∗ \| 0.269 \| 0.211 \| 0.194 \| 0.014” |  |

*Why E51_1 is the main estimate:* The specification presented in the main table.

### E52 — In Ad creation task, Human-AI versus Human-Human on Human rating of text quality, for Higher vs lower interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI | Linear regression predicting text quality with demographic controls, evaluating the interaction of treatment with interpersonal communication. |  |  |  |  |  |  | 2041 | -0.685∗∗∗ | -0.685 | regression_coefficient | outcome_units | 0.195 |  |  | <0.001 |  | ad | p. 30 ✓ “Interpersonal×H-AI \| -4.799 ∗∗∗ \| -0.685∗∗∗ \| -0.581∗∗∗ \| -0.599∗∗∗ \| 0.030” | p. 28 ✓ “and ad quality in human-AI teams ( β=−0.685 , p<0.001 for text; β=−0.581 , p<0.001 for image; β=−0.599 , p<0.001 for click).” |

*Why E52_1 is the main estimate:* The specification presented in the main results section and table.

### E53 — In Ad creation task, Human-Human on Human rating of image quality, for Higher vs lower interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_1 | main | Table 6, panel Panel A: Communication, col Image, row Interpersonal | Linear regression predicting image quality with demographic controls, evaluating the association with interpersonal communication in human-human teams. |  |  |  |  |  |  | 2041 | 0.211 | 0.211 | regression_coefficient | outcome_units | 0.118 |  |  |  |  | ad | p. 30 ✓ “Interpersonal \| 4.247 ∗∗∗ \| 0.269 \| 0.211 \| 0.194 \| 0.014” |  |

*Why E53_1 is the main estimate:* The specification presented in the main table.

### E54 — In Ad creation task, Human-AI versus Human-Human on Human rating of image quality, for Higher vs lower interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_1 | main | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI | Linear regression predicting image quality with demographic controls, evaluating the interaction of treatment with interpersonal communication. |  |  |  |  |  |  | 2041 | -0.581∗∗∗ | -0.581 | regression_coefficient | outcome_units | 0.168 |  |  | <0.001 |  | ad | p. 30 ✓ “Interpersonal×H-AI \| -4.799 ∗∗∗ \| -0.685∗∗∗ \| -0.581∗∗∗ \| -0.599∗∗∗ \| 0.030” | p. 28 ✓ “β=−0.581 , p<0.001 for image” |

*Why E54_1 is the main estimate:* The specification presented in the main results section and table.

### E55 — In Ad creation task, Human-Human on Human rating of estimated click likelihood, for Higher vs lower interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | Table 6, panel Panel A: Communication, col Click, row Interpersonal | Linear regression predicting estimated click likelihood with demographic controls, evaluating the association with interpersonal communication in human-human teams. |  |  |  |  |  |  | 2041 | 0.194 | 0.194 | regression_coefficient | outcome_units | 0.119 |  |  |  |  | ad | p. 30 ✓ “Interpersonal \| 4.247 ∗∗∗ \| 0.269 \| 0.211 \| 0.194 \| 0.014” |  |

*Why E55_1 is the main estimate:* The specification presented in the main table.

### E56 — In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood, for Higher vs lower interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_1 | main | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI | Linear regression predicting estimated click likelihood with demographic controls, evaluating the interaction of treatment with interpersonal communication. |  |  |  |  |  |  | 2041 | -0.599∗∗∗ | -0.599 | regression_coefficient | outcome_units | 0.161 |  |  | <0.001 |  | ad | p. 30 ✓ “Interpersonal×H-AI \| -4.799 ∗∗∗ \| -0.685∗∗∗ \| -0.581∗∗∗ \| -0.599∗∗∗ \| 0.030” | p. 28 ✓ “β=−0.599 , p<0.001 for click” |

*Why E56_1 is the main estimate:* The specification presented in the main results section and table.

### E57 — In Ad creation task, Human-Human on Output diversity, for Higher vs lower interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_1 | main | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal | Linear regression predicting output diversity with demographic controls, evaluating the association with interpersonal communication in human-human teams. |  |  |  |  |  |  | 2030 | 0.014 | 0.014 | regression_coefficient | outcome_units | 0.026 |  |  |  |  |  | p. 30 ✓ “Interpersonal \| 4.247 ∗∗∗ \| 0.269 \| 0.211 \| 0.194 \| 0.014” |  |

*Why E57_1 is the main estimate:* The specification presented in the main table.

### E58 — In Ad creation task, Human-AI versus Human-Human on Output diversity, for Higher vs lower interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_1 | main | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI | Linear regression predicting output diversity with demographic controls, evaluating the interaction of treatment with interpersonal communication. |  |  |  |  |  |  | 2030 | 0.030 | 0.03 | regression_coefficient | outcome_units | 0.034 |  |  |  |  |  | p. 30 ✓ “Interpersonal×H-AI \| -4.799 ∗∗∗ \| -0.685∗∗∗ \| -0.581∗∗∗ \| -0.599∗∗∗ \| 0.030” |  |

*Why E58_1 is the main estimate:* The specification presented in the main table.

### E59 — In Ad creation task, Human-AI on Individual submissions, for Higher vs lower delegation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_1 | main | Table 6, panel Panel B: Task Execution, col Productivity, row Delegation | Linear regression predicting individual productivity with demographic controls, evaluating the association with delegation in human-AI teams. |  |  |  |  |  |  | 1222 | -1.382∗ | -1.382 | regression_coefficient | outcome_units | 0.586 |  |  | <0.05 |  |  | p. 30 ✓ “Delegation \| -1.382 ∗ \| 0.302∗∗∗ \| 0.132 \| 0.178 ∗∗ \| -0.083∗∗∗” | p. 29 ✓ “Notably, delegation is associated with lower productivity (β=−1.38 , p<0.05 )” |

*Why E59_1 is the main estimate:* The specification presented in the main results section and table.

### E60 — In Ad creation task, Human-AI on Human rating of text quality, for Higher vs lower delegation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_1 | main | Table 6, panel Panel B: Task Execution, col Text, row Delegation | Linear regression predicting text quality with demographic controls, evaluating the association with delegation in human-AI teams. |  |  |  |  |  |  | 1222 | 0.302∗∗∗ | 0.302 | regression_coefficient | outcome_units | 0.071 |  |  | <0.001 |  | ad | p. 30 ✓ “Delegation \| -1.382 ∗ \| 0.302∗∗∗ \| 0.132 \| 0.178 ∗∗ \| -0.083∗∗∗” | p. 30 ✓ “In human-AI teams, delegation improves text ratings (β=0.302 , p<0.001 ) and click ratings (β=0.178 , p<0.01 ) but has no effect on image ratings ( β=0.132 , n.s.; Table 6, Panel B)” |

*Why E60_1 is the main estimate:* The specification presented in the main results section and table.

### E61 — In Ad creation task, Human-AI on Human rating of image quality, for Higher vs lower delegation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_1 | main | Table 6, panel Panel B: Task Execution, col Image, row Delegation | Linear regression predicting image quality with demographic controls, evaluating the association with delegation in human-AI teams. |  |  |  |  |  |  | 1222 | 0.132 | 0.132 | regression_coefficient | outcome_units | 0.069 |  |  |  |  | ad | p. 30 ✓ “Delegation \| -1.382 ∗ \| 0.302∗∗∗ \| 0.132 \| 0.178 ∗∗ \| -0.083∗∗∗” | p. 30 ✓ “In human-AI teams, delegation improves text ratings (β=0.302 , p<0.001 ) and click ratings (β=0.178 , p<0.01 ) but has no effect on image ratings ( β=0.132 , n.s.; Table 6, Panel B)” |

*Why E61_1 is the main estimate:* The specification presented in the main results section and table.

### E62 — In Ad creation task, Human-AI on Human rating of estimated click likelihood, for Higher vs lower delegation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_1 | main | Table 6, panel Panel B: Task Execution, col Click, row Delegation | Linear regression predicting estimated click likelihood with demographic controls, evaluating the association with delegation in human-AI teams. |  |  |  |  |  |  | 1222 | 0.178∗∗ | 0.178 | regression_coefficient | outcome_units | 0.065 |  |  | <0.01 |  | ad | p. 30 ✓ “Delegation \| -1.382 ∗ \| 0.302∗∗∗ \| 0.132 \| 0.178 ∗∗ \| -0.083∗∗∗” | p. 30 ✓ “In human-AI teams, delegation improves text ratings (β=0.302 , p<0.001 ) and click ratings (β=0.178 , p<0.01 ) but has no effect on image ratings ( β=0.132 , n.s.; Table 6, Panel B)” |

*Why E62_1 is the main estimate:* The specification presented in the main results section and table.

### E63 — In Ad creation task, Human-AI on Output diversity, for Higher vs lower delegation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_1 | main | Table 6, panel Panel B: Task Execution, col Output Diversity, row Delegation | Linear regression predicting output diversity with demographic controls, evaluating the association with delegation in human-AI teams. |  |  |  |  |  |  | 1222 | -0.083∗∗∗ | -0.083 | regression_coefficient | outcome_units | 0.012 |  |  | <0.001 |  |  | p. 30 ✓ “Delegation \| -1.382 ∗ \| 0.302∗∗∗ \| 0.132 \| 0.178 ∗∗ \| -0.083∗∗∗” | p. 29 ✓ “Delegation also reduces output diversity ( β=−0.083 , p<0.001 )” |

*Why E63_1 is the main estimate:* The specification presented in the main results section and table.

### E64 — In Ad creation task, Human-AI on Delegation, for Higher vs lower task-oriented communication.

*No estimate mapped.*

### E65 — In Ad creation task, Human-Human on Cost-per-click, for Higher vs lower image quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_1 | main | Table 3, col CPC ($), row Image | Mixed effects regression predicting CPC with campaign random effects and spend control, evaluating the association with human-rated image quality. |  |  |  |  |  |  | 1822 | -0.290∗ | -0.29 | regression_coefficient | outcome_units | 0.132 |  |  |  |  |  | p. 25 ✓ “Image \| -0.290 ∗ \| 0.002 \| -0.002” | p. 24 ✓ “Ads with stronger image quality significantly reduced CPC by $0.29 or 2.5%.” |

*Why E65_1 is the main estimate:* The specification presented in the main results section and table.

### E66 — In Ad creation task, Human-Human on Click-through rate, for Higher vs lower image quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_1 | main | Table 3, col CTR (%), row Image | Mixed effects regression predicting CTR with campaign random effects and spend control, evaluating the association with human-rated image quality. |  |  |  |  |  |  | 1962 | 0.002 | 0.002 | regression_coefficient | outcome_units | 0.003 |  |  |  |  |  | p. 25 ✓ “Image \| -0.290 ∗ \| 0.002 \| -0.002” |  |

*Why E66_1 is the main estimate:* The specification presented in the main results table.

### E67 — In Ad creation task, Human-Human on View-through duration, for Higher vs lower image quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_1 | main | Table 3, col VTD (log-sec), row Image | Mixed effects regression predicting VTD with campaign random effects and spend control, evaluating the association with human-rated image quality. |  |  |  |  |  |  | 4997 | -0.002 | -0.002 | regression_coefficient | outcome_units | 0.023 |  |  |  |  |  | p. 25 ✓ “Image \| -0.290 ∗ \| 0.002 \| -0.002” |  |
| E67_2 | robustness | Table I, col VTD (log-sec), row Image | Controls for Human-AI, Click, Text, Spend |  |  |  |  |  |  | 4997 | -0.002 | -0.002 | regression_coefficient | outcome_units | 0.023 |  |  |  |  |  | p. 53 ✓ “Image \| \| -0.003 \| -0.003 \| \| -0.002 \| -0.002” |  |
| E67_3 | robustness | Table I, col VTD (log-sec), row Image | Controls for Click, Text, Spend |  |  |  |  |  |  | 4997 | -0.002 | -0.002 | regression_coefficient | outcome_units | 0.023 |  |  |  |  |  | p. 53 ✓ “Image \| \| -0.003 \| -0.003 \| \| -0.002 \| -0.002” |  |

*Why E67_1 is the main estimate:* The specification presented in the main results table.

### E68 — In Ad creation task, Human-Human on View-through rate, for Higher vs lower image quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_1 | main | Table I, col VTR, row Image | Controls for Human-AI, Click, Text, Spend |  |  |  |  |  |  | 4997 | -0.003 | -0.003 | regression_coefficient | outcome_units | 0.002 |  |  |  |  |  | p. 53 ✓ “Image \| \| -0.003 \| -0.003 \| \| -0.002 \| -0.002” |  |
| E68_2 | robustness | Table I, col VTR, row Image | Controls for Click, Text, Spend |  |  |  |  |  |  | 4997 | -0.003 | -0.003 | regression_coefficient | outcome_units | 0.002 |  |  |  |  |  | p. 53 ✓ “Image \| \| -0.003 \| -0.003 \| \| -0.002 \| -0.002” |  |

*Why E68_1 is the main estimate:* The specification that matches the primary model including the Human-AI indicator.

### E69 — In Ad creation task, Human-Human on Cost-per-click, for Higher vs lower text quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_1 | main | Table 3, col CPC ($), row Text | Mixed effects regression predicting CPC with campaign random effects and spend control, evaluating the association with human-rated text quality. |  |  |  |  |  |  | 1822 | -0.149 | -0.149 | regression_coefficient | outcome_units | 0.116 |  |  |  |  |  | p. 25 ✓ “Text \| -0.149 \| 0.007 ∗∗∗ \| 0.037†” |  |

*Why E69_1 is the main estimate:* The specification presented in the main results table.

### E70 — In Ad creation task, Human-Human on Click-through rate, for Higher vs lower text quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_1 | main | Table 3, col CTR (%), row Text | Mixed effects regression predicting CTR with campaign random effects and spend control, evaluating the association with human-rated text quality. |  |  |  |  |  |  | 1962 | 0.007∗∗∗ | 0.007 | regression_coefficient | outcome_units | 0.002 |  |  |  |  |  | p. 25 ✓ “Text \| -0.149 \| 0.007 ∗∗∗ \| 0.037†” | p. 24 ✓ “Text quality increased CTR by a small but statistically significant 0.007%.” |

*Why E70_1 is the main estimate:* The specification presented in the main results section and table.

### E71 — In Ad creation task, Human-Human on View-through duration, for Higher vs lower text quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_1 | main | Table 3, col VTD (log-sec), row Text | Mixed effects regression predicting VTD with campaign random effects and spend control, evaluating the association with human-rated text quality. |  |  |  |  |  |  | 4997 | 0.037† | 0.037 | regression_coefficient | outcome_units | 0.019 |  |  | =0.051 |  |  | p. 25 ✓ “Text \| -0.149 \| 0.007 ∗∗∗ \| 0.037†” | p. 24 ✓ “While there was no direct human-AI effect, text quality was associated with longer viewing duration (p = 0.051). On average, one point higher text quality ratings were associated with approximately 4% longer view-through duration.” |
| E71_2 | robustness | Table I, col VTD (log-sec), row Text | Controls for Human-AI, Click, Image, Spend |  |  |  |  |  |  | 4997 | 0.037† | 0.037 | regression_coefficient | outcome_units | 0.019 |  |  |  |  |  | p. 53 ✓ “Text \| \| 0.002 \| 0.002 \| \| 0.037 † \| 0.037†” |  |
| E71_3 | robustness | Table I, col VTD (log-sec), row Text | Controls for Click, Image, Spend |  |  |  |  |  |  | 4997 | 0.037† | 0.037 | regression_coefficient | outcome_units | 0.019 |  |  |  |  |  | p. 53 ✓ “Text \| \| 0.002 \| 0.002 \| \| 0.037 † \| 0.037†” |  |

*Why E71_1 is the main estimate:* The specification presented in the main results section and table.

### E72 — In Ad creation task, Human-Human on View-through rate, for Higher vs lower text quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_1 | main | Table I, col VTR, row Text | Controls for Human-AI, Click, Image, Spend |  |  |  |  |  |  | 4997 | 0.002 | 0.002 | regression_coefficient | outcome_units | 0.002 |  |  |  |  |  | p. 53 ✓ “Text \| \| 0.002 \| 0.002 \| \| 0.037 † \| 0.037†” |  |
| E72_2 | robustness | Table I, col VTR, row Text | Controls for Click, Image, Spend |  |  |  |  |  |  | 4997 | 0.002 | 0.002 | regression_coefficient | outcome_units | 0.002 |  |  |  |  |  | p. 53 ✓ “Text \| \| 0.002 \| 0.002 \| \| 0.037 † \| 0.037†” |  |

*Why E72_1 is the main estimate:* The specification that matches the primary model including the Human-AI indicator.

### E73 — In Ad creation task, Human-Human on Cost-per-click, for Higher vs lower estimated click likelihood.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E73_1 | main | Table 3, col CPC ($), row Click | Mixed effects regression predicting CPC with campaign random effects and spend control, evaluating the association with human-rated estimated click likelihood. |  |  |  |  |  |  | 1822 | 0.209 | 0.209 | regression_coefficient | outcome_units | 0.148 |  |  |  |  |  | p. 25 ✓ “Click \| 0.209 \| -0.002 \| -0.008” |  |

*Why E73_1 is the main estimate:* The specification presented in the main results table.

### E74 — In Ad creation task, Human-Human on Click-through rate, for Higher vs lower estimated click likelihood.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E74_1 | main | Table 3, col CTR (%), row Click | Mixed effects regression predicting CTR with campaign random effects and spend control, evaluating the association with human-rated estimated click likelihood. |  |  |  |  |  |  | 1962 | -0.002 | -0.002 | regression_coefficient | outcome_units | 0.003 |  |  |  |  |  | p. 25 ✓ “Click \| 0.209 \| -0.002 \| -0.008” |  |

*Why E74_1 is the main estimate:* The specification presented in the main results table.

### E75 — In Ad creation task, Human-Human on View-through duration, for Higher vs lower estimated click likelihood.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E75_1 | main | Table 3, col VTD (log-sec), row Click | Mixed effects regression predicting VTD with campaign random effects and spend control, evaluating the association with human-rated estimated click likelihood. |  |  |  |  |  |  | 4997 | -0.008 | -0.008 | regression_coefficient | outcome_units | 0.027 |  |  |  |  |  | p. 25 ✓ “Click \| 0.209 \| -0.002 \| -0.008” |  |
| E75_2 | robustness | Table I, col VTD (log-sec), row Click | Controls for Human-AI, Image, Text, Spend |  |  |  |  |  |  | 4997 | -0.008 | -0.008 | regression_coefficient | outcome_units | 0.027 |  |  |  |  |  | p. 53 ✓ “Click \| \| -0.000 \| -0.000 \| \| -0.008 \| -0.008” |  |
| E75_3 | robustness | Table I, col VTD (log-sec), row Click | Controls for Image, Text, Spend |  |  |  |  |  |  | 4997 | -0.008 | -0.008 | regression_coefficient | outcome_units | 0.027 |  |  |  |  |  | p. 53 ✓ “Click \| \| -0.000 \| -0.000 \| \| -0.008 \| -0.008” |  |

*Why E75_1 is the main estimate:* The specification presented in the main results table.

### E76 — In Ad creation task, Human-Human on View-through rate, for Higher vs lower estimated click likelihood.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E76_1 | main | Table I, col VTR, row Click | Controls for Human-AI, Image, Text, Spend |  |  |  |  |  |  | 4997 | -0.000 | -0.0 | regression_coefficient | outcome_units | 0.003 |  |  |  |  |  | p. 53 ✓ “Click \| \| -0.000 \| -0.000 \| \| -0.008 \| -0.008” |  |
| E76_2 | robustness | Table I, col VTR, row Click | Controls for Image, Text, Spend |  |  |  |  |  |  | 4997 | -0.000 | -0.0 | regression_coefficient | outcome_units | 0.003 |  |  |  |  |  | p. 53 ✓ “Click \| \| -0.000 \| -0.000 \| \| -0.008 \| -0.008” |  |

*Why E76_1 is the main estimate:* The specification that matches the primary model including the Human-AI indicator.

### E77 — In Ad creation task, Human-Human on Human rating of text quality, for Higher vs lower human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E77_1 | main | Table G, col Text, row # Human Copy Edits | Linear regression predicting human rating of text quality with full covariates, evaluating the association with human copy edits. |  |  |  |  |  |  | 45803 | 0.140∗∗∗ | 0.14 | regression_coefficient | outcome_units | 0.017 |  |  |  |  | ad | p. 51 ✓ “# Human Copy Edits \| \| 0.140 ∗∗∗ \| \| 0.042∗∗ \| \| 0.080∗∗∗” |  |

*Why E77_1 is the main estimate:* The specification presented in the main table with full covariates.

### E78 — In Ad creation task, Human-AI versus Human-Human on Human rating of text quality, for Higher vs lower human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E78_1 | main | Table G, col Text, row # Human Copy Edits×(H-AI) | Linear regression predicting human rating of text quality with full covariates, evaluating the interaction of treatment with human copy edits. |  |  |  |  |  |  | 45803 | -0.032 | -0.032 | regression_coefficient | outcome_units | 0.027 |  |  |  |  | ad | p. 51 ✓ “# Human Copy Edits×(H-AI) \| \| -0.032 \| \| -0.001 \| \| -0.019” |  |

*Why E78_1 is the main estimate:* The specification presented in the main table with full covariates.

### E79 — In Ad creation task, Human-Human on Human rating of image quality, for Higher vs lower human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E79_1 | main | Table G, col Image, row # Human Copy Edits | Linear regression predicting human rating of image quality with full covariates, evaluating the association with human copy edits. |  |  |  |  |  |  | 45803 | 0.042∗∗ | 0.042 | regression_coefficient | outcome_units | 0.014 |  |  |  |  | ad | p. 51 ✓ “# Human Copy Edits \| \| 0.140 ∗∗∗ \| \| 0.042∗∗ \| \| 0.080∗∗∗” |  |

*Why E79_1 is the main estimate:* The specification presented in the main table with full covariates.

### E80 — In Ad creation task, Human-AI versus Human-Human on Human rating of image quality, for Higher vs lower human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E80_1 | main | Table G, col Image, row # Human Copy Edits×(H-AI) | Linear regression predicting human rating of image quality with full covariates, evaluating the interaction of treatment with human copy edits. |  |  |  |  |  |  | 45803 | -0.001 | -0.001 | regression_coefficient | outcome_units | 0.027 |  |  |  |  | ad | p. 51 ✓ “# Human Copy Edits×(H-AI) \| \| -0.032 \| \| -0.001 \| \| -0.019” |  |

*Why E80_1 is the main estimate:* The specification presented in the main table with full covariates.

### E81 — In Ad creation task, Human-Human on Human rating of estimated click likelihood, for Higher vs lower human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E81_1 | main | Table G, col Click, row # Human Copy Edits | Regression with demographics and work process covariates |  |  |  |  |  |  | 45803 | 0.080∗∗∗ | 0.08 | regression_coefficient | points | 0.015 |  |  | ∗∗∗ |  | ad level | p. 51 ✓ “\| # Human Copy Edits \|  \| 0.140 ∗∗∗ \|  \| 0.042∗∗ \|  \| 0.080∗∗∗ \|” |  |

*Why E81_1 is the main estimate:* Only estimate provided.

### E82 — In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood, for Higher vs lower human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E82_1 | main | Table G, col Click, row # Human Copy Edits×(H-AI) | Regression with demographics and work process covariates |  |  |  |  |  |  | 45803 | -0.019 | -0.019 | regression_coefficient | points | 0.026 |  |  |  |  | ad level | p. 51 ✓ “\| # Human Copy Edits×(H-AI) \|  \| -0.032 \|  \| -0.001 \|  \| -0.019 \|” |  |

*Why E82_1 is the main estimate:* Only estimate provided.

### E83 — In Ad creation task, Human-Human on Human rating of text quality, for Higher vs lower human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E83_1 | main | Table G, col Text, row # Human Image Edits | Regression with demographics and work process covariates |  |  |  |  |  |  | 45803 | -2.165 ∗ | -2.165 | regression_coefficient | points | 0.893 |  |  | ∗ |  | ad level | p. 51 ✓ “\| # Human Image Edits \|  \| -2.165 ∗ \|  \| -1.054 \|  \| -0.664 \|” |  |

*Why E83_1 is the main estimate:* Only estimate provided.

### E84 — In Ad creation task, Human-AI versus Human-Human on Human rating of text quality, for Higher vs lower human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E84_1 | main | Table G, col Text, row # Human Image Edits×(H-AI) | Regression with demographics and work process covariates |  |  |  |  |  |  | 45803 | 2.255 ∗ | 2.255 | regression_coefficient | points | 1.004 |  |  | ∗ |  | ad level | p. 51 ✓ “\| # Human Image Edits×(H-AI) \|  \| 2.255 ∗ \|  \| 2.072∗ \|  \| 1.832∗ \|” |  |

*Why E84_1 is the main estimate:* Only estimate provided.

### E85 — In Ad creation task, Human-Human on Human rating of image quality, for Higher vs lower human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E85_1 | main | Table G, col Image, row # Human Image Edits | Regression with demographics and work process covariates |  |  |  |  |  |  | 45803 | -1.054 | -1.054 | regression_coefficient | points | 0.704 |  |  |  |  | ad level | p. 51 ✓ “\| # Human Image Edits \|  \| -2.165 ∗ \|  \| -1.054 \|  \| -0.664 \|” |  |

*Why E85_1 is the main estimate:* Only estimate provided.

### E86 — In Ad creation task, Human-AI versus Human-Human on Human rating of image quality, for Higher vs lower human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E86_1 | main | Table G, col Image, row # Human Image Edits×(H-AI) | Regression with demographics and work process covariates |  |  |  |  |  |  | 45803 | 2.072∗ | 2.072 | regression_coefficient | points | 0.822 |  |  | ∗ |  | ad level | p. 51 ✓ “\| # Human Image Edits×(H-AI) \|  \| 2.255 ∗ \|  \| 2.072∗ \|  \| 1.832∗ \|” |  |

*Why E86_1 is the main estimate:* Only estimate provided.

### E87 — In Ad creation task, Human-Human on Human rating of estimated click likelihood, for Higher vs lower human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E87_1 | main | Table G, col Click, row # Human Image Edits | Regression with demographics and work process covariates |  |  |  |  |  |  | 45803 | -0.664 | -0.664 | regression_coefficient | points | 0.722 |  |  |  |  | ad level | p. 51 ✓ “\| # Human Image Edits \|  \| -2.165 ∗ \|  \| -1.054 \|  \| -0.664 \|” |  |

*Why E87_1 is the main estimate:* Only estimate provided.

### E88 — In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood, for Higher vs lower human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E88_1 | main | Table G, col Click, row # Human Image Edits×(H-AI) | Regression with demographics and work process covariates |  |  |  |  |  |  | 45803 | 1.832∗ | 1.832 | regression_coefficient | points | 0.827 |  |  | ∗ |  | ad level | p. 51 ✓ “\| # Human Image Edits×(H-AI) \|  \| 2.255 ∗ \|  \| 2.072∗ \|  \| 1.832∗ \|” |  |

*Why E88_1 is the main estimate:* Only estimate provided.

### E89 — In Ad creation task, Human-Human on AI rating of text quality, for Higher vs lower human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E89_1 | main | Table H, col Text, row # Human Copy Edits | Regression with demographics and work process covariates |  |  |  |  |  |  | 11024 | -0.004 | -0.004 | regression_coefficient | points | 0.011 |  |  |  |  | ad level | p. 52 ✓ “\| # Human Copy Edits \|  \| -0.004 \|  \| -0.005 \|  \| -0.025 ∗ \|” |  |

*Why E89_1 is the main estimate:* Only estimate provided.

### E90 — In Ad creation task, Human-AI versus Human-Human on AI rating of text quality, for Higher vs lower human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E90_1 | main | Table H, col Text, row # Human Copy Edits×(H-AI) | Regression with demographics and work process covariates |  |  |  |  |  |  | 11024 | -0.038 ∗ | -0.038 | regression_coefficient | points | 0.018 |  |  | ∗ |  | ad level | p. 52 ✓ “\| # Human Copy Edits×(H-AI) \|  \| -0.038 ∗ \|  \| 0.004 \|  \| -0.061 ∗∗∗ \|” |  |

*Why E90_1 is the main estimate:* Only estimate provided.

### E91 — In Ad creation task, Human-Human on AI rating of image quality, for Higher vs lower human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E91_1 | main | Table H, col Image, row # Human Copy Edits | Regression with demographics and work process covariates |  |  |  |  |  |  | 11024 | -0.005 | -0.005 | regression_coefficient | points | 0.01 |  |  |  |  | ad level | p. 52 ✓ “\| # Human Copy Edits \|  \| -0.004 \|  \| -0.005 \|  \| -0.025 ∗ \|” |  |

*Why E91_1 is the main estimate:* Only estimate provided.

### E92 — In Ad creation task, Human-AI versus Human-Human on AI rating of image quality, for Higher vs lower human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E92_1 | main | Table H, col Image, row # Human Copy Edits×(H-AI) | Regression with demographics and work process covariates |  |  |  |  |  |  | 11024 | 0.004 | 0.004 | regression_coefficient | points | 0.018 |  |  |  |  | ad level | p. 52 ✓ “\| # Human Copy Edits×(H-AI) \|  \| -0.038 ∗ \|  \| 0.004 \|  \| -0.061 ∗∗∗ \|” |  |

*Why E92_1 is the main estimate:* Only estimate provided.

### E93 — In Ad creation task, Human-Human on AI rating of estimated click likelihood, for Higher vs lower human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E93_1 | main | Table H, col Click, row # Human Copy Edits | Regression with demographics and work process covariates |  |  |  |  |  |  | 11024 | -0.025 ∗ | -0.025 | regression_coefficient | points | 0.01 |  |  | ∗ |  | ad level | p. 52 ✓ “\| # Human Copy Edits \|  \| -0.004 \|  \| -0.005 \|  \| -0.025 ∗ \|” |  |

*Why E93_1 is the main estimate:* Only estimate provided.

### E94 — In Ad creation task, Human-AI versus Human-Human on AI rating of estimated click likelihood, for Higher vs lower human copy edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E94_1 | main | Table H, col Click, row # Human Copy Edits×(H-AI) | Regression with demographics and work process covariates |  |  |  |  |  |  | 11024 | -0.061 ∗∗∗ | -0.061 | regression_coefficient | points | 0.016 |  |  | ∗∗∗ |  | ad level | p. 52 ✓ “\| # Human Copy Edits×(H-AI) \|  \| -0.038 ∗ \|  \| 0.004 \|  \| -0.061 ∗∗∗ \|” |  |

*Why E94_1 is the main estimate:* Only estimate provided.

### E95 — In Ad creation task, Human-Human on AI rating of text quality, for Higher vs lower human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E95_1 | main | Table H, col Text, row # Human Image Edits | Regression with demographics and work process covariates |  |  |  |  |  |  | 11024 | -1.460 ∗∗ | -1.46 | regression_coefficient | points | 0.527 |  |  | ∗∗ |  | ad level | p. 52 ✓ “\| # Human Image Edits \|  \| -1.460 ∗∗ \|  \| -1.909∗∗∗ \|  \| -1.259∗∗ \|” |  |

*Why E95_1 is the main estimate:* Only estimate provided.

### E96 — In Ad creation task, Human-AI versus Human-Human on AI rating of text quality, for Higher vs lower human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E96_1 | main | Table H, col Text, row # Human Image Edits×(H-AI) | Regression with demographics and work process covariates |  |  |  |  |  |  | 11024 | 0.342 | 0.342 | regression_coefficient | points | 0.581 |  |  |  |  | ad level | p. 52 ✓ “\| # Human Image Edits×(H-AI) \|  \| 0.342 \|  \| 2.381 ∗∗∗ \|  \| 0.999∗ \|” |  |

*Why E96_1 is the main estimate:* Only estimate provided.

### E97 — In Ad creation task, Human-Human on AI rating of image quality, for Higher vs lower human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E97_1 | main | Table H, col Image, row # Human Image Edits | Regression with demographics and work process covariates |  |  |  |  |  |  | 11024 | -1.909∗∗∗ | -1.909 | regression_coefficient | points | 0.446 |  |  | ∗∗∗ |  | ad level | p. 52 ✓ “\| # Human Image Edits \|  \| -1.460 ∗∗ \|  \| -1.909∗∗∗ \|  \| -1.259∗∗ \|” |  |

*Why E97_1 is the main estimate:* Only estimate provided.

### E98 — In Ad creation task, Human-AI versus Human-Human on AI rating of image quality, for Higher vs lower human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E98_1 | main | Table H, col Image, row # Human Image Edits×(H-AI) | Regression with demographics and work process covariates |  |  |  |  |  |  | 11024 | 2.381 ∗∗∗ | 2.381 | regression_coefficient | points | 0.507 |  |  | ∗∗∗ |  | ad level | p. 52 ✓ “\| # Human Image Edits×(H-AI) \|  \| 0.342 \|  \| 2.381 ∗∗∗ \|  \| 0.999∗ \|” |  |

*Why E98_1 is the main estimate:* Only estimate provided.

### E99 — In Ad creation task, Human-Human on AI rating of estimated click likelihood, for Higher vs lower human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E99_1 | main | Table H, col Click, row # Human Image Edits | Regression with demographics and work process covariates |  |  |  |  |  |  | 11024 | -1.259∗∗ | -1.259 | regression_coefficient | points | 0.425 |  |  | ∗∗ |  | ad level | p. 52 ✓ “\| # Human Image Edits \|  \| -1.460 ∗∗ \|  \| -1.909∗∗∗ \|  \| -1.259∗∗ \|” |  |

*Why E99_1 is the main estimate:* Only estimate provided.

### E100 — In Ad creation task, Human-AI versus Human-Human on AI rating of estimated click likelihood, for Higher vs lower human image edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E100_1 | main | Table H, col Click, row # Human Image Edits×(H-AI) | Regression with demographics and work process covariates |  |  |  |  |  |  | 11024 | 0.999∗ | 0.999 | regression_coefficient | points | 0.477 |  |  | ∗ |  | ad level | p. 52 ✓ “\| # Human Image Edits×(H-AI) \|  \| 0.342 \|  \| 2.381 ∗∗∗ \|  \| 0.999∗ \|” |  |

*Why E100_1 is the main estimate:* Only estimate provided.

### Estimands without a number

- E64: The text states 'We also found that directive communication was positively associated with more delegation' but no number is printed for this effect.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Row Spend, columns CPC ($), CTR (%), VTD (log-sec): Effect of advertising spend on outcomes
- Table I, Row Spend, all columns: Effect of advertising spend on VTR and VTD
- Table 5, Row Recognition, all columns: Effect of correct partner recognition in Human-Human teams
- Table G, Row # Submissions, all columns: Effect of number of submissions on human ratings
- Table G, Row # AI Images Generated, all columns: Effect of AI images on human ratings
- Table G, Row # Human Messages, all columns: Effect of human messages on human ratings
- Table H, Row # Submissions, all columns: Effect of number of submissions on AI ratings
- Table H, Row # AI Images Generated, all columns: Effect of AI images on AI ratings
- Table H, Row # Human Messages, all columns: Effect of human messages on AI ratings

*Pass c was asked in 3 request(s) of 40, 40, 20 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 19 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 14 ✓) |
| unit_of_analysis | "individual" (p. 19 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2024 (p. 15 ✓) |
| period_start_month | 10 |
| period_end_year | 2025 (p. 19 ✓) |
| period_end_month | 2 |
| sample_size | 2234 (p. 15 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| preregistration_id | "osf.io/jfzha and osf.io/95dhu" (p. 11 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 16 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 34 ✓) |
| focus_dimension | ["supply"] (p. 38 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "marketing campaigns for a think tank's year-end annual report" |
| task_label | "thinking_creatively" (p. 4 ✓) |
| soc_major_group | "27" (p. 4 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 14 ✓) |
| task_notes | "Ads were evaluated by human raters, an AI model, and through a field experiment on the X platform." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "participants, representative of the U.S. population" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["US"] (p. 15 ✓) |
| n_arm | 976 (p. 15 ✓) |
| arm_description | "Collaborates with another human participant in real-time." (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Human-AI" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "participants, representative of the U.S. population" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["US"] (p. 15 ✓) |
| n_arm | 1258 (p. 15 ✓) |
| arm_description | "Collaborates with an AI agent (gpt-4o) that has full context of the UI and can take actions." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-2024-08-06" (p. 12 ✓) |
| ai_role | "ai_as_counterpart" (p. 6 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | true (p. 35 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 216 result row(s) (99 reference-arm rows, 198 marked main). Quotes found: 333/339.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Team submissions | full sample |  | reference | ✓ |  | 7.623 |  |  |  |  | Table B, col Team, row Human-AI |
| T1 | T1 | C | Team submissions | full sample |  | main | ✓ |  |  |  | -1.847 *** | 0.315 |  | Table B, col Team, row Human-AI |
| T1 | C |  | Individual submissions | full sample |  | reference | ✓ |  | 4.601 |  |  |  |  | Table 2, col Productivity, row Human-AI |
| T1 | T1 | C | Individual submissions | full sample |  | main | ✓ |  |  |  | 1.954 *** | 0.197 |  | Table 2, col Productivity, row Human-AI |
| T1 | T1 | C | Individual submissions | full sample |  | supporting |  |  |  |  | 1.925*** | 0.197 |  | Table B, col Individual, row Human-AI |
| T1 | C |  | Human rating of text quality | full sample |  | reference | ✓ |  | 5.011 |  |  |  |  | Table 2, col Text, row Human-AI |
| T1 | T1 | C | Human rating of text quality | full sample |  | main | ✓ |  |  |  | 0.327*** | 0.024 |  | Table 2, col Text, row Human-AI |
| T1 | T1 | C | Human rating of text quality | full sample |  | robustness |  |  |  |  | 0.432*** | 0.052 |  | Table G, col Text, row Human-AI |
| T1 | C |  | Human rating of image quality | full sample |  | reference | ✓ |  | 4.666 |  |  |  |  | Table 2, col Image, row Human-AI |
| T1 | T1 | C | Human rating of image quality | full sample |  | main | ✓ |  |  |  | -0.133*** | 0.021 |  | Table 2, col Image, row Human-AI |
| T1 | T1 | C | Human rating of image quality | full sample |  | robustness |  |  |  |  | -0.165*** | 0.044 |  | Table G, col Image, row Human-AI |
| T1 | C |  | Human rating of estimated click likelihood | full sample |  | reference | ✓ |  | 3.698 |  |  |  |  | Table 2, col Click, row Human-AI |
| T1 | T1 | C | Human rating of estimated click likelihood | full sample |  | main | ✓ |  |  |  | -0.013 | 0.021 |  | Table 2, col Click, row Human-AI |
| T1 | T1 | C | Human rating of estimated click likelihood | full sample |  | robustness |  |  |  |  | 0.027 | 0.044 |  | Table G, col Click, row Human-AI |
| T1 | C |  | Output diversity | full sample |  | reference | ✓ |  | 0.303 |  |  |  |  | Table 2, col Output Diversity, row Human-AI |
| T1 | T1 | C | Output diversity | full sample |  | main | ✓ |  |  |  | -0.094 *** | 0.006 | <0.001 | Table 2, col Output Diversity, row Human-AI |
| T1 | C |  | Cost-per-click | full sample |  | reference | ✓ |  | 11.628 |  |  |  |  | Table 3, col CPC ($), row Human-AI |
| T1 | T1 | C | Cost-per-click | full sample |  | main | ✓ |  |  |  | 0.122 | 0.213 |  | Table 3, col CPC ($), row Human-AI |
| T1 | C |  | Click-through rate | full sample |  | reference | ✓ |  | -0.028 |  |  |  |  | Table 3, col CTR (%), row Human-AI |
| T1 | T1 | C | Click-through rate | full sample |  | main | ✓ |  |  |  | -0.000 | 0.004 |  | Table 3, col CTR (%), row Human-AI |
| T1 | C |  | View-through duration | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 3, col VTD (log-sec), row Human-AI |
| T1 | T1 | C | View-through duration | full sample |  | main | ✓ |  |  |  | 0.002 | 0.038 |  | Table 3, col VTD (log-sec), row Human-AI |
| T1 | T1 | C | View-through duration | full sample |  | robustness |  |  |  |  | 0.012 | 0.037 |  | Table I, col VTD (log-sec), row Human-AI |
| T1 | C |  | View-through rate | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table I, col VTR, row Human-AI |
| T1 | T1 | C | View-through rate | full sample |  | main | ✓ |  |  |  | 0.001 | 0.004 |  | Table I, col VTR, row Human-AI |
| T1 | T1 | C | View-through rate | full sample |  | supporting |  |  |  |  | -0.000 | 0.004 |  | Table I, col VTR, row Human-AI |
| T1 | C |  | Message count | full sample |  | reference | ✓ |  | 20.296 |  |  |  |  | Table 4, col Count, row Human-AI |
| T1 | T1 | C | Message count | full sample |  | main | ✓ |  |  |  | 12.580 *** | 0.843 |  | Table 4, col Count, row Human-AI |
| T1 | C |  | Task-oriented messages | full sample |  | reference | ✓ |  | 0.362 |  |  |  |  | Table 4, col Task-Oriented, row Human-AI |
| T1 | T1 | C | Task-oriented messages | full sample |  | main | ✓ |  |  |  | 0.090*** | 0.008 |  | Table 4, col Task-Oriented, row Human-AI |
| T1 | C |  | Interpersonal messages | full sample |  | reference | ✓ |  | 0.58 |  |  |  |  | Table 4, col Interpersonal, row Human-AI |
| T1 | T1 | C | Interpersonal messages | full sample |  | main | ✓ |  |  |  | -0.107*** | 0.008 |  | Table 4, col Interpersonal, row Human-AI |
| T1 | C |  | Content messages | full sample |  | reference | ✓ |  | 0.179 |  |  |  |  | Table D, col Content, row Human-AI |
| T1 | T1 | C | Content messages | full sample |  | main | ✓ |  |  |  | 0.048 *** | 0.006 |  | Table D, col Content, row Human-AI |
| T1 | C |  | Process messages | full sample |  | reference | ✓ |  | 0.187 |  |  |  |  | Table D, col Process, row Human-AI |
| T1 | T1 | C | Process messages | full sample |  | main | ✓ |  |  |  | 0.040*** | 0.006 |  | Table D, col Process, row Human-AI |
| T1 | C |  | Emotional messages | full sample |  | reference | ✓ |  | 0.195 |  |  |  |  | Table D, col Emotional, row Human-AI |
| T1 | T1 | C | Emotional messages | full sample |  | main | ✓ |  |  |  | -0.044*** | 0.005 |  | Table D, col Emotional, row Human-AI |
| T1 | C |  | Social messages | full sample |  | reference | ✓ |  | 0.391 |  |  |  |  | Table D, col Social, row Human-AI |
| T1 | T1 | C | Social messages | full sample |  | main | ✓ |  |  |  | -0.067*** | 0.007 |  | Table D, col Social, row Human-AI |
| T1 | C |  | Feedback messages | full sample |  | reference | ✓ |  | 0.048 |  |  |  |  | Table D, col Feedback, row Human-AI |
| T1 | T1 | C | Feedback messages | full sample |  | main | ✓ |  |  |  | 0.022*** | 0.003 |  | Table D, col Feedback, row Human-AI |
| T1 | C |  | Copy edits | full sample |  | reference | ✓ |  | 1676.458 |  |  |  |  | Table 4, col Copy Edits, row Human-AI |
| T1 | T1 | C | Copy edits | full sample |  | main | ✓ |  |  |  | -1032.406*** | 33.588 |  | Table 4, col Copy Edits, row Human-AI |
| T1 | C |  | Delegation | full sample |  | reference | ✓ |  | 0.478 |  |  |  |  | Table 4, col Delegation, row Human-AI |
| T1 | T1 | C | Delegation | full sample |  | main | ✓ |  |  |  | 0.083*** | 0.01 | <0.001 | Table 4, col Delegation, row Human-AI |
| T1 | C |  | Image edits | full sample |  | reference | ✓ |  | 28.397 |  |  |  |  | Table C, col Image Edits, row Human-AI |
| T1 | T1 | C | Image edits | full sample |  | main | ✓ |  |  |  | 6.592*** | 0.931 |  | Table C, col Image Edits, row Human-AI |
| T1 | C |  | AI image generations | full sample |  | reference | ✓ |  | 6.067 |  |  |  |  | Table C, col AI Images, row Human-AI |
| T1 | T1 | C | AI image generations | full sample |  | main | ✓ |  |  |  | 0.328 | 0.219 |  | Table C, col AI Images, row Human-AI |
| T1 | C |  | Headline completion | full sample |  | reference | ✓ |  | 0.808 |  |  |  |  | Table E, col Headline, row Human-AI |
| T1 | T1 | C | Headline completion | full sample |  | main | ✓ |  |  |  | 0.150 *** | 0.014 |  | Table E, col Headline, row Human-AI |
| T1 | C |  | Primary text completion | full sample |  | reference | ✓ |  | 0.769 |  |  |  |  | Table E, col Primary Text, row Human-AI |
| T1 | T1 | C | Primary text completion | full sample |  | main | ✓ |  |  |  | 0.169*** | 0.014 |  | Table E, col Primary Text, row Human-AI |
| T1 | C |  | Description completion | full sample |  | reference | ✓ |  | 0.719 |  |  |  |  | Table E, col Description, row Human-AI |
| T1 | T1 | C | Description completion | full sample |  | main | ✓ |  |  |  | 0.161*** | 0.015 |  | Table E, col Description, row Human-AI |
| T1 | C |  | AI rating of text quality | full sample |  | reference | ✓ |  | 5.463 |  |  |  |  | Table H, col Text, row Human-AI |
| T1 | T1 | C | AI rating of text quality | full sample |  | main | ✓ |  |  |  | 0.128 *** | 0.015 |  | Table H, col Text, row Human-AI |
| T1 | T1 | C | AI rating of text quality | full sample |  | robustness |  |  |  |  | 0.120*** | 0.031 |  | Table H, col Text, row Human-AI |
| T1 | C |  | AI rating of image quality | full sample |  | reference | ✓ |  | 6.494 |  |  |  |  | Table H, col Image, row Human-AI |
| T1 | T1 | C | AI rating of image quality | full sample |  | main | ✓ |  |  |  | -0.011 | 0.015 |  | Table H, col Image, row Human-AI |
| T1 | T1 | C | AI rating of image quality | full sample |  | robustness |  |  |  |  | -0.114 *** | 0.03 |  | Table H, col Image, row Human-AI |
| T1 | C |  | AI rating of estimated click likelihood | full sample |  | reference | ✓ |  | 5.281 |  |  |  |  | Table H, col Click, row Human-AI |
| T1 | T1 | C | AI rating of estimated click likelihood | full sample |  | main | ✓ |  |  |  | 0.071*** | 0.013 |  | Table H, col Click, row Human-AI |
| T1 | T1 | C | AI rating of estimated click likelihood | full sample |  | robustness |  |  |  |  | 0.040 | 0.027 |  | Table H, col Click, row Human-AI |
| T1 | C |  | Message count | Did not recognize partner |  | reference | ✓ |  | 17.069 |  |  |  |  | Table 5, col Count, row Human-AI |
| T1 | T1 | C | Message count | Did not recognize partner |  | main | ✓ |  |  |  | 3.280 * | 1.317 |  | Table 5, col Count, row Human-AI |
| T1 | C |  | Message count | Correctly recognized partner vs Did not recognize partner |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Count, row Human-AI×Recognition |
| T1 | T1 | C | Message count | Correctly recognized partner vs Did not recognize partner |  | main | ✓ |  |  |  | 11.453 *** | 1.676 | <0.001 | Table 5, col Count, row Human-AI×Recognition |
| T1 | C |  | Task-oriented messages | Did not recognize partner |  | reference | ✓ |  | 0.371 |  |  |  |  | Table 5, col Task-Oriented, row Human-AI |
| T1 | T1 | C | Task-oriented messages | Did not recognize partner |  | main | ✓ |  |  |  | 0.044** | 0.016 |  | Table 5, col Task-Oriented, row Human-AI |
| T1 | C |  | Task-oriented messages | Correctly recognized partner vs Did not recognize partner |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Task-Oriented, row Human-AI×Recognition |
| T1 | T1 | C | Task-oriented messages | Correctly recognized partner vs Did not recognize partner |  | main | ✓ |  |  |  | 0.061*** | 0.018 | <0.001 | Table 5, col Task-Oriented, row Human-AI×Recognition |
| T1 | C |  | Interpersonal messages | Did not recognize partner |  | reference | ✓ |  | 0.584 |  |  |  |  | Table 5, col Interpersonal, row Human-AI |
| T1 | T1 | C | Interpersonal messages | Did not recognize partner |  | main | ✓ |  |  |  | -0.066*** | 0.016 |  | Table 5, col Interpersonal, row Human-AI |
| T1 | C |  | Interpersonal messages | Correctly recognized partner vs Did not recognize partner |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Interpersonal, row Human-AI×Recognition |
| T1 | T1 | C | Interpersonal messages | Correctly recognized partner vs Did not recognize partner |  | main | ✓ |  |  |  | -0.059** | 0.019 | <0.01 | Table 5, col Interpersonal, row Human-AI×Recognition |
| T1 | C |  | Copy edits | Did not recognize partner |  | reference | ✓ |  | 1632.538 |  |  |  |  | Table 5, col Copy Edits, row Human-AI |
| T1 | T1 | C | Copy edits | Did not recognize partner |  | main | ✓ |  |  |  | -1155.053*** | 48.054 | <0.001 | Table 5, col Copy Edits, row Human-AI |
| T1 | C |  | Copy edits | Correctly recognized partner vs Did not recognize partner |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Copy Edits, row Human-AI×Recognition |
| T1 | T1 | C | Copy edits | Correctly recognized partner vs Did not recognize partner |  | main | ✓ |  |  |  | 150.632* | 66.08 | <0.05 | Table 5, col Copy Edits, row Human-AI×Recognition |
| T1 | C |  | Delegation | Did not recognize partner |  | reference | ✓ |  | 0.483 |  |  |  |  | Table 5, col Delegation, row Human-AI |
| T1 | T1 | C | Delegation | Did not recognize partner |  | main | ✓ |  |  |  | 0.043* | 0.02 |  | Table 5, col Delegation, row Human-AI |
| T1 | C |  | Delegation | Correctly recognized partner vs Did not recognize partner |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Delegation, row Human-AI×Recognition |
| T1 | T1 | C | Delegation | Correctly recognized partner vs Did not recognize partner |  | main | ✓ |  |  |  | 0.056* | 0.023 | <0.05 | Table 5, col Delegation, row Human-AI×Recognition |
| T1 | null |  | Individual submissions | Higher vs lower task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented |
| T1 | C | null | Individual submissions | Higher vs lower task-oriented communication |  | main | ✓ |  |  |  | -4.187 *** | 0.847 | <0.001 | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented |
| T1 | C |  | Individual submissions | Higher vs lower task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI |
| T1 | T1 | C | Individual submissions | Higher vs lower task-oriented communication |  | main | ✓ |  |  |  | 4.693 *** | 1.242 | <0.001 | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI |
| T1 | null |  | Human rating of text quality | Higher vs lower task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Text, row Task-Oriented |
| T1 | C | null | Human rating of text quality | Higher vs lower task-oriented communication |  | main | ✓ |  |  |  | -0.416∗ | 0.166 | <0.05 | Table 6, panel Panel A: Communication, col Text, row Task-Oriented |
| T1 | C |  | Human rating of text quality | Higher vs lower task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI |
| T1 | T1 | C | Human rating of text quality | Higher vs lower task-oriented communication |  | main | ✓ |  |  |  | 0.746∗∗∗ | 0.206 | <0.001 | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI |
| T1 | null |  | Human rating of image quality | Higher vs lower task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Image, row Task-Oriented |
| T1 | C | null | Human rating of image quality | Higher vs lower task-oriented communication |  | main | ✓ |  |  |  | -0.267∗ | 0.126 | <0.05 | Table 6, panel Panel A: Communication, col Image, row Task-Oriented |
| T1 | C |  | Human rating of image quality | Higher vs lower task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI |
| T1 | T1 | C | Human rating of image quality | Higher vs lower task-oriented communication |  | main | ✓ |  |  |  | 0.506∗∗ | 0.173 | <0.01 | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI |
| T1 | null |  | Human rating of estimated click likelihood | Higher vs lower task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Click, row Task-Oriented |
| T1 | C | null | Human rating of estimated click likelihood | Higher vs lower task-oriented communication |  | main | ✓ |  |  |  | -0.286∗ | 0.124 |  | Table 6, panel Panel A: Communication, col Click, row Task-Oriented |
| T1 | C |  | Human rating of estimated click likelihood | Higher vs lower task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI |
| T1 | T1 | C | Human rating of estimated click likelihood | Higher vs lower task-oriented communication |  | main | ✓ |  |  |  | 0.584∗∗∗ | 0.166 | <0.001 | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI |
| T1 | null |  | Output diversity | Higher vs lower task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented |
| T1 | C | null | Output diversity | Higher vs lower task-oriented communication |  | main | ✓ |  |  |  | 0.011 | 0.027 |  | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented |
| T1 | C |  | Output diversity | Higher vs lower task-oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI |
| T1 | T1 | C | Output diversity | Higher vs lower task-oriented communication |  | main | ✓ |  |  |  | -0.035 | 0.035 |  | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI |
| T1 | null |  | Individual submissions | Higher vs lower interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal |
| T1 | C | null | Individual submissions | Higher vs lower interpersonal communication |  | main | ✓ |  |  |  | 4.247∗∗∗ | 0.754 | <0.001 | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal |
| T1 | C |  | Individual submissions | Higher vs lower interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI |
| T1 | T1 | C | Individual submissions | Higher vs lower interpersonal communication |  | main | ✓ |  |  |  | -4.799∗∗∗ | 1.141 | <0.001 | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI |
| T1 | null |  | Human rating of text quality | Higher vs lower interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Text, row Interpersonal |
| T1 | C | null | Human rating of text quality | Higher vs lower interpersonal communication |  | main | ✓ |  |  |  | 0.269 | 0.156 |  | Table 6, panel Panel A: Communication, col Text, row Interpersonal |
| T1 | C |  | Human rating of text quality | Higher vs lower interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI |
| T1 | T1 | C | Human rating of text quality | Higher vs lower interpersonal communication |  | main | ✓ |  |  |  | -0.685∗∗∗ | 0.195 | <0.001 | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI |
| T1 | null |  | Human rating of image quality | Higher vs lower interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Image, row Interpersonal |
| T1 | C | null | Human rating of image quality | Higher vs lower interpersonal communication |  | main | ✓ |  |  |  | 0.211 | 0.118 |  | Table 6, panel Panel A: Communication, col Image, row Interpersonal |
| T1 | C |  | Human rating of image quality | Higher vs lower interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI |
| T1 | T1 | C | Human rating of image quality | Higher vs lower interpersonal communication |  | main | ✓ |  |  |  | -0.581∗∗∗ | 0.168 | <0.001 | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI |
| T1 | null |  | Human rating of estimated click likelihood | Higher vs lower interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Click, row Interpersonal |
| T1 | C | null | Human rating of estimated click likelihood | Higher vs lower interpersonal communication |  | main | ✓ |  |  |  | 0.194 | 0.119 |  | Table 6, panel Panel A: Communication, col Click, row Interpersonal |
| T1 | C |  | Human rating of estimated click likelihood | Higher vs lower interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI |
| T1 | T1 | C | Human rating of estimated click likelihood | Higher vs lower interpersonal communication |  | main | ✓ |  |  |  | -0.599∗∗∗ | 0.161 | <0.001 | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI |
| T1 | null |  | Output diversity | Higher vs lower interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal |
| T1 | C | null | Output diversity | Higher vs lower interpersonal communication |  | main | ✓ |  |  |  | 0.014 | 0.026 |  | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal |
| T1 | C |  | Output diversity | Higher vs lower interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI |
| T1 | T1 | C | Output diversity | Higher vs lower interpersonal communication |  | main | ✓ |  |  |  | 0.030 | 0.034 |  | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI |
| T1 | null |  | Individual submissions | Higher vs lower delegation |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B: Task Execution, col Productivity, row Delegation |
| T1 | T1 | null | Individual submissions | Higher vs lower delegation |  | main | ✓ |  |  |  | -1.382∗ | 0.586 | <0.05 | Table 6, panel Panel B: Task Execution, col Productivity, row Delegation |
| T1 | null |  | Human rating of text quality | Higher vs lower delegation |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B: Task Execution, col Text, row Delegation |
| T1 | T1 | null | Human rating of text quality | Higher vs lower delegation |  | main | ✓ |  |  |  | 0.302∗∗∗ | 0.071 | <0.001 | Table 6, panel Panel B: Task Execution, col Text, row Delegation |
| T1 | null |  | Human rating of image quality | Higher vs lower delegation |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B: Task Execution, col Image, row Delegation |
| T1 | T1 | null | Human rating of image quality | Higher vs lower delegation |  | main | ✓ |  |  |  | 0.132 | 0.069 |  | Table 6, panel Panel B: Task Execution, col Image, row Delegation |
| T1 | null |  | Human rating of estimated click likelihood | Higher vs lower delegation |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B: Task Execution, col Click, row Delegation |
| T1 | T1 | null | Human rating of estimated click likelihood | Higher vs lower delegation |  | main | ✓ |  |  |  | 0.178∗∗ | 0.065 | <0.01 | Table 6, panel Panel B: Task Execution, col Click, row Delegation |
| T1 | null |  | Output diversity | Higher vs lower delegation |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B: Task Execution, col Output Diversity, row Delegation |
| T1 | T1 | null | Output diversity | Higher vs lower delegation |  | main | ✓ |  |  |  | -0.083∗∗∗ | 0.012 | <0.001 | Table 6, panel Panel B: Task Execution, col Output Diversity, row Delegation |
| T1 | null |  | Cost-per-click | Higher vs lower image quality |  | reference | ✓ |  |  |  |  |  |  | Table 3, col CPC ($), row Image |
| T1 | C | null | Cost-per-click | Higher vs lower image quality |  | main | ✓ |  |  |  | -0.290∗ | 0.132 |  | Table 3, col CPC ($), row Image |
| T1 | null |  | Click-through rate | Higher vs lower image quality |  | reference | ✓ |  |  |  |  |  |  | Table 3, col CTR (%), row Image |
| T1 | C | null | Click-through rate | Higher vs lower image quality |  | main | ✓ |  |  |  | 0.002 | 0.003 |  | Table 3, col CTR (%), row Image |
| T1 | null |  | View-through duration | Higher vs lower image quality |  | reference | ✓ |  |  |  |  |  |  | Table 3, col VTD (log-sec), row Image |
| T1 | C | null | View-through duration | Higher vs lower image quality |  | main | ✓ |  |  |  | -0.002 | 0.023 |  | Table 3, col VTD (log-sec), row Image |
| T1 | C | null | View-through duration | Higher vs lower image quality |  | robustness |  |  |  |  | -0.002 | 0.023 |  | Table I, col VTD (log-sec), row Image |
| T1 | C | null | View-through duration | Higher vs lower image quality |  | robustness |  |  |  |  | -0.002 | 0.023 |  | Table I, col VTD (log-sec), row Image |
| T1 | null |  | View-through rate | Higher vs lower image quality |  | reference | ✓ |  |  |  |  |  |  | Table I, col VTR, row Image |
| T1 | C | null | View-through rate | Higher vs lower image quality |  | main | ✓ |  |  |  | -0.003 | 0.002 |  | Table I, col VTR, row Image |
| T1 | C | null | View-through rate | Higher vs lower image quality |  | robustness |  |  |  |  | -0.003 | 0.002 |  | Table I, col VTR, row Image |
| T1 | null |  | Cost-per-click | Higher vs lower text quality |  | reference | ✓ |  |  |  |  |  |  | Table 3, col CPC ($), row Text |
| T1 | C | null | Cost-per-click | Higher vs lower text quality |  | main | ✓ |  |  |  | -0.149 | 0.116 |  | Table 3, col CPC ($), row Text |
| T1 | null |  | Click-through rate | Higher vs lower text quality |  | reference | ✓ |  |  |  |  |  |  | Table 3, col CTR (%), row Text |
| T1 | C | null | Click-through rate | Higher vs lower text quality |  | main | ✓ |  |  |  | 0.007∗∗∗ | 0.002 |  | Table 3, col CTR (%), row Text |
| T1 | null |  | View-through duration | Higher vs lower text quality |  | reference | ✓ |  |  |  |  |  |  | Table 3, col VTD (log-sec), row Text |
| T1 | C | null | View-through duration | Higher vs lower text quality |  | main | ✓ |  |  |  | 0.037† | 0.019 | =0.051 | Table 3, col VTD (log-sec), row Text |
| T1 | C | null | View-through duration | Higher vs lower text quality |  | robustness |  |  |  |  | 0.037† | 0.019 |  | Table I, col VTD (log-sec), row Text |
| T1 | C | null | View-through duration | Higher vs lower text quality |  | robustness |  |  |  |  | 0.037† | 0.019 |  | Table I, col VTD (log-sec), row Text |
| T1 | null |  | View-through rate | Higher vs lower text quality |  | reference | ✓ |  |  |  |  |  |  | Table I, col VTR, row Text |
| T1 | C | null | View-through rate | Higher vs lower text quality |  | main | ✓ |  |  |  | 0.002 | 0.002 |  | Table I, col VTR, row Text |
| T1 | C | null | View-through rate | Higher vs lower text quality |  | robustness |  |  |  |  | 0.002 | 0.002 |  | Table I, col VTR, row Text |
| T1 | null |  | Cost-per-click | Higher vs lower estimated click likelihood |  | reference | ✓ |  |  |  |  |  |  | Table 3, col CPC ($), row Click |
| T1 | C | null | Cost-per-click | Higher vs lower estimated click likelihood |  | main | ✓ |  |  |  | 0.209 | 0.148 |  | Table 3, col CPC ($), row Click |
| T1 | null |  | Click-through rate | Higher vs lower estimated click likelihood |  | reference | ✓ |  |  |  |  |  |  | Table 3, col CTR (%), row Click |
| T1 | C | null | Click-through rate | Higher vs lower estimated click likelihood |  | main | ✓ |  |  |  | -0.002 | 0.003 |  | Table 3, col CTR (%), row Click |
| T1 | null |  | View-through duration | Higher vs lower estimated click likelihood |  | reference | ✓ |  |  |  |  |  |  | Table 3, col VTD (log-sec), row Click |
| T1 | C | null | View-through duration | Higher vs lower estimated click likelihood |  | main | ✓ |  |  |  | -0.008 | 0.027 |  | Table 3, col VTD (log-sec), row Click |
| T1 | C | null | View-through duration | Higher vs lower estimated click likelihood |  | robustness |  |  |  |  | -0.008 | 0.027 |  | Table I, col VTD (log-sec), row Click |
| T1 | C | null | View-through duration | Higher vs lower estimated click likelihood |  | robustness |  |  |  |  | -0.008 | 0.027 |  | Table I, col VTD (log-sec), row Click |
| T1 | null |  | View-through rate | Higher vs lower estimated click likelihood |  | reference | ✓ |  |  |  |  |  |  | Table I, col VTR, row Click |
| T1 | C | null | View-through rate | Higher vs lower estimated click likelihood |  | main | ✓ |  |  |  | -0.000 | 0.003 |  | Table I, col VTR, row Click |
| T1 | C | null | View-through rate | Higher vs lower estimated click likelihood |  | robustness |  |  |  |  | -0.000 | 0.003 |  | Table I, col VTR, row Click |
| T1 | null |  | Human rating of text quality | Higher vs lower human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Text, row # Human Copy Edits |
| T1 | C | null | Human rating of text quality | Higher vs lower human copy edits |  | main | ✓ |  |  |  | 0.140∗∗∗ | 0.017 |  | Table G, col Text, row # Human Copy Edits |
| T1 | C |  | Human rating of text quality | Higher vs lower human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Text, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | Human rating of text quality | Higher vs lower human copy edits |  | main | ✓ |  |  |  | -0.032 | 0.027 |  | Table G, col Text, row # Human Copy Edits×(H-AI) |
| T1 | null |  | Human rating of image quality | Higher vs lower human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Image, row # Human Copy Edits |
| T1 | C | null | Human rating of image quality | Higher vs lower human copy edits |  | main | ✓ |  |  |  | 0.042∗∗ | 0.014 |  | Table G, col Image, row # Human Copy Edits |
| T1 | C |  | Human rating of image quality | Higher vs lower human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Image, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | Human rating of image quality | Higher vs lower human copy edits |  | main | ✓ |  |  |  | -0.001 | 0.027 |  | Table G, col Image, row # Human Copy Edits×(H-AI) |
| T1 | null |  | Human rating of estimated click likelihood | Higher vs lower human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Click, row # Human Copy Edits |
| T1 | C | null | Human rating of estimated click likelihood | Higher vs lower human copy edits |  | main | ✓ |  |  |  | 0.080∗∗∗ | 0.015 | ∗∗∗ | Table G, col Click, row # Human Copy Edits |
| T1 | C |  | Human rating of estimated click likelihood | Higher vs lower human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Click, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | Human rating of estimated click likelihood | Higher vs lower human copy edits |  | main | ✓ |  |  |  | -0.019 | 0.026 |  | Table G, col Click, row # Human Copy Edits×(H-AI) |
| T1 | null |  | Human rating of text quality | Higher vs lower human image edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Text, row # Human Image Edits |
| T1 | C | null | Human rating of text quality | Higher vs lower human image edits |  | main | ✓ |  |  |  | -2.165 ∗ | 0.893 | ∗ | Table G, col Text, row # Human Image Edits |
| T1 | C |  | Human rating of text quality | Higher vs lower human image edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Text, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | Human rating of text quality | Higher vs lower human image edits |  | main | ✓ |  |  |  | 2.255 ∗ | 1.004 | ∗ | Table G, col Text, row # Human Image Edits×(H-AI) |
| T1 | null |  | Human rating of image quality | Higher vs lower human image edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Image, row # Human Image Edits |
| T1 | C | null | Human rating of image quality | Higher vs lower human image edits |  | main | ✓ |  |  |  | -1.054 | 0.704 |  | Table G, col Image, row # Human Image Edits |
| T1 | C |  | Human rating of image quality | Higher vs lower human image edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Image, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | Human rating of image quality | Higher vs lower human image edits |  | main | ✓ |  |  |  | 2.072∗ | 0.822 | ∗ | Table G, col Image, row # Human Image Edits×(H-AI) |
| T1 | null |  | Human rating of estimated click likelihood | Higher vs lower human image edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Click, row # Human Image Edits |
| T1 | C | null | Human rating of estimated click likelihood | Higher vs lower human image edits |  | main | ✓ |  |  |  | -0.664 | 0.722 |  | Table G, col Click, row # Human Image Edits |
| T1 | C |  | Human rating of estimated click likelihood | Higher vs lower human image edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Click, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | Human rating of estimated click likelihood | Higher vs lower human image edits |  | main | ✓ |  |  |  | 1.832∗ | 0.827 | ∗ | Table G, col Click, row # Human Image Edits×(H-AI) |
| T1 | null |  | AI rating of text quality | Higher vs lower human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Text, row # Human Copy Edits |
| T1 | C | null | AI rating of text quality | Higher vs lower human copy edits |  | main | ✓ |  |  |  | -0.004 | 0.011 |  | Table H, col Text, row # Human Copy Edits |
| T1 | C |  | AI rating of text quality | Higher vs lower human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Text, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | AI rating of text quality | Higher vs lower human copy edits |  | main | ✓ |  |  |  | -0.038 ∗ | 0.018 | ∗ | Table H, col Text, row # Human Copy Edits×(H-AI) |
| T1 | null |  | AI rating of image quality | Higher vs lower human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Image, row # Human Copy Edits |
| T1 | C | null | AI rating of image quality | Higher vs lower human copy edits |  | main | ✓ |  |  |  | -0.005 | 0.01 |  | Table H, col Image, row # Human Copy Edits |
| T1 | C |  | AI rating of image quality | Higher vs lower human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Image, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | AI rating of image quality | Higher vs lower human copy edits |  | main | ✓ |  |  |  | 0.004 | 0.018 |  | Table H, col Image, row # Human Copy Edits×(H-AI) |
| T1 | null |  | AI rating of estimated click likelihood | Higher vs lower human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Click, row # Human Copy Edits |
| T1 | C | null | AI rating of estimated click likelihood | Higher vs lower human copy edits |  | main | ✓ |  |  |  | -0.025 ∗ | 0.01 | ∗ | Table H, col Click, row # Human Copy Edits |
| T1 | C |  | AI rating of estimated click likelihood | Higher vs lower human copy edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Click, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | AI rating of estimated click likelihood | Higher vs lower human copy edits |  | main | ✓ |  |  |  | -0.061 ∗∗∗ | 0.016 | ∗∗∗ | Table H, col Click, row # Human Copy Edits×(H-AI) |
| T1 | null |  | AI rating of text quality | Higher vs lower human image edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Text, row # Human Image Edits |
| T1 | C | null | AI rating of text quality | Higher vs lower human image edits |  | main | ✓ |  |  |  | -1.460 ∗∗ | 0.527 | ∗∗ | Table H, col Text, row # Human Image Edits |
| T1 | C |  | AI rating of text quality | Higher vs lower human image edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Text, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | AI rating of text quality | Higher vs lower human image edits |  | main | ✓ |  |  |  | 0.342 | 0.581 |  | Table H, col Text, row # Human Image Edits×(H-AI) |
| T1 | null |  | AI rating of image quality | Higher vs lower human image edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Image, row # Human Image Edits |
| T1 | C | null | AI rating of image quality | Higher vs lower human image edits |  | main | ✓ |  |  |  | -1.909∗∗∗ | 0.446 | ∗∗∗ | Table H, col Image, row # Human Image Edits |
| T1 | C |  | AI rating of image quality | Higher vs lower human image edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Image, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | AI rating of image quality | Higher vs lower human image edits |  | main | ✓ |  |  |  | 2.381 ∗∗∗ | 0.507 | ∗∗∗ | Table H, col Image, row # Human Image Edits×(H-AI) |
| T1 | null |  | AI rating of estimated click likelihood | Higher vs lower human image edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Click, row # Human Image Edits |
| T1 | C | null | AI rating of estimated click likelihood | Higher vs lower human image edits |  | main | ✓ |  |  |  | -1.259∗∗ | 0.425 | ∗∗ | Table H, col Click, row # Human Image Edits |
| T1 | C |  | AI rating of estimated click likelihood | Higher vs lower human image edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Click, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | AI rating of estimated click likelihood | Higher vs lower human image edits |  | main | ✓ |  |  |  | 0.999∗ | 0.477 | ∗ | Table H, col Click, row # Human Image Edits×(H-AI) |

### Checks: 180 failing, 428 warnings

- **fail** `tasks[0].results[46].stats` quote_not_found: quote not found in the PDF text (p. 47): "Human-AI 6.592∗∗∗ (0.931) | Participants in human-AI teams made substantially fewer direct copy edits but engaged in mor"
- **fail** `tasks[0].results[47].stats` quote_not_found: quote not found in the PDF text (p. 47): "Human-AI 6.592∗∗∗ (0.931) | Participants in human-AI teams made substantially fewer direct copy edits but engaged in mor"
- **fail** `tasks[0].results[47].effect` quote_not_found: quote not found in the PDF text (p. 47): "Human-AI 6.592∗∗∗ (0.931) | Participants in human-AI teams made substantially fewer direct copy edits but engaged in mor"
- **fail** `tasks[0].results[48].stats` quote_not_found: quote not found in the PDF text (p. 47): "Human-AI 0.328 (0.219) | Participants in human-AI teams made substantially fewer direct copy edits but engaged in more i"
- **fail** `tasks[0].results[49].stats` quote_not_found: quote not found in the PDF text (p. 47): "Human-AI 0.328 (0.219) | Participants in human-AI teams made substantially fewer direct copy edits but engaged in more i"
- **fail** `tasks[0].results[49].effect` quote_not_found: quote not found in the PDF text (p. 47): "Human-AI 0.328 (0.219) | Participants in human-AI teams made substantially fewer direct copy edits but engaged in more i"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 7.623 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 4.601 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 5.011 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 4.666 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 3.698 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 0.303 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 11.628 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = -0.028 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 20.296 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 0.362 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 0.58 does not appear in its quote
- **fail** `tasks[0].results[32].stats:mean` number_not_in_quote: mean = 0.179 does not appear in its quote
- **fail** `tasks[0].results[34].stats:mean` number_not_in_quote: mean = 0.187 does not appear in its quote
- **fail** `tasks[0].results[36].stats:mean` number_not_in_quote: mean = 0.195 does not appear in its quote
- **fail** `tasks[0].results[38].stats:mean` number_not_in_quote: mean = 0.391 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = 0.048 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 1676.458 does not appear in its quote
- **fail** `tasks[0].results[44].stats:mean` number_not_in_quote: mean = 0.478 does not appear in its quote
- **fail** `tasks[0].results[46].stats:mean` number_not_in_quote: mean = 28.397 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 6.067 does not appear in its quote
- **fail** `tasks[0].results[50].stats:mean` number_not_in_quote: mean = 0.808 does not appear in its quote
- **fail** `tasks[0].results[52].stats:mean` number_not_in_quote: mean = 0.769 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 0.719 does not appear in its quote
- **fail** `tasks[0].results[56].stats:mean` number_not_in_quote: mean = 5.463 does not appear in its quote
- **fail** `tasks[0].results[59].stats:mean` number_not_in_quote: mean = 6.494 does not appear in its quote
- **fail** `tasks[0].results[62].stats:mean` number_not_in_quote: mean = 5.281 does not appear in its quote
- **fail** `tasks[0].results[65].stats:mean` number_not_in_quote: mean = 17.069 does not appear in its quote
- **fail** `tasks[0].results[69].stats:mean` number_not_in_quote: mean = 0.371 does not appear in its quote
- **fail** `tasks[0].results[73].stats:mean` number_not_in_quote: mean = 0.584 does not appear in its quote
- **fail** `tasks[0].results[77].stats:mean` number_not_in_quote: mean = 1632.538 does not appear in its quote
- **fail** `tasks[0].results[81].stats:mean` number_not_in_quote: mean = 0.483 does not appear in its quote
- **fail** `tasks[0].results[90].effect:se` number_not_in_quote: se = 0.166 does not appear in its quote
- **fail** `tasks[0].results[92].effect:se` number_not_in_quote: se = 0.206 does not appear in its quote
- **fail** `tasks[0].results[94].effect:se` number_not_in_quote: se = 0.126 does not appear in its quote
- **fail** `tasks[0].results[96].effect:se` number_not_in_quote: se = 0.173 does not appear in its quote
- **fail** `tasks[0].results[100].effect:se` number_not_in_quote: se = 0.166 does not appear in its quote
- **fail** `tasks[0].results[85]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[86]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[89]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[90]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[93]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[94]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[97]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[98]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[101]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[102]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[105]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[106]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[109]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[110]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[113]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[114]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[117]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[118]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[121]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[122]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[125]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[126]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[127]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[128]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[129]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[130]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[131]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[132]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[133]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[134]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[135]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[136]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[137]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[138]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[139]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[140]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[141]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[142]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[143]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[144]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[145]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[146]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[147]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[148]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[149]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[150]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[151]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[152]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[153]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[154]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[155]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[156]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[157]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[158]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[159]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[160]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[161]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[162]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[163]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[164]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[165]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[166]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[167]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[168]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[169]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[172]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[173]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[176]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[177]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[180]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[181]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[184]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[185]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[188]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[189]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[192]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[193]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[196]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[197]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[200]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[201]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[204]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[205]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[208]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[209]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `tasks[0].results[212]` arm_unknown: arm 'null' is not an arm of the task
- **fail** `tasks[0].results[213]` vs_arm_unknown: vs_arm 'null' is not an arm of the task
- **fail** `estimates[E3_robustness]` source_cell_mismatch: effect 0.432 is not printed in the cited cell “0.327 ∗∗∗” (Table G, row “Human-AI”, column “Text”)
- **fail** `estimates[E4_robustness]` source_cell_mismatch: effect -0.165 is not printed in the cited cell “-0.133∗∗∗” (Table G, row “Human-AI”, column “Image”)
- **fail** `estimates[E5_robustness]` source_cell_mismatch: effect 0.027 is not printed in the cited cell “-0.013” (Table G, row “Human-AI”, column “Click”)
- **fail** `estimates[E10_supporting]` source_cell_mismatch: effect 0.0 is not printed in the cited cell “0.001” (Table I, row “Human-AI”, column “VTR”)
- **fail** `estimates[E26_robustness]` source_cell_mismatch: effect 0.12 is not printed in the cited cell “0.128 ∗∗∗” (Table H, row “Human-AI”, column “Text”)
- **fail** `estimates[E27_robustness]` source_cell_mismatch: effect -0.114 is not printed in the cited cell “-0.011” (Table H, row “Human-AI”, column “Image”)
- **fail** `estimates[E28_robustness]` source_cell_mismatch: effect 0.04 is not printed in the cited cell “0.071∗∗∗” (Table H, row “Human-AI”, column “Click”)
- **fail** `estimates[E67_2]` source_cell_mismatch: effect -0.002 is not printed in the cited cell “” (Table I, row “Image”, column “VTD (log-sec)”)
- **fail** `estimates[E67_3]` source_cell_mismatch: effect -0.002 is not printed in the cited cell “” (Table I, row “Image”, column “VTD (log-sec)”)
- **fail** `estimates[E68_1]` source_cell_mismatch: effect -0.003 is not printed in the cited cell “” (Table I, row “Image”, column “VTR”)
- **fail** `estimates[E68_2]` source_cell_mismatch: effect -0.003 is not printed in the cited cell “” (Table I, row “Image”, column “VTR”)
- **fail** `estimates[E71_2]` source_cell_mismatch: effect 0.037 is not printed in the cited cell “” (Table I, row “Text”, column “VTD (log-sec)”)
- **fail** `estimates[E71_3]` source_cell_mismatch: effect 0.037 is not printed in the cited cell “” (Table I, row “Text”, column “VTD (log-sec)”)
- **fail** `estimates[E72_1]` source_cell_mismatch: effect 0.002 is not printed in the cited cell “” (Table I, row “Text”, column “VTR”)
- **fail** `estimates[E72_2]` source_cell_mismatch: effect 0.002 is not printed in the cited cell “” (Table I, row “Text”, column “VTR”)
- **fail** `estimates[E75_2]` source_cell_mismatch: effect -0.008 is not printed in the cited cell “” (Table I, row “Click”, column “VTD (log-sec)”)
- **fail** `estimates[E75_3]` source_cell_mismatch: effect -0.008 is not printed in the cited cell “” (Table I, row “Click”, column “VTD (log-sec)”)
- **fail** `estimates[E76_1]` source_cell_mismatch: effect -0.0 is not printed in the cited cell “” (Table I, row “Click”, column “VTR”)
- **fail** `estimates[E76_2]` source_cell_mismatch: effect -0.0 is not printed in the cited cell “” (Table I, row “Click”, column “VTR”)
- **fail** `estimates[E77_1]` source_cell_mismatch: effect 0.14 is not printed in the cited cell “” (Table G, row “# Human Copy Edits”, column “Text”)
- **fail** `estimates[E78_1]` source_cell_mismatch: effect -0.032 is not printed in the cited cell “” (Table G, row “# Human Copy Edits×(H-AI)”, column “Text”)
- **fail** `estimates[E79_1]` source_cell_mismatch: effect 0.042 is not printed in the cited cell “” (Table G, row “# Human Copy Edits”, column “Image”)
- **fail** `estimates[E80_1]` source_cell_mismatch: effect -0.001 is not printed in the cited cell “” (Table G, row “# Human Copy Edits×(H-AI)”, column “Image”)
- **fail** `estimates[E81_1]` source_cell_mismatch: effect 0.08 is not printed in the cited cell “” (Table G, row “# Human Copy Edits”, column “Click”)
- **fail** `estimates[E82_1]` source_cell_mismatch: effect -0.019 is not printed in the cited cell “” (Table G, row “# Human Copy Edits×(H-AI)”, column “Click”)
- **fail** `estimates[E83_1]` source_cell_mismatch: effect -2.165 is not printed in the cited cell “” (Table G, row “# Human Image Edits”, column “Text”)
- **fail** `estimates[E84_1]` source_cell_mismatch: effect 2.255 is not printed in the cited cell “” (Table G, row “# Human Image Edits×(H-AI)”, column “Text”)
- **fail** `estimates[E85_1]` source_cell_mismatch: effect -1.054 is not printed in the cited cell “” (Table G, row “# Human Image Edits”, column “Image”)
- **fail** `estimates[E86_1]` source_cell_mismatch: effect 2.072 is not printed in the cited cell “” (Table G, row “# Human Image Edits×(H-AI)”, column “Image”)
- **fail** `estimates[E87_1]` source_cell_mismatch: effect -0.664 is not printed in the cited cell “” (Table G, row “# Human Image Edits”, column “Click”)
- **fail** `estimates[E88_1]` source_cell_mismatch: effect 1.832 is not printed in the cited cell “” (Table G, row “# Human Image Edits×(H-AI)”, column “Click”)
- **fail** `estimates[E89_1]` source_cell_mismatch: effect -0.004 is not printed in the cited cell “” (Table H, row “# Human Copy Edits”, column “Text”)
- **fail** `estimates[E90_1]` source_cell_mismatch: effect -0.038 is not printed in the cited cell “” (Table H, row “# Human Copy Edits×(H-AI)”, column “Text”)
- **fail** `estimates[E91_1]` source_cell_mismatch: effect -0.005 is not printed in the cited cell “” (Table H, row “# Human Copy Edits”, column “Image”)
- **fail** `estimates[E92_1]` source_cell_mismatch: effect 0.004 is not printed in the cited cell “” (Table H, row “# Human Copy Edits×(H-AI)”, column “Image”)
- **fail** `estimates[E93_1]` source_cell_mismatch: effect -0.025 is not printed in the cited cell “” (Table H, row “# Human Copy Edits”, column “Click”)
- **fail** `estimates[E94_1]` source_cell_mismatch: effect -0.061 is not printed in the cited cell “” (Table H, row “# Human Copy Edits×(H-AI)”, column “Click”)
- **fail** `estimates[E95_1]` source_cell_mismatch: effect -1.46 is not printed in the cited cell “” (Table H, row “# Human Image Edits”, column “Text”)
- **fail** `estimates[E96_1]` source_cell_mismatch: effect 0.342 is not printed in the cited cell “” (Table H, row “# Human Image Edits×(H-AI)”, column “Text”)
- **fail** `estimates[E97_1]` source_cell_mismatch: effect -1.909 is not printed in the cited cell “” (Table H, row “# Human Image Edits”, column “Image”)
- **fail** `estimates[E98_1]` source_cell_mismatch: effect 2.381 is not printed in the cited cell “” (Table H, row “# Human Image Edits×(H-AI)”, column “Image”)
- **fail** `estimates[E99_1]` source_cell_mismatch: effect -1.259 is not printed in the cited cell “” (Table H, row “# Human Image Edits”, column “Click”)
- **fail** `estimates[E100_1]` source_cell_mismatch: effect 0.999 is not printed in the cited cell “” (Table H, row “# Human Image Edits×(H-AI)”, column “Click”)
- **fail** `estimates[E3_robustness]` se_differs_from_table: se 0.052 but the table prints “(0.024)”
- **fail** `estimates[E4_robustness]` se_differs_from_table: se 0.044 but the table prints “(0.021)”
- **fail** `estimates[E5_robustness]` se_differs_from_table: se 0.044 but the table prints “(0.021)”
- **fail** `estimates[E26_robustness]` se_differs_from_table: se 0.031 but the table prints “(0.015)”
- **fail** `estimates[E27_robustness]` se_differs_from_table: se 0.03 but the table prints “(0.015)”
- **fail** `estimates[E28_robustness]` se_differs_from_table: se 0.027 but the table prints “(0.013)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1751 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 2034 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1822 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1962 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 2233 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 11024 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:n_obs` number_on_page_not_in_quote: n_obs = 11024 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:n_obs` number_on_page_not_in_quote: n_obs = 11024 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 11024 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 11024 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:n_obs` number_on_page_not_in_quote: n_obs = 11024 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[74].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[76].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[78].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].effect:n_obs` number_on_page_not_in_quote: n_obs = 2233 is on the cited page but not in the quote
- **warn** `tasks[0].results[84].effect:n_obs` number_on_page_not_in_quote: n_obs = 2233 is on the cited page but not in the quote
- **warn** `tasks[0].results[86].effect:n_obs` number_on_page_not_in_quote: n_obs = 2041 is on the cited page but not in the quote
- **warn** `tasks[0].results[86].effect:se` number_on_page_not_in_quote: se = 0.847 is on the cited page but not in the quote
- **warn** `tasks[0].results[88].effect:n_obs` number_on_page_not_in_quote: n_obs = 2041 is on the cited page but not in the quote
- **warn** `tasks[0].results[88].effect:se` number_on_page_not_in_quote: se = 1.242 is on the cited page but not in the quote
- **warn** `tasks[0].results[90].effect:n_obs` n_not_in_quote: n_obs = 2041 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[92].effect:n_obs` n_not_in_quote: n_obs = 2041 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[94].effect:n_obs` n_not_in_quote: n_obs = 2041 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[96].effect:n_obs` n_not_in_quote: n_obs = 2041 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[98].effect:n_obs` number_on_page_not_in_quote: n_obs = 2041 is on the cited page but not in the quote
- **warn** `tasks[0].results[98].effect:se` number_on_page_not_in_quote: se = 0.124 is on the cited page but not in the quote
- **warn** `tasks[0].results[100].effect:n_obs` n_not_in_quote: n_obs = 2041 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[102].effect:n_obs` number_on_page_not_in_quote: n_obs = 2030 is on the cited page but not in the quote
- **warn** `tasks[0].results[102].effect:se` number_on_page_not_in_quote: se = 0.027 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 28 of 28
- estimands: 60 in both runs, 40 only here, 40 only in r2
- estimates: 105 stable, 0 with a differing field, 12 without a counterpart in r2, 0 extra in r2 (36 matched by their cell under another estimand)
- design cells equal: study 14/14, tasks 4/4, arms 13/16
- design cells over 0 runs and the primary: 31 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: ('substitute_complement',) by 2 of 3 readings; also () (1)
- `tasks[0].arms[0].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
