# Split extraction, a trial — Collaborating with AI Agents: Field Experiments on Teamwork, Productivity, and Performance (23362b2f0f92)

Four passes run 2026-11-17 04:56 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 154,890 input and 111,952 output tokens, about $1.65. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Ad Creation Task | Participants collaborated in a real-time workspace to create display ads for a think tank, either with another human participant or an AI agent. The ads were subsequently rated by independent human evaluators and an AI model, and run in a real-world field experiment on the social media platform X to track market performance metrics. | U.S. participants recruited through Prolific, N=2,234. | p. 4 ✓ “A total of 2,234 participants, representative of the U.S. population, were recruited through Prolific and randomly assigned to human-human or human-AI teams using the Pairit platform.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-Human | Paired with another human participant in the collaborative workspace, with access to all standard tools including Dall-E 3. | Prolific participants assigned to human-human pairs | 976 | p. 15 ✓ “yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” | p. 14 ✓ “In the human-human condition, participants joined a queue until another participant was available, at which point they were paired with each other.” |
| T1 | T1 |  |  | Human-AI | Paired with an AI agent (powered by gpt-4o) in the collaborative workspace, capable of real-time actions and chat. | Prolific participants assigned to human-AI pairs | 1258 | p. 15 ✓ “yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” | p. 14 ✓ “In the human-AI condition, a participant joined a simulated queue, in which they waited for a random amount of time... after which they were paired with an AI agent.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Productivity (Individual) | ads | up | performance | output_count | productivity_time | worker | Count of ad submissions per participant | p. 22 ✓ “teams submitted 50% more ads per worker, per unit time than their counterparts in human-human teams” |
| O2 | Text Quality (Human) | 1-7 scale | up | performance | rating | productivity_quality | output | Human evaluation survey scores | p. 23 ✓ “In human evaluations of the quality of the ads, we found that human-AI teams produced higher quality ad text” |
| O3 | Image Quality (Human) | 1-7 scale | up | performance | rating | productivity_quality | output | Human evaluation survey scores | p. 23 ✓ “we found that human-AI teams produced higher quality ad text but lower quality ad images compared to human-human teams (Table 2).” |
| O4 | Click Likelihood (Human) | 1-7 scale | up | performance | rating | productivity_quality | output | Human evaluation survey scores | p. 23 ✓ “The estimated likelihood of clicking on the ad was indistinguishable between the two groups.” |
| O5 | Output Diversity | cosine distance | up | performance | dispersion | performance_dispersion | output | Cosine distance of ad copy embeddings to the treatment centroid | p. 23 ✓ “human-AI teams produce outputs that are closer to their condition centroid than human-human teams” |
| O6 | Cost-per-click (CPC) | $ | down | performance | other | other | output | Field experiment tracking on X platform | p. 24 ✓ “For CPC, measured in dollars, our analysis reveals no significant effect of collaboration type.” |
| O7 | Click-through rate (CTR) | % | up | performance | pass_rate | productivity_quality | recipient | Field experiment tracking on X platform | p. 24 ✓ “For CTR, expressed as a percentage, there was no direct human-AI effect.” |
| O8 | View-through duration (VTD) | log-seconds | up | performance | duration | productivity_time | recipient | Time spent on document via DocSend link | p. 24 ✓ “Our analysis of VTD followed a similar pattern as observed in the click metrics. While there was no direct human-AI effect...” |
| O9 | View-through rate (VTR) | fraction | up | performance | completion_share | productivity_time | recipient | Fraction of document viewed via DocSend | p. 25 ✓ “Our analysis of VTR showed no significant effects for collaboration type or quality.” |
| O10 | Message Count | messages | neutral | behaviour |  | other | worker | Count of chat messages sent by participant | p. 26 ✓ “Participants in human-AI teams sent 62% more messages than those in human-human teams” |
| O11 | Task-Oriented Messages | fraction | neutral | behaviour |  | other | worker | LLM classification of chat messages | p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages” |
| O12 | Interpersonal Messages | fraction | neutral | behaviour |  | other | worker | LLM classification of chat messages | p. 26 ✓ “while human-human teams sent 18% more interpersonal messages (Table 4).” |
| O13 | Copy Edits | count | neutral | behaviour |  | other | worker | Count of text input events | p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” |
| O14 | Delegation | fraction | neutral | behaviour |  | other | worker | Fraction of text work performed by partner | p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams” |
| O15 | Image Edits | count | neutral | behaviour |  | other | worker | Count of image edits from system logs | p. 46 ✓ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI” |
| O16 | AI Images Generated | count | neutral | behaviour |  | adoption_usage | worker | Count of AI image generation requests | p. 46 ✓ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI” |
| O17 | Content Messages | fraction | neutral | behaviour |  | other | worker | LLM classification of chat messages | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages” |
| O18 | Process Messages | fraction | neutral | behaviour |  | other | worker | LLM classification of chat messages | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages” |
| O19 | Emotional Messages | fraction | neutral | behaviour |  | other | worker | LLM classification of chat messages | p. 48 ✓ “while human-human teams sent more social and emotional messages.” |
| O20 | Social Messages | fraction | neutral | behaviour |  | other | worker | LLM classification of chat messages | p. 48 ✓ “while human-human teams sent more social and emotional messages.” |
| O21 | Feedback Messages | fraction | neutral | behaviour |  | other | worker | LLM classification of chat messages | p. 48 ✓ “Table D: Collaborating with AI increases content-, process-, and feedback-related messages while decreasing social and emotional messages.” |
| O22 | Productivity (Team) | ads | up | performance | output_count | productivity_time | worker | Count of ad submissions per team | p. 46 ✓ “At the team level, human-AI teams produced fewer total submissions” |
| O23 | Headline Completion | fraction | up | performance | completion_share | productivity_time | output | Proportion of ads with completed text | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| O24 | Primary Text Completion | fraction | up | performance | completion_share | productivity_time | output | Proportion of ads with completed text | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| O25 | Description Completion | fraction | up | performance | completion_share | productivity_time | output | Proportion of ads with completed text | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| O26 | Text Quality (AI) | 1-7 scale | up | performance | rating | productivity_quality | output | AI evaluation scores | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |
| O27 | Image Quality (AI) | 1-7 scale | up | performance | rating | productivity_quality | output | AI evaluation scores | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |
| O28 | Click Likelihood (AI) | 1-7 scale | up | performance | rating | productivity_quality | output | AI evaluation scores | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table B | In Ad Creation Task, Human-AI versus Human-Human on Productivity (Individual), for full sample | p. 22 ✓ “teams submitted 50% more ads per worker, per unit time than their counterparts in human-human teams” |
| E2 | T1 | T1 vs C | O1 | by Task-Oriented communication |  | interaction |  | Table 6 | In Ad Creation Task, Human-AI versus Human-Human on Productivity (Individual), for by Task-Oriented communication | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E3 | T1 | T1 vs C | O1 | by Interpersonal communication |  | interaction |  | Table 6 | In Ad Creation Task, Human-AI versus Human-Human on Productivity (Individual), for by Interpersonal communication | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E4 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Table G | In Ad Creation Task, Human-AI versus Human-Human on Text Quality (Human), for full sample | p. 23 ✓ “we found that human-AI teams produced higher quality ad text but lower quality ad images compared to human-human teams (Table 2).” |
| E5 | T1 | T1 vs C | O2 | by Task-Oriented communication |  | interaction |  | Table 6 | In Ad Creation Task, Human-AI versus Human-Human on Text Quality (Human), for by Task-Oriented communication | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E6 | T1 | T1 vs C | O2 | by Interpersonal communication |  | interaction |  | Table 6 | In Ad Creation Task, Human-AI versus Human-Human on Text Quality (Human), for by Interpersonal communication | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E7 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2, Table G | In Ad Creation Task, Human-AI versus Human-Human on Image Quality (Human), for full sample | p. 23 ✓ “we found that human-AI teams produced higher quality ad text but lower quality ad images compared to human-human teams (Table 2).” |
| E8 | T1 | T1 vs C | O3 | by Task-Oriented communication |  | interaction |  | Table 6 | In Ad Creation Task, Human-AI versus Human-Human on Image Quality (Human), for by Task-Oriented communication | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E9 | T1 | T1 vs C | O3 | by Interpersonal communication |  | interaction |  | Table 6 | In Ad Creation Task, Human-AI versus Human-Human on Image Quality (Human), for by Interpersonal communication | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E10 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2, Table G | In Ad Creation Task, Human-AI versus Human-Human on Click Likelihood (Human), for full sample | p. 23 ✓ “The estimated likelihood of clicking on the ad was indistinguishable between the two groups.” |
| E11 | T1 | T1 vs C | O4 | by Task-Oriented communication |  | interaction |  | Table 6 | In Ad Creation Task, Human-AI versus Human-Human on Click Likelihood (Human), for by Task-Oriented communication | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E12 | T1 | T1 vs C | O4 | by Interpersonal communication |  | interaction |  | Table 6 | In Ad Creation Task, Human-AI versus Human-Human on Click Likelihood (Human), for by Interpersonal communication | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E13 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2 | In Ad Creation Task, Human-AI versus Human-Human on Output Diversity, for full sample | p. 23 ✓ “human-AI teams produce outputs that are closer to their condition centroid than human-human teams” |
| E14 | T1 | T1 vs C | O5 | by Task-Oriented communication |  | interaction |  | Table 6 | In Ad Creation Task, Human-AI versus Human-Human on Output Diversity, for by Task-Oriented communication | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E15 | T1 | T1 vs C | O5 | by Interpersonal communication |  | interaction |  | Table 6 | In Ad Creation Task, Human-AI versus Human-Human on Output Diversity, for by Interpersonal communication | p. 28 ✓ “communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams (Table 6, Panel A).” |
| E16 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 3 | In Ad Creation Task, Human-AI versus Human-Human on Cost-per-click (CPC), for full sample | p. 24 ✓ “For CPC, measured in dollars, our analysis reveals no significant effect of collaboration type.” |
| E17 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 3 | In Ad Creation Task, Human-AI versus Human-Human on Click-through rate (CTR), for full sample | p. 24 ✓ “For CTR, expressed as a percentage, there was no direct human-AI effect.” |
| E18 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 3, Table I | In Ad Creation Task, Human-AI versus Human-Human on View-through duration (VTD), for full sample | p. 24 ✓ “Our analysis of VTD followed a similar pattern as observed in the click metrics. While there was no direct human-AI effect...” |
| E19 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table I | In Ad Creation Task, Human-AI versus Human-Human on View-through rate (VTR), for full sample | p. 25 ✓ “Our analysis of VTR showed no significant effects for collaboration type or quality.” |
| E20 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 4 | In Ad Creation Task, Human-AI versus Human-Human on Message Count, for full sample | p. 26 ✓ “Participants in human-AI teams sent 62% more messages than those in human-human teams” |
| E21 | T1 | T1 vs C | O10 | by Recognition |  | interaction |  | Table 5 | In Ad Creation Task, Human-AI versus Human-Human on Message Count, for by Recognition | p. 28 ✓ “correct identification predicts communication volume, style, and task execution (Table 5).” |
| E22 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 4 | In Ad Creation Task, Human-AI versus Human-Human on Task-Oriented Messages, for full sample | p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages” |
| E23 | T1 | T1 vs C | O11 | by Recognition |  | interaction |  | Table 5 | In Ad Creation Task, Human-AI versus Human-Human on Task-Oriented Messages, for by Recognition | p. 28 ✓ “correct identification predicts communication volume, style, and task execution (Table 5).” |
| E24 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 4 | In Ad Creation Task, Human-AI versus Human-Human on Interpersonal Messages, for full sample | p. 26 ✓ “while human-human teams sent 18% more interpersonal messages (Table 4).” |
| E25 | T1 | T1 vs C | O12 | by Recognition |  | interaction |  | Table 5 | In Ad Creation Task, Human-AI versus Human-Human on Interpersonal Messages, for by Recognition | p. 28 ✓ “correct identification predicts communication volume, style, and task execution (Table 5).” |
| E26 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 4, Table C | In Ad Creation Task, Human-AI versus Human-Human on Copy Edits, for full sample | p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” |
| E27 | T1 | T1 vs C | O13 | by Recognition |  | interaction |  | Table 5 | In Ad Creation Task, Human-AI versus Human-Human on Copy Edits, for by Recognition | p. 28 ✓ “correct identification predicts communication volume, style, and task execution (Table 5).” |
| E28 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 4 | In Ad Creation Task, Human-AI versus Human-Human on Delegation, for full sample | p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams” |
| E29 | T1 | T1 vs C | O14 | by Recognition |  | interaction |  | Table 5 | In Ad Creation Task, Human-AI versus Human-Human on Delegation, for by Recognition | p. 28 ✓ “correct identification predicts communication volume, style, and task execution (Table 5).” |
| E30 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table C | In Ad Creation Task, Human-AI versus Human-Human on Image Edits, for full sample | p. 46 ✓ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI” |
| E31 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table C | In Ad Creation Task, Human-AI versus Human-Human on AI Images Generated, for full sample | p. 46 ✓ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits and AI” |
| E32 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  | Table D | In Ad Creation Task, Human-AI versus Human-Human on Content Messages, for full sample | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages” |
| E33 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  | Table D | In Ad Creation Task, Human-AI versus Human-Human on Process Messages, for full sample | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages” |
| E34 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai |  | Table D | In Ad Creation Task, Human-AI versus Human-Human on Emotional Messages, for full sample | p. 48 ✓ “while human-human teams sent more social and emotional messages.” |
| E35 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai |  | Table D | In Ad Creation Task, Human-AI versus Human-Human on Social Messages, for full sample | p. 48 ✓ “while human-human teams sent more social and emotional messages.” |
| E36 | T1 | T1 vs C | O21 | full sample |  | ai_vs_no_ai |  | Table D | In Ad Creation Task, Human-AI versus Human-Human on Feedback Messages, for full sample | p. 48 ✓ “Table D: Collaborating with AI increases content-, process-, and feedback-related messages while decreasing social and emotional messages.” |
| E37 | T1 | T1 vs C | O22 | full sample |  | ai_vs_no_ai |  | Table B | In Ad Creation Task, Human-AI versus Human-Human on Productivity (Team), for full sample | p. 46 ✓ “At the team level, human-AI teams produced fewer total submissions” |
| E38 | T1 | T1 vs C | O23 | full sample |  | ai_vs_no_ai |  | Table E | In Ad Creation Task, Human-AI versus Human-Human on Headline Completion, for full sample | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| E39 | T1 | T1 vs C | O24 | full sample |  | ai_vs_no_ai |  | Table E | In Ad Creation Task, Human-AI versus Human-Human on Primary Text Completion, for full sample | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| E40 | T1 | T1 vs C | O25 | full sample |  | ai_vs_no_ai |  | Table E | In Ad Creation Task, Human-AI versus Human-Human on Description Completion, for full sample | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| E41 | T1 | T1 vs C | O26 | full sample |  | ai_vs_no_ai |  | Table H | In Ad Creation Task, Human-AI versus Human-Human on Text Quality (AI), for full sample | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |
| E42 | T1 | T1 vs C | O27 | full sample |  | ai_vs_no_ai |  | Table H | In Ad Creation Task, Human-AI versus Human-Human on Image Quality (AI), for full sample | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |
| E43 | T1 | T1 vs C | O28 | full sample |  | ai_vs_no_ai |  | Table H | In Ad Creation Task, Human-AI versus Human-Human on Click Likelihood (AI), for full sample | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |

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
- p. 19 ✓ “removed 8 ads that potentially violated moderation policies (due to the inclusion ofe.g.violence, sexual, or drug content” — Number of ads removed for policy violations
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
- p. 25 ✓ “one point higher text quality ratings were associated with approximately 4% longer view-through duration” — Effect of text quality on view-through duration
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

### E1 — In Ad Creation Task, Human-AI versus Human-Human on Productivity (Individual), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 2, col Productivity, row Human-AI | With demographic controls |  | 4.601 |  |  |  |  | 2234 | 1.954 ∗∗∗ | 1.954 | regression_coefficient | ads | 0.197 |  |  | <0.001 |  |  | p. 22 ✓ “1.954 ∗∗∗ (0.197)” | p. 22 ✓ “teams submitted 50% more ads per worker, per unit time than their counterparts in human-human teams, with results consistent when demographic controls are added (Table 2” |
| E1_rob | robustness | Table B, col Individual, row Human-AI | Without demographic controls |  | 3.85 |  |  |  |  | 2234 | 1.925∗∗∗ | 1.925 | mean_difference | ads | 0.197 |  |  | <0.001 |  |  | p. 47 ✓ “1.925∗∗∗ (0.197)” |  |

*Why E1_main is the main estimate:* Main results table with preferred controls

### E2 — In Ad Creation Task, Human-AI versus Human-Human on Productivity (Individual), for by Task-Oriented communication

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI | Interaction with Task-Oriented communication |  |  |  |  |  |  | 2041 | 4.693 ∗∗∗ | 4.693 | interaction | ads | 1.242 |  |  | <0.001 |  |  | p. 30 ✓ “4.693 ∗∗∗ (1.242)” | p. 28 ✓ “task-oriented communication improves productivity (β=4.69 , p<0.001 )” |

*Why E2_main is the main estimate:* Main table for interaction effects

### E3 — In Ad Creation Task, Human-AI versus Human-Human on Productivity (Individual), for by Interpersonal communication

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI | Interaction with Interpersonal communication |  |  |  |  |  |  | 2041 | -4.799 ∗∗∗ | -4.799 | interaction | ads | 1.141 |  |  | <0.001 |  |  | p. 30 ✓ “-4.799 ∗∗∗ (1.141)” | p. 28 ✓ “it is negatively associated with productivity (β=−4.80 , p<0.001 )” |

*Why E3_main is the main estimate:* Main table for interaction effects

### E4 — In Ad Creation Task, Human-AI versus Human-Human on Text Quality (Human), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 2, col Text, row Human-AI | With demographic controls |  | 5.011 |  |  |  |  | 45803 | 0.327∗∗∗ | 0.327 | regression_coefficient | points | 0.024 |  |  | <0.001 |  | ad level | p. 22 ✓ “0.327∗∗∗ (0.024)” |  |
| E4_rob | robustness | Table G, col Text, row Human-AI | With full collaboration covariates |  | 5.045 |  |  |  |  | 45803 | 0.432∗∗∗ | 0.432 | regression_coefficient | points | 0.052 |  |  | <0.001 |  | ad level | p. 51 ✓ “0.432∗∗∗ (0.052)” |  |

*Why E4_main is the main estimate:* Main results table with preferred controls

### E5 — In Ad Creation Task, Human-AI versus Human-Human on Text Quality (Human), for by Task-Oriented communication

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI | Interaction with Task-Oriented communication |  |  |  |  |  |  | 2041 | 0.746∗∗∗ | 0.746 | interaction | points | 0.206 |  |  | <0.001 |  | ad level | p. 30 ✓ “0.746∗∗∗ (0.206)” | p. 28 ✓ “β=0.746 , p<0.001 for text” |

*Why E5_main is the main estimate:* Main table for interaction effects

### E6 — In Ad Creation Task, Human-AI versus Human-Human on Text Quality (Human), for by Interpersonal communication

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI | Interaction with Interpersonal communication |  |  |  |  |  |  | 2041 | -0.685∗∗∗ | -0.685 | interaction | points | 0.195 |  |  | <0.001 |  | ad level | p. 30 ✓ “-0.685∗∗∗ (0.195)” | p. 28 ✓ “β=−0.685 , p<0.001 for text” |

*Why E6_main is the main estimate:* Main table for interaction effects

### E7 — In Ad Creation Task, Human-AI versus Human-Human on Image Quality (Human), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 2, col Image, row Human-AI | With demographic controls |  | 4.666 |  |  |  |  | 45803 | -0.133∗∗∗ | -0.133 | regression_coefficient | points | 0.021 |  |  | <0.001 |  | ad level | p. 22 ✓ “-0.133∗∗∗ (0.021)” |  |
| E7_rob | robustness | Table G, col Image, row Human-AI | With full collaboration covariates |  | 4.413 |  |  |  |  | 45803 | -0.165∗∗∗ | -0.165 | regression_coefficient | points | 0.044 |  |  | <0.001 |  | ad level | p. 51 ✓ “-0.165∗∗∗ (0.044)” |  |

*Why E7_main is the main estimate:* Main results table with preferred controls

### E8 — In Ad Creation Task, Human-AI versus Human-Human on Image Quality (Human), for by Task-Oriented communication

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI | Interaction with Task-Oriented communication |  |  |  |  |  |  | 2041 | 0.506∗∗ | 0.506 | interaction | points | 0.173 |  |  | <0.01 |  | ad level | p. 30 ✓ “0.506∗∗ (0.173)” | p. 28 ✓ “β=0.506 , p<0.01 for image” |

*Why E8_main is the main estimate:* Main table for interaction effects

### E9 — In Ad Creation Task, Human-AI versus Human-Human on Image Quality (Human), for by Interpersonal communication

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI | Interaction with Interpersonal communication |  |  |  |  |  |  | 2041 | -0.581∗∗∗ | -0.581 | interaction | points | 0.168 |  |  | <0.001 |  | ad level | p. 30 ✓ “-0.581∗∗∗ (0.168)” | p. 28 ✓ “β=−0.581 , p<0.001 for image” |

*Why E9_main is the main estimate:* Main table for interaction effects

### E10 — In Ad Creation Task, Human-AI versus Human-Human on Click Likelihood (Human), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 2, col Click, row Human-AI | With demographic controls |  | 3.698 |  |  |  |  | 45803 | -0.013 | -0.013 | regression_coefficient | points | 0.021 |  |  |  |  | ad level | p. 22 ✓ “-0.013 (0.021)” |  |
| E10_rob | robustness | Table G, col Click, row Human-AI | With full collaboration covariates |  | 3.539 |  |  |  |  | 45803 | 0.027 | 0.027 | regression_coefficient | points | 0.044 |  |  |  |  | ad level | p. 51 ✓ “0.027 (0.044)” |  |

*Why E10_main is the main estimate:* Main results table with preferred controls

### E11 — In Ad Creation Task, Human-AI versus Human-Human on Click Likelihood (Human), for by Task-Oriented communication

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI | Interaction with Task-Oriented communication |  |  |  |  |  |  | 2041 | 0.584∗∗∗ | 0.584 | interaction | points | 0.166 |  |  | <0.001 |  | ad level | p. 30 ✓ “0.584∗∗∗ (0.166)” | p. 28 ✓ “β=0.584 , p<0.001 for click” |

*Why E11_main is the main estimate:* Main table for interaction effects

### E12 — In Ad Creation Task, Human-AI versus Human-Human on Click Likelihood (Human), for by Interpersonal communication

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI | Interaction with Interpersonal communication |  |  |  |  |  |  | 2041 | -0.599∗∗∗ | -0.599 | interaction | points | 0.161 |  |  | <0.001 |  | ad level | p. 30 ✓ “-0.599∗∗∗ (0.161)” | p. 28 ✓ “β=−0.599 , p<0.001 for click” |

*Why E12_main is the main estimate:* Main table for interaction effects

### E13 — In Ad Creation Task, Human-AI versus Human-Human on Output Diversity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 2, col Output Diversity, row Human-AI | With demographic controls |  | 0.303 |  |  |  |  | 2034 | -0.094 ∗∗∗ | -0.094 | regression_coefficient | cosine distance | 0.006 |  |  | <0.001 |  |  | p. 22 ✓ “-0.094 ∗∗∗ (0.006)” | p. 23 ✓ “human-AI teams produce outputs that are closer to their condition centroid than human-human teams (β=−0.094 , p<0.001 )” |

*Why E13_main is the main estimate:* Main results table with preferred controls

### E14 — In Ad Creation Task, Human-AI versus Human-Human on Output Diversity, for by Task-Oriented communication

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI | Interaction with Task-Oriented communication |  |  |  |  |  |  | 2030 | -0.035 | -0.035 | interaction | cosine distance | 0.035 |  |  |  |  |  | p. 30 ✓ “-0.035 (0.035)” |  |

*Why E14_main is the main estimate:* Main table for interaction effects

### E15 — In Ad Creation Task, Human-AI versus Human-Human on Output Diversity, for by Interpersonal communication

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI | Interaction with Interpersonal communication |  |  |  |  |  |  | 2030 | 0.030 | 0.03 | interaction | cosine distance | 0.034 |  |  |  |  |  | p. 30 ✓ “0.030 (0.034)” |  |

*Why E15_main is the main estimate:* Main table for interaction effects

### E16 — In Ad Creation Task, Human-AI versus Human-Human on Cost-per-click (CPC), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table 3, col CPC ($), row Human-AI | With campaign random effects |  | 11.628 |  |  |  |  | 1822 | 0.122 | 0.122 | regression_coefficient | $ | 0.213 |  |  |  |  |  | p. 25 ✓ “0.122 (0.213)” | p. 24 ✓ “For CPC, measured in dollars, our analysis reveals no significant effect of collaboration type.” |

*Why E16_main is the main estimate:* Main table for field experiment results

### E17 — In Ad Creation Task, Human-AI versus Human-Human on Click-through rate (CTR), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table 3, col CTR (%), row Human-AI | With campaign random effects |  | -0.028 |  |  |  |  | 1962 | -0.000 | 0.0 | regression_coefficient | % | 0.004 |  |  |  |  |  | p. 25 ✓ “-0.000 (0.004)” | p. 24 ✓ “For CTR, expressed as a percentage, there was no direct human-AI effect.” |

*Why E17_main is the main estimate:* Main table for field experiment results

### E18 — In Ad Creation Task, Human-AI versus Human-Human on View-through duration (VTD), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table 3, col VTD (log-sec), row Human-AI | With campaign random effects and quality controls |  | 0.0 |  |  |  |  | 4997 | 0.002 | 0.002 | regression_coefficient | log-seconds | 0.038 |  |  |  |  |  | p. 25 ✓ “0.002 (0.038)” | p. 24 ✓ “While there was no direct human-AI effect, text quality was associated with longer viewing duration” |
| E18_rob | robustness | Table I, col VTD (log-sec), row Human-AI | Without quality controls |  | 0.518 |  |  |  |  | 4997 | 0.012 | 0.012 | regression_coefficient | log-seconds | 0.037 |  |  |  |  |  | p. 53 ✓ “0.012 (0.037)” |  |

*Why E18_main is the main estimate:* Main table for field experiment results

### E19 — In Ad Creation Task, Human-AI versus Human-Human on View-through rate (VTR), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table I, col VTR, row Human-AI | With quality controls and campaign random effects |  | 0.0 |  |  |  |  | 4997 | -0.000 | 0.0 | regression_coefficient | fraction | 0.004 |  |  |  |  |  | p. 53 ✓ “-0.000 (0.004)” | p. 25 ✓ “Our analysis of VTR showed no significant effects for collaboration type or quality.” |
| E19_rob | robustness | Table I, col VTR, row Human-AI | Without quality controls |  | 0.0 |  |  |  |  | 4997 | 0.001 | 0.001 | regression_coefficient | fraction | 0.004 |  |  |  |  |  | p. 53 ✓ “0.001 (0.004)” |  |

*Why E19_main is the main estimate:* Preferred specification with quality controls consistent with Table 3

### E20 — In Ad Creation Task, Human-AI versus Human-Human on Message Count, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table 4, col Count, row Human-AI | With demographic controls |  | 20.296 |  |  |  |  | 2234 | 12.580 ∗∗∗ | 12.58 | regression_coefficient | messages | 0.843 |  |  | <0.001 |  |  | p. 26 ✓ “12.580 ∗∗∗ (0.843)” | p. 5 ✓ “individuals in human-AI teams sent 62% more messages than those in human-human teams” |

*Why E20_main is the main estimate:* Main results table for communication

### E21 — In Ad Creation Task, Human-AI versus Human-Human on Message Count, for by Recognition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table 5, col Count, row Human-AI×Recognition | Interaction with Partner Recognition |  |  |  |  |  |  | 2234 | 11.453 ∗∗∗ | 11.453 | interaction | messages | 1.676 |  |  | <0.001 |  |  | p. 29 ✓ “11.453 ∗∗∗ (1.676)” | p. 28 ✓ “Participants who correctly identified their partner as an AI agent sent more messages (β3 =11.453 , p<0.001 )” |

*Why E21_main is the main estimate:* Main table for interaction effects with recognition

### E22 — In Ad Creation Task, Human-AI versus Human-Human on Task-Oriented Messages, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table 4, col Task-Oriented, row Human-AI | With demographic controls |  | 0.362 |  |  |  |  | 2234 | 0.090∗∗∗ | 0.09 | regression_coefficient | fraction | 0.008 |  |  | <0.001 |  |  | p. 26 ✓ “0.090∗∗∗ (0.008)” |  |

*Why E22_main is the main estimate:* Main results table for communication content

### E23 — In Ad Creation Task, Human-AI versus Human-Human on Task-Oriented Messages, for by Recognition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table 5, col Task-Oriented, row Human-AI×Recognition | Interaction with Partner Recognition |  |  |  |  |  |  | 2228 | 0.061∗∗∗ | 0.061 | interaction | fraction | 0.018 |  |  | <0.001 |  |  | p. 29 ✓ “0.061∗∗∗ (0.018)” | p. 28 ✓ “with a higher proportion of task-oriented messages ( β3 =0.061 , p<0.001 )” |

*Why E23_main is the main estimate:* Main table for interaction effects with recognition

### E24 — In Ad Creation Task, Human-AI versus Human-Human on Interpersonal Messages, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table 4, col Interpersonal, row Human-AI | With demographic controls |  | 0.58 |  |  |  |  | 2234 | -0.107∗∗∗ | -0.107 | regression_coefficient | fraction | 0.008 |  |  | <0.001 |  |  | p. 26 ✓ “-0.107∗∗∗ (0.008)” |  |

*Why E24_main is the main estimate:* Main results table for communication content

### E25 — In Ad Creation Task, Human-AI versus Human-Human on Interpersonal Messages, for by Recognition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table 5, col Interpersonal, row Human-AI×Recognition | Interaction with Partner Recognition |  |  |  |  |  |  | 2228 | -0.059∗∗ | -0.059 | interaction | fraction | 0.019 |  |  | <0.01 |  |  | p. 29 ✓ “-0.059∗∗ (0.019)” | p. 28 ✓ “and a lower proportion of interpersonal messages (β3 =−0.059 , p<0.01 ).” |

*Why E25_main is the main estimate:* Main table for interaction effects with recognition

### E26 — In Ad Creation Task, Human-AI versus Human-Human on Copy Edits, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table 4, col Copy Edits, row Human-AI | With demographic controls |  | 1676.458 |  |  |  |  | 2234 | -1032.406∗∗∗ | -1032.406 | regression_coefficient | count | 33.588 |  |  | <0.001 |  |  | p. 26 ✓ “-1032.406∗∗∗ (33.588)” | p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” |

*Why E26_main is the main estimate:* Main results table for task execution

### E27 — In Ad Creation Task, Human-AI versus Human-Human on Copy Edits, for by Recognition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table 5, col Copy Edits, row Human-AI×Recognition | Interaction with Partner Recognition |  |  |  |  |  |  | 2234 | 150.632∗ | 150.632 | interaction | count | 66.08 |  |  | <0.05 |  |  | p. 29 ✓ “150.632∗ (66.080)” | p. 28 ✓ “made slightly more edits than participants who did not correctly identify their partner (β3 =150.6 , p<0.05 )” |

*Why E27_main is the main estimate:* Main table for interaction effects with recognition

### E28 — In Ad Creation Task, Human-AI versus Human-Human on Delegation, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table 4, col Delegation, row Human-AI | With demographic controls |  | 0.478 |  |  |  |  | 2233 | 0.083∗∗∗ | 0.083 | regression_coefficient | fraction | 0.01 |  |  | <0.001 |  |  | p. 26 ✓ “0.083∗∗∗ (0.010)” | p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams (β=0.084 , p<0.001 ), a 17% increase.” |

*Why E28_main is the main estimate:* Main results table for task execution

### E29 — In Ad Creation Task, Human-AI versus Human-Human on Delegation, for by Recognition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Table 5, col Delegation, row Human-AI×Recognition | Interaction with Partner Recognition |  |  |  |  |  |  | 2233 | 0.056∗ | 0.056 | interaction | fraction | 0.023 |  |  | <0.05 |  |  | p. 29 ✓ “0.056∗ (0.023)” | p. 28 ✓ “They also delegated more (β3 =0.056 , p<0.05 )” |

*Why E29_main is the main estimate:* Main table for interaction effects with recognition

### E30 — In Ad Creation Task, Human-AI versus Human-Human on Image Edits, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table C, col Image Edits, row Human-AI | With demographic controls |  | 28.397 |  |  |  |  | 2234 | 6.592∗∗∗ | 6.592 | regression_coefficient | count | 0.931 |  |  | <0.001 |  |  | p. 47 ✓ “6.592∗∗∗ (0.931)” |  |

*Why E30_main is the main estimate:* Only results table for this outcome

### E31 — In Ad Creation Task, Human-AI versus Human-Human on AI Images Generated, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | Table C, col AI Images, row Human-AI | With demographic controls |  | 6.067 |  |  |  |  | 2234 | 0.328 | 0.328 | regression_coefficient | count | 0.219 |  |  |  |  |  | p. 47 ✓ “0.328 (0.219)” |  |

*Why E31_main is the main estimate:* Only results table for this outcome

### E32 — In Ad Creation Task, Human-AI versus Human-Human on Content Messages, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | Table D, col Content, row Human-AI | With demographic controls |  | 0.179 |  |  |  |  | 2228 | 0.048 ∗∗∗ | 0.048 | regression_coefficient | fraction | 0.006 |  |  | <0.001 |  |  | p. 48 ✓ “0.048 ∗∗∗ (0.006)” |  |

*Why E32_main is the main estimate:* Only results table for this outcome

### E33 — In Ad Creation Task, Human-AI versus Human-Human on Process Messages, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | Table D, col Process, row Human-AI | With demographic controls |  | 0.187 |  |  |  |  | 2228 | 0.040∗∗∗ | 0.04 | regression_coefficient | fraction | 0.006 |  |  | <0.001 |  |  | p. 48 ✓ “0.040∗∗∗ (0.006)” |  |

*Why E33_main is the main estimate:* Only results table for this outcome

### E34 — In Ad Creation Task, Human-AI versus Human-Human on Emotional Messages, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | Table D, col Emotional, row Human-AI | With demographic controls |  | 0.195 |  |  |  |  | 2228 | -0.044∗∗∗ | -0.044 | regression_coefficient | fraction | 0.005 |  |  | <0.001 |  |  | p. 48 ✓ “-0.044∗∗∗ (0.005)” |  |

*Why E34_main is the main estimate:* Only results table for this outcome

### E35 — In Ad Creation Task, Human-AI versus Human-Human on Social Messages, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | Table D, col Social, row Human-AI | With demographic controls |  | 0.391 |  |  |  |  | 2228 | -0.067∗∗∗ | -0.067 | regression_coefficient | fraction | 0.007 |  |  | <0.001 |  |  | p. 48 ✓ “-0.067∗∗∗ (0.007)” |  |

*Why E35_main is the main estimate:* Only results table for this outcome

### E36 — In Ad Creation Task, Human-AI versus Human-Human on Feedback Messages, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | Table D, col Feedback, row Human-AI | With demographic controls |  | 0.048 |  |  |  |  | 2228 | 0.022∗∗∗ | 0.022 | regression_coefficient | fraction | 0.003 |  |  | <0.001 |  |  | p. 48 ✓ “0.022∗∗∗ (0.003)” |  |

*Why E36_main is the main estimate:* Only results table for this outcome

### E37 — In Ad Creation Task, Human-AI versus Human-Human on Productivity (Team), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_main | main | Table B, col Team, row Human-AI | Without demographic controls |  | 7.623 |  |  |  |  | 1751 | -1.847 ∗∗∗ | -1.847 | mean_difference | ads | 0.315 |  |  | <0.001 |  |  | p. 47 ✓ “-1.847 ∗∗∗ (0.315)” |  |

*Why E37_main is the main estimate:* Only results table for team-level productivity

### E38 — In Ad Creation Task, Human-AI versus Human-Human on Headline Completion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_main | main | Table E, col Headline, row Human-AI | With demographic controls |  | 0.808 |  |  |  |  | 2234 | 0.150 ∗∗∗ | 0.15 | regression_coefficient | fraction | 0.014 |  |  | <0.001 |  |  | p. 49 ✓ “0.150 ∗∗∗ (0.014)” |  |

*Why E38_main is the main estimate:* Only results table for this outcome

### E39 — In Ad Creation Task, Human-AI versus Human-Human on Primary Text Completion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_main | main | Table E, col Primary Text, row Human-AI | With demographic controls |  | 0.769 |  |  |  |  | 2234 | 0.169∗∗∗ | 0.169 | regression_coefficient | fraction | 0.014 |  |  | <0.001 |  |  | p. 49 ✓ “0.169∗∗∗ (0.014)” |  |

*Why E39_main is the main estimate:* Only results table for this outcome

### E40 — In Ad Creation Task, Human-AI versus Human-Human on Description Completion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_main | main | Table E, col Description, row Human-AI | With demographic controls |  | 0.719 |  |  |  |  | 2234 | 0.161∗∗∗ | 0.161 | regression_coefficient | fraction | 0.015 |  |  | <0.001 |  |  | p. 49 ✓ “0.161∗∗∗ (0.015)” |  |

*Why E40_main is the main estimate:* Only results table for this outcome

### E41 — In Ad Creation Task, Human-AI versus Human-Human on Text Quality (AI), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_main | main | Table H, col Text, row Human-AI | With demographic controls |  | 5.463 |  |  |  |  | 11024 | 0.128 ∗∗∗ | 0.128 | regression_coefficient | points | 0.015 |  |  | <0.001 |  | ad level | p. 52 ✓ “0.128 ∗∗∗ (0.015)” |  |
| E41_rob | robustness | Table H, col Text, row Human-AI | With full collaboration covariates |  | 5.396 |  |  |  |  | 11024 | 0.120∗∗∗ | 0.12 | regression_coefficient | points | 0.031 |  |  | <0.001 |  | ad level | p. 52 ✓ “0.120∗∗∗ (0.031)” |  |

*Why E41_main is the main estimate:* Main results table with preferred controls

### E42 — In Ad Creation Task, Human-AI versus Human-Human on Image Quality (AI), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_main | main | Table H, col Image, row Human-AI | With demographic controls |  | 6.494 |  |  |  |  | 11024 | -0.011 | -0.011 | regression_coefficient | points | 0.015 |  |  |  |  | ad level | p. 52 ✓ “-0.011 (0.015)” |  |
| E42_rob | robustness | Table H, col Image, row Human-AI | With full collaboration covariates |  | 6.369 |  |  |  |  | 11024 | -0.114 ∗∗∗ | -0.114 | regression_coefficient | points | 0.03 |  |  | <0.001 |  | ad level | p. 52 ✓ “-0.114 ∗∗∗ (0.030)” |  |

*Why E42_main is the main estimate:* Main results table with preferred controls

### E43 — In Ad Creation Task, Human-AI versus Human-Human on Click Likelihood (AI), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_main | main | Table H, col Click, row Human-AI | With demographic controls |  | 5.281 |  |  |  |  | 11024 | 0.071∗∗∗ | 0.071 | regression_coefficient | points | 0.013 |  |  | <0.001 |  | ad level | p. 52 ✓ “0.071∗∗∗ (0.013)” |  |
| E43_rob | robustness | Table H, col Click, row Human-AI | With full collaboration covariates |  | 5.253 |  |  |  |  | 11024 | 0.040 | 0.04 | regression_coefficient | points | 0.027 |  |  |  |  | ad level | p. 52 ✓ “0.040 (0.027)” |  |

*Why E43_main is the main estimate:* Main results table with preferred controls

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Rows: Image, Text, Click: Observational associations between ad characteristics and field outcomes
- Table 5, Rows: Human-AI, Recognition: Base terms for the interaction model
- Table 6, Panel A, Rows: Task-Oriented, Interpersonal: Base terms for the interaction model
- Table 6, Panel B, Row: Delegation: Observational associations between delegation and outcomes within the Human-AI arm only
- Table G, Rows: # Submissions, # AI Images Generated, # Human Messages, # Human Copy Edits, # Human Copy Edits×(H-AI), # Human Image Edits, # Human Image Edits×(H-AI): Observational associations of task behaviors with ad quality ratings
- Table H, Rows: # Submissions, # AI Images Generated, # Human Messages, # Human Copy Edits, # Human Copy Edits×(H-AI), # Human Image Edits, # Human Image Edits×(H-AI): Observational associations of task behaviors with AI quality ratings
- Table I, Rows: Click, Image, Text, Spend: Observational associations and controls for view-through metrics

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 21 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 19 ✓) |
| data_source | ["experimental_data", "online_platform_data"] (p. 4 ✓) |
| period_start_year | 2024 (p. 15 ✓) |
| period_start_month | 10 |
| period_end_year | 2025 (p. 19 ✓) |
| period_end_month | 2 |
| sample_size | 2234 (p. 15 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| incentivized | "yes" (p. 16 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 38 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The study consists of an online lab experiment on Prolific to generate ads, followed by a field experiment running the ads on X (formerly Twitter) to evaluate their real-world performance." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Ad Creation Task" |
| task_label | "other" [proposed: advertising design] (p. 4 ✓) |
| soc_major_group | "27" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 21 ✓) |
| task_notes | "Ads were evaluated post-task by human raters and in an online field experiment on X." |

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
| countries | ["US"] (p. 15 ✓) |
| n_arm | 976 (p. 15 ✓) |
| arm_description | "Paired with another human participant in the collaborative workspace, with access to all standard tools including Dall-E 3." (p. 14 ✓) |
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
| control_type | null (p. 14 ✓) |
| sample_population | "participants, representative of the U.S. population, were recruited through Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "representative_sample" (p. 4 ✓) |
| countries | ["US"] (p. 15 ✓) |
| n_arm | 1258 (p. 15 ✓) |
| arm_description | "Paired with an AI agent (powered by gpt-4o) in the collaborative workspace, capable of real-time actions and chat." (p. 14 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-2024-08-06" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | true (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 95 result row(s) (43 reference-arm rows, 86 marked main). Quotes found: 190/190.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Productivity (Individual) | full sample |  | reference | ✓ |  | 4.601 |  |  |  |  | Table 2, col Productivity, row Human-AI |
| T1 | T1 | C | Productivity (Individual) | full sample |  | main | ✓ |  |  |  | 1.954 ∗∗∗ | 0.197 | <0.001 | Table 2, col Productivity, row Human-AI |
| T1 | T1 | C | Productivity (Individual) | full sample |  | robustness |  |  |  |  | 1.925∗∗∗ | 0.197 | <0.001 | Table B, col Individual, row Human-AI |
| T1 | C |  | Productivity (Individual) | by Task-Oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI |
| T1 | T1 | C | Productivity (Individual) | by Task-Oriented communication |  | main | ✓ |  |  |  | 4.693 ∗∗∗ | 1.242 | <0.001 | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI |
| T1 | C |  | Productivity (Individual) | by Interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI |
| T1 | T1 | C | Productivity (Individual) | by Interpersonal communication |  | main | ✓ |  |  |  | -4.799 ∗∗∗ | 1.141 | <0.001 | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI |
| T1 | C |  | Text Quality (Human) | full sample |  | reference | ✓ |  | 5.011 |  |  |  |  | Table 2, col Text, row Human-AI |
| T1 | T1 | C | Text Quality (Human) | full sample |  | main | ✓ |  |  |  | 0.327∗∗∗ | 0.024 | <0.001 | Table 2, col Text, row Human-AI |
| T1 | T1 | C | Text Quality (Human) | full sample |  | robustness |  |  |  |  | 0.432∗∗∗ | 0.052 | <0.001 | Table G, col Text, row Human-AI |
| T1 | C |  | Text Quality (Human) | by Task-Oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI |
| T1 | T1 | C | Text Quality (Human) | by Task-Oriented communication |  | main | ✓ |  |  |  | 0.746∗∗∗ | 0.206 | <0.001 | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI |
| T1 | C |  | Text Quality (Human) | by Interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI |
| T1 | T1 | C | Text Quality (Human) | by Interpersonal communication |  | main | ✓ |  |  |  | -0.685∗∗∗ | 0.195 | <0.001 | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI |
| T1 | C |  | Image Quality (Human) | full sample |  | reference | ✓ |  | 4.666 |  |  |  |  | Table 2, col Image, row Human-AI |
| T1 | T1 | C | Image Quality (Human) | full sample |  | main | ✓ |  |  |  | -0.133∗∗∗ | 0.021 | <0.001 | Table 2, col Image, row Human-AI |
| T1 | T1 | C | Image Quality (Human) | full sample |  | robustness |  |  |  |  | -0.165∗∗∗ | 0.044 | <0.001 | Table G, col Image, row Human-AI |
| T1 | C |  | Image Quality (Human) | by Task-Oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI |
| T1 | T1 | C | Image Quality (Human) | by Task-Oriented communication |  | main | ✓ |  |  |  | 0.506∗∗ | 0.173 | <0.01 | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI |
| T1 | C |  | Image Quality (Human) | by Interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI |
| T1 | T1 | C | Image Quality (Human) | by Interpersonal communication |  | main | ✓ |  |  |  | -0.581∗∗∗ | 0.168 | <0.001 | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI |
| T1 | C |  | Click Likelihood (Human) | full sample |  | reference | ✓ |  | 3.698 |  |  |  |  | Table 2, col Click, row Human-AI |
| T1 | T1 | C | Click Likelihood (Human) | full sample |  | main | ✓ |  |  |  | -0.013 | 0.021 |  | Table 2, col Click, row Human-AI |
| T1 | T1 | C | Click Likelihood (Human) | full sample |  | robustness |  |  |  |  | 0.027 | 0.044 |  | Table G, col Click, row Human-AI |
| T1 | C |  | Click Likelihood (Human) | by Task-Oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI |
| T1 | T1 | C | Click Likelihood (Human) | by Task-Oriented communication |  | main | ✓ |  |  |  | 0.584∗∗∗ | 0.166 | <0.001 | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI |
| T1 | C |  | Click Likelihood (Human) | by Interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI |
| T1 | T1 | C | Click Likelihood (Human) | by Interpersonal communication |  | main | ✓ |  |  |  | -0.599∗∗∗ | 0.161 | <0.001 | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI |
| T1 | C |  | Output Diversity | full sample |  | reference | ✓ |  | 0.303 |  |  |  |  | Table 2, col Output Diversity, row Human-AI |
| T1 | T1 | C | Output Diversity | full sample |  | main | ✓ |  |  |  | -0.094 ∗∗∗ | 0.006 | <0.001 | Table 2, col Output Diversity, row Human-AI |
| T1 | C |  | Output Diversity | by Task-Oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI |
| T1 | T1 | C | Output Diversity | by Task-Oriented communication |  | main | ✓ |  |  |  | -0.035 | 0.035 |  | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI |
| T1 | C |  | Output Diversity | by Interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI |
| T1 | T1 | C | Output Diversity | by Interpersonal communication |  | main | ✓ |  |  |  | 0.030 | 0.034 |  | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI |
| T1 | C |  | Cost-per-click (CPC) | full sample |  | reference | ✓ |  | 11.628 |  |  |  |  | Table 3, col CPC ($), row Human-AI |
| T1 | T1 | C | Cost-per-click (CPC) | full sample |  | main | ✓ |  |  |  | 0.122 | 0.213 |  | Table 3, col CPC ($), row Human-AI |
| T1 | C |  | Click-through rate (CTR) | full sample |  | reference | ✓ |  | -0.028 |  |  |  |  | Table 3, col CTR (%), row Human-AI |
| T1 | T1 | C | Click-through rate (CTR) | full sample |  | main | ✓ |  |  |  | -0.000 | 0.004 |  | Table 3, col CTR (%), row Human-AI |
| T1 | C |  | View-through duration (VTD) | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 3, col VTD (log-sec), row Human-AI |
| T1 | T1 | C | View-through duration (VTD) | full sample |  | main | ✓ |  |  |  | 0.002 | 0.038 |  | Table 3, col VTD (log-sec), row Human-AI |
| T1 | T1 | C | View-through duration (VTD) | full sample |  | robustness |  |  |  |  | 0.012 | 0.037 |  | Table I, col VTD (log-sec), row Human-AI |
| T1 | C |  | View-through rate (VTR) | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table I, col VTR, row Human-AI |
| T1 | T1 | C | View-through rate (VTR) | full sample |  | main | ✓ |  |  |  | -0.000 | 0.004 |  | Table I, col VTR, row Human-AI |
| T1 | T1 | C | View-through rate (VTR) | full sample |  | robustness |  |  |  |  | 0.001 | 0.004 |  | Table I, col VTR, row Human-AI |
| T1 | C |  | Message Count | full sample |  | reference | ✓ |  | 20.296 |  |  |  |  | Table 4, col Count, row Human-AI |
| T1 | T1 | C | Message Count | full sample |  | main | ✓ |  |  |  | 12.580 ∗∗∗ | 0.843 | <0.001 | Table 4, col Count, row Human-AI |
| T1 | C |  | Message Count | by Recognition |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Count, row Human-AI×Recognition |
| T1 | T1 | C | Message Count | by Recognition |  | main | ✓ |  |  |  | 11.453 ∗∗∗ | 1.676 | <0.001 | Table 5, col Count, row Human-AI×Recognition |
| T1 | C |  | Task-Oriented Messages | full sample |  | reference | ✓ |  | 0.362 |  |  |  |  | Table 4, col Task-Oriented, row Human-AI |
| T1 | T1 | C | Task-Oriented Messages | full sample |  | main | ✓ |  |  |  | 0.090∗∗∗ | 0.008 | <0.001 | Table 4, col Task-Oriented, row Human-AI |
| T1 | C |  | Task-Oriented Messages | by Recognition |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Task-Oriented, row Human-AI×Recognition |
| T1 | T1 | C | Task-Oriented Messages | by Recognition |  | main | ✓ |  |  |  | 0.061∗∗∗ | 0.018 | <0.001 | Table 5, col Task-Oriented, row Human-AI×Recognition |
| T1 | C |  | Interpersonal Messages | full sample |  | reference | ✓ |  | 0.58 |  |  |  |  | Table 4, col Interpersonal, row Human-AI |
| T1 | T1 | C | Interpersonal Messages | full sample |  | main | ✓ |  |  |  | -0.107∗∗∗ | 0.008 | <0.001 | Table 4, col Interpersonal, row Human-AI |
| T1 | C |  | Interpersonal Messages | by Recognition |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Interpersonal, row Human-AI×Recognition |
| T1 | T1 | C | Interpersonal Messages | by Recognition |  | main | ✓ |  |  |  | -0.059∗∗ | 0.019 | <0.01 | Table 5, col Interpersonal, row Human-AI×Recognition |
| T1 | C |  | Copy Edits | full sample |  | reference | ✓ |  | 1676.458 |  |  |  |  | Table 4, col Copy Edits, row Human-AI |
| T1 | T1 | C | Copy Edits | full sample |  | main | ✓ |  |  |  | -1032.406∗∗∗ | 33.588 | <0.001 | Table 4, col Copy Edits, row Human-AI |
| T1 | C |  | Copy Edits | by Recognition |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Copy Edits, row Human-AI×Recognition |
| T1 | T1 | C | Copy Edits | by Recognition |  | main | ✓ |  |  |  | 150.632∗ | 66.08 | <0.05 | Table 5, col Copy Edits, row Human-AI×Recognition |
| T1 | C |  | Delegation | full sample |  | reference | ✓ |  | 0.478 |  |  |  |  | Table 4, col Delegation, row Human-AI |
| T1 | T1 | C | Delegation | full sample |  | main | ✓ |  |  |  | 0.083∗∗∗ | 0.01 | <0.001 | Table 4, col Delegation, row Human-AI |
| T1 | C |  | Delegation | by Recognition |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Delegation, row Human-AI×Recognition |
| T1 | T1 | C | Delegation | by Recognition |  | main | ✓ |  |  |  | 0.056∗ | 0.023 | <0.05 | Table 5, col Delegation, row Human-AI×Recognition |
| T1 | C |  | Image Edits | full sample |  | reference | ✓ |  | 28.397 |  |  |  |  | Table C, col Image Edits, row Human-AI |
| T1 | T1 | C | Image Edits | full sample |  | main | ✓ |  |  |  | 6.592∗∗∗ | 0.931 | <0.001 | Table C, col Image Edits, row Human-AI |
| T1 | C |  | AI Images Generated | full sample |  | reference | ✓ |  | 6.067 |  |  |  |  | Table C, col AI Images, row Human-AI |
| T1 | T1 | C | AI Images Generated | full sample |  | main | ✓ |  |  |  | 0.328 | 0.219 |  | Table C, col AI Images, row Human-AI |
| T1 | C |  | Content Messages | full sample |  | reference | ✓ |  | 0.179 |  |  |  |  | Table D, col Content, row Human-AI |
| T1 | T1 | C | Content Messages | full sample |  | main | ✓ |  |  |  | 0.048 ∗∗∗ | 0.006 | <0.001 | Table D, col Content, row Human-AI |
| T1 | C |  | Process Messages | full sample |  | reference | ✓ |  | 0.187 |  |  |  |  | Table D, col Process, row Human-AI |
| T1 | T1 | C | Process Messages | full sample |  | main | ✓ |  |  |  | 0.040∗∗∗ | 0.006 | <0.001 | Table D, col Process, row Human-AI |
| T1 | C |  | Emotional Messages | full sample |  | reference | ✓ |  | 0.195 |  |  |  |  | Table D, col Emotional, row Human-AI |
| T1 | T1 | C | Emotional Messages | full sample |  | main | ✓ |  |  |  | -0.044∗∗∗ | 0.005 | <0.001 | Table D, col Emotional, row Human-AI |
| T1 | C |  | Social Messages | full sample |  | reference | ✓ |  | 0.391 |  |  |  |  | Table D, col Social, row Human-AI |
| T1 | T1 | C | Social Messages | full sample |  | main | ✓ |  |  |  | -0.067∗∗∗ | 0.007 | <0.001 | Table D, col Social, row Human-AI |
| T1 | C |  | Feedback Messages | full sample |  | reference | ✓ |  | 0.048 |  |  |  |  | Table D, col Feedback, row Human-AI |
| T1 | T1 | C | Feedback Messages | full sample |  | main | ✓ |  |  |  | 0.022∗∗∗ | 0.003 | <0.001 | Table D, col Feedback, row Human-AI |
| T1 | C |  | Productivity (Team) | full sample |  | reference | ✓ |  | 7.623 |  |  |  |  | Table B, col Team, row Human-AI |
| T1 | T1 | C | Productivity (Team) | full sample |  | main | ✓ |  |  |  | -1.847 ∗∗∗ | 0.315 | <0.001 | Table B, col Team, row Human-AI |
| T1 | C |  | Headline Completion | full sample |  | reference | ✓ |  | 0.808 |  |  |  |  | Table E, col Headline, row Human-AI |
| T1 | T1 | C | Headline Completion | full sample |  | main | ✓ |  |  |  | 0.150 ∗∗∗ | 0.014 | <0.001 | Table E, col Headline, row Human-AI |
| T1 | C |  | Primary Text Completion | full sample |  | reference | ✓ |  | 0.769 |  |  |  |  | Table E, col Primary Text, row Human-AI |
| T1 | T1 | C | Primary Text Completion | full sample |  | main | ✓ |  |  |  | 0.169∗∗∗ | 0.014 | <0.001 | Table E, col Primary Text, row Human-AI |
| T1 | C |  | Description Completion | full sample |  | reference | ✓ |  | 0.719 |  |  |  |  | Table E, col Description, row Human-AI |
| T1 | T1 | C | Description Completion | full sample |  | main | ✓ |  |  |  | 0.161∗∗∗ | 0.015 | <0.001 | Table E, col Description, row Human-AI |
| T1 | C |  | Text Quality (AI) | full sample |  | reference | ✓ |  | 5.463 |  |  |  |  | Table H, col Text, row Human-AI |
| T1 | T1 | C | Text Quality (AI) | full sample |  | main | ✓ |  |  |  | 0.128 ∗∗∗ | 0.015 | <0.001 | Table H, col Text, row Human-AI |
| T1 | T1 | C | Text Quality (AI) | full sample |  | robustness |  |  |  |  | 0.120∗∗∗ | 0.031 | <0.001 | Table H, col Text, row Human-AI |
| T1 | C |  | Image Quality (AI) | full sample |  | reference | ✓ |  | 6.494 |  |  |  |  | Table H, col Image, row Human-AI |
| T1 | T1 | C | Image Quality (AI) | full sample |  | main | ✓ |  |  |  | -0.011 | 0.015 |  | Table H, col Image, row Human-AI |
| T1 | T1 | C | Image Quality (AI) | full sample |  | robustness |  |  |  |  | -0.114 ∗∗∗ | 0.03 | <0.001 | Table H, col Image, row Human-AI |
| T1 | C |  | Click Likelihood (AI) | full sample |  | reference | ✓ |  | 5.281 |  |  |  |  | Table H, col Click, row Human-AI |
| T1 | T1 | C | Click Likelihood (AI) | full sample |  | main | ✓ |  |  |  | 0.071∗∗∗ | 0.013 | <0.001 | Table H, col Click, row Human-AI |
| T1 | T1 | C | Click Likelihood (AI) | full sample |  | robustness |  |  |  |  | 0.040 | 0.027 |  | Table H, col Click, row Human-AI |

### Checks: 38 failing, 144 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 4.601 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 5.011 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 4.666 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 3.698 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 0.303 does not appear in its quote
- **fail** `tasks[0].results[34].stats:mean` number_not_in_quote: mean = 11.628 does not appear in its quote
- **fail** `tasks[0].results[36].stats:mean` number_not_in_quote: mean = -0.028 does not appear in its quote
- **fail** `tasks[0].results[44].stats:mean` number_not_in_quote: mean = 20.296 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 0.362 does not appear in its quote
- **fail** `tasks[0].results[52].stats:mean` number_not_in_quote: mean = 0.58 does not appear in its quote
- **fail** `tasks[0].results[56].stats:mean` number_not_in_quote: mean = 1676.458 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 0.478 does not appear in its quote
- **fail** `tasks[0].results[64].stats:mean` number_not_in_quote: mean = 28.397 does not appear in its quote
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = 6.067 does not appear in its quote
- **fail** `tasks[0].results[68].stats:mean` number_not_in_quote: mean = 0.179 does not appear in its quote
- **fail** `tasks[0].results[70].stats:mean` number_not_in_quote: mean = 0.187 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 0.195 does not appear in its quote
- **fail** `tasks[0].results[74].stats:mean` number_not_in_quote: mean = 0.391 does not appear in its quote
- **fail** `tasks[0].results[76].stats:mean` number_not_in_quote: mean = 0.048 does not appear in its quote
- **fail** `tasks[0].results[78].stats:mean` number_not_in_quote: mean = 7.623 does not appear in its quote
- **fail** `tasks[0].results[80].stats:mean` number_not_in_quote: mean = 0.808 does not appear in its quote
- **fail** `tasks[0].results[82].stats:mean` number_not_in_quote: mean = 0.769 does not appear in its quote
- **fail** `tasks[0].results[84].stats:mean` number_not_in_quote: mean = 0.719 does not appear in its quote
- **fail** `tasks[0].results[86].stats:mean` number_not_in_quote: mean = 5.463 does not appear in its quote
- **fail** `tasks[0].results[89].stats:mean` number_not_in_quote: mean = 6.494 does not appear in its quote
- **fail** `tasks[0].results[92].stats:mean` number_not_in_quote: mean = 5.281 does not appear in its quote
- **fail** `estimates[E4_rob]` source_cell_mismatch: effect 0.432 is not printed in the cited cell “0.327 ∗∗∗” (Table G, row “Human-AI”, column “Text”)
- **fail** `estimates[E7_rob]` source_cell_mismatch: effect -0.165 is not printed in the cited cell “-0.133∗∗∗” (Table G, row “Human-AI”, column “Image”)
- **fail** `estimates[E10_rob]` source_cell_mismatch: effect 0.027 is not printed in the cited cell “-0.013” (Table G, row “Human-AI”, column “Click”)
- **fail** `estimates[E41_rob]` source_cell_mismatch: effect 0.12 is not printed in the cited cell “0.128 ∗∗∗” (Table H, row “Human-AI”, column “Text”)
- **fail** `estimates[E42_rob]` source_cell_mismatch: effect -0.114 is not printed in the cited cell “-0.011” (Table H, row “Human-AI”, column “Image”)
- **fail** `estimates[E43_rob]` source_cell_mismatch: effect 0.04 is not printed in the cited cell “0.071∗∗∗” (Table H, row “Human-AI”, column “Click”)
- **fail** `estimates[E4_rob]` se_differs_from_table: se 0.052 but the table prints “(0.024)”
- **fail** `estimates[E7_rob]` se_differs_from_table: se 0.044 but the table prints “(0.021)”
- **fail** `estimates[E10_rob]` se_differs_from_table: se 0.044 but the table prints “(0.021)”
- **fail** `estimates[E41_rob]` se_differs_from_table: se 0.031 but the table prints “(0.015)”
- **fail** `estimates[E42_rob]` se_differs_from_table: se 0.03 but the table prints “(0.015)”
- **fail** `estimates[E43_rob]` se_differs_from_table: se 0.027 but the table prints “(0.013)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 2041 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 2041 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 2041 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 2041 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 2041 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 2041 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 2041 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 2041 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 2034 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 2030 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 2030 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 1822 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 1962 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 2233 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 2233 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[79].effect:n_obs` number_on_page_not_in_quote: n_obs = 1751 is on the cited page but not in the quote
- **warn** `tasks[0].results[81].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[83].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[85].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[87].effect:n_obs` number_on_page_not_in_quote: n_obs = 11024 is on the cited page but not in the quote
- **warn** `tasks[0].results[88].effect:n_obs` number_on_page_not_in_quote: n_obs = 11024 is on the cited page but not in the quote
- **warn** `tasks[0].results[90].effect:n_obs` number_on_page_not_in_quote: n_obs = 11024 is on the cited page but not in the quote
- **warn** `tasks[0].results[91].effect:n_obs` number_on_page_not_in_quote: n_obs = 11024 is on the cited page but not in the quote
- **warn** `tasks[0].results[93].effect:n_obs` number_on_page_not_in_quote: n_obs = 11024 is on the cited page but not in the quote
- **warn** `tasks[0].results[94].effect:n_obs` number_on_page_not_in_quote: n_obs = 11024 is on the cited page but not in the quote
- **warn** `estimates[E1_main]` number_not_in_source_row: mean_ref = 4.601 is not in the cited row “Human-AI” nor its SE row
- **warn** `estimates[E1_rob]` number_not_in_source_row: mean_ref = 3.85 is not in the cited row “Human-AI” nor its SE row
- **warn** `estimates[E4_main]` number_not_in_source_row: mean_ref = 5.011 is not in the cited row “Human-AI” nor its SE row
- **warn** `estimates[E4_rob]` number_not_in_source_row: mean_ref = 5.045 is not in the cited row “Human-AI” nor its SE row
- **warn** `estimates[E7_main]` number_not_in_source_row: mean_ref = 4.666 is not in the cited row “Human-AI” nor its SE row
- **warn** `estimates[E7_rob]` number_not_in_source_row: mean_ref = 4.413 is not in the cited row “Human-AI” nor its SE row
- **warn** `estimates[E10_main]` number_not_in_source_row: mean_ref = 3.698 is not in the cited row “Human-AI” nor its SE row
- **warn** `estimates[E10_rob]` number_not_in_source_row: mean_ref = 3.539 is not in the cited row “Human-AI” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 28 of 28
- estimands: 43 in both runs, 0 only here, 12 only in r2
- estimates: 15 stable, 37 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 15/16
- design cells over 0 runs and the primary: 31 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate E1_main: run r2 gives mean_ref=None
- `tasks[0].results[2]`: estimate E1_rob: run r2 gives mean_ref=None
- `tasks[0].results[8]`: estimate E4_main: run r2 gives mean_ref=None
- `tasks[0].results[9]`: estimate E4_rob: run r2 gives mean_ref=None
- `tasks[0].results[15]`: estimate E7_main: run r2 gives mean_ref=None
- `tasks[0].results[16]`: estimate E7_rob: run r2 gives mean_ref=None
- `tasks[0].results[22]`: estimate E10_main: run r2 gives mean_ref=None
- `tasks[0].results[23]`: estimate E10_rob: run r2 gives mean_ref=None
- `tasks[0].results[29]`: estimate E13_main: run r2 gives mean_ref=None
- `tasks[0].results[35]`: estimate E16_main: run r2 gives mean_ref=None
- `tasks[0].results[37]`: estimate E17_main: run r2 gives mean_ref=None
- `tasks[0].results[39]`: estimate E18_main: run r2 gives mean_ref=None
- `tasks[0].results[40]`: estimate E18_rob: run r2 gives mean_ref=None
- `tasks[0].results[42]`: estimate E19_main: run r2 gives mean_ref=None, effect_value=0.001
- `tasks[0].results[43]`: estimate E19_rob: run r2 gives mean_ref=None, effect_value=0.0
- `tasks[0].results[45]`: estimate E20_main: run r2 gives mean_ref=None
- `tasks[0].results[49]`: estimate E22_main: run r2 gives mean_ref=None
- `tasks[0].results[53]`: estimate E24_main: run r2 gives mean_ref=None
- `tasks[0].results[57]`: estimate E26_main: run r2 gives mean_ref=None
- `tasks[0].results[61]`: estimate E28_main: run r2 gives mean_ref=None
- `tasks[0].results[65]`: estimate E30_main: run r2 gives mean_ref=None
- `tasks[0].results[67]`: estimate E31_main: run r2 gives mean_ref=None
- `tasks[0].results[69]`: estimate E32_main: run r2 gives mean_ref=None
- `tasks[0].results[71]`: estimate E33_main: run r2 gives mean_ref=None
- `tasks[0].results[73]`: estimate E34_main: run r2 gives mean_ref=None
- `tasks[0].results[75]`: estimate E35_main: run r2 gives mean_ref=None
- `tasks[0].results[77]`: estimate E36_main: run r2 gives mean_ref=None
- `tasks[0].results[79]`: estimate E37_main: run r2 gives mean_ref=None
- `tasks[0].results[81]`: estimate E38_main: run r2 gives mean_ref=None
- `tasks[0].results[83]`: estimate E39_main: run r2 gives mean_ref=None
- `tasks[0].results[85]`: estimate E40_main: run r2 gives mean_ref=None
- `tasks[0].results[87]`: estimate E41_main: run r2 gives mean_ref=None
- `tasks[0].results[88]`: estimate E41_rob: run r2 gives mean_ref=None
- `tasks[0].results[90]`: estimate E42_main: run r2 gives mean_ref=None
- `tasks[0].results[91]`: estimate E42_rob: run r2 gives mean_ref=None
- `tasks[0].results[93]`: estimate E43_main: run r2 gives mean_ref=None
- `tasks[0].results[94]`: estimate E43_rob: run r2 gives mean_ref=None
- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'online_platform_data') (1)
- `tasks[0].arms[0].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
