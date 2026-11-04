# Split extraction, a trial — Collaborating with AI Agents: Field Experiments on Teamwork, Productivity, and Performance (23362b2f0f92)

Four passes run 2026-11-04 01:11 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 49,988 input and 6,193 output tokens, about $0.17. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Ad creation task | Participants collaborated in pairs (human-human or human-AI) in a real-time workspace to create and submit marketing campaigns, including ad copy and images. | 2,234 participants representative of the U.S. population from Prolific | p. 4 ✓ “A total of 2,234 participants, representative of the U.S. population, were recruited through Prolific and randomly assigned to human-human or human-AI teams using the Pairit platform. Teams worked collaboratively to create marketing campaigns for a think tank’s year-end annual report, including generating and selecting ad images and writing ad copy and calls to action.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-Human | Participants collaborated with another human participant to create ads in a shared workspace. | Participants on Prolific | 976 | p. 15 ✓ “yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” | p. 14 ✓ “In the human-human condition, participants joined a queue until another participant was available, at which point they were paired with each other.” |
| T1 | T1 |  |  | Human-AI | Participants collaborated with an AI agent (gpt-4o) equipped with full context of the user interface, capable of editing text and generating images. | Participants on Prolific | 1258 | p. 15 ✓ “yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” | p. 14 ✓ “In the human-AI condition, a participant joined a simulated queue, in which they waited for a random amount of time between 1 and 5 seconds, after which they were paired with an AI agent.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Productivity (Individual submissions) | count | up | performance | output_count | productivity_time | worker | System logs of submitted ads per individual | p. 22 ✓ “teams submitted 50% more ads per worker, per unit time than their counterparts in human-human teams” |
| O2 | Productivity (Team submissions) | count | up | performance | output_count | productivity_time | output | System logs of submitted ads per team | p. 46 ✓ “At the team level, human-AI teams produced fewer total submissions, which is expected given that these teams have half as many human workers.” |
| O3 | Text Quality (Human rating) | 1 to 7 scale | up | performance | rating | productivity_quality | output | Rated by human evaluators on Prolific | p. 18 ✓ “The first rating was based on the following prompt "The text is present, clear, relevant, and engaging"” |
| O4 | Image Quality (Human rating) | 1 to 7 scale | up | performance | rating | productivity_quality | output | Rated by human evaluators on Prolific | p. 18 ✓ “the second on "The image is visually appealing"” |
| O5 | Click likelihood (Human rating) | 1 to 7 scale | up | performance | rating | productivity_quality | output | Rated by human evaluators on Prolific | p. 18 ✓ “and the third on "I am likely to click on this ad."” |
| O6 | Output Diversity | cosine distance | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Text embeddings and cosine distance to centroid | p. 21 ✓ “To measure output diversity, we embed each submission’s ad copy (headline, primary text, and description) using OpenAI’s text-embedding-3-small model. We compute the centroid (mean embedding vector) for each treatment group and calculate the cosine distance from each submission to its own treatment’s centroid.” |
| O7 | Cost-per-click (CPC) | dollars | down | performance | other | other | recipient | Field experiment metrics tracking on X | p. 18 ✓ “We use the following as outcome variables: click-through rate (CTR), cost-per-click (CPC), view-through rate (VTR; as a fraction of document viewed), and view-through duration (VTD; in seconds).” |
| O8 | Click-through rate (CTR) | percentage | up | performance | pass_rate | productivity_quality | recipient | Field experiment metrics tracking on X | p. 18 ✓ “We use the following as outcome variables: click-through rate (CTR), cost-per-click (CPC), view-through rate (VTR; as a fraction of document viewed), and view-through duration (VTD; in seconds).” |
| O9 | View-through duration (VTD) | log-seconds | up | performance | duration | productivity_time | recipient | DocSend view metrics tracking | p. 18 ✓ “We use the following as outcome variables: click-through rate (CTR), cost-per-click (CPC), view-through rate (VTR; as a fraction of document viewed), and view-through duration (VTD; in seconds).” |
| O10 | Message Count | count | neutral | behaviour |  | other | worker | System logs of real-time chat messages | p. 26 ✓ “To test how human-AI collaboration affects communication, we measured the number of messages sent by participants in both human-human and human-AI groups.” |
| O11 | Task-Oriented Messages | fraction | neutral | behaviour |  | other | worker | GPT-4o-mini classification of chat logs | p. 17 ✓ “We group content and process messages as task-oriented communication” |
| O12 | Interpersonal Messages | fraction | neutral | behaviour |  | other | worker | GPT-4o-mini classification of chat logs | p. 17 ✓ “and social and emotional messages as interpersonal communication.” |
| O13 | Copy Edits | count | neutral | behaviour |  | other | worker | System logs of text changes | p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” |
| O14 | Delegation | fraction | neutral | behaviour |  | other | worker | Calculated from character contributions in logs | p. 21 ✓ “We measure delegation as the fraction of text editing work performed by the partner rather than the focal participant.” |
| O15 | Image Edits | count | neutral | behaviour |  | other | worker | System logs | p. 46 ✓ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI” |
| O16 | AI Images Generated | count | neutral | behaviour |  | adoption_usage | worker | System logs | p. 46 ✓ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI” |
| O17 | Content Messages | fraction | neutral | behaviour |  | other | worker | GPT-4o-mini classification of chat logs | p. 17 ✓ “Categories include content, process, social, emotional, feedback, and other.” |
| O18 | Process Messages | fraction | neutral | behaviour |  | other | worker | GPT-4o-mini classification of chat logs | p. 17 ✓ “Categories include content, process, social, emotional, feedback, and other.” |
| O19 | Emotional Messages | fraction | neutral | behaviour |  | other | worker | GPT-4o-mini classification of chat logs | p. 17 ✓ “Categories include content, process, social, emotional, feedback, and other.” |
| O20 | Social Messages | fraction | neutral | behaviour |  | other | worker | GPT-4o-mini classification of chat logs | p. 17 ✓ “Categories include content, process, social, emotional, feedback, and other.” |
| O21 | Feedback Messages | fraction | neutral | behaviour |  | other | worker | GPT-4o-mini classification of chat logs | p. 17 ✓ “Categories include content, process, social, emotional, feedback, and other.” |
| O22 | Headline Completion | fraction | up | performance | completion_share | productivity_time | output | System logs of submitted ads | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| O23 | Primary Text Completion | fraction | up | performance | completion_share | productivity_time | output | System logs of submitted ads | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| O24 | Description Completion | fraction | up | performance | completion_share | productivity_time | output | System logs of submitted ads | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| O25 | Text Quality (AI rating) | 1 to 7 scale | up | performance | rating | productivity_quality | output | Rated by gpt-4o-mini | p. 49 ✓ “To obtain AI ratings of ad quality, we prompt OpenAI’s multimodal gpt-4o-mini-2024-07-18, which supports image input and structured outputs.” |
| O26 | Image Quality (AI rating) | 1 to 7 scale | up | performance | rating | productivity_quality | output | Rated by gpt-4o-mini | p. 49 ✓ “To obtain AI ratings of ad quality, we prompt OpenAI’s multimodal gpt-4o-mini-2024-07-18, which supports image input and structured outputs.” |
| O27 | Click likelihood (AI rating) | 1 to 7 scale | up | performance | rating | productivity_quality | output | Rated by gpt-4o-mini | p. 49 ✓ “To obtain AI ratings of ad quality, we prompt OpenAI’s multimodal gpt-4o-mini-2024-07-18, which supports image input and structured outputs.” |
| O28 | View-through rate (VTR) | fraction | up | performance | completion_share | productivity_time | recipient | DocSend view metrics tracking | p. 18 ✓ “We use the following as outcome variables: click-through rate (CTR), cost-per-click (CPC), view-through rate (VTR; as a fraction of document viewed), and view-through duration (VTD; in seconds).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 2, Table B | In Ad creation task, Human-AI versus Human-Human on Productivity (Individual submissions), for full sample. | p. 22 ✓ “teams submitted 50% more ads per worker, per unit time than their counterparts in human-human teams” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table B | In Ad creation task, Human-AI versus Human-Human on Productivity (Team submissions), for full sample. | p. 46 ✓ “At the team level, human-AI teams produced fewer total submissions, which is expected given that these teams have half as many human workers.” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 2, Table G | In Ad creation task, Human-AI versus Human-Human on Text Quality (Human rating), for full sample. | p. 23 ✓ “In human evaluations of the quality of the ads, we found that human-AI teams produced higher quality ad text but lower quality ad images compared to human-human teams” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 2, Table G | In Ad creation task, Human-AI versus Human-Human on Image Quality (Human rating), for full sample. | p. 23 ✓ “In human evaluations of the quality of the ads, we found that human-AI teams produced higher quality ad text but lower quality ad images compared to human-human teams” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 2, Table G | In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for full sample. | p. 23 ✓ “In human evaluations of the quality of the ads, we found that human-AI teams produced higher quality ad text but lower quality ad images compared to human-human teams” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 2 | In Ad creation task, Human-AI versus Human-Human on Output Diversity, for full sample. | p. 23 ✓ “human-AI teams produce outputs that are closer to their condition centroid than human-human teams” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 3 | In Ad creation task, Human-AI versus Human-Human on Cost-per-click (CPC), for full sample. | p. 24 ✓ “For CPC, measured in dollars, our analysis reveals no significant effect of collaboration type.” |
| E8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 3 | In Ad creation task, Human-AI versus Human-Human on Click-through rate (CTR), for full sample. | p. 24 ✓ “For CTR, expressed as a percentage, there was no direct human-AI effect.” |
| E9 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Table 3 | In Ad creation task, Human-AI versus Human-Human on View-through duration (VTD), for full sample. | p. 24 ✓ “Our analysis of VTD followed a similar pattern as observed in the click metrics. While there was no direct human-AI effect, text quality was associated with longer viewing duration” |
| E10 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai | itt | Table 4, Table 5 | In Ad creation task, Human-AI versus Human-Human on Message Count, for full sample. | p. 26 ✓ “Participants in human-AI teams sent 62% more messages than those in human-human teams, with consistent results when demographic covariates were included (Table 4).” |
| E11 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai | itt | Table 4, Table 5 | In Ad creation task, Human-AI versus Human-Human on Task-Oriented Messages, for full sample. | p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages, while human-human teams sent 18% more interpersonal messages (Table 4).” |
| E12 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai | itt | Table 4, Table 5 | In Ad creation task, Human-AI versus Human-Human on Interpersonal Messages, for full sample. | p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages, while human-human teams sent 18% more interpersonal messages (Table 4).” |
| E13 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai | itt | Table 4, Table 5, Table C | In Ad creation task, Human-AI versus Human-Human on Copy Edits, for full sample. | p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” |
| E14 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai | itt | Table 4, Table 5 | In Ad creation task, Human-AI versus Human-Human on Delegation, for full sample. | p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams” |
| E15 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai | itt | Table C | In Ad creation task, Human-AI versus Human-Human on Image Edits, for full sample. | p. 46 ✗ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI image generations, suggesting a shift from direct text manipulation to delegation and visual content creation.” |
| E16 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai | itt | Table C | In Ad creation task, Human-AI versus Human-Human on AI Images Generated, for full sample. | p. 46 ✗ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI image generations, suggesting a shift from direct text manipulation to delegation and visual content creation.” |
| E17 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai | itt | Table D | In Ad creation task, Human-AI versus Human-Human on Content Messages, for full sample. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E18 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai | itt | Table D | In Ad creation task, Human-AI versus Human-Human on Process Messages, for full sample. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E19 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai | itt | Table D | In Ad creation task, Human-AI versus Human-Human on Emotional Messages, for full sample. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E20 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai | itt | Table D | In Ad creation task, Human-AI versus Human-Human on Social Messages, for full sample. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E21 | T1 | T1 vs C | O21 | full sample |  | ai_vs_no_ai | itt | Table D | In Ad creation task, Human-AI versus Human-Human on Feedback Messages, for full sample. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E22 | T1 | T1 vs C | O22 | full sample |  | ai_vs_no_ai | itt | Table E | In Ad creation task, Human-AI versus Human-Human on Headline Completion, for full sample. | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| E23 | T1 | T1 vs C | O23 | full sample |  | ai_vs_no_ai | itt | Table E | In Ad creation task, Human-AI versus Human-Human on Primary Text Completion, for full sample. | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| E24 | T1 | T1 vs C | O24 | full sample |  | ai_vs_no_ai | itt | Table E | In Ad creation task, Human-AI versus Human-Human on Description Completion, for full sample. | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| E25 | T1 | T1 vs C | O25 | full sample |  | ai_vs_no_ai | itt | Table H | In Ad creation task, Human-AI versus Human-Human on Text Quality (AI rating), for full sample. | p. 49 ✓ “The treatment effects on text and image quality remain robust after controlling for participant characteristics and the number of edits made during the collaboration.” |
| E26 | T1 | T1 vs C | O26 | full sample |  | ai_vs_no_ai | itt | Table H | In Ad creation task, Human-AI versus Human-Human on Image Quality (AI rating), for full sample. | p. 49 ✓ “The treatment effects on text and image quality remain robust after controlling for participant characteristics and the number of edits made during the collaboration.” |
| E27 | T1 | T1 vs C | O27 | full sample |  | ai_vs_no_ai | itt | Table H | In Ad creation task, Human-AI versus Human-Human on Click likelihood (AI rating), for full sample. | p. 49 ✓ “The treatment effects on text and image quality remain robust after controlling for participant characteristics and the number of edits made during the collaboration.” |
| E28 | T1 | T1 vs C | O28 | full sample |  | ai_vs_no_ai | itt | Table I | In Ad creation task, Human-AI versus Human-Human on View-through rate (VTR), for full sample. | p. 25 ✓ “Our analysis of VTR showed no significant effects for collaboration type or quality.” |
| E29 | T1 | T1 vs C | O10 | by correct recognition of partner type |  | interaction | itt | Table 5 | In Ad creation task, Human-AI versus Human-Human on Message Count, for by correct recognition of partner type subgroup. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior (Equation 3) we found that correct identification predicts communication volume, style, and task execution (Table 5).” |
| E30 | T1 | T1 vs C | O11 | by correct recognition of partner type |  | interaction | itt | Table 5 | In Ad creation task, Human-AI versus Human-Human on Task-Oriented Messages, for by correct recognition of partner type subgroup. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior (Equation 3) we found that correct identification predicts communication volume, style, and task execution (Table 5).” |
| E31 | T1 | T1 vs C | O12 | by correct recognition of partner type |  | interaction | itt | Table 5 | In Ad creation task, Human-AI versus Human-Human on Interpersonal Messages, for by correct recognition of partner type subgroup. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior (Equation 3) we found that correct identification predicts communication volume, style, and task execution (Table 5).” |
| E32 | T1 | T1 vs C | O13 | by correct recognition of partner type |  | interaction | itt | Table 5 | In Ad creation task, Human-AI versus Human-Human on Copy Edits, for by correct recognition of partner type subgroup. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior (Equation 3) we found that correct identification predicts communication volume, style, and task execution (Table 5).” |
| E33 | T1 | T1 vs C | O14 | by correct recognition of partner type |  | interaction | itt | Table 5 | In Ad creation task, Human-AI versus Human-Human on Delegation, for by correct recognition of partner type subgroup. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior (Equation 3) we found that correct identification predicts communication volume, style, and task execution (Table 5).” |
| E34 | T1 | T1 vs C | O1 | by task-oriented communication level |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Productivity (Individual submissions), for by task-oriented communication level subgroup. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E35 | T1 | T1 vs C | O3 | by task-oriented communication level |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Text Quality (Human rating), for by task-oriented communication level subgroup. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E36 | T1 | T1 vs C | O4 | by task-oriented communication level |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Image Quality (Human rating), for by task-oriented communication level subgroup. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E37 | T1 | T1 vs C | O5 | by task-oriented communication level |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for by task-oriented communication level subgroup. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E38 | T1 | T1 vs C | O6 | by task-oriented communication level |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Output Diversity, for by task-oriented communication level subgroup. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E39 | T1 | T1 vs C | O1 | by interpersonal communication level |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Productivity (Individual submissions), for by interpersonal communication level subgroup. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E40 | T1 | T1 vs C | O3 | by interpersonal communication level |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Text Quality (Human rating), for by interpersonal communication level subgroup. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E41 | T1 | T1 vs C | O4 | by interpersonal communication level |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Image Quality (Human rating), for by interpersonal communication level subgroup. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E42 | T1 | T1 vs C | O5 | by interpersonal communication level |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for by interpersonal communication level subgroup. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E43 | T1 | T1 vs C | O6 | by interpersonal communication level |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Output Diversity, for by interpersonal communication level subgroup. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |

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

### Table 2 (p. 22) — Collaborating with AI agents improves productivity and text quality but lowers image quality (i.e., a jagged frontier), and decreases output diversity.

Cells found on the page: 25/25 (table_cells).

|  | Productivity | Text | Image | Click | Diversity |
|---|---|---|---|---|---|
| Intercept | 4.601 ∗∗∗ | 5.011∗∗∗ | 4.666∗∗∗ | 3.698∗∗∗ | 0.303∗∗∗ |
| Intercept (SE) | (0.346) | (0.038) | (0.034) | (0.035) | (0.010) |
| Human-AI | 1.954 ∗∗∗ | 0.327∗∗∗ | -0.133∗∗∗ | -0.013 | -0.094 ∗∗∗ |
| Human-AI (SE) | (0.197) | (0.024) | (0.021) | (0.021) | (0.006) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2234 | 45803 | 45803 | 45803 | 2034 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Productivity is the number of submissions by participants. Text, Image, Click are human ratings (7-point scale) with standard errors clustered at the ad level. Output Diversity is cosine distance to treatment centroid (higher is more diverse). Robust standard errors account for heteroskedasticity. Full ratings model with covariates appears in Table G.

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

*Notes:* Notes: †p<0.1, ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Spend is controlled to account for auto-bidding. Campaign RE represents campaign random effects. CPC excludes ads with zero clicks. Robust standard errors account for heteroskedasticity.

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

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Count is the number of messages sent by a participant. Task-oriented is the fraction of messages labeled as content or process. Interpersonal is the fraction of messages labeled as emotional or social. Copy edits are counts of text changes (i.e., text input events). Delegation is fraction of text work performed by partner. Robust standard errors account for heteroskedasticity.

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

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Recognition indicates whether the participant correctly identified their partner type. Count is the number of messages sent by a participant. Task-oriented is the fraction of messages labeled as content or process. Interpersonal is the fraction of messages labeled as emotional or social. Copy edits are counts of text changes (i.e., text input events). Delegation is fraction of text work performed by partner. Robust standard errors account for heteroskedasticity.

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

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Panel A: both treatments; base coefficients are H-H. Panel B: H-AI only. Task-oriented is the fraction of messages labeled as content or process. Interpersonal is the fraction of messages labeled as emotional or social. Delegation is fraction of text work performed by partner. Productivity is the number of submissions by participants. Text, Image, Click are human ratings (7-point scale) with standard errors clustered at the ad level. Output Diversity is cosine distance to treatment centroid (higher is more diverse). Robust standard errors account for heteroskedasticity.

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

|  | Text | Image | Click |  |  |  |
|---|---|---|---|---|---|---|
| Intercept | 5.011 ∗∗∗ | 5.045∗∗∗ | 4.666∗∗∗ | 4.413∗∗∗ | 3.698∗∗∗ | 3.539∗∗∗ |
| Intercept (SE) | (0.038) | (0.048) | (0.034) | (0.045) | (0.035) | (0.044) |
| Human-AI | 0.327 ∗∗∗ | 0.432∗∗∗ | -0.133∗∗∗ | -0.165∗∗∗ | -0.013 | 0.027 |
| Human-AI (SE) | (0.024) | (0.052) | (0.021) | (0.044) | (0.021) | (0.044) |
| # Submissions |  |  |  | -0.028 ∗∗∗ | -0.012∗∗∗ | -0.018∗∗∗ |
| # Submissions (SE) |  |  |  | (0.002) | (0.001) | (0.001) |
| # AI Images Generated |  |  |  | 0.008 ∗∗∗ | 0.029∗∗∗ | 0.023∗∗∗ |
| # AI Images Generated (SE) |  |  |  | (0.002) | (0.002) | (0.002) |
| # Human Messages |  |  |  | 0.004 ∗∗∗ | 0.002∗∗∗ | 0.002∗∗∗ |
| # Human Messages (SE) |  |  |  | (0.000) | (0.000) | (0.000) |
| # Human Copy Edits |  |  |  | 0.140 ∗∗∗ | 0.042∗∗ | 0.080∗∗∗ |
| # Human Copy Edits (SE) |  |  |  | (0.017) | (0.014) | (0.015) |
| # Human Copy Edits×(H-AI) |  |  |  | -0.032 | -0.001 | -0.019 |
| # Human Copy Edits×(H-AI) (SE) |  |  |  | (0.027) | (0.027) | (0.026) |
| # Human Image Edits |  |  |  | -2.165 ∗ | -1.054 | -0.664 |
| # Human Image Edits (SE) |  |  |  | (0.893) | (0.704) | (0.722) |
| # Human Image Edits×(H-AI) |  |  |  | 2.255 ∗ | 2.072∗ | 1.832∗ |
| # Human Image Edits×(H-AI) (SE) |  |  |  | (1.004) | (0.822) | (0.827) |
| Demographics | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 45803 | 45803 | 45803 | 45803 | 45803 | 45803 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Standard errors are clustered at the ad level. Copy and image edits are per thousand.

### Table H (p. 52) — AI ratings of ads with full covariates.

Cells found on the page: 60/60 (table_cells).

|  | Text | Image | Click |  |  |  |
|---|---|---|---|---|---|---|
| Intercept | 5.463 ∗∗∗ | 5.396∗∗∗ | 6.494∗∗∗ | 6.369∗∗∗ | 5.281∗∗∗ | 5.253∗∗∗ |
| Intercept (SE) | (0.026) | (0.038) | (0.026) | (0.034) | (0.022) | (0.032) |
| Human-AI | 0.128 ∗∗∗ | 0.120∗∗∗ | -0.011 | -0.114 ∗∗∗ | 0.071∗∗∗ | 0.040 |
| Human-AI (SE) | (0.015) | (0.031) | (0.015) | (0.030) | (0.013) | (0.027) |
| # Submissions |  |  |  | -0.013 ∗∗∗ | -0.010∗∗∗ | -0.008∗∗∗ |
| # Submissions (SE) |  |  |  | (0.001) | (0.001) | (0.001) |
| # AI Images Generated |  |  |  | 0.024 ∗∗∗ | 0.029∗∗∗ | 0.020∗∗∗ |
| # AI Images Generated (SE) |  |  |  | (0.001) | (0.001) | (0.001) |
| # Human Messages |  |  |  | 0.003 ∗∗∗ | 0.002∗∗∗ | 0.001∗∗∗ |
| # Human Messages (SE) |  |  |  | (0.000) | (0.000) | (0.000) |
| # Human Copy Edits |  |  |  | -0.004 | -0.005 | -0.025 ∗ |
| # Human Copy Edits (SE) |  |  |  | (0.011) | (0.010) | (0.010) |
| # Human Copy Edits×(H-AI) |  |  |  | -0.038 ∗ | 0.004 | -0.061 ∗∗∗ |
| # Human Copy Edits×(H-AI) (SE) |  |  |  | (0.018) | (0.018) | (0.016) |
| # Human Image Edits |  |  |  | -1.460 ∗∗ | -1.909∗∗∗ | -1.259∗∗ |
| # Human Image Edits (SE) |  |  |  | (0.527) | (0.446) | (0.425) |
| # Human Image Edits×(H-AI) |  |  |  | 0.342 | 2.381 ∗∗∗ | 0.999∗ |
| # Human Image Edits×(H-AI) (SE) |  |  |  | (0.581) | (0.507) | (0.477) |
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
| Click | -0.000 | -0.000 |  | -0.008 | -0.008 |  |
| Click (SE) | (0.003) | (0.003) |  | (0.027) | (0.027) |  |
| Image | -0.003 | -0.003 |  | -0.002 | -0.002 |  |
| Image (SE) | (0.002) | (0.002) |  | (0.023) | (0.023) |  |
| Text | 0.002 | 0.002 |  | 0.037 † | 0.037† |  |
| Text (SE) | (0.002) | (0.002) |  | (0.019) | (0.019) |  |
| Spend | 0.001 ∗∗∗ | 0.001∗∗∗ | 0.001∗∗∗ | -0.001 | 0.004 ∗ | 0.004∗ |
| Spend (SE) | (0.000) | (0.000) | (0.000) | (0.002) | (0.002) | (0.002) |
| Campaign RE | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 4997 | 4997 | 4997 | 4997 | 4997 | 4997 |

*Notes:* Notes: †p<0.1, ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Campaign RE represents campaign random effects.

### Figure 1 (p. 13) — The Pairit platform. On the left is the task panel, and on the right is the chat panel. In the human-human condition, chat messages and edits on the task panel (including text edits, image selections, and AI image generations) are synchronized in real-time. In the human-AI condition, the participant chats with an AI agent with full context of the user interface (UI; see Section 3.2), and the AI can edit text, select images, and generate AI images.

No numbers reported in this figure.

### Figure 2 (p. 14) — Overview of methods. (A) Participants are randomized into collaborating with another participant or an AI agent. (B) Participants collaborate with another participant or an AI agent to produce ads in a real-time collaborative workspace.

No numbers reported in this figure.

### Figure F (p. 50) — The user interface for the ad quality survey.

No numbers reported in this figure.

### Numbers stated in the text

- p. 2 ✓ “For example, large language models (LLMs) decreased the average time taken for mid-level professional writing tasks by 40% and increased output quality by 18% (Noy and Zhang, 2023).” — productivity effect in previous study
- p. 2 ✓ “For job seekers, AI assistance with resumes increased job hiring by an average of 8% (Wiles et al., 2023), and for customer support workers, AI assistance increased productivity by an average of 14% (Brynjolfsson et al., 2023).” — hiring and productivity effects in previous studies
- p. 2 ✓ “In a study reviewing over 106 papers, Vaccaro et al. (2024) showed that human-AI groups outperformed humans alone in 85% of the studies.” — meta-analysis result on human-AI performance
- p. 4 ✓ “A total of 2,234 participants, representative of the U.S. population, were recruited through Prolific and randomly assigned to human-human or human-AI teams using the Pairit platform.” — sample size and demographics
- p. 4 ✓ “This process was fully recorded, resulting in a dataset including 11,024 ads, 182,607 messages, 1,889,559 text edits, 62,119 image edits, and 10,074 AI-generated images, offering an unprecedented level of detail with which to understand work processes, communication, productivity and output quality.” — dataset metrics
- p. 4 ✓ “We found evidence of all three effects in our agentic setting: human-AI teams produced 50% more ads per worker, higher-quality text, and more homogeneous outputs, while human-human teams produced higher-quality images.” — productivity effect
- p. 5 ✓ “In mining the rich collaboration data produced by Pairit, we found individuals in human-AI teams sent 62% more messages than those in human-human teams.” — communication volume effect
- p. 5 ✓ “Furthermore, human-AI teams sent 25% more content- and process-oriented messages, especially messages containing suggestions, instructions, prioritization, and planning.” — communication style effect
- p. 5 ✓ “Conversely, human-human teams sent 18% more social and emotional messages, including messages that expressed rapport building, self-assessment, and concern.” — interpersonal communication effect
- p. 5 ✓ “We also tracked work process changes: human-AI teams made 62% fewer direct edits to the copy and delegated 17% more work to their AI partners.” — delegation and editing effect
- p. 12 ✓ “The agent is prompted every 10 seconds whether to engage in action.” — AI agent prompt interval
- p. 14 ✓ “In the human-AI condition, a participant joined a simulated queue, in which they waited for a random amount of time between 1 and 5 seconds, after which they were paired with an AI agent.” — waiting time in queue
- p. 14 ✓ “After participants were paired with each other, they answered a 10-item survey, on a 7-point Likert scale, to measure their Big Five personality traits (Rammstedt and John, 2007).” — survey length and scale
- p. 14 ✓ “The participants had 40 minutes to submit as many ads as they could produce.” — task duration
- p. 15 ✓ “We pre-registered a sample of 2,500 participants from Prolific (www.prolific.com) based in the US, with representative stratification across gender and ethnicity.” — pre-registered sample size
- p. 15 ✓ “Of the 2,500 participants who entered, 23 did not enter the matching queue (see Section 3.3 for details) and were removed from the study.” — dropped participants
- p. 15 ✓ “A further 167 participants quit the study or were timed out before they were matched to a partner.” — timed out or quit participants
- p. 15 ✓ “In 83 human-human sessions (14% of HH teams), the matched partner did not complete the task due to dropout or timeout.” — incomplete sessions
- p. 15 ✓ “Because these sessions do not represent collaborative work and submissions required confirmation by both participants, we exclude them from all analyses, yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” — final sample size
- p. 15 ✓ “The study was conducted from October 15 to 18, 2024, and took a median of 46.32 minutes to complete.” — study duration
- p. 16 ✓ “In total, the dataset includes 2,234 participants, 1,751 teams, 11,024 display ad submissions, 182,607 messages, 62,119 edits on images, 1,889,559 edits on ad copy, and 10,074 AI-generated images.” — final dataset statistics
- p. 16 ✓ “To incentivize participants to create high-quality ads, we informed them that they were eligible for additional $100 prizes based on the quantity and quality of the ads they submitted, as well as the performance of the ads in the marketing field experiment.” — incentive prize amount
- p. 17 ✓ “To obtain human ratings of ad quality, we recruited a separate sample of 1,995 participants from Prolific based in the US, with representative stratification across gender, age, and ethnicity.” — rater sample size
- p. 17 ✓ “Of these participants, 5 dropped out before submitting their surveys, resulting in a dropout rate of 0.42%.” — survey dropout rate
- p. 17 ✓ “This evaluation was conducted from November 7 to 9, 2024, and took a median of 16.47 minutes to complete.” — survey duration
- p. 17 ✓ “To obtain ratings for all ads while avoiding survey fatigue, we created a random sample, with random order, of 40 ads per participant.” — number of ads per participant
- p. 17 ✓ “To ensure that each ad received at least 3 ratings, we produced a set of 1,300 samples.” — ratings per ad and total samples
- p. 18 ✓ “We obtained a sample of 2,000 ads from a total of 11,138 ads, sampling between one and two ads from each of the 1,751 teams.” — ad sample for field study
- p. 18 ✓ “We first divided the ads into those created by human-human teams and human-AI teams and then further divided the ads into 10 strata according to the human predictions of the likelihood of user clicks, from low to high predicted click probability (see Section 3.8).” — stratification of ads
- p. 19 ✓ “removed 8 ads that potentially violated moderation policies (due to the inclusion ofe.g.violence, sexual, or drug content” — removed ads
- p. 19 ✓ “Consistent with other analyses, field analyses exclude 37 ads from human-human sessions where one partner did not complete the collaboration.” — excluded ads from incomplete sessions
- p. 19 ✓ “To prevent overlapping audience targeting, we assigned five unique ads to each of 400 campaigns, structuring them as 5-ad split tests within individual campaigns (noting the platform’s limit of five split tests per campaign).” — assignment of ads to campaigns
- p. 19 ✓ “To further ensure no overlap across campaigns, we allocated a random set of 133 ZIP codes to each campaign, selecting ZIP codes with populations between 10,000 and 100,000.” — ZIP codes allocated per campaign
- p. 19 ✓ “We tested the robustness of this allocation across ZIP codes by conducting one-way ANOVA on population and income, yielding non-significant results: F(399, 53199) = 0.954, p=0.734 for population, and F(399, 53199) = 0.973, p=0.636 for income.” — randomization check on ZIP codes
- p. 19 ✓ “Ad impressions were delivered from January 21, 2025, to February 9, 2025.” — delivery period of impressions
- p. 19 ✓ “Due to platform limits in running separate ad campaigns, we ran 50 ad campaigns for two days at a time.” — campaign batch limit and duration
- p. 21 ✓ “For human-AI teams, we detect AI-generated content by identifying large text jumps (simultaneous edits of more than 10 characters), which is how the AI produced the content compared to the human editing incrementally.” — detecting AI generated content
- p. 21 ✓ “This analysis is restricted to users who submitted at least one ad with text content (N=2,034 of 2,234 participants).” — restricted sample for diversity analysis
- p. 22 ✓ “teams submitted 50% more ads per worker, per unit time than their counterparts in human-human teams, with results consistent when demographic controls are added (Table 2” — productivity effect per worker
- p. 23 ✓ “Using cosine distance to treatment centroids as a measure of output diversity (Table 2), human-AI teams produce outputs that are closer to their condition centroid than human-human teams (β=−0.094, p<0.001), indicating a homogenization of teams outputs (Chen and Chan, 2024; Padmakumar and He, 2024).” — output diversity effect
- p. 24 ✓ “Our ad campaigns generated 4,932,373 impressions and 7,546 clicks over 20 days.” — total impressions and clicks
- p. 24 ✓ “Ads with stronger image quality significantly reduced CPC by $0.29 or 2.5%.” — image quality effect on CPC
- p. 24 ✓ “Text quality increased CTR by a small but statistically significant 0.007%.” — text quality effect on CTR
- p. 25 ✓ “one point higher text quality ratings were associated with approximately 4% longer view-through duration” — text quality effect on view-through duration
- p. 26 ✓ “Participants in human-AI teams sent 62% more messages than those in human-human teams, with consistent results when demographic covariates were included (Table 4).” — communication volume effect
- p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages, while human-human teams sent 18% more interpersonal messages (Table 4).” — communication style effects
- p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” — direct edits effect
- p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams (β=0.084, p<0.001), a 17% increase.” — delegation effect
- p. 28 ✓ “First, participants in the human-AI treatment group were highly accurate in identifying their partner as AI (94.5%), while human-human group participants were relatively less accurate (57.6%).” — AI partner recognition accuracy
- p. 28 ✓ “Participants who correctly identified their partner as an AI agent sent more messages (β3 =11.453, p<0.001), with a higher proportion of task-oriented messages (β3 =0.061, p<0.001) and a lower proportion of interpersonal messages (β3 =−0.059, p<0.01).” — communication effect of AI recognition
- p. 28 ✓ “They also delegated more (β3 =0.056, p<0.05) and, despite making far fewer direct copy edits overall in human-AI teams (β1 =−1155, p<0.001), made slightly more edits than participants who did not correctly identify their partner (β3 =150.6, p<0.05), suggesting that recognition may prompt greater oversight of AI-generated content.” — delegation and editing effect of AI recognition
- p. 28 ✓ “In human-human teams, task-oriented communication is negatively associated with productivity (β=−4.19, p<0.001), text quality (β=−0.416, p<0.05), and image quality (β=−0.267, p<0.05).” — task-oriented communication effects in human-human teams
- p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity (β=4.69, p<0.001) and ad quality when working with AI (β=0.746, p<0.001 for text; β=0.506, p<0.01 for image; β=0.584, p<0.001 for click).” — task-oriented communication effects in human-AI teams
- p. 28 ✓ “In contrast, while interpersonal communication is positively associated with productivity in human-human teams (β=4.25, p<0.001), it is negatively associated with productivity (β=−4.80, p<0.001) and ad quality in human-AI teams (β=−0.685, p<0.001 for text; β=−0.581, p<0.001 for image; β=−0.599, p<0.001 for click).” — interpersonal communication effects across teams
- p. 29 ✗ “In human-AI teams, delegation improves text ratings (β=0.302, p<0.001) and click ratings (β=0.178, p<0.01) but has no effect on image ratings (β=0.132, n.s.; Table 6, Panel B), consistent with the jagged frontier of AI capabilities (Dell’Acqua et al., 2023).” — delegation effect on ad quality
- p. 29 ✓ “Delegation also reduces output diversity (β=−0.083, p<0.001), explaining the diversity collapse observed in human-AI teams.” — delegation effect on output diversity
- p. 29 ✓ “Notably, delegation is associated with lower productivity (β=−1.38, p<0.05), perhaps because excessive delegators are less engaged overall.” — delegation effect on productivity
- p. 32 ✓ “The asymmetry in recognition accuracy (94.5% in human-AI teams versus 57.6% in human-human teams) suggests that AI communication patterns are distinctive and detectable, which may itself shape how humans calibrate their collaborative strategies.” — recognition accuracy difference
- p. 34 ✓ “Although human-AI teams produce fewer total submissions than human-human teams, the 50% increase in individual productivity suggests that AI can serve as a partial substitute for additional personnel in certain contexts.” — individual productivity increase
- p. 34 ✓ “In our experiment, this capability allowed us to analyze 182,607 messages, 1,889,559 text edits, 62,119 image edits, and 10,074 AI-generated images, revealing nuanced patterns such as how AI-driven suggestions shifted human effort from direct text editing to instructional messaging.” — scale of collected interaction data
- p. 38 ✓ “First, human-AI teams achieved 50% higher productivity per worker, suggesting that AI agents can substitute for human collaborators.” — productivity effect per worker
- p. 39 ✓ “25% more task-oriented messages and 18% fewer interpersonal messages),delegation(participants delegated 17% more work to AI and made 62% fewer direct edits), andrecognition(participants who correctly identified their AI partner were more task-oriented and delegated more” — mechanisms explaining collaboration differences

## c. The estimates mapped to the estimands

### E1 — In Ad creation task, Human-AI versus Human-Human on Productivity (Individual submissions), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 2, col Productivity, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2234 | 1.954 *** | 1.954 | regression_coefficient | count | 0.197 |  |  | <0.001 |  |  | p. 22 ✗ “1.954 ***” | p. 22 ✓ “teams submitted 50% more ads per worker, per unit time than their counterparts in human-human teams, with results consistent when demographic controls are added (Table 2” |
| E1_2 | robustness | Table B, col Individual, row Human-AI | OLS without demographic controls |  |  |  |  |  |  | 2234 | 1.925*** | 1.925 | regression_coefficient | count | 0.197 |  |  | <0.001 |  |  | p. 47 ✗ “1.925***” |  |

*Why E1_1 is the main estimate:* Main result table with demographic controls.

### E2 — In Ad creation task, Human-AI versus Human-Human on Productivity (Team submissions), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table B, col Team, row Human-AI | OLS without demographic controls |  |  |  |  |  |  | 1751 | -1.847 *** | -1.847 | regression_coefficient | count | 0.315 |  |  | <0.001 |  |  | p. 47 ✗ “-1.847 ***” |  |

*Why E2_1 is the main estimate:* Only reported estimate for team-level productivity.

### E3 — In Ad creation task, Human-AI versus Human-Human on Text Quality (Human rating), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 2, col Text, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 45803 | 0.327*** | 0.327 | regression_coefficient | scale | 0.024 |  |  | <0.001 |  | ad | p. 22 ✗ “0.327***” |  |
| E3_2 | robustness | Table G, row Human-AI | OLS with full work process covariates |  |  |  |  |  |  | 45803 | 0.432*** | 0.432 | regression_coefficient | scale | 0.052 |  |  | <0.001 |  | ad | p. 51 ✗ “0.432***” |  |

*Why E3_1 is the main estimate:* Main result table with baseline controls.

### E4 — In Ad creation task, Human-AI versus Human-Human on Image Quality (Human rating), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 2, col Image, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 45803 | -0.133*** | -0.133 | regression_coefficient | scale | 0.021 |  |  | <0.001 |  | ad | p. 22 ✗ “-0.133***” |  |
| E4_2 | robustness | Table G, row Human-AI | OLS with full work process covariates |  |  |  |  |  |  | 45803 | -0.165*** | -0.165 | regression_coefficient | scale | 0.044 |  |  | <0.001 |  | ad | p. 51 ✗ “-0.165***” |  |

*Why E4_1 is the main estimate:* Main result table with baseline controls.

### E5 — In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 2, col Click, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 45803 | -0.013 | -0.013 | regression_coefficient | scale | 0.021 |  |  |  |  | ad | p. 22 ✗ “-0.013” |  |
| E5_2 | robustness | Table G, row Human-AI | OLS with full work process covariates |  |  |  |  |  |  | 45803 | 0.027 | 0.027 | regression_coefficient | scale | 0.044 |  |  |  |  | ad | p. 51 ✗ “0.027” |  |

*Why E5_1 is the main estimate:* Main result table with baseline controls.

### E6 — In Ad creation task, Human-AI versus Human-Human on Output Diversity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 2, col Diversity, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2034 | -0.094 *** | -0.094 | regression_coefficient | cosine distance | 0.006 |  |  | <0.001 |  |  | p. 22 ✗ “-0.094 ***” | p. 23 ✓ “Using cosine distance to treatment centroids as a measure of output diversity (Table 2), human-AI teams produce outputs that are closer to their condition centroid than human-human teams (β=−0.094, p<0.001)” |

*Why E6_1 is the main estimate:* Only reported estimate.

### E7 — In Ad creation task, Human-AI versus Human-Human on Cost-per-click (CPC), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 3, col CPC ($), row Human-AI | Mixed effects model with campaign random effects and spend controls |  |  |  |  |  |  | 1822 | 0.122 | 0.122 | regression_coefficient | dollars | 0.213 |  |  |  |  |  | p. 25 ✗ “0.122” |  |

*Why E7_1 is the main estimate:* Only reported estimate.

### E8 — In Ad creation task, Human-AI versus Human-Human on Click-through rate (CTR), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 3, col CTR (%), row Human-AI | Mixed effects model with campaign random effects and spend controls |  |  |  |  |  |  | 1962 | -0.000 | 0.0 | regression_coefficient | percentage | 0.004 |  |  |  |  |  | p. 25 ✗ “-0.000” |  |

*Why E8_1 is the main estimate:* Only reported estimate.

### E9 — In Ad creation task, Human-AI versus Human-Human on View-through duration (VTD), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 3, col VTD (log-sec), row Human-AI | Mixed effects model with campaign random effects, spend controls, and quality controls |  |  |  |  |  |  | 4997 | 0.002 | 0.002 | regression_coefficient | log-seconds | 0.038 |  |  |  |  |  | p. 25 ✗ “0.002” |  |
| E9_2 | robustness | Table I, col VTD (log-sec), row Human-AI | Mixed effects model with campaign random effects and spend controls |  |  |  |  |  |  | 4997 | 0.012 | 0.012 | regression_coefficient | log-seconds | 0.037 |  |  |  |  |  | p. 53 ✗ “0.012” |  |

*Why E9_1 is the main estimate:* Main specification including ad quality controls.

### E10 — In Ad creation task, Human-AI versus Human-Human on Message Count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 4, col Count, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2234 | 12.580 *** | 12.58 | regression_coefficient | count | 0.843 |  |  | <0.001 |  |  | p. 26 ✗ “12.580 ***” | p. 26 ✓ “Participants in human-AI teams sent 62% more messages than those in human-human teams, with consistent results when demographic covariates were included (Table 4).” |

*Why E10_1 is the main estimate:* Main table reporting communication outcomes.

### E11 — In Ad creation task, Human-AI versus Human-Human on Task-Oriented Messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 4, col Task-Oriented, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2234 | 0.090*** | 0.09 | regression_coefficient | fraction | 0.008 |  |  | <0.001 |  |  | p. 26 ✗ “0.090***” |  |

*Why E11_1 is the main estimate:* Main estimate.

### E12 — In Ad creation task, Human-AI versus Human-Human on Interpersonal Messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 4, col Interpersonal, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2234 | -0.107*** | -0.107 | regression_coefficient | fraction | 0.008 |  |  | <0.001 |  |  | p. 26 ✗ “-0.107***” |  |

*Why E12_1 is the main estimate:* Main estimate.

### E13 — In Ad creation task, Human-AI versus Human-Human on Copy Edits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 4, col Copy Edits, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2234 | -1032.406*** | -1032.406 | regression_coefficient | count | 33.588 |  |  | <0.001 |  |  | p. 26 ✗ “-1032.406***” | p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” |

*Why E13_1 is the main estimate:* Main estimate.

### E14 — In Ad creation task, Human-AI versus Human-Human on Delegation, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 4, col Delegation, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2233 | 0.083*** | 0.083 | regression_coefficient | fraction | 0.01 |  |  | <0.001 |  |  | p. 26 ✗ “0.083***” | p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams (β=0.084, p<0.001), a 17% increase.” |

*Why E14_1 is the main estimate:* Main estimate.

### E15 — In Ad creation task, Human-AI versus Human-Human on Image Edits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table C, col Image Edits, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2234 | 6.592*** | 6.592 | regression_coefficient | count | 0.931 |  |  | <0.001 |  |  | p. 47 ✗ “6.592***” |  |

*Why E15_1 is the main estimate:* Main estimate.

### E16 — In Ad creation task, Human-AI versus Human-Human on AI Images Generated, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table C, col AI Images, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2234 | 0.328 | 0.328 | regression_coefficient | count | 0.219 |  |  |  |  |  | p. 47 ✗ “0.328” |  |

*Why E16_1 is the main estimate:* Main estimate.

### E17 — In Ad creation task, Human-AI versus Human-Human on Content Messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table D, col Content, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2228 | 0.048 *** | 0.048 | regression_coefficient | fraction | 0.006 |  |  | <0.001 |  |  | p. 48 ✗ “0.048 ***” |  |

*Why E17_1 is the main estimate:* Main estimate.

### E18 — In Ad creation task, Human-AI versus Human-Human on Process Messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table D, col Process, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2228 | 0.040*** | 0.04 | regression_coefficient | fraction | 0.006 |  |  | <0.001 |  |  | p. 48 ✗ “0.040***” |  |

*Why E18_1 is the main estimate:* Main estimate.

### E19 — In Ad creation task, Human-AI versus Human-Human on Emotional Messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table D, col Emotional, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2228 | -0.044*** | -0.044 | regression_coefficient | fraction | 0.005 |  |  | <0.001 |  |  | p. 48 ✗ “-0.044***” |  |

*Why E19_1 is the main estimate:* Main estimate.

### E20 — In Ad creation task, Human-AI versus Human-Human on Social Messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table D, col Social, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2228 | -0.067*** | -0.067 | regression_coefficient | fraction | 0.007 |  |  | <0.001 |  |  | p. 48 ✗ “-0.067***” |  |

*Why E20_1 is the main estimate:* Main estimate.

### E21 — In Ad creation task, Human-AI versus Human-Human on Feedback Messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table D, col Feedback, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2228 | 0.022*** | 0.022 | regression_coefficient | fraction | 0.003 |  |  | <0.001 |  |  | p. 48 ✗ “0.022***” |  |

*Why E21_1 is the main estimate:* Main estimate.

### E22 — In Ad creation task, Human-AI versus Human-Human on Headline Completion, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table E, col Headline, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2234 | 0.150 *** | 0.15 | regression_coefficient | fraction | 0.014 |  |  | <0.001 |  |  | p. 49 ✗ “0.150 ***” |  |

*Why E22_1 is the main estimate:* Main estimate.

### E23 — In Ad creation task, Human-AI versus Human-Human on Primary Text Completion, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table E, col Primary Text, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2234 | 0.169*** | 0.169 | regression_coefficient | fraction | 0.014 |  |  | <0.001 |  |  | p. 49 ✗ “0.169***” |  |

*Why E23_1 is the main estimate:* Main estimate.

### E24 — In Ad creation task, Human-AI versus Human-Human on Description Completion, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table E, col Description, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 2234 | 0.161*** | 0.161 | regression_coefficient | fraction | 0.015 |  |  | <0.001 |  |  | p. 49 ✗ “0.161***” |  |

*Why E24_1 is the main estimate:* Main estimate.

### E25 — In Ad creation task, Human-AI versus Human-Human on Text Quality (AI rating), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table H, col Text, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 11024 | 0.128 *** | 0.128 | regression_coefficient | scale | 0.015 |  |  | <0.001 |  | ad | p. 52 ✗ “0.128 ***” |  |
| E25_2 | robustness | Table H, row Human-AI | OLS with full work process covariates |  |  |  |  |  |  | 11024 | 0.120*** | 0.12 | regression_coefficient | scale | 0.031 |  |  | <0.001 |  | ad | p. 52 ✗ “0.120***” |  |

*Why E25_1 is the main estimate:* Main specification for AI evaluation without work process covariates.

### E26 — In Ad creation task, Human-AI versus Human-Human on Image Quality (AI rating), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table H, col Image, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 11024 | -0.011 | -0.011 | regression_coefficient | scale | 0.015 |  |  |  |  | ad | p. 52 ✗ “-0.011” |  |
| E26_2 | robustness | Table H, row Human-AI | OLS with full work process covariates |  |  |  |  |  |  | 11024 | -0.114 *** | -0.114 | regression_coefficient | scale | 0.03 |  |  | <0.001 |  | ad | p. 52 ✗ “-0.114 ***” |  |

*Why E26_1 is the main estimate:* Main specification for AI evaluation without work process covariates.

### E27 — In Ad creation task, Human-AI versus Human-Human on Click likelihood (AI rating), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table H, col Click, row Human-AI | OLS with demographic controls |  |  |  |  |  |  | 11024 | 0.071*** | 0.071 | regression_coefficient | scale | 0.013 |  |  | <0.001 |  | ad | p. 52 ✗ “0.071***” |  |
| E27_2 | robustness | Table H, row Human-AI | OLS with full work process covariates |  |  |  |  |  |  | 11024 | 0.040 | 0.04 | regression_coefficient | scale | 0.027 |  |  |  |  | ad | p. 52 ✗ “0.040” |  |

*Why E27_1 is the main estimate:* Main specification for AI evaluation without work process covariates.

### E28 — In Ad creation task, Human-AI versus Human-Human on View-through rate (VTR), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | Table I, row Human-AI | Mixed effects model with campaign random effects, spend controls, and quality controls |  |  |  |  |  |  | 4997 | -0.000 | 0.0 | regression_coefficient | fraction | 0.004 |  |  |  |  |  | p. 53 ✗ “-0.000” |  |
| E28_2 | robustness | Table I, col VTR, row Human-AI | Mixed effects model with campaign random effects and spend controls |  |  |  |  |  |  | 4997 | 0.001 | 0.001 | regression_coefficient | fraction | 0.004 |  |  |  |  |  | p. 53 ✗ “0.001” |  |

*Why E28_1 is the main estimate:* Includes quality controls.

### E29 — In Ad creation task, Human-AI versus Human-Human on Message Count, for by correct recognition of partner type subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table 5, col Count, row Human-AI×Recognition | OLS interaction with recognition, including demographic controls |  |  |  |  |  |  | 2234 | 11.453 *** | 11.453 | interaction | count | 1.676 |  |  | <0.001 |  |  | p. 29 ✗ “11.453 ***” | p. 28 ✓ “Participants who correctly identified their partner as an AI agent sent more messages (β3 =11.453, p<0.001)...” |

*Why E29_1 is the main estimate:* Main estimate for interaction.

### E30 — In Ad creation task, Human-AI versus Human-Human on Task-Oriented Messages, for by correct recognition of partner type subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table 5, col Task-Oriented, row Human-AI×Recognition | OLS interaction with recognition, including demographic controls |  |  |  |  |  |  | 2228 | 0.061*** | 0.061 | interaction | fraction | 0.018 |  |  | <0.001 |  |  | p. 29 ✗ “0.061***” | p. 28 ✓ “...with a higher proportion of task-oriented messages (β3 =0.061, p<0.001)...” |

*Why E30_1 is the main estimate:* Main estimate for interaction.

### E31 — In Ad creation task, Human-AI versus Human-Human on Interpersonal Messages, for by correct recognition of partner type subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | Table 5, col Interpersonal, row Human-AI×Recognition | OLS interaction with recognition, including demographic controls |  |  |  |  |  |  | 2228 | -0.059** | -0.059 | interaction | fraction | 0.019 |  |  | <0.01 |  |  | p. 29 ✗ “-0.059**” | p. 28 ✓ “...and a lower proportion of interpersonal messages (β3 =−0.059, p<0.01).” |

*Why E31_1 is the main estimate:* Main estimate for interaction.

### E32 — In Ad creation task, Human-AI versus Human-Human on Copy Edits, for by correct recognition of partner type subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | Table 5, col Copy Edits, row Human-AI×Recognition | OLS interaction with recognition, including demographic controls |  |  |  |  |  |  | 2234 | 150.632* | 150.632 | interaction | count | 66.08 |  |  | <0.05 |  |  | p. 29 ✗ “150.632*” | p. 28 ✓ “...made slightly more edits than participants who did not correctly identify their partner (β3 =150.6, p<0.05)...” |

*Why E32_1 is the main estimate:* Main estimate for interaction.

### E33 — In Ad creation task, Human-AI versus Human-Human on Delegation, for by correct recognition of partner type subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | Table 5, col Delegation, row Human-AI×Recognition | OLS interaction with recognition, including demographic controls |  |  |  |  |  |  | 2233 | 0.056* | 0.056 | interaction | fraction | 0.023 |  |  | <0.05 |  |  | p. 29 ✗ “0.056*” | p. 28 ✓ “They also delegated more (β3 =0.056, p<0.05)...” |

*Why E33_1 is the main estimate:* Main estimate for interaction.

### E34 — In Ad creation task, Human-AI versus Human-Human on Productivity (Individual submissions), for by task-oriented communication level subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI | OLS interaction with communication level, including demographic controls |  |  |  |  |  |  | 2041 | 4.693 *** | 4.693 | interaction | count | 1.242 |  |  | <0.001 |  |  | p. 30 ✗ “4.693 ***” | p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity (β=4.69, p<0.001)...” |

*Why E34_1 is the main estimate:* Main estimate for interaction.

### E35 — In Ad creation task, Human-AI versus Human-Human on Text Quality (Human rating), for by task-oriented communication level subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI | OLS interaction with communication level, including demographic controls |  |  |  |  |  |  | 2041 | 0.746*** | 0.746 | interaction | scale | 0.206 |  |  | <0.001 |  | ad | p. 30 ✗ “0.746***” | p. 28 ✓ “...and ad quality when working with AI (β=0.746, p<0.001 for text...” |

*Why E35_1 is the main estimate:* Main estimate for interaction.

### E36 — In Ad creation task, Human-AI versus Human-Human on Image Quality (Human rating), for by task-oriented communication level subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI | OLS interaction with communication level, including demographic controls |  |  |  |  |  |  | 2041 | 0.506** | 0.506 | interaction | scale | 0.173 |  |  | <0.01 |  | ad | p. 30 ✗ “0.506**” | p. 28 ✓ “...β=0.506, p<0.01 for image...” |

*Why E36_1 is the main estimate:* Main estimate for interaction.

### E37 — In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for by task-oriented communication level subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI | OLS interaction with communication level, including demographic controls |  |  |  |  |  |  | 2041 | 0.584*** | 0.584 | interaction | scale | 0.166 |  |  | <0.001 |  | ad | p. 30 ✗ “0.584***” | p. 28 ✓ “...β=0.584, p<0.001 for click).” |

*Why E37_1 is the main estimate:* Main estimate for interaction.

### E38 — In Ad creation task, Human-AI versus Human-Human on Output Diversity, for by task-oriented communication level subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_1 | main | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI | OLS interaction with communication level, including demographic controls |  |  |  |  |  |  | 2030 | -0.035 | -0.035 | interaction | cosine distance | 0.035 |  |  |  |  |  | p. 30 ✗ “-0.035” |  |

*Why E38_1 is the main estimate:* Main estimate for interaction.

### E39 — In Ad creation task, Human-AI versus Human-Human on Productivity (Individual submissions), for by interpersonal communication level subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_1 | main | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI | OLS interaction with communication level, including demographic controls |  |  |  |  |  |  | 2041 | -4.799 *** | -4.799 | interaction | count | 1.141 |  |  | <0.001 |  |  | p. 30 ✗ “-4.799 ***” | p. 28 ✓ “...it is negatively associated with productivity (β=−4.80, p<0.001) and ad quality in human-AI teams...” |

*Why E39_1 is the main estimate:* Main estimate for interaction.

### E40 — In Ad creation task, Human-AI versus Human-Human on Text Quality (Human rating), for by interpersonal communication level subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_1 | main | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI | OLS interaction with communication level, including demographic controls |  |  |  |  |  |  | 2041 | -0.685*** | -0.685 | interaction | scale | 0.195 |  |  | <0.001 |  | ad | p. 30 ✗ “-0.685***” | p. 28 ✓ “...(β=−0.685, p<0.001 for text...” |

*Why E40_1 is the main estimate:* Main estimate for interaction.

### E41 — In Ad creation task, Human-AI versus Human-Human on Image Quality (Human rating), for by interpersonal communication level subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_1 | main | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI | OLS interaction with communication level, including demographic controls |  |  |  |  |  |  | 2041 | -0.581*** | -0.581 | interaction | scale | 0.168 |  |  | <0.001 |  | ad | p. 30 ✗ “-0.581***” | p. 28 ✓ “...β=−0.581, p<0.001 for image...” |

*Why E41_1 is the main estimate:* Main estimate for interaction.

### E42 — In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for by interpersonal communication level subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI | OLS interaction with communication level, including demographic controls |  |  |  |  |  |  | 2041 | -0.599*** | -0.599 | interaction | scale | 0.161 |  |  | <0.001 |  | ad | p. 30 ✗ “-0.599***” | p. 28 ✓ “...β=−0.599, p<0.001 for click).” |

*Why E42_1 is the main estimate:* Main estimate for interaction.

### E43 — In Ad creation task, Human-AI versus Human-Human on Output Diversity, for by interpersonal communication level subgroup.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_1 | main | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI | OLS interaction with communication level, including demographic controls |  |  |  |  |  |  | 2030 | 0.030 | 0.03 | interaction | cosine distance | 0.034 |  |  |  |  |  | p. 30 ✗ “0.030” |  |

*Why E43_1 is the main estimate:* Main estimate for interaction.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, row 'Image', columns 'CPC ($)', 'CTR (%)', 'VTD (log-sec)': effect of human-rated image quality on field ad performance
- Table 3, row 'Text', columns 'CPC ($)', 'CTR (%)', 'VTD (log-sec)': effect of human-rated text quality on field ad performance
- Table 3, row 'Click', columns 'CPC ($)', 'CTR (%)', 'VTD (log-sec)': effect of human-rated click likelihood on field ad performance
- Table 6, Panel B, row 'Delegation', columns 'Productivity', 'Text', 'Image', 'Click', 'Output Diversity': effect of delegation on productivity and quality in Human-AI teams
- Table G, row '# Human Copy Edits×(H-AI)', unnamed columns 4, 5, 6: interaction effect of copy edits and Human-AI treatment on human-rated quality
- Table G, row '# Human Image Edits×(H-AI)', unnamed columns 4, 5, 6: interaction effect of image edits and Human-AI treatment on human-rated quality
- Table H, row '# Human Copy Edits×(H-AI)', unnamed columns 4, 5, 6: interaction effect of copy edits and Human-AI treatment on AI-rated quality
- Table H, row '# Human Image Edits×(H-AI)', unnamed columns 4, 5, 6: interaction effect of image edits and Human-AI treatment on AI-rated quality

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 19 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 15 ✓) |
| period_start_month | 10 |
| period_end_year | 2025 (p. 19 ✓) |
| period_end_month | 2 |
| sample_size | 2234 (p. 15 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| incentivized | "yes" (p. 16 ✓) |
| focus_topic | ["productivity"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study evaluates an online lab experiment (N=2234) on Prolific where participants generated ads in Human-Human and Human-AI pairs. It also contains an evaluation of ad quality by other Prolific workers (N=1195) and a field experiment running the ads on X." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Ad creation task" |
| task_label | "visual_design" (p. 4 ✓) |
| soc_major_group | "27" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "The ads produced in this task are subsequently evaluated by human raters and in a field experiment on X." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "participants, representative of the U.S. population, were recruited through Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 15 ✗) |
| n_arm | 976 (p. 15 ✓) |
| arm_description | "Participants collaborated with another human participant to create ads in a shared workspace." (p. 14 ✓) |
| arm_notes | null |
| ai_model | null (p. 11 ✓) |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null (p. 11 ✓) |
| ai_measure | null (p. 11 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Human-AI" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "participants, representative of the U.S. population, were recruited through Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 15 ✗) |
| n_arm | 1258 (p. 15 ✓) |
| arm_description | "Participants collaborated with an AI agent (gpt-4o) equipped with full context of the user interface, capable of editing text and generating images." (p. 14 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| is_agentic | true (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 95 result row(s) (43 reference-arm rows, 86 marked main). Quotes found: 188/192.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Productivity (Individual submissions) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Productivity, row Human-AI |
| T1 | T1 | C | Productivity (Individual submissions) | full sample |  | main | ✓ |  |  |  | 1.954 *** | 0.197 | <0.001 | Table 2, col Productivity, row Human-AI |
| T1 | T1 | C | Productivity (Individual submissions) | full sample |  | robustness |  |  |  |  | 1.925*** | 0.197 | <0.001 | Table B, col Individual, row Human-AI |
| T1 | C |  | Productivity (Team submissions) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B, col Team, row Human-AI |
| T1 | T1 | C | Productivity (Team submissions) | full sample |  | main | ✓ |  |  |  | -1.847 *** | 0.315 | <0.001 | Table B, col Team, row Human-AI |
| T1 | C |  | Text Quality (Human rating) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Text, row Human-AI |
| T1 | T1 | C | Text Quality (Human rating) | full sample |  | main | ✓ |  |  |  | 0.327*** | 0.024 | <0.001 | Table 2, col Text, row Human-AI |
| T1 | T1 | C | Text Quality (Human rating) | full sample |  | robustness |  |  |  |  | 0.432*** | 0.052 | <0.001 | Table G, row Human-AI |
| T1 | C |  | Image Quality (Human rating) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Image, row Human-AI |
| T1 | T1 | C | Image Quality (Human rating) | full sample |  | main | ✓ |  |  |  | -0.133*** | 0.021 | <0.001 | Table 2, col Image, row Human-AI |
| T1 | T1 | C | Image Quality (Human rating) | full sample |  | robustness |  |  |  |  | -0.165*** | 0.044 | <0.001 | Table G, row Human-AI |
| T1 | C |  | Click likelihood (Human rating) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Click, row Human-AI |
| T1 | T1 | C | Click likelihood (Human rating) | full sample |  | main | ✓ |  |  |  | -0.013 | 0.021 |  | Table 2, col Click, row Human-AI |
| T1 | T1 | C | Click likelihood (Human rating) | full sample |  | robustness |  |  |  |  | 0.027 | 0.044 |  | Table G, row Human-AI |
| T1 | C |  | Output Diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Diversity, row Human-AI |
| T1 | T1 | C | Output Diversity | full sample |  | main | ✓ |  |  |  | -0.094 *** | 0.006 | <0.001 | Table 2, col Diversity, row Human-AI |
| T1 | C |  | Cost-per-click (CPC) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col CPC ($), row Human-AI |
| T1 | T1 | C | Cost-per-click (CPC) | full sample |  | main | ✓ |  |  |  | 0.122 | 0.213 |  | Table 3, col CPC ($), row Human-AI |
| T1 | C |  | Click-through rate (CTR) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col CTR (%), row Human-AI |
| T1 | T1 | C | Click-through rate (CTR) | full sample |  | main | ✓ |  |  |  | -0.000 | 0.004 |  | Table 3, col CTR (%), row Human-AI |
| T1 | C |  | View-through duration (VTD) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col VTD (log-sec), row Human-AI |
| T1 | T1 | C | View-through duration (VTD) | full sample |  | main | ✓ |  |  |  | 0.002 | 0.038 |  | Table 3, col VTD (log-sec), row Human-AI |
| T1 | T1 | C | View-through duration (VTD) | full sample |  | robustness |  |  |  |  | 0.012 | 0.037 |  | Table I, col VTD (log-sec), row Human-AI |
| T1 | C |  | Message Count | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Count, row Human-AI |
| T1 | T1 | C | Message Count | full sample |  | main | ✓ |  |  |  | 12.580 *** | 0.843 | <0.001 | Table 4, col Count, row Human-AI |
| T1 | C |  | Task-Oriented Messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Task-Oriented, row Human-AI |
| T1 | T1 | C | Task-Oriented Messages | full sample |  | main | ✓ |  |  |  | 0.090*** | 0.008 | <0.001 | Table 4, col Task-Oriented, row Human-AI |
| T1 | C |  | Interpersonal Messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Interpersonal, row Human-AI |
| T1 | T1 | C | Interpersonal Messages | full sample |  | main | ✓ |  |  |  | -0.107*** | 0.008 | <0.001 | Table 4, col Interpersonal, row Human-AI |
| T1 | C |  | Copy Edits | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Copy Edits, row Human-AI |
| T1 | T1 | C | Copy Edits | full sample |  | main | ✓ |  |  |  | -1032.406*** | 33.588 | <0.001 | Table 4, col Copy Edits, row Human-AI |
| T1 | C |  | Delegation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Delegation, row Human-AI |
| T1 | T1 | C | Delegation | full sample |  | main | ✓ |  |  |  | 0.083*** | 0.01 | <0.001 | Table 4, col Delegation, row Human-AI |
| T1 | C |  | Image Edits | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C, col Image Edits, row Human-AI |
| T1 | T1 | C | Image Edits | full sample |  | main | ✓ |  |  |  | 6.592*** | 0.931 | <0.001 | Table C, col Image Edits, row Human-AI |
| T1 | C |  | AI Images Generated | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C, col AI Images, row Human-AI |
| T1 | T1 | C | AI Images Generated | full sample |  | main | ✓ |  |  |  | 0.328 | 0.219 |  | Table C, col AI Images, row Human-AI |
| T1 | C |  | Content Messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Content, row Human-AI |
| T1 | T1 | C | Content Messages | full sample |  | main | ✓ |  |  |  | 0.048 *** | 0.006 | <0.001 | Table D, col Content, row Human-AI |
| T1 | C |  | Process Messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Process, row Human-AI |
| T1 | T1 | C | Process Messages | full sample |  | main | ✓ |  |  |  | 0.040*** | 0.006 | <0.001 | Table D, col Process, row Human-AI |
| T1 | C |  | Emotional Messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Emotional, row Human-AI |
| T1 | T1 | C | Emotional Messages | full sample |  | main | ✓ |  |  |  | -0.044*** | 0.005 | <0.001 | Table D, col Emotional, row Human-AI |
| T1 | C |  | Social Messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Social, row Human-AI |
| T1 | T1 | C | Social Messages | full sample |  | main | ✓ |  |  |  | -0.067*** | 0.007 | <0.001 | Table D, col Social, row Human-AI |
| T1 | C |  | Feedback Messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Feedback, row Human-AI |
| T1 | T1 | C | Feedback Messages | full sample |  | main | ✓ |  |  |  | 0.022*** | 0.003 | <0.001 | Table D, col Feedback, row Human-AI |
| T1 | C |  | Headline Completion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E, col Headline, row Human-AI |
| T1 | T1 | C | Headline Completion | full sample |  | main | ✓ |  |  |  | 0.150 *** | 0.014 | <0.001 | Table E, col Headline, row Human-AI |
| T1 | C |  | Primary Text Completion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E, col Primary Text, row Human-AI |
| T1 | T1 | C | Primary Text Completion | full sample |  | main | ✓ |  |  |  | 0.169*** | 0.014 | <0.001 | Table E, col Primary Text, row Human-AI |
| T1 | C |  | Description Completion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E, col Description, row Human-AI |
| T1 | T1 | C | Description Completion | full sample |  | main | ✓ |  |  |  | 0.161*** | 0.015 | <0.001 | Table E, col Description, row Human-AI |
| T1 | C |  | Text Quality (AI rating) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table H, col Text, row Human-AI |
| T1 | T1 | C | Text Quality (AI rating) | full sample |  | main | ✓ |  |  |  | 0.128 *** | 0.015 | <0.001 | Table H, col Text, row Human-AI |
| T1 | T1 | C | Text Quality (AI rating) | full sample |  | robustness |  |  |  |  | 0.120*** | 0.031 | <0.001 | Table H, row Human-AI |
| T1 | C |  | Image Quality (AI rating) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table H, col Image, row Human-AI |
| T1 | T1 | C | Image Quality (AI rating) | full sample |  | main | ✓ |  |  |  | -0.011 | 0.015 |  | Table H, col Image, row Human-AI |
| T1 | T1 | C | Image Quality (AI rating) | full sample |  | robustness |  |  |  |  | -0.114 *** | 0.03 | <0.001 | Table H, row Human-AI |
| T1 | C |  | Click likelihood (AI rating) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table H, col Click, row Human-AI |
| T1 | T1 | C | Click likelihood (AI rating) | full sample |  | main | ✓ |  |  |  | 0.071*** | 0.013 | <0.001 | Table H, col Click, row Human-AI |
| T1 | T1 | C | Click likelihood (AI rating) | full sample |  | robustness |  |  |  |  | 0.040 | 0.027 |  | Table H, row Human-AI |
| T1 | C |  | View-through rate (VTR) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table I, row Human-AI |
| T1 | T1 | C | View-through rate (VTR) | full sample |  | main | ✓ |  |  |  | -0.000 | 0.004 |  | Table I, row Human-AI |
| T1 | T1 | C | View-through rate (VTR) | full sample |  | robustness |  |  |  |  | 0.001 | 0.004 |  | Table I, col VTR, row Human-AI |
| T1 | C |  | Message Count | by correct recognition of partner type |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Count, row Human-AI×Recognition |
| T1 | T1 | C | Message Count | by correct recognition of partner type |  | main | ✓ |  |  |  | 11.453 *** | 1.676 | <0.001 | Table 5, col Count, row Human-AI×Recognition |
| T1 | C |  | Task-Oriented Messages | by correct recognition of partner type |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Task-Oriented, row Human-AI×Recognition |
| T1 | T1 | C | Task-Oriented Messages | by correct recognition of partner type |  | main | ✓ |  |  |  | 0.061*** | 0.018 | <0.001 | Table 5, col Task-Oriented, row Human-AI×Recognition |
| T1 | C |  | Interpersonal Messages | by correct recognition of partner type |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Interpersonal, row Human-AI×Recognition |
| T1 | T1 | C | Interpersonal Messages | by correct recognition of partner type |  | main | ✓ |  |  |  | -0.059** | 0.019 | <0.01 | Table 5, col Interpersonal, row Human-AI×Recognition |
| T1 | C |  | Copy Edits | by correct recognition of partner type |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Copy Edits, row Human-AI×Recognition |
| T1 | T1 | C | Copy Edits | by correct recognition of partner type |  | main | ✓ |  |  |  | 150.632* | 66.08 | <0.05 | Table 5, col Copy Edits, row Human-AI×Recognition |
| T1 | C |  | Delegation | by correct recognition of partner type |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Delegation, row Human-AI×Recognition |
| T1 | T1 | C | Delegation | by correct recognition of partner type |  | main | ✓ |  |  |  | 0.056* | 0.023 | <0.05 | Table 5, col Delegation, row Human-AI×Recognition |
| T1 | C |  | Productivity (Individual submissions) | by task-oriented communication level |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI |
| T1 | T1 | C | Productivity (Individual submissions) | by task-oriented communication level |  | main | ✓ |  |  |  | 4.693 *** | 1.242 | <0.001 | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI |
| T1 | C |  | Text Quality (Human rating) | by task-oriented communication level |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI |
| T1 | T1 | C | Text Quality (Human rating) | by task-oriented communication level |  | main | ✓ |  |  |  | 0.746*** | 0.206 | <0.001 | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI |
| T1 | C |  | Image Quality (Human rating) | by task-oriented communication level |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI |
| T1 | T1 | C | Image Quality (Human rating) | by task-oriented communication level |  | main | ✓ |  |  |  | 0.506** | 0.173 | <0.01 | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI |
| T1 | C |  | Click likelihood (Human rating) | by task-oriented communication level |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI |
| T1 | T1 | C | Click likelihood (Human rating) | by task-oriented communication level |  | main | ✓ |  |  |  | 0.584*** | 0.166 | <0.001 | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI |
| T1 | C |  | Output Diversity | by task-oriented communication level |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI |
| T1 | T1 | C | Output Diversity | by task-oriented communication level |  | main | ✓ |  |  |  | -0.035 | 0.035 |  | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI |
| T1 | C |  | Productivity (Individual submissions) | by interpersonal communication level |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI |
| T1 | T1 | C | Productivity (Individual submissions) | by interpersonal communication level |  | main | ✓ |  |  |  | -4.799 *** | 1.141 | <0.001 | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI |
| T1 | C |  | Text Quality (Human rating) | by interpersonal communication level |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI |
| T1 | T1 | C | Text Quality (Human rating) | by interpersonal communication level |  | main | ✓ |  |  |  | -0.685*** | 0.195 | <0.001 | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI |
| T1 | C |  | Image Quality (Human rating) | by interpersonal communication level |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI |
| T1 | T1 | C | Image Quality (Human rating) | by interpersonal communication level |  | main | ✓ |  |  |  | -0.581*** | 0.168 | <0.001 | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI |
| T1 | C |  | Click likelihood (Human rating) | by interpersonal communication level |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI |
| T1 | T1 | C | Click likelihood (Human rating) | by interpersonal communication level |  | main | ✓ |  |  |  | -0.599*** | 0.161 | <0.001 | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI |
| T1 | C |  | Output Diversity | by interpersonal communication level |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI |
| T1 | T1 | C | Output Diversity | by interpersonal communication level |  | main | ✓ |  |  |  | 0.030 | 0.034 |  | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI |

### Checks: 8 failing, 190 warnings

- **fail** `tasks[0].interdependence` quote_not_found: quote not found in the PDF text (p. 11): "The ad copy creation and editing panel includes a headline, primary text, and a description. All edits, including image "
- **fail** `tasks[0].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 15): "recruited through Prolific based in the US"
- **fail** `tasks[0].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 15): "recruited through Prolific based in the US"
- **fail** `tasks[0].results[32].effect` quote_not_found: quote not found in the PDF text (p. 26): "0.083*** | Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams (β=0.084, p<0.0"
- **fail** `estimates[E26_1]` source_cell_mismatch: effect -0.011 is not printed in the cited cell “0.120∗∗∗” (Table H, row “Human-AI”, column “Image”)
- **fail** `estimates[E27_1]` source_cell_mismatch: effect 0.071 is not printed in the cited cell “-0.011” (Table H, row “Human-AI”, column “Click”)
- **fail** `estimates[E26_1]` se_differs_from_table: se 0.015 but the table prints “(0.031)”
- **fail** `estimates[E27_1]` se_differs_from_table: se 0.013 but the table prints “(0.015)”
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
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.843 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 33.588 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 2233 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.931 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.219 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 0.014 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:se` number_on_page_not_in_quote: se = 0.014 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 11024 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- …
