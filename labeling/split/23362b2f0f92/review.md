# Split extraction, a trial — Collaborating with AI Agents: Field Experiments on Teamwork, Productivity, and Performance (23362b2f0f92)

Four passes run 2026-11-17 02:04 with gemini-3.1-pro-preview, prompt version 6c23d30a34+afbb8492d2; 160,474 input and 113,818 output tokens, about $1.69. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Ad creation task | Participants collaborate with another participant or an AI agent to produce ads in a real-time collaborative workspace. | 2,234 participants | p. 4 ✓ “were recruited through Prolific and randomly assigned to human-human or human-AI teams using the Pairit platform. Teams worked collaboratively to create marketing campaigns for a think tank’s year-end annual report” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-Human | Participants collaborated with another human participant. | 976 participants | 976 | p. 15 ✓ “yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” | p. 14 ✓ “In the human-human condition, participants joined a queue until another participant was available, at which point they were paired with each other.” |
| T1 | T1 |  |  | Human-AI | Participants collaborated with an AI agent with full context of the user interface. | 1258 participants | 1258 | p. 15 ✓ “yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” | p. 14 ✓ “In the human-AI condition, a participant joined a simulated queue... after which they were paired with an AI agent.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Individual productivity | count | up | performance | output_count | productivity_time | worker | system logs | p. 22 ✓ “teams submitted 50% more ads per worker, per unit time than their counterparts in human-human teams” |
| O2 | Team productivity | count | up | performance | output_count | productivity_time | worker | system logs | p. 46 ✓ “At the team level, human-AI teams produced fewer total submissions, which is expected given that these teams have half as many human workers.” |
| O3 | Text quality (Human rating) | 1-7 scale | up | performance | rating | productivity_quality | output | human raters | p. 23 ✓ “we found that human-AI teams produced higher quality ad text but lower quality ad images compared to human-human teams” |
| O4 | Image quality (Human rating) | 1-7 scale | up | performance | rating | productivity_quality | output | human raters | p. 23 ✓ “we found that human-AI teams produced higher quality ad text but lower quality ad images compared to human-human teams” |
| O5 | Click likelihood (Human rating) | 1-7 scale | up | performance | rating | productivity_quality | output | human raters | p. 23 ✓ “The estimated likelihood of clicking on the ad was indistinguishable between the two groups.” |
| O6 | Output diversity | cosine distance | neutral | performance | dispersion | performance_dispersion | output | text embeddings | p. 23 ✓ “human-AI teams produce outputs that are closer to their condition centroid than human-human teams” |
| O7 | Cost-per-click (CPC) | $ | down | performance | other | productivity_quality | recipient | platform analytics | p. 24 ✓ “For CPC, measured in dollars, our analysis reveals no significant effect of collaboration type.” |
| O8 | Click-through rate (CTR) | % | up | performance | pass_rate | productivity_quality | recipient | platform analytics | p. 24 ✓ “For CTR, expressed as a percentage, there was no direct human-AI effect.” |
| O9 | View-through duration (VTD) | log-sec | up | performance | duration | productivity_time | recipient | platform analytics | p. 24 ✓ “Our analysis of VTD followed a similar pattern as observed in the click metrics. While there was no direct human-AI effect” |
| O10 | View-through rate (VTR) | fraction | up | performance | pass_rate | productivity_quality | recipient | platform analytics | p. 25 ✓ “Our analysis of VTR showed no significant effects for collaboration type or quality.” |
| O11 | Message count | count | neutral | behaviour |  | other | worker | system logs | p. 26 ✓ “Participants in human-AI teams sent 62% more messages than those in human-human teams” |
| O12 | Task-oriented communication | fraction | neutral | behaviour |  | other | worker | AI classification | p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages” |
| O13 | Interpersonal communication | fraction | neutral | behaviour |  | other | worker | AI classification | p. 48 ✓ “while human-human teams sent more social and emotional messages” |
| O14 | Copy edits | count | neutral | behaviour |  | other | worker | system logs | p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams” |
| O15 | Delegation | fraction | neutral | behaviour |  | other | worker | system logs | p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams” |
| O16 | Image edits | count | neutral | behaviour |  | other | worker | system logs | p. 46 ✓ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits” |
| O17 | AI images generated | count | neutral | behaviour |  | other | worker | system logs | p. 47 ✗ “but engaged in more image edits and AI image generations, suggesting a shift from direct text manipulation to delegation” |
| O18 | Content messages | fraction | neutral | behaviour |  | other | worker | AI classification | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| O19 | Process messages | fraction | neutral | behaviour |  | other | worker | AI classification | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| O20 | Emotional messages | fraction | neutral | behaviour |  | other | worker | AI classification | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| O21 | Social messages | fraction | neutral | behaviour |  | other | worker | AI classification | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| O22 | Feedback messages | fraction | neutral | behaviour |  | other | worker | AI classification | p. 48 ✓ “Table D: Collaborating with AI increases content-, process-, and feedback-related messages while decreasing social and emotional messages.” |
| O23 | Headline completion | fraction | up | performance | completion_share | productivity_time | worker | system logs | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| O24 | Primary text completion | fraction | up | performance | completion_share | productivity_time | worker | system logs | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| O25 | Description completion | fraction | up | performance | completion_share | productivity_time | worker | system logs | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| O26 | Text quality (AI rating) | 1-7 scale | up | performance | rating | productivity_quality | output | AI raters | p. 49 ✓ “The treatment effects on text and image quality remain robust after controlling for participant characteristics and the number of edits made during the collaboration.” |
| O27 | Image quality (AI rating) | 1-7 scale | up | performance | rating | productivity_quality | output | AI raters | p. 49 ✓ “The treatment effects on text and image quality remain robust after controlling for participant characteristics and the number of edits made during the collaboration.” |
| O28 | Click likelihood (AI rating) | 1-7 scale | up | performance | rating | productivity_quality | output | AI raters | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 2, Table B | In Ad creation task, Human-AI versus Human-Human on Individual productivity, for full sample. | p. 22 ✓ “teams submitted 50% more ads per worker, per unit time than their counterparts in human-human teams” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table B | In Ad creation task, Human-AI versus Human-Human on Team productivity, for full sample. | p. 46 ✓ “At the team level, human-AI teams produced fewer total submissions, which is expected given that these teams have half as many human workers.” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 2, Table G | In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for full sample. | p. 23 ✓ “we found that human-AI teams produced higher quality ad text but lower quality ad images compared to human-human teams” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 2, Table G | In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for full sample. | p. 23 ✓ “we found that human-AI teams produced higher quality ad text but lower quality ad images compared to human-human teams” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 2, Table G | In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for full sample. | p. 23 ✓ “The estimated likelihood of clicking on the ad was indistinguishable between the two groups.” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 2 | In Ad creation task, Human-AI versus Human-Human on Output diversity, for full sample. | p. 23 ✓ “human-AI teams produce outputs that are closer to their condition centroid than human-human teams” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 3 | In Ad creation task, Human-AI versus Human-Human on Cost-per-click (CPC), for full sample. | p. 24 ✓ “For CPC, measured in dollars, our analysis reveals no significant effect of collaboration type.” |
| E8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 3 | In Ad creation task, Human-AI versus Human-Human on Click-through rate (CTR), for full sample. | p. 24 ✓ “For CTR, expressed as a percentage, there was no direct human-AI effect.” |
| E9 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Table 3, Table I | In Ad creation task, Human-AI versus Human-Human on View-through duration (VTD), for full sample. | p. 24 ✓ “Our analysis of VTD followed a similar pattern as observed in the click metrics. While there was no direct human-AI effect” |
| E10 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai | itt | Table I | In Ad creation task, Human-AI versus Human-Human on View-through rate (VTR), for full sample. | p. 25 ✓ “Our analysis of VTR showed no significant effects for collaboration type or quality.” |
| E11 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai | itt | Table 4 | In Ad creation task, Human-AI versus Human-Human on Message count, for full sample. | p. 26 ✓ “Participants in human-AI teams sent 62% more messages than those in human-human teams” |
| E12 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai | itt | Table 4 | In Ad creation task, Human-AI versus Human-Human on Task-oriented communication, for full sample. | p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages” |
| E13 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai | itt | Table 4 | In Ad creation task, Human-AI versus Human-Human on Interpersonal communication, for full sample. | p. 48 ✓ “while human-human teams sent more social and emotional messages” |
| E14 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai | itt | Table 4, Table C | In Ad creation task, Human-AI versus Human-Human on Copy edits, for full sample. | p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams” |
| E15 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai | itt | Table 4 | In Ad creation task, Human-AI versus Human-Human on Delegation, for full sample. | p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams” |
| E16 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai | itt | Table C | In Ad creation task, Human-AI versus Human-Human on Image edits, for full sample. | p. 46 ✓ “Participants in human-AI teams made substantially fewer direct copy edits but engaged in more image edits” |
| E17 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai | itt | Table C | In Ad creation task, Human-AI versus Human-Human on AI images generated, for full sample. | p. 47 ✗ “but engaged in more image edits and AI image generations, suggesting a shift from direct text manipulation to delegation” |
| E18 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai | itt | Table D | In Ad creation task, Human-AI versus Human-Human on Content messages, for full sample. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E19 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai | itt | Table D | In Ad creation task, Human-AI versus Human-Human on Process messages, for full sample. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E20 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai | itt | Table D | In Ad creation task, Human-AI versus Human-Human on Emotional messages, for full sample. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E21 | T1 | T1 vs C | O21 | full sample |  | ai_vs_no_ai | itt | Table D | In Ad creation task, Human-AI versus Human-Human on Social messages, for full sample. | p. 48 ✓ “Human-AI teams sent significantly more content- and process-oriented messages, while human-human teams sent more social and emotional messages.” |
| E22 | T1 | T1 vs C | O22 | full sample |  | ai_vs_no_ai | itt | Table D | In Ad creation task, Human-AI versus Human-Human on Feedback messages, for full sample. | p. 48 ✓ “Table D: Collaborating with AI increases content-, process-, and feedback-related messages while decreasing social and emotional messages.” |
| E23 | T1 | T1 vs C | O23 | full sample |  | ai_vs_no_ai | itt | Table E | In Ad creation task, Human-AI versus Human-Human on Headline completion, for full sample. | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| E24 | T1 | T1 vs C | O24 | full sample |  | ai_vs_no_ai | itt | Table E | In Ad creation task, Human-AI versus Human-Human on Primary text completion, for full sample. | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| E25 | T1 | T1 vs C | O25 | full sample |  | ai_vs_no_ai | itt | Table E | In Ad creation task, Human-AI versus Human-Human on Description completion, for full sample. | p. 48 ✓ “Participants in human-AI teams had consistently higher completion rates for all ad copy elements (headline, primary text, and description)” |
| E26 | T1 | T1 vs C | O26 | full sample |  | ai_vs_no_ai | itt | Table H | In Ad creation task, Human-AI versus Human-Human on Text quality (AI rating), for full sample. | p. 49 ✓ “The treatment effects on text and image quality remain robust after controlling for participant characteristics and the number of edits made during the collaboration.” |
| E27 | T1 | T1 vs C | O27 | full sample |  | ai_vs_no_ai | itt | Table H | In Ad creation task, Human-AI versus Human-Human on Image quality (AI rating), for full sample. | p. 49 ✓ “The treatment effects on text and image quality remain robust after controlling for participant characteristics and the number of edits made during the collaboration.” |
| E28 | T1 | T1 vs C | O28 | full sample |  | ai_vs_no_ai | itt | Table H | In Ad creation task, Human-AI versus Human-Human on Click likelihood (AI rating), for full sample. | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |
| E29 | T1 | T1 vs C | O11 | Recognition |  | interaction | itt | Table 5 | In Ad creation task, Human-AI versus Human-Human on Message count, for Recognition. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior... we found that correct identification predicts communication volume, style, and task execution” |
| E30 | T1 | T1 vs C | O12 | Recognition |  | interaction | itt | Table 5 | In Ad creation task, Human-AI versus Human-Human on Task-oriented communication, for Recognition. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior... we found that correct identification predicts communication volume, style, and task execution” |
| E31 | T1 | T1 vs C | O13 | Recognition |  | interaction | itt | Table 5 | In Ad creation task, Human-AI versus Human-Human on Interpersonal communication, for Recognition. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior... we found that correct identification predicts communication volume, style, and task execution” |
| E32 | T1 | T1 vs C | O14 | Recognition |  | interaction | itt | Table 5 | In Ad creation task, Human-AI versus Human-Human on Copy edits, for Recognition. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior... we found that correct identification predicts communication volume, style, and task execution” |
| E33 | T1 | T1 vs C | O15 | Recognition |  | interaction | itt | Table 5 | In Ad creation task, Human-AI versus Human-Human on Delegation, for Recognition. | p. 28 ✓ “When we tested whether this recognition shaped collaboration behavior... we found that correct identification predicts communication volume, style, and task execution” |
| E34 | T1 | T1 vs C | O1 | Task-Oriented communication |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Individual productivity, for Task-Oriented communication. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E35 | T1 | T1 vs C | O3 | Task-Oriented communication |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for Task-Oriented communication. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E36 | T1 | T1 vs C | O4 | Task-Oriented communication |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for Task-Oriented communication. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E37 | T1 | T1 vs C | O5 | Task-Oriented communication |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for Task-Oriented communication. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E38 | T1 | T1 vs C | O6 | Task-Oriented communication |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Output diversity, for Task-Oriented communication. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E39 | T1 | T1 vs C | O1 | Interpersonal communication |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Individual productivity, for Interpersonal communication. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E40 | T1 | T1 vs C | O3 | Interpersonal communication |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for Interpersonal communication. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E41 | T1 | T1 vs C | O4 | Interpersonal communication |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for Interpersonal communication. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E42 | T1 | T1 vs C | O5 | Interpersonal communication |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for Interpersonal communication. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E43 | T1 | T1 vs C | O6 | Interpersonal communication |  | interaction | itt | Table 6 | In Ad creation task, Human-AI versus Human-Human on Output diversity, for Interpersonal communication. | p. 28 ✓ “Second, communication style and delegation predict productivity, ad quality and output diversity, but these effects vary across human-AI and human-human teams” |
| E44 | T1 | T1 vs C | O3 | Human Copy Edits |  | interaction | itt | Table G | In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for Human Copy Edits. | p. 51 ✓ “Table G: Human ratings of ads with full covariates.” |
| E45 | T1 | T1 vs C | O4 | Human Copy Edits |  | interaction | itt | Table G | In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for Human Copy Edits. | p. 51 ✓ “Table G: Human ratings of ads with full covariates.” |
| E46 | T1 | T1 vs C | O5 | Human Copy Edits |  | interaction | itt | Table G | In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for Human Copy Edits. | p. 51 ✓ “Table G: Human ratings of ads with full covariates.” |
| E47 | T1 | T1 vs C | O3 | Human Image Edits |  | interaction | itt | Table G | In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for Human Image Edits. | p. 51 ✓ “Table G: Human ratings of ads with full covariates.” |
| E48 | T1 | T1 vs C | O4 | Human Image Edits |  | interaction | itt | Table G | In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for Human Image Edits. | p. 51 ✓ “Table G: Human ratings of ads with full covariates.” |
| E49 | T1 | T1 vs C | O5 | Human Image Edits |  | interaction | itt | Table G | In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for Human Image Edits. | p. 51 ✓ “Table G: Human ratings of ads with full covariates.” |
| E50 | T1 | T1 vs C | O26 | Human Copy Edits |  | interaction | itt | Table H | In Ad creation task, Human-AI versus Human-Human on Text quality (AI rating), for Human Copy Edits. | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |
| E51 | T1 | T1 vs C | O27 | Human Copy Edits |  | interaction | itt | Table H | In Ad creation task, Human-AI versus Human-Human on Image quality (AI rating), for Human Copy Edits. | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |
| E52 | T1 | T1 vs C | O28 | Human Copy Edits |  | interaction | itt | Table H | In Ad creation task, Human-AI versus Human-Human on Click likelihood (AI rating), for Human Copy Edits. | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |
| E53 | T1 | T1 vs C | O26 | Human Image Edits |  | interaction | itt | Table H | In Ad creation task, Human-AI versus Human-Human on Text quality (AI rating), for Human Image Edits. | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |
| E54 | T1 | T1 vs C | O27 | Human Image Edits |  | interaction | itt | Table H | In Ad creation task, Human-AI versus Human-Human on Image quality (AI rating), for Human Image Edits. | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |
| E55 | T1 | T1 vs C | O28 | Human Image Edits |  | interaction | itt | Table H | In Ad creation task, Human-AI versus Human-Human on Click likelihood (AI rating), for Human Image Edits. | p. 52 ✓ “Table H: AI ratings of ads with full covariates.” |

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

|  | Productivity | Text | Image | Click | Output Diversity |
|---|---|---|---|---|---|
| Intercept | 4.601∗∗∗ | 5.011∗∗∗ | 4.666∗∗∗ | 3.698∗∗∗ | 0.303∗∗∗ |
| Intercept (SE) | (0.346) | (0.038) | (0.034) | (0.035) | (0.010) |
| Human-AI | 1.954∗∗∗ | 0.327∗∗∗ | -0.133∗∗∗ | -0.013 | -0.094∗∗∗ |
| Human-AI (SE) | (0.197) | (0.024) | (0.021) | (0.021) | (0.006) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2234 | 45803 | 45803 | 45803 | 2034 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Productivity is the number of submissions by participants. Text, Image, Click are human ratings (7-point scale) with standard errors clustered at the ad level. Output Diversity is cosine distance to treatment centroid (higher is more diverse). Robust standard errors account for heteroskedasticity. Full ratings model with covariates appears in Table G.

### Table 3 (p. 25) — In the field experiment, higher image quality reduces cost-per-click while higher text quality increases click-through rate and view-through duration.

Cells found on the page: 33/33 (table_cells).

|  | CPC ($) | CTR (%) | VTD (log-sec) |
|---|---|---|---|
| Intercept | 11.628∗∗∗ | -0.028∗ | 0.000 |
| Intercept (SE) | (0.705) | (0.013) | (0.121) |
| Human-AI | 0.122 | -0.000 | 0.002 |
| Human-AI (SE) | (0.213) | (0.004) | (0.038) |
| Image | -0.290∗ | 0.002 | -0.002 |
| Image (SE) | (0.132) | (0.003) | (0.023) |
| Text | -0.149 | 0.007∗∗∗ | 0.037† |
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
| Intercept | 20.296∗∗∗ | 0.362∗∗∗ | 0.580∗∗∗ | 1676.458∗∗∗ | 0.478∗∗∗ |
| Intercept (SE) | (1.450) | (0.014) | (0.015) | (57.646) | (0.018) |
| Human-AI | 12.580∗∗∗ | 0.090∗∗∗ | -0.107∗∗∗ | -1032.406∗∗∗ | 0.083∗∗∗ |
| Human-AI (SE) | (0.843) | (0.008) | (0.008) | (33.588) | (0.010) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2234 | 2234 | 2234 | 2234 | 2233 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Count is the number of messages sent by a participant. Task-oriented is the fraction of messages labeled as content or process. Interpersonal is the fraction of messages labeled as emotional or social. Copy edits are counts of text changes (i.e., text input events). Delegation is fraction of text work performed by partner. Robust standard errors account for heteroskedasticity.

### Table 5 (p. 29) — Recognition of AI partner moderates communication and task execution.

Cells found on the page: 45/45 (table_cells).

|  | Count | Task-Oriented | Interpersonal | Copy Edits | Delegation |
|---|---|---|---|---|---|
| Intercept | 17.069∗∗∗ | 0.371∗∗∗ | 0.584∗∗∗ | 1632.538∗∗∗ | 0.483∗∗∗ |
| Intercept (SE) | (1.552) | (0.017) | (0.017) | (69.997) | (0.020) |
| Human-AI×Recognition | 11.453∗∗∗ | 0.061∗∗∗ | -0.059∗∗ | 150.632∗ | 0.056∗ |
| Human-AI×Recognition (SE) | (1.676) | (0.018) | (0.019) | (66.080) | (0.023) |
| Human-AI | 3.280∗ | 0.044∗∗ | -0.066∗∗∗ | -1155.053∗∗∗ | 0.043∗ |
| Human-AI (SE) | (1.317) | (0.016) | (0.016) | (48.054) | (0.020) |
| Recognition | 3.904∗∗∗ | -0.011 | 0.007 | 53.490 | -0.012 |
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
| Task-Oriented | -4.187∗∗∗ | -0.416∗ | -0.267∗ | -0.286∗ | 0.011 |
| Task-Oriented (SE) | (0.847) | (0.166) | (0.126) | (0.124) | (0.027) |
| Task-Oriented×H-AI | 4.693∗∗∗ | 0.746∗∗∗ | 0.506∗∗ | 0.584∗∗∗ | -0.035 |
| Task-Oriented×H-AI (SE) | (1.242) | (0.206) | (0.173) | (0.166) | (0.035) |
| Interpersonal | 4.247∗∗∗ | 0.269 | 0.211 | 0.194 | 0.014 |
| Interpersonal (SE) | (0.754) | (0.156) | (0.118) | (0.119) | (0.026) |
| Interpersonal×H-AI | -4.799∗∗∗ | -0.685∗∗∗ | -0.581∗∗∗ | -0.599∗∗∗ | 0.030 |
| Interpersonal×H-AI (SE) | (1.141) | (0.195) | (0.168) | (0.161) | (0.034) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2041 | 2041 | 2041 | 2041 | 2030 |

**Panel Panel B: Task Execution**

**Panel B: Task Execution**
|  | Productivity | Text | Image | Click | Output Diversity |
|---|---|---|---|---|---|
| Delegation | -1.382∗ | 0.302∗∗∗ | 0.132 | 0.178∗∗ | -0.083∗∗∗ |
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
| Intercept | 7.623∗∗∗ | 3.850∗∗∗ | 4.601∗∗∗ |
| Intercept (SE) | (0.277) | (0.129) | (0.346) |
| Human-AI | -1.847∗∗∗ | 1.925∗∗∗ | 1.954∗∗∗ |
| Human-AI (SE) | (0.315) | (0.197) | (0.197) |
| Demographics | No | No | Yes |
| Observations | 1751 | 2234 | 2234 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Robust standard errors account for heteroskedasticity.

### Table C (p. 47) — Collaborating with AI reduces copy edits but increases image edits and AI image generations at the individual level.

Cells found on the page: 15/15 (table_cells).

|  | Copy Edits | Image Edits | AI Images |
|---|---|---|---|
| Intercept | 1676.458∗∗∗ | 28.397∗∗∗ | 6.067∗∗∗ |
| Intercept (SE) | (57.646) | (1.559) | (0.390) |
| Human-AI | -1032.406∗∗∗ | 6.592∗∗∗ | 0.328 |
| Human-AI (SE) | (33.588) | (0.931) | (0.219) |
| Demographics | Yes | Yes | Yes |
| Observations | 2234 | 2234 | 2234 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Robust standard errors account for heteroskedasticity.

### Table D (p. 48) — Collaborating with AI increases content-, process-, and feedback-related messages while decreasing social and emotional messages.

Cells found on the page: 25/25 (table_cells).

|  | Content | Process | Emotional | Social | Feedback |
|---|---|---|---|---|---|
| Intercept | 0.179∗∗∗ | 0.187∗∗∗ | 0.195∗∗∗ | 0.391∗∗∗ | 0.048∗∗∗ |
| Intercept (SE) | (0.012) | (0.010) | (0.010) | (0.013) | (0.005) |
| Human-AI | 0.048∗∗∗ | 0.040∗∗∗ | -0.044∗∗∗ | -0.067∗∗∗ | 0.022∗∗∗ |
| Human-AI (SE) | (0.006) | (0.006) | (0.005) | (0.007) | (0.003) |
| Demographics | Yes | Yes | Yes | Yes | Yes |
| Observations | 2228 | 2228 | 2228 | 2228 | 2228 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Robust standard errors account for heteroskedasticity.

### Table E (p. 49) — Individuals in Human-AI teams submit ads with more copy completed.

Cells found on the page: 15/15 (table_cells).

|  | Headline | Primary Text | Description |
|---|---|---|---|
| Intercept | 0.808∗∗∗ | 0.769∗∗∗ | 0.719∗∗∗ |
| Intercept (SE) | (0.025) | (0.026) | (0.027) |
| Human-AI | 0.150∗∗∗ | 0.169∗∗∗ | 0.161∗∗∗ |
| Human-AI (SE) | (0.014) | (0.014) | (0.015) |
| Demographics | Yes | Yes | Yes |
| Observations | 2234 | 2234 | 2234 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Robust standard errors account for heteroskedasticity.

### Table G (p. 51) — Human ratings of ads with full covariates.

Cells found on the page: 60/60 (table_cells).

|  | Text | Image | Click | Text | Image | Click |
|---|---|---|---|---|---|---|
| Intercept | 5.011∗∗∗ | 5.045∗∗∗ | 4.666∗∗∗ | 4.413∗∗∗ | 3.698∗∗∗ | 3.539∗∗∗ |
| Intercept (SE) | (0.038) | (0.048) | (0.034) | (0.045) | (0.035) | (0.044) |
| Human-AI | 0.327∗∗∗ | 0.432∗∗∗ | -0.133∗∗∗ | -0.165∗∗∗ | -0.013 | 0.027 |
| Human-AI (SE) | (0.024) | (0.052) | (0.021) | (0.044) | (0.021) | (0.044) |
| # Submissions | -0.028∗∗∗ | -0.012∗∗∗ | -0.018∗∗∗ |  |  |  |
| # Submissions (SE) | (0.002) | (0.001) | (0.001) |  |  |  |
| # AI Images Generated | 0.008∗∗∗ | 0.029∗∗∗ | 0.023∗∗∗ |  |  |  |
| # AI Images Generated (SE) | (0.002) | (0.002) | (0.002) |  |  |  |
| # Human Messages | 0.004∗∗∗ | 0.002∗∗∗ | 0.002∗∗∗ |  |  |  |
| # Human Messages (SE) | (0.000) | (0.000) | (0.000) |  |  |  |
| # Human Copy Edits | 0.140∗∗∗ | 0.042∗∗ | 0.080∗∗∗ |  |  |  |
| # Human Copy Edits (SE) | (0.017) | (0.014) | (0.015) |  |  |  |
| # Human Copy Edits×(H-AI) | -0.032 | -0.001 | -0.019 |  |  |  |
| # Human Copy Edits×(H-AI) (SE) | (0.027) | (0.027) | (0.026) |  |  |  |
| # Human Image Edits | -2.165∗ | -1.054 | -0.664 |  |  |  |
| # Human Image Edits (SE) | (0.893) | (0.704) | (0.722) |  |  |  |
| # Human Image Edits×(H-AI) | 2.255∗ | 2.072∗ | 1.832∗ |  |  |  |
| # Human Image Edits×(H-AI) (SE) | (1.004) | (0.822) | (0.827) |  |  |  |
| Demographics | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 45803 | 45803 | 45803 | 45803 | 45803 | 45803 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Standard errors are clustered at the ad level. Copy and image edits are per thousand.

### Table H (p. 52) — AI ratings of ads with full covariates.

Cells found on the page: 60/60 (table_cells).

|  | Text | Image | Click | Text | Image | Click |
|---|---|---|---|---|---|---|
| Intercept | 5.463∗∗∗ | 5.396∗∗∗ | 6.494∗∗∗ | 6.369∗∗∗ | 5.281∗∗∗ | 5.253∗∗∗ |
| Intercept (SE) | (0.026) | (0.038) | (0.026) | (0.034) | (0.022) | (0.032) |
| Human-AI | 0.128∗∗∗ | 0.120∗∗∗ | -0.011 | -0.114∗∗∗ | 0.071∗∗∗ | 0.040 |
| Human-AI (SE) | (0.015) | (0.031) | (0.015) | (0.030) | (0.013) | (0.027) |
| # Submissions | -0.013∗∗∗ | -0.010∗∗∗ | -0.008∗∗∗ |  |  |  |
| # Submissions (SE) | (0.001) | (0.001) | (0.001) |  |  |  |
| # AI Images Generated | 0.024∗∗∗ | 0.029∗∗∗ | 0.020∗∗∗ |  |  |  |
| # AI Images Generated (SE) | (0.001) | (0.001) | (0.001) |  |  |  |
| # Human Messages | 0.003∗∗∗ | 0.002∗∗∗ | 0.001∗∗∗ |  |  |  |
| # Human Messages (SE) | (0.000) | (0.000) | (0.000) |  |  |  |
| # Human Copy Edits | -0.004 | -0.005 | -0.025∗ |  |  |  |
| # Human Copy Edits (SE) | (0.011) | (0.010) | (0.010) |  |  |  |
| # Human Copy Edits×(H-AI) | -0.038∗ | 0.004 | -0.061∗∗∗ |  |  |  |
| # Human Copy Edits×(H-AI) (SE) | (0.018) | (0.018) | (0.016) |  |  |  |
| # Human Image Edits | -1.460∗∗ | -1.909∗∗∗ | -1.259∗∗ |  |  |  |
| # Human Image Edits (SE) | (0.527) | (0.446) | (0.425) |  |  |  |
| # Human Image Edits×(H-AI) | 0.342 | 2.381∗∗∗ | 0.999∗ |  |  |  |
| # Human Image Edits×(H-AI) (SE) | (0.581) | (0.507) | (0.477) |  |  |  |
| Demographics | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 11024 | 11024 | 11024 | 11024 | 11024 | 11024 |

*Notes:* Notes: ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Standard errors are clustered at the ad level. Copy and image edits are per thousand.

### Table I (p. 53) — Effects on view-through rate (VTR) and view-through duration (VTD) from the field study.

Cells found on the page: 60/60 (table_cells).

|  | VTR | VTR | VTR | VTD (log-sec) | VTD (log-sec) | VTD (log-sec) |
|---|---|---|---|---|---|---|
| Intercept | 0.000 | -0.000 | -0.000 | 0.518∗∗∗ | 0.000 | 0.000 |
| Intercept (SE) | (0.006) | (0.012) | (0.012) | (0.053) | (0.119) | (0.121) |
| Human-AI | 0.001 | -0.000 | 0.012 | 0.002 |  |  |
| Human-AI (SE) | (0.004) | (0.004) | (0.037) | (0.038) |  |  |
| Click | -0.000 | -0.000 | -0.008 | -0.008 |  |  |
| Click (SE) | (0.003) | (0.003) | (0.027) | (0.027) |  |  |
| Image | -0.003 | -0.003 | -0.002 | -0.002 |  |  |
| Image (SE) | (0.002) | (0.002) | (0.023) | (0.023) |  |  |
| Text | 0.002 | 0.002 | 0.037† | 0.037† |  |  |
| Text (SE) | (0.002) | (0.002) | (0.019) | (0.019) |  |  |
| Spend | 0.001∗∗∗ | 0.001∗∗∗ | 0.001∗∗∗ | -0.001 | 0.004∗ | 0.004∗ |
| Spend (SE) | (0.000) | (0.000) | (0.000) | (0.002) | (0.002) | (0.002) |
| Campaign RE | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 4997 | 4997 | 4997 | 4997 | 4997 | 4997 |

*Notes:* Notes: †p<0.1, ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001. Campaign RE represents campaign random effects.

### Figure 1 (p. 13) — The Pairit platform. On the left is the task panel, and on the right is the chat panel. In the human-human condition, chat messages and edits on the task panel (including text edits, image selections, and AI image generations) are synchronized in real-time. In the human-AI condition, the participant chats with an AI agent with full context of the user interface (UI; see Section 3.2), and the AI can edit text, select images, and generate AI images.

Shows a screenshot of the experimental UI interface with no numbers estimating an effect.

### Figure 2 (p. 14) — Overview of methods. (A) Participants are randomized into collaborating with another participant or an AI agent. (B) Participants collaborate with another participant or an AI agent to produce ads in a real-time collaborative workspace.

Shows experimental flowcharts with no numbers estimating an effect.

### Figure F (p. 50) — The user interface for the ad quality survey.

Shows a screenshot of the survey UI with no numbers estimating an effect.

### Numbers stated in the text

- p. 2 ✓ “For example, large language models (LLMs) decreased the average time taken for mid-level professional writing tasks by 40% and increased output quality by 18% (Noy and Zhang, 2023).” — Prior work effect on writing task time and quality
- p. 2 ✓ “For job seekers, AI assistance with resumes increased job hiring by an average of 8% (Wiles et al., 2023), and for customer support workers, AI assistance increased productivity by an average of 14% (Brynjolfsson et al., 2023).” — Prior work effect on hiring and support productivity
- p. 2 ✓ “In a study reviewing over 106 papers, Vaccaro et al. (2024) showed that human-AI groups outperformed humans alone in 85% of the studies.” — Prior work summary on human-AI outperformance
- p. 4 ✓ “A total of 2,234 participants, representative of the U.S. population, were recruited through Prolific and randomly assigned to human-human or human-AI teams using the Pairit platform.” — Sample size of experimental participants
- p. 4 ✓ “This process was fully recorded, resulting in a dataset including 11,024 ads, 182,607 messages, 1,889,559 text edits, 62,119 image edits, and 10,074 AI-generated images, offering an unprecedented level of detail with which to understand work processes, communication, productivity and output quality.” — Counts of recorded activities in the dataset
- p. 4 ✓ “We then ran the ads in a real online display ad ecosystem, generating over 4.9 million impressions on X, and evaluated click-through rate, cost-per-click, view-through rate, and view-through duration metrics on the annual report using the platform’s ads API and DocSend’s view metrics, which allow us to record how much of the report consumers read, page by page, after clicking through on the ads.” — Field experiment ad impressions generated
- p. 4 ✓ “We found evidence of all three effects in our agentic setting: human-AI teams produced 50% more ads per worker, higher-quality text, and more homogeneous outputs, while human-human teams produced higher-quality images.” — Productivity effect in human-AI teams
- p. 5 ✓ “In mining the rich collaboration data produced by Pairit, we found individuals in human-AI teams sent 62% more messages than those in human-human teams.” — Effect on message quantity for human-AI teams
- p. 5 ✓ “Furthermore, human-AI teams sent 25% more content- and process-oriented messages, especially messages containing suggestions, instructions, prioritization, and planning.” — Effect on task-oriented messages in human-AI teams
- p. 5 ✓ “Conversely, human-human teams sent 18% more social and emotional messages, including messages that expressed rapport building, self-assessment, and concern.” — Effect on interpersonal messages in human-human teams
- p. 5 ✓ “We also tracked work process changes: human-AI teams made 62% fewer direct edits to the copy and delegated 17% more work to their AI partners.” — Effect on manual edits and delegation in human-AI teams
- p. 11 ✓ “The platform includes a carousel of seven pre-selected stock images provided by the think tank that the participants and the AI agent can choose from, and the participants (as well as the AI) can also access the Dall-E 3 application programming interface (API) to generate new images.” — Number of stock images in task arm
- p. 12 ✓ “The agent is prompted every 10 seconds whether to engage in action.” — AI arm prompting frequency
- p. 14 ✓ “In the human-AI condition, a participant joined a simulated queue, in which they waited for a random amount of time between 1 and 5 seconds, after which they were paired with an AI agent.” — AI condition matching wait time
- p. 14 ✓ “After participants were paired with each other, they answered a 10-item survey, on a 7-point Likert scale, to measure their Big Five personality traits (Rammstedt and John, 2007).” — Pre-task survey dimensions
- p. 14 ✓ “The participants had 40 minutes to submit as many ads as they could produce.” — Duration of the ad production task
- p. 15 ✓ “85% of participants completed the post-task survey.” — Post-task survey completion rate
- p. 15 ✓ “We pre-registered a sample of 2,500 participants from Prolific (www.prolific.com) based in the US, with representative stratification across gender and ethnicity.” — Pre-registered target sample size
- p. 15 ✓ “In total, 2,310 participants completed the task.” — Number of participants completing the task
- p. 15 ✓ “Of the 2,500 participants who entered, 23 did not enter the matching queue (see Section 3.3 for details) and were removed from the study.” — Participants removed before matching
- p. 15 ✓ “A further 167 participants quit the study or were timed out before they were matched to a partner.” — Participants quitting before matching
- p. 15 ✓ “In 83 human-human sessions (14% of HH teams), the matched partner did not complete the task due to dropout or timeout.” — Excluded human-human sessions due to dropout
- p. 15 ✓ “Because these sessions do not represent collaborative work and submissions required confirmation by both participants, we exclude them from all analyses, yielding a final sample of 2,234 participants (1,258 human-AI, 976 human-human).” — Final analyzed sample sizes for both arms
- p. 15 ✓ “The overall attrition rate was 8.9%.” — Overall participant attrition rate
- p. 15 ✓ “The study was conducted from October 15 to 18, 2024, and took a median of 46.32 minutes to complete.” — Median duration of the study completion
- p. 15 ✓ “The participants were paid $9.” — Participant compensation
- p. 16 ✓ “In total, the dataset includes 2,234 participants, 1,751 teams, 11,024 display ad submissions, 182,607 messages, 62,119 edits on images, 1,889,559 edits on ad copy, and 10,074 AI-generated images.” — Dataset artifact totals
- p. 16 ✓ “To incentivize participants to create high-quality ads, we informed them that they were eligible for additional $100 prizes based on the quantity and quality of the ads they submitted, as well as the performance of the ads in the marketing field experiment.” — Incentive prize amount
- p. 16 ✓ “Ultimately, two participants were awarded $100 each.” — Number of participants receiving prize
- p. 17 ✓ “To obtain human ratings of ad quality, we recruited a separate sample of 1,995 participants from Prolific based in the US, with representative stratification across gender, age, and ethnicity.” — Sample size for ad quality human evaluation
- p. 17 ✓ “A total of 1,200 individuals entered the survey.” — Individuals entering the ad evaluation survey
- p. 17 ✓ “Of these participants, 5 dropped out before submitting their surveys, resulting in a dropout rate of 0.42%.” — Dropout count and rate for ad evaluation
- p. 17 ✓ “This evaluation was conducted from November 7 to 9, 2024, and took a median of 16.47 minutes to complete.” — Median completion time of ad evaluation survey
- p. 17 ✓ “To obtain ratings for all ads while avoiding survey fatigue, we created a random sample, with random order, of 40 ads per participant.” — Number of ads rated per evaluator
- p. 17 ✓ “To ensure that each ad received at least 3 ratings, we produced a set of 1,300 samples.” — Minimum ratings per ad and samples created
- p. 18 ✓ “We obtained a sample of 2,000 ads from a total of 11,138 ads, sampling between one and two ads from each of the 1,751 teams.” — Sampling pool of ads for field experiment
- p. 18 ✓ “We first divided the ads into those created by human-human teams and human-AI teams and then further divided the ads into 10 strata according to the human predictions of the likelihood of user clicks, from low to high predicted click probability (see Section 3.8).” — Stratification parameter for field test ads
- p. 19 ✓ “removed 8 ads that potentially violated moderation policies (due to the inclusion ofe.g.violence, sexual, or drug content” — Ads removed for policy violations
- p. 19 ✓ “Consistent with other analyses, field analyses exclude 37 ads from human-human sessions where one partner did not complete the collaboration.” — Ads excluded due to incomplete human sessions
- p. 19 ✓ “To prevent overlapping audience targeting, we assigned five unique ads to each of 400 campaigns, structuring them as 5-ad split tests within individual campaigns (noting the platform’s limit of five split tests per campaign).” — Campaign allocation count and group sizes
- p. 19 ✓ “To further ensure no overlap across campaigns, we allocated a random set of 133 ZIP codes to each campaign, selecting ZIP codes with populations between 10,000 and 100,000.” — ZIP code allocation per campaign
- p. 19 ✓ “We tested the robustness of this allocation across ZIP codes by conducting one-way ANOVA on population and income, yielding non-significant results: F(399, 53199) = 0.954, p=0.734 for population, and F(399, 53199) = 0.973, p=0.636 for income.” — ANOVA stat showing randomization robustness
- p. 19 ✓ “Due to platform limits in running separate ad campaigns, we ran 50 ad campaigns for two days at a time.” — Batch size and duration of field campaigns
- p. 21 ✓ “We defined delegation as one minus the participant’s character contribution divided by the session’s total character contribution, which, on average for human-human teams, is mechanically 50%.” — Baseline contribution logic for human-human teams
- p. 21 ✓ “For human-AI teams, we detect AI-generated content by identifying large text jumps (simultaneous edits of more than 10 characters), which is how the AI produced the content compared to the human editing incrementally.” — Threshold for detecting AI-generated text content
- p. 21 ✓ “This analysis is restricted to users who submitted at least one ad with text content (N=2,034 of 2,234 participants).” — Restricted sample size for diversity analysis
- p. 22 ✓ “teams submitted 50% more ads per worker, per unit time than their counterparts in human-human teams, with results consistent when demographic controls are added (Table 2” — Productivity increase for human-AI participants
- p. 23 ✓ “Using cosine distance to treatment centroids as a measure of output diversity (Table 2), human-AI teams produce outputs that are closer to their condition centroid than human-human teams (β=−0.094, p<0.001), indicating a homogenization of teams outputs (Chen and Chan, 2024; Padmakumar and He, 2024).” — Diversity collapse effect in human-AI teams
- p. 24 ✓ “Our ad campaigns generated 4,932,373 impressions and 7,546 clicks over 20 days.” — Totals for field experiment impressions and clicks
- p. 24 ✓ “Ads with stronger image quality significantly reduced CPC by $0.29 or 2.5%.” — Effect of image quality on CPC
- p. 24 ✓ “Text quality increased CTR by a small but statistically significant 0.007%.” — Effect of text quality on CTR
- p. 24 ✓ “While there was no direct human-AI effect, text quality was associated with longer viewing duration (p = 0.051).” — Effect of text quality on viewing duration
- p. 25 ✓ “one point higher text quality ratings were associated with approximately 4% longer view-through duration” — Duration impact per text quality point
- p. 26 ✓ “Participants in human-AI teams sent 62% more messages than those in human-human teams, with consistent results when demographic covariates were included (Table 4).” — Increase in messaging for human-AI teams
- p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages, while human-human teams sent 18% more interpersonal messages (Table 4).” — Effects on message categories by team type
- p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” — Reduction in direct edits for human-AI teams
- p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams (β=0.084, p<0.001), a 17% increase.” — Delegation increase in human-AI teams
- p. 28 ✓ “First, participants in the human-AI treatment group were highly accurate in identifying their partner as AI (94.5%), while human-human group participants were relatively less accurate (57.6%).” — Rates of accurate partner recognition
- p. 28 ✓ “Participants who correctly identified their partner as an AI agent sent more messages (β3 =11.453, p<0.001), with a higher proportion of task-oriented messages (β3 =0.061, p<0.001) and a lower proportion of interpersonal messages (β3 =−0.059, p<0.01).” — Communication changes driven by AI partner recognition
- p. 28 ✓ “They also delegated more (β3 =0.056, p<0.05) and, despite making far fewer direct copy edits overall in human-AI teams (β1 =−1155, p<0.001), made slightly more edits than participants who did not correctly identify their partner (β3 =150.6, p<0.05), suggesting that recognition may prompt greater oversight of AI-generated content.” — Action changes driven by AI partner recognition
- p. 28 ✓ “In human-human teams, task-oriented communication is negatively associated with productivity (β=−4.19, p<0.001), text quality (β=−0.416, p<0.05), and image quality (β=−0.267, p<0.05).” — Effects of task-oriented communication in human teams
- p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity (β=4.69, p<0.001) and ad quality when working with AI (β=0.746, p<0.001 for text; β=0.506, p<0.01 for image; β=0.584, p<0.001 for click).” — Effects of task-oriented communication in AI teams
- p. 28 ✓ “In contrast, while interpersonal communication is positively associated with productivity in human-human teams (β=4.25, p<0.001), it is negatively associated with productivity (β=−4.80, p<0.001) and ad quality in human-AI teams (β=−0.685, p<0.001 for text; β=−0.581, p<0.001 for image; β=−0.599, p<0.001 for click).” — Effects of interpersonal communication by team type
- p. 28 ✗ “In human-AI teams, delegation improves text ratings (β=0.302, p<0.001) and click ratings (β=0.178, p<0.01) but has no effect on image ratings (β=0.132, n.s.; Table 6, Panel B), consistent with the jagged frontier of AI capabilities (Dell’Acqua et al., 2023).” — Effects of delegation on quality in AI teams
- p. 29 ✓ “Delegation also reduces output diversity (β=−0.083, p<0.001), explaining the diversity collapse observed in human-AI teams.” — Effect of delegation on output diversity
- p. 29 ✓ “Notably, delegation is associated with lower productivity (β=−1.38, p<0.05), perhaps because excessive delegators are less engaged overall.” — Effect of delegation on productivity
- p. 32 ✓ “The asymmetry in recognition accuracy (94.5% in human-AI teams versus 57.6% in human-human teams) suggests that AI communication patterns are distinctive and detectable, which may itself shape how humans calibrate their collaborative strategies.” — Recap of partner recognition differences
- p. 34 ✓ “Although human-AI teams produce fewer total submissions than human-human teams, the 50% increase in individual productivity suggests that AI can serve as a partial substitute for additional personnel in certain contexts.” — Recap of individual productivity increase
- p. 38 ✓ “First, human-AI teams achieved 50% higher productivity per worker, suggesting that AI agents can substitute for human collaborators.” — Conclusion recap on productivity effect
- p. 39 ✓ “25% more task-oriented messages and 18% fewer interpersonal messages),delegation(participants delegated 17% more work to AI and made 62% fewer direct edits), andrecognition(participants who correctly identified their AI partner were more task-oriented and delegated more” — Conclusion recap on collaboration mechanisms

## c. The estimates mapped to the estimands

### E1 — In Ad creation task, Human-AI versus Human-Human on Individual productivity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 2, col Productivity, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2234 | 1.954*** | 1.954 | regression_coefficient | count | 0.197 |  |  | *** |  |  | p. 22 ✓ “Human-AI \| 1.954*** \| (0.197)” | p. 22 ✓ “teams submitted 50% more ads per worker, per unit time than their counterparts in human-human teams, with results consistent when demographic controls are added (Table 2” |
| E1_2 | robustness | Table B, col Individual (first), row Human-AI | Regression without demographic controls |  |  |  |  |  |  | 2234 | 1.925*** | 1.925 | regression_coefficient | count | 0.197 |  |  | *** |  |  | p. 47 ✓ “Human-AI \| 1.925***” |  |
| E1_3 | robustness | Table B, col Individual (second), row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2234 | 1.954*** | 1.954 | regression_coefficient | count | 0.197 |  |  | *** |  |  | p. 47 ✓ “Human-AI \| 1.954***” |  |

*Why E1_1 is the main estimate:* Main table result referenced in the text to report the individual productivity effect.

### E2 — In Ad creation task, Human-AI versus Human-Human on Team productivity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table B, col Team, row Human-AI | Team-level regression without demographic controls |  |  |  |  |  |  | 1751 | -1.847*** | -1.847 | regression_coefficient | count | 0.315 |  |  | *** |  |  | p. 47 ✓ “Human-AI \| -1.847***” | p. 34 ✓ “Although human-AI teams produce fewer total submissions than human-human teams, the 50% increase in individual productivity suggests” |

*Why E2_1 is the main estimate:* Only estimate of team productivity provided in the exhibits.

### E3 — In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 2, col Text, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 45803 | 0.327*** | 0.327 | regression_coefficient | 1-7 scale | 0.024 |  |  | *** |  | ad level | p. 22 ✓ “Human-AI \| 0.327***” |  |
| E3_2 | robustness | Table G, col Text (first), row Human-AI | Regression with process covariates and demographics |  |  |  |  |  |  | 45803 | 0.327*** | 0.327 | regression_coefficient | 1-7 scale | 0.024 |  |  | *** |  | ad level | p. 51 ✓ “Human-AI \| 0.327***” |  |
| E3_3 | robustness | Table G, col Text (second), row Human-AI | Regression with demographic controls only |  |  |  |  |  |  | 45803 | -0.165*** | -0.165 | regression_coefficient | 1-7 scale | 0.044 |  |  | *** |  | ad level | p. 51 ✓ “Human-AI \| -0.165***” |  |

*Why E3_1 is the main estimate:* Main table referenced for quality ratings.

### E4 — In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 2, col Image, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 45803 | -0.133*** | -0.133 | regression_coefficient | 1-7 scale | 0.021 |  |  | *** |  | ad level | p. 22 ✓ “Human-AI \| -0.133***” |  |
| E4_2 | robustness | Table G, col Image (first), row Human-AI | Regression with process covariates and demographics |  |  |  |  |  |  | 45803 | 0.432*** | 0.432 | regression_coefficient | 1-7 scale | 0.052 |  |  | *** |  | ad level | p. 51 ✓ “Human-AI \| 0.432***” |  |
| E4_3 | robustness | Table G, col Image (second), row Human-AI | Regression with demographic controls only |  |  |  |  |  |  | 45803 | -0.013 | -0.013 | regression_coefficient | 1-7 scale | 0.021 |  |  |  |  | ad level | p. 51 ✓ “Human-AI \| -0.013” |  |

*Why E4_1 is the main estimate:* Main table referenced for quality ratings.

### E5 — In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 2, col Click, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 45803 | -0.013 | -0.013 | regression_coefficient | 1-7 scale | 0.021 |  |  |  |  | ad level | p. 22 ✓ “Human-AI \| -0.013” |  |
| E5_2 | robustness | Table G, col Click (first), row Human-AI | Regression with process covariates and demographics |  |  |  |  |  |  | 45803 | -0.133*** | -0.133 | regression_coefficient | 1-7 scale | 0.021 |  |  | *** |  | ad level | p. 51 ✓ “Human-AI \| -0.133***” |  |
| E5_3 | robustness | Table G, col Click (second), row Human-AI | Regression with demographic controls only |  |  |  |  |  |  | 45803 | 0.027 | 0.027 | regression_coefficient | 1-7 scale | 0.044 |  |  |  |  | ad level | p. 51 ✓ “Human-AI \| 0.027” |  |

*Why E5_1 is the main estimate:* Main table referenced for quality ratings.

### E6 — In Ad creation task, Human-AI versus Human-Human on Output diversity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 2, col Output Diversity, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2034 | -0.094*** | -0.094 | regression_coefficient | cosine distance | 0.006 |  |  | *** |  |  | p. 22 ✓ “Human-AI \| -0.094***” | p. 24 ✓ “Using cosine distance to treatment centroids as a measure of output diversity (Table 2), human-AI teams produce outputs that are closer to their condition centroid than human-human teams (β=−0.094, p<0.001)” |

*Why E6_1 is the main estimate:* Only estimate of output diversity in the exhibits.

### E7 — In Ad creation task, Human-AI versus Human-Human on Cost-per-click (CPC), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 3, col CPC ($), row Human-AI | Regression with ad quality and spend controls and campaign random effects |  |  |  |  |  |  | 1822 | 0.122 | 0.122 | regression_coefficient | $ | 0.213 |  |  |  |  |  | p. 25 ✓ “Human-AI \| 0.122” |  |

*Why E7_1 is the main estimate:* Only estimate of CPC in the exhibits.

### E8 — In Ad creation task, Human-AI versus Human-Human on Click-through rate (CTR), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 3, col CTR (%), row Human-AI | Regression with ad quality and spend controls and campaign random effects |  |  |  |  |  |  | 1962 | -0.000 | 0.0 | regression_coefficient | % | 0.004 |  |  |  |  |  | p. 25 ✓ “Human-AI \| -0.000” |  |

*Why E8_1 is the main estimate:* Only estimate of CTR in the exhibits.

### E9 — In Ad creation task, Human-AI versus Human-Human on View-through duration (VTD), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 3, col VTD (log-sec), row Human-AI | Regression with ad quality and spend controls and campaign random effects |  |  |  |  |  |  | 4997 | 0.002 | 0.002 | regression_coefficient | log-sec | 0.038 |  |  |  |  |  | p. 25 ✓ “Human-AI \| 0.002” |  |
| E9_2 | robustness | Table I, col VTD (log-sec) (first), row Human-AI | Regression with ad quality and spend controls and campaign random effects |  |  |  |  |  |  | 4997 | 0.002 | 0.002 | regression_coefficient | log-sec | 0.038 |  |  |  |  |  | p. 53 ✓ “Human-AI \| 0.002” |  |

*Why E9_1 is the main estimate:* Reported in the main text field outcomes table.

### E10 — In Ad creation task, Human-AI versus Human-Human on View-through rate (VTR), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table I, col VTR (first), row Human-AI | Regression with ad quality and spend controls and campaign random effects |  |  |  |  |  |  | 4997 | 0.001 | 0.001 | regression_coefficient | fraction | 0.004 |  |  |  |  |  | p. 53 ✓ “Human-AI \| 0.001” |  |
| E10_2 | robustness | Table I, col VTR (second), row Human-AI | Regression with ad quality and spend controls and campaign random effects |  |  |  |  |  |  | 4997 | -0.000 | 0.0 | regression_coefficient | fraction | 0.004 |  |  |  |  |  | p. 53 ✓ “Human-AI \| -0.000” |  |
| E10_3 | robustness | Table I, col VTR (third), row Human-AI | Regression with ad quality and spend controls and campaign random effects |  |  |  |  |  |  | 4997 | 0.012 | 0.012 | regression_coefficient | fraction | 0.037 |  |  |  |  |  | p. 53 ✓ “Human-AI \| 0.012” |  |

*Why E10_1 is the main estimate:* Fully specified model for VTR in appendix.

### E11 — In Ad creation task, Human-AI versus Human-Human on Message count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 4, col Count, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2234 | 12.580*** | 12.58 | regression_coefficient | count | 0.843 |  |  | *** |  |  | p. 26 ✓ “Human-AI \| 12.580***” | p. 26 ✓ “Participants in human-AI teams sent 62% more messages than those in human-human teams, with consistent results when demographic covariates were included (Table 4).” |

*Why E11_1 is the main estimate:* Main text table for communication counts.

### E12 — In Ad creation task, Human-AI versus Human-Human on Task-oriented communication, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 4, col Task-Oriented, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2234 | 0.090*** | 0.09 | regression_coefficient | fraction | 0.008 |  |  | *** |  |  | p. 26 ✓ “Human-AI \| 0.090***” | p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages, while human-human teams sent 18% more interpersonal messages (Table 4).” |

*Why E12_1 is the main estimate:* Main table for communication types.

### E13 — In Ad creation task, Human-AI versus Human-Human on Interpersonal communication, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 4, col Interpersonal, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2234 | -0.107*** | -0.107 | regression_coefficient | fraction | 0.008 |  |  | *** |  |  | p. 26 ✓ “Human-AI \| -0.107***” | p. 26 ✓ “We found that human-AI teams sent 25% more task-oriented messages, while human-human teams sent 18% more interpersonal messages (Table 4).” |

*Why E13_1 is the main estimate:* Main table for communication types.

### E14 — In Ad creation task, Human-AI versus Human-Human on Copy edits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 4, col Copy Edits, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2234 | -1032.406*** | -1032.406 | regression_coefficient | count | 33.588 |  |  | *** |  |  | p. 26 ✓ “Human-AI \| -1032.406***” | p. 27 ✓ “Participants in human-AI teams made 62% fewer direct copy edits compared to human-human teams (Table 4).” |
| E14_2 | robustness | Table C, col Copy Edits, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2234 | -1032.406*** | -1032.406 | regression_coefficient | count | 33.588 |  |  | *** |  |  | p. 47 ✓ “Human-AI \| -1032.406***” |  |

*Why E14_1 is the main estimate:* Main table for task execution edits.

### E15 — In Ad creation task, Human-AI versus Human-Human on Delegation, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 4, col Delegation, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2233 | 0.083*** | 0.083 | regression_coefficient | fraction | 0.01 |  |  | *** |  |  | p. 26 ✓ “Human-AI \| 0.083***” | p. 27 ✓ “Human-AI teams also delegated 58% of work to AI partners compared to 50% in human-human teams (β=0.084, p<0.001), a 17% increase.” |

*Why E15_1 is the main estimate:* Main table for delegation fraction.

### E16 — In Ad creation task, Human-AI versus Human-Human on Image edits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table C, col Image Edits, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2234 | 6.592*** | 6.592 | regression_coefficient | count | 0.931 |  |  | *** |  |  | p. 47 ✓ “Human-AI \| 6.592***” |  |

*Why E16_1 is the main estimate:* Only estimate of image edits in exhibits.

### E17 — In Ad creation task, Human-AI versus Human-Human on AI images generated, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table C, col AI Images, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2234 | 0.328 | 0.328 | regression_coefficient | count | 0.219 |  |  |  |  |  | p. 47 ✓ “Human-AI \| 0.328” |  |

*Why E17_1 is the main estimate:* Only estimate of AI images generated in exhibits.

### E18 — In Ad creation task, Human-AI versus Human-Human on Content messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table D, col Content, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2228 | 0.048*** | 0.048 | regression_coefficient | fraction | 0.006 |  |  | *** |  |  | p. 48 ✓ “Human-AI \| 0.048***” |  |

*Why E18_1 is the main estimate:* Only estimate of content messages in exhibits.

### E19 — In Ad creation task, Human-AI versus Human-Human on Process messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table D, col Process, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2228 | 0.040*** | 0.04 | regression_coefficient | fraction | 0.006 |  |  | *** |  |  | p. 48 ✓ “Human-AI \| 0.040***” |  |

*Why E19_1 is the main estimate:* Only estimate of process messages in exhibits.

### E20 — In Ad creation task, Human-AI versus Human-Human on Emotional messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table D, col Emotional, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2228 | -0.044*** | -0.044 | regression_coefficient | fraction | 0.005 |  |  | *** |  |  | p. 48 ✓ “Human-AI \| -0.044***” |  |

*Why E20_1 is the main estimate:* Only estimate of emotional messages in exhibits.

### E21 — In Ad creation task, Human-AI versus Human-Human on Social messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table D, col Social, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2228 | -0.067*** | -0.067 | regression_coefficient | fraction | 0.007 |  |  | *** |  |  | p. 48 ✓ “Human-AI \| -0.067***” |  |

*Why E21_1 is the main estimate:* Only estimate of social messages in exhibits.

### E22 — In Ad creation task, Human-AI versus Human-Human on Feedback messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table D, col Feedback, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2228 | 0.022*** | 0.022 | regression_coefficient | fraction | 0.003 |  |  | *** |  |  | p. 48 ✓ “Human-AI \| 0.022***” |  |

*Why E22_1 is the main estimate:* Only estimate of feedback messages in exhibits.

### E23 — In Ad creation task, Human-AI versus Human-Human on Headline completion, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table E, col Headline, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2234 | 0.150*** | 0.15 | regression_coefficient | fraction | 0.014 |  |  | *** |  |  | p. 49 ✓ “Human-AI \| 0.150***” |  |

*Why E23_1 is the main estimate:* Only estimate of headline completion in exhibits.

### E24 — In Ad creation task, Human-AI versus Human-Human on Primary text completion, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table E, col Primary Text, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2234 | 0.169*** | 0.169 | regression_coefficient | fraction | 0.014 |  |  | *** |  |  | p. 49 ✓ “Human-AI \| 0.169***” |  |

*Why E24_1 is the main estimate:* Only estimate of primary text completion in exhibits.

### E25 — In Ad creation task, Human-AI versus Human-Human on Description completion, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table E, col Description, row Human-AI | Regression with demographic controls |  |  |  |  |  |  | 2234 | 0.161*** | 0.161 | regression_coefficient | fraction | 0.015 |  |  | *** |  |  | p. 49 ✓ “Human-AI \| 0.161***” |  |

*Why E25_1 is the main estimate:* Only estimate of description completion in exhibits.

### E26 — In Ad creation task, Human-AI versus Human-Human on Text quality (AI rating), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table H, col Text (first), row Human-AI | Regression with process covariates and demographics |  |  |  |  |  |  | 11024 | 0.128*** | 0.128 | regression_coefficient | 1-7 scale | 0.015 |  |  | *** |  | ad level | p. 52 ✓ “Human-AI \| 0.128***” |  |
| E26_2 | robustness | Table H, col Text (second), row Human-AI | Regression with demographic controls only |  |  |  |  |  |  | 11024 | -0.114*** | -0.114 | regression_coefficient | 1-7 scale | 0.03 |  |  | *** |  | ad level | p. 52 ✓ “Human-AI \| -0.114***” |  |

*Why E26_1 is the main estimate:* Table reporting AI ratings with full covariates.

### E27 — In Ad creation task, Human-AI versus Human-Human on Image quality (AI rating), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table H, col Image (first), row Human-AI | Regression with process covariates and demographics |  |  |  |  |  |  | 11024 | 0.120*** | 0.12 | regression_coefficient | 1-7 scale | 0.031 |  |  | *** |  | ad level | p. 52 ✓ “Human-AI \| 0.120***” |  |
| E27_2 | robustness | Table H, col Image (second), row Human-AI | Regression with demographic controls only |  |  |  |  |  |  | 11024 | 0.071*** | 0.071 | regression_coefficient | 1-7 scale | 0.013 |  |  | *** |  | ad level | p. 52 ✓ “Human-AI \| 0.071***” |  |

*Why E27_1 is the main estimate:* Table reporting AI ratings with full covariates.

### E28 — In Ad creation task, Human-AI versus Human-Human on Click likelihood (AI rating), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | Table H, col Click (first), row Human-AI | Regression with process covariates and demographics |  |  |  |  |  |  | 11024 | -0.011 | -0.011 | regression_coefficient | 1-7 scale | 0.015 |  |  |  |  | ad level | p. 52 ✓ “Human-AI \| -0.011” |  |
| E28_2 | robustness | Table H, col Click (second), row Human-AI | Regression with demographic controls only |  |  |  |  |  |  | 11024 | 0.040 | 0.04 | regression_coefficient | 1-7 scale | 0.027 |  |  |  |  | ad level | p. 52 ✓ “Human-AI \| 0.040” |  |

*Why E28_1 is the main estimate:* Table reporting AI ratings with full covariates.

### E29 — In Ad creation task, Human-AI versus Human-Human on Message count, for Recognition.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table 5, col Count, row Human-AI×Recognition | Interaction regression with demographic controls |  |  |  |  |  |  | 2234 | 11.453*** | 11.453 | interaction | count | 1.676 |  |  | *** |  |  | p. 29 ✓ “Human-AI×Recognition \| 11.453***” | p. 28 ✓ “Participants who correctly identified their partner as an AI agent sent more messages (β3 =11.453, p<0.001)” |

*Why E29_1 is the main estimate:* Table estimating interaction effect of AI recognition.

### E30 — In Ad creation task, Human-AI versus Human-Human on Task-oriented communication, for Recognition.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table 5, col Task-Oriented, row Human-AI×Recognition | Interaction regression with demographic controls |  |  |  |  |  |  | 2228 | 0.061*** | 0.061 | interaction | fraction | 0.018 |  |  | *** |  |  | p. 29 ✓ “Human-AI×Recognition \| 0.061***” | p. 28 ✓ “with a higher proportion of task-oriented messages (β3 =0.061, p<0.001)” |

*Why E30_1 is the main estimate:* Table estimating interaction effect of AI recognition.

### E31 — In Ad creation task, Human-AI versus Human-Human on Interpersonal communication, for Recognition.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | Table 5, col Interpersonal, row Human-AI×Recognition | Interaction regression with demographic controls |  |  |  |  |  |  | 2228 | -0.059** | -0.059 | interaction | fraction | 0.019 |  |  | ** |  |  | p. 29 ✓ “Human-AI×Recognition \| -0.059**” | p. 28 ✓ “and a lower proportion of interpersonal messages (β3 =−0.059, p<0.01).” |

*Why E31_1 is the main estimate:* Table estimating interaction effect of AI recognition.

### E32 — In Ad creation task, Human-AI versus Human-Human on Copy edits, for Recognition.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | Table 5, col Copy Edits, row Human-AI×Recognition | Interaction regression with demographic controls |  |  |  |  |  |  | 2234 | 150.632* | 150.632 | interaction | count | 66.08 |  |  | * |  |  | p. 29 ✓ “Human-AI×Recognition \| 150.632*” | p. 28 ✓ “made slightly more edits than participants who did not correctly identify their partner (β3 =150.6, p<0.05)” |

*Why E32_1 is the main estimate:* Table estimating interaction effect of AI recognition.

### E33 — In Ad creation task, Human-AI versus Human-Human on Delegation, for Recognition.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | Table 5, col Delegation, row Human-AI×Recognition | Interaction regression with demographic controls |  |  |  |  |  |  | 2233 | 0.056* | 0.056 | interaction | fraction | 0.023 |  |  | * |  |  | p. 29 ✓ “Human-AI×Recognition \| 0.056*” | p. 28 ✓ “They also delegated more (β3 =0.056, p<0.05)” |

*Why E33_1 is the main estimate:* Table estimating interaction effect of AI recognition.

### E34 — In Ad creation task, Human-AI versus Human-Human on Individual productivity, for Task-Oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI | Interaction regression with demographic controls |  |  |  |  |  |  | 2041 | 4.693*** | 4.693 | interaction | count | 1.242 |  |  | *** |  |  | p. 30 ✓ “Task-Oriented×H-AI \| 4.693***” | p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity (β=4.69, p<0.001) and ad quality when working with AI (β=0.746, p<0.001 for text; β=0.506, p<0.01 for image; β=0.584, p<0.001 for click).” |

*Why E34_1 is the main estimate:* Table estimating interaction effect of task-oriented communication by arm.

### E35 — In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for Task-Oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI | Interaction regression with demographic controls |  |  |  |  |  |  | 2041 | 0.746*** | 0.746 | interaction | 1-7 scale | 0.206 |  |  | *** |  | ad level | p. 30 ✓ “Task-Oriented×H-AI \| 0.746***” | p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity (β=4.69, p<0.001) and ad quality when working with AI (β=0.746, p<0.001 for text; β=0.506, p<0.01 for image; β=0.584, p<0.001 for click).” |

*Why E35_1 is the main estimate:* Table estimating interaction effect of task-oriented communication by arm.

### E36 — In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for Task-Oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI | Interaction regression with demographic controls |  |  |  |  |  |  | 2041 | 0.506** | 0.506 | interaction | 1-7 scale | 0.173 |  |  | ** |  | ad level | p. 30 ✓ “Task-Oriented×H-AI \| 0.506**” | p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity (β=4.69, p<0.001) and ad quality when working with AI (β=0.746, p<0.001 for text; β=0.506, p<0.01 for image; β=0.584, p<0.001 for click).” |

*Why E36_1 is the main estimate:* Table estimating interaction effect of task-oriented communication by arm.

### E37 — In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for Task-Oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI | Interaction regression with demographic controls |  |  |  |  |  |  | 2041 | 0.584*** | 0.584 | interaction | 1-7 scale | 0.166 |  |  | *** |  | ad level | p. 30 ✓ “Task-Oriented×H-AI \| 0.584***” | p. 28 ✓ “However, in human-AI teams, the reverse is true: task-oriented communication improves productivity (β=4.69, p<0.001) and ad quality when working with AI (β=0.746, p<0.001 for text; β=0.506, p<0.01 for image; β=0.584, p<0.001 for click).” |

*Why E37_1 is the main estimate:* Table estimating interaction effect of task-oriented communication by arm.

### E38 — In Ad creation task, Human-AI versus Human-Human on Output diversity, for Task-Oriented communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_1 | main | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI | Interaction regression with demographic controls |  |  |  |  |  |  | 2030 | -0.035 | -0.035 | interaction | cosine distance | 0.035 |  |  |  |  |  | p. 30 ✓ “Task-Oriented×H-AI \| -0.035” |  |

*Why E38_1 is the main estimate:* Table estimating interaction effect of task-oriented communication by arm.

### E39 — In Ad creation task, Human-AI versus Human-Human on Individual productivity, for Interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_1 | main | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI | Interaction regression with demographic controls |  |  |  |  |  |  | 2041 | -4.799*** | -4.799 | interaction | count | 1.141 |  |  | *** |  |  | p. 30 ✓ “Interpersonal×H-AI \| -4.799***” | p. 28 ✓ “In contrast, while interpersonal communication is positively associated with productivity in human-human teams (β=4.25, p<0.001), it is negatively associated with productivity (β=−4.80, p<0.001) and ad quality in human-AI teams (β=−0.685, p<0.001 for text; β=−0.581, p<0.001 for image; β=−0.599, p<0.001 for click).” |

*Why E39_1 is the main estimate:* Table estimating interaction effect of interpersonal communication by arm.

### E40 — In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for Interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_1 | main | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI | Interaction regression with demographic controls |  |  |  |  |  |  | 2041 | -0.685*** | -0.685 | interaction | 1-7 scale | 0.195 |  |  | *** |  | ad level | p. 30 ✓ “Interpersonal×H-AI-4.799 ∗∗∗ -0.685” | p. 28 ✓ “In contrast, while interpersonal communication is positively associated with productivity in human-human teams (β=4.25, p<0.001), it is negatively associated with productivity (β=−4.80, p<0.001) and ad quality in human-AI teams (β=−0.685, p<0.001 for text; β=−0.581, p<0.001 for image; β=−0.599, p<0.001 for click).” |

*Why E40_1 is the main estimate:* Table estimating interaction effect of interpersonal communication by arm.

### E41 — In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for Interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_1 | main | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI | Interaction regression with demographic controls |  |  |  |  |  |  | 2041 | -0.581*** | -0.581 | interaction | 1-7 scale | 0.168 |  |  | *** |  | ad level | p. 30 ✓ “Interpersonal×H-AI-4.799 ∗∗∗ -0.685” | p. 28 ✓ “In contrast, while interpersonal communication is positively associated with productivity in human-human teams (β=4.25, p<0.001), it is negatively associated with productivity (β=−4.80, p<0.001) and ad quality in human-AI teams (β=−0.685, p<0.001 for text; β=−0.581, p<0.001 for image; β=−0.599, p<0.001 for click).” |

*Why E41_1 is the main estimate:* Table estimating interaction effect of interpersonal communication by arm.

### E42 — In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for Interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI | Interaction regression with demographic controls |  |  |  |  |  |  | 2041 | -0.599*** | -0.599 | interaction | 1-7 scale | 0.161 |  |  | *** |  | ad level | p. 30 ✓ “Interpersonal×H-AI-4.799” | p. 28 ✓ “In contrast, while interpersonal communication is positively associated with productivity in human-human teams (β=4.25, p<0.001), it is negatively associated with productivity (β=−4.80, p<0.001) and ad quality in human-AI teams (β=−0.685, p<0.001 for text; β=−0.581, p<0.001 for image; β=−0.599, p<0.001 for click).” |

*Why E42_1 is the main estimate:* Table estimating interaction effect of interpersonal communication by arm.

### E43 — In Ad creation task, Human-AI versus Human-Human on Output diversity, for Interpersonal communication.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_1 | main | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI | Interaction regression with demographic controls |  |  |  |  |  |  | 2030 | 0.030 | 0.03 | interaction | cosine distance | 0.034 |  |  |  |  |  | p. 30 ✓ “Interpersonal×H-AI-4.799 ∗∗∗ -0.685∗∗∗ -0” |  |

*Why E43_1 is the main estimate:* Table estimating interaction effect of interpersonal communication by arm.

### E44 — In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for Human Copy Edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_1 | main | Table G, col Text, row # Human Copy Edits×(H-AI) | Interaction regression with ad quality controls |  |  |  |  |  |  | 45803 | -0.032 | -0.032 | interaction | 1-7 scale | 0.027 |  |  |  |  | ad level | p. 51 ✓ “# Human Copy Edits×(H-AI) \| -0.032” |  |

*Why E44_1 is the main estimate:* Interaction effect of human copy edits in ad rating regressions.

### E45 — In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for Human Copy Edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_1 | main | Table G, col Image, row # Human Copy Edits×(H-AI) | Interaction regression with ad quality controls |  |  |  |  |  |  | 45803 | -0.001 | -0.001 | interaction | 1-7 scale | 0.027 |  |  |  |  | ad level | p. 51 ✓ “Human Copy Edits×(H-AI)-0.032 -0.001” |  |

*Why E45_1 is the main estimate:* Interaction effect of human copy edits in ad rating regressions.

### E46 — In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for Human Copy Edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_1 | main | Table G, col Click, row # Human Copy Edits×(H-AI) | Interaction regression with ad quality controls |  |  |  |  |  |  | 45803 | -0.019 | -0.019 | interaction | 1-7 scale | 0.026 |  |  |  |  | ad level | p. 51 ✓ “Human Copy Edits×(H-AI)-0.032 -0.001” |  |

*Why E46_1 is the main estimate:* Interaction effect of human copy edits in ad rating regressions.

### E47 — In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for Human Image Edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_1 | main | Table G, col Text, row # Human Image Edits×(H-AI) | Interaction regression with ad quality controls |  |  |  |  |  |  | 45803 | 2.255* | 2.255 | interaction | 1-7 scale | 1.004 |  |  | * |  | ad level | p. 51 ✓ “# Human Image Edits×(H-AI) \| 2.255*” |  |

*Why E47_1 is the main estimate:* Interaction effect of human image edits in ad rating regressions.

### E48 — In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for Human Image Edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_1 | main | Table G, col Image, row # Human Image Edits×(H-AI) | Interaction regression with ad quality controls |  |  |  |  |  |  | 45803 | 2.072* | 2.072 | interaction | 1-7 scale | 0.822 |  |  | * |  | ad level | p. 51 ✓ “Human Image Edits×(H-AI)2.255 ∗ 2.072” |  |

*Why E48_1 is the main estimate:* Interaction effect of human image edits in ad rating regressions.

### E49 — In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for Human Image Edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_1 | main | Table G, col Click, row # Human Image Edits×(H-AI) | Interaction regression with ad quality controls |  |  |  |  |  |  | 45803 | 1.832* | 1.832 | interaction | 1-7 scale | 0.827 |  |  | * |  | ad level | p. 51 ✓ “# Human Image Edits×(H-AI) \| 1.832*” |  |

*Why E49_1 is the main estimate:* Interaction effect of human image edits in ad rating regressions.

### E50 — In Ad creation task, Human-AI versus Human-Human on Text quality (AI rating), for Human Copy Edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_1 | main | Table H, col Text, row # Human Copy Edits×(H-AI) | Interaction regression with ad quality controls |  |  |  |  |  |  | 11024 | -0.038* | -0.038 | interaction | 1-7 scale | 0.018 |  |  | * |  | ad level | p. 52 ✓ “# Human Copy Edits×(H-AI) \| -0.038*” |  |

*Why E50_1 is the main estimate:* Interaction effect of human copy edits in AI ad rating regressions.

### E51 — In Ad creation task, Human-AI versus Human-Human on Image quality (AI rating), for Human Copy Edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | Table H, col Image, row # Human Copy Edits×(H-AI) | Interaction regression with ad quality controls |  |  |  |  |  |  | 11024 | 0.004 | 0.004 | interaction | 1-7 scale | 0.018 |  |  |  |  | ad level | p. 52 ✓ “Human Copy Edits×(H-AI)-0.038 ∗ 0.004” |  |

*Why E51_1 is the main estimate:* Interaction effect of human copy edits in AI ad rating regressions.

### E52 — In Ad creation task, Human-AI versus Human-Human on Click likelihood (AI rating), for Human Copy Edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | Table H, col Click, row # Human Copy Edits×(H-AI) | Interaction regression with ad quality controls |  |  |  |  |  |  | 11024 | -0.061*** | -0.061 | interaction | 1-7 scale | 0.016 |  |  | *** |  | ad level | p. 52 ✓ “Human Copy Edits×(H-AI)-0.038” |  |

*Why E52_1 is the main estimate:* Interaction effect of human copy edits in AI ad rating regressions.

### E53 — In Ad creation task, Human-AI versus Human-Human on Text quality (AI rating), for Human Image Edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_1 | main | Table H, col Text, row # Human Image Edits×(H-AI) | Interaction regression with ad quality controls |  |  |  |  |  |  | 11024 | 0.342 | 0.342 | interaction | 1-7 scale | 0.581 |  |  |  |  | ad level | p. 52 ✓ “# Human Image Edits×(H-AI) \| 0.342” |  |

*Why E53_1 is the main estimate:* Interaction effect of human image edits in AI ad rating regressions.

### E54 — In Ad creation task, Human-AI versus Human-Human on Image quality (AI rating), for Human Image Edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_1 | main | Table H, col Image, row # Human Image Edits×(H-AI) | Interaction regression with ad quality controls |  |  |  |  |  |  | 11024 | 2.381*** | 2.381 | interaction | 1-7 scale | 0.507 |  |  | *** |  | ad level | p. 52 ✓ “Human Image Edits×(H-AI)0.342 2.381” |  |

*Why E54_1 is the main estimate:* Interaction effect of human image edits in AI ad rating regressions.

### E55 — In Ad creation task, Human-AI versus Human-Human on Click likelihood (AI rating), for Human Image Edits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | Table H, col Click, row # Human Image Edits×(H-AI) | Interaction regression with ad quality controls |  |  |  |  |  |  | 11024 | 0.999* | 0.999 | interaction | 1-7 scale | 0.477 |  |  | * |  | ad level | p. 52 ✓ “Human Image Edits×(H-AI)0” |  |

*Why E55_1 is the main estimate:* Interaction effect of human image edits in AI ad rating regressions.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Rows for Image, Text, and Click: The causal effect of ad quality dimensions (Image, Text, Click) on field metrics (CPC, CTR, VTD).
- Table 5, Rows for Human-AI base coefficient and Recognition base coefficient: Main effects of treatment (when Recognition=0) and of Recognition on communication patterns and work execution.
- Table 6, Panel A, Rows for Task-Oriented and Interpersonal base coefficients: Main effects of task-oriented and interpersonal communication on productivity and ad quality in human-human teams.
- Table 6, Panel B, Row for Delegation: Effect of delegation on productivity and ad quality in human-AI teams.
- Table G, Rows for # Submissions, # AI Images Generated, # Human Messages, # Human Copy Edits, and # Human Image Edits base coefficients: Main effects of work process covariates on human ad quality ratings.
- Table H, Rows for # Submissions, # AI Images Generated, # Human Messages, # Human Copy Edits, and # Human Image Edits base coefficients: Main effects of work process covariates on AI ad quality ratings.
- Table I, Rows for Click, Image, Text, and Spend: Effects of ad quality covariates and ad spend on VTR and VTD in the field.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 3 ✗) |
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
| focus_topic_secondary | [] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 22 ✓) |
| study_notes | "The field experiment runs ads on X to measure click-through rate, cost-per-click, view metrics, etc. The lab experiment measures work process, time, and ad quality among participants." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Ad creation task" |
| task_label | "visual_design" (p. 4 ✓) |
| soc_major_group | "27" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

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
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 15 ✓) |
| n_arm | 976 (p. 15 ✓) |
| arm_description | "Participants collaborated with another human participant." (p. 14 ✓) |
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
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 15 ✓) |
| n_arm | 1258 (p. 15 ✓) |
| arm_description | "Participants collaborated with an AI agent with full context of the user interface." (p. 14 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-2024-08-06" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| is_agentic | true (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 125 result row(s) (55 reference-arm rows, 110 marked main). Quotes found: 240/241.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Individual productivity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Productivity, row Human-AI |
| T1 | T1 | C | Individual productivity | full sample |  | main | ✓ |  |  |  | 1.954*** | 0.197 | *** | Table 2, col Productivity, row Human-AI |
| T1 | T1 | C | Individual productivity | full sample |  | robustness |  |  |  |  | 1.925*** | 0.197 | *** | Table B, col Individual (first), row Human-AI |
| T1 | T1 | C | Individual productivity | full sample |  | robustness |  |  |  |  | 1.954*** | 0.197 | *** | Table B, col Individual (second), row Human-AI |
| T1 | C |  | Team productivity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B, col Team, row Human-AI |
| T1 | T1 | C | Team productivity | full sample |  | main | ✓ |  |  |  | -1.847*** | 0.315 | *** | Table B, col Team, row Human-AI |
| T1 | C |  | Text quality (Human rating) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Text, row Human-AI |
| T1 | T1 | C | Text quality (Human rating) | full sample |  | main | ✓ |  |  |  | 0.327*** | 0.024 | *** | Table 2, col Text, row Human-AI |
| T1 | T1 | C | Text quality (Human rating) | full sample |  | robustness |  |  |  |  | 0.327*** | 0.024 | *** | Table G, col Text (first), row Human-AI |
| T1 | T1 | C | Text quality (Human rating) | full sample |  | robustness |  |  |  |  | -0.165*** | 0.044 | *** | Table G, col Text (second), row Human-AI |
| T1 | C |  | Image quality (Human rating) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Image, row Human-AI |
| T1 | T1 | C | Image quality (Human rating) | full sample |  | main | ✓ |  |  |  | -0.133*** | 0.021 | *** | Table 2, col Image, row Human-AI |
| T1 | T1 | C | Image quality (Human rating) | full sample |  | robustness |  |  |  |  | 0.432*** | 0.052 | *** | Table G, col Image (first), row Human-AI |
| T1 | T1 | C | Image quality (Human rating) | full sample |  | robustness |  |  |  |  | -0.013 | 0.021 |  | Table G, col Image (second), row Human-AI |
| T1 | C |  | Click likelihood (Human rating) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Click, row Human-AI |
| T1 | T1 | C | Click likelihood (Human rating) | full sample |  | main | ✓ |  |  |  | -0.013 | 0.021 |  | Table 2, col Click, row Human-AI |
| T1 | T1 | C | Click likelihood (Human rating) | full sample |  | robustness |  |  |  |  | -0.133*** | 0.021 | *** | Table G, col Click (first), row Human-AI |
| T1 | T1 | C | Click likelihood (Human rating) | full sample |  | robustness |  |  |  |  | 0.027 | 0.044 |  | Table G, col Click (second), row Human-AI |
| T1 | C |  | Output diversity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Output Diversity, row Human-AI |
| T1 | T1 | C | Output diversity | full sample |  | main | ✓ |  |  |  | -0.094*** | 0.006 | *** | Table 2, col Output Diversity, row Human-AI |
| T1 | C |  | Cost-per-click (CPC) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col CPC ($), row Human-AI |
| T1 | T1 | C | Cost-per-click (CPC) | full sample |  | main | ✓ |  |  |  | 0.122 | 0.213 |  | Table 3, col CPC ($), row Human-AI |
| T1 | C |  | Click-through rate (CTR) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col CTR (%), row Human-AI |
| T1 | T1 | C | Click-through rate (CTR) | full sample |  | main | ✓ |  |  |  | -0.000 | 0.004 |  | Table 3, col CTR (%), row Human-AI |
| T1 | C |  | View-through duration (VTD) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col VTD (log-sec), row Human-AI |
| T1 | T1 | C | View-through duration (VTD) | full sample |  | main | ✓ |  |  |  | 0.002 | 0.038 |  | Table 3, col VTD (log-sec), row Human-AI |
| T1 | T1 | C | View-through duration (VTD) | full sample |  | robustness |  |  |  |  | 0.002 | 0.038 |  | Table I, col VTD (log-sec) (first), row Human-AI |
| T1 | C |  | View-through rate (VTR) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table I, col VTR (first), row Human-AI |
| T1 | T1 | C | View-through rate (VTR) | full sample |  | main | ✓ |  |  |  | 0.001 | 0.004 |  | Table I, col VTR (first), row Human-AI |
| T1 | T1 | C | View-through rate (VTR) | full sample |  | robustness |  |  |  |  | -0.000 | 0.004 |  | Table I, col VTR (second), row Human-AI |
| T1 | T1 | C | View-through rate (VTR) | full sample |  | robustness |  |  |  |  | 0.012 | 0.037 |  | Table I, col VTR (third), row Human-AI |
| T1 | C |  | Message count | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Count, row Human-AI |
| T1 | T1 | C | Message count | full sample |  | main | ✓ |  |  |  | 12.580*** | 0.843 | *** | Table 4, col Count, row Human-AI |
| T1 | C |  | Task-oriented communication | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Task-Oriented, row Human-AI |
| T1 | T1 | C | Task-oriented communication | full sample |  | main | ✓ |  |  |  | 0.090*** | 0.008 | *** | Table 4, col Task-Oriented, row Human-AI |
| T1 | C |  | Interpersonal communication | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Interpersonal, row Human-AI |
| T1 | T1 | C | Interpersonal communication | full sample |  | main | ✓ |  |  |  | -0.107*** | 0.008 | *** | Table 4, col Interpersonal, row Human-AI |
| T1 | C |  | Copy edits | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Copy Edits, row Human-AI |
| T1 | T1 | C | Copy edits | full sample |  | main | ✓ |  |  |  | -1032.406*** | 33.588 | *** | Table 4, col Copy Edits, row Human-AI |
| T1 | T1 | C | Copy edits | full sample |  | robustness |  |  |  |  | -1032.406*** | 33.588 | *** | Table C, col Copy Edits, row Human-AI |
| T1 | C |  | Delegation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Delegation, row Human-AI |
| T1 | T1 | C | Delegation | full sample |  | main | ✓ |  |  |  | 0.083*** | 0.01 | *** | Table 4, col Delegation, row Human-AI |
| T1 | C |  | Image edits | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C, col Image Edits, row Human-AI |
| T1 | T1 | C | Image edits | full sample |  | main | ✓ |  |  |  | 6.592*** | 0.931 | *** | Table C, col Image Edits, row Human-AI |
| T1 | C |  | AI images generated | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C, col AI Images, row Human-AI |
| T1 | T1 | C | AI images generated | full sample |  | main | ✓ |  |  |  | 0.328 | 0.219 |  | Table C, col AI Images, row Human-AI |
| T1 | C |  | Content messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Content, row Human-AI |
| T1 | T1 | C | Content messages | full sample |  | main | ✓ |  |  |  | 0.048*** | 0.006 | *** | Table D, col Content, row Human-AI |
| T1 | C |  | Process messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Process, row Human-AI |
| T1 | T1 | C | Process messages | full sample |  | main | ✓ |  |  |  | 0.040*** | 0.006 | *** | Table D, col Process, row Human-AI |
| T1 | C |  | Emotional messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Emotional, row Human-AI |
| T1 | T1 | C | Emotional messages | full sample |  | main | ✓ |  |  |  | -0.044*** | 0.005 | *** | Table D, col Emotional, row Human-AI |
| T1 | C |  | Social messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Social, row Human-AI |
| T1 | T1 | C | Social messages | full sample |  | main | ✓ |  |  |  | -0.067*** | 0.007 | *** | Table D, col Social, row Human-AI |
| T1 | C |  | Feedback messages | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D, col Feedback, row Human-AI |
| T1 | T1 | C | Feedback messages | full sample |  | main | ✓ |  |  |  | 0.022*** | 0.003 | *** | Table D, col Feedback, row Human-AI |
| T1 | C |  | Headline completion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E, col Headline, row Human-AI |
| T1 | T1 | C | Headline completion | full sample |  | main | ✓ |  |  |  | 0.150*** | 0.014 | *** | Table E, col Headline, row Human-AI |
| T1 | C |  | Primary text completion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E, col Primary Text, row Human-AI |
| T1 | T1 | C | Primary text completion | full sample |  | main | ✓ |  |  |  | 0.169*** | 0.014 | *** | Table E, col Primary Text, row Human-AI |
| T1 | C |  | Description completion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E, col Description, row Human-AI |
| T1 | T1 | C | Description completion | full sample |  | main | ✓ |  |  |  | 0.161*** | 0.015 | *** | Table E, col Description, row Human-AI |
| T1 | C |  | Text quality (AI rating) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table H, col Text (first), row Human-AI |
| T1 | T1 | C | Text quality (AI rating) | full sample |  | main | ✓ |  |  |  | 0.128*** | 0.015 | *** | Table H, col Text (first), row Human-AI |
| T1 | T1 | C | Text quality (AI rating) | full sample |  | robustness |  |  |  |  | -0.114*** | 0.03 | *** | Table H, col Text (second), row Human-AI |
| T1 | C |  | Image quality (AI rating) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table H, col Image (first), row Human-AI |
| T1 | T1 | C | Image quality (AI rating) | full sample |  | main | ✓ |  |  |  | 0.120*** | 0.031 | *** | Table H, col Image (first), row Human-AI |
| T1 | T1 | C | Image quality (AI rating) | full sample |  | robustness |  |  |  |  | 0.071*** | 0.013 | *** | Table H, col Image (second), row Human-AI |
| T1 | C |  | Click likelihood (AI rating) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table H, col Click (first), row Human-AI |
| T1 | T1 | C | Click likelihood (AI rating) | full sample |  | main | ✓ |  |  |  | -0.011 | 0.015 |  | Table H, col Click (first), row Human-AI |
| T1 | T1 | C | Click likelihood (AI rating) | full sample |  | robustness |  |  |  |  | 0.040 | 0.027 |  | Table H, col Click (second), row Human-AI |
| T1 | C |  | Message count | Recognition |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Count, row Human-AI×Recognition |
| T1 | T1 | C | Message count | Recognition |  | main | ✓ |  |  |  | 11.453*** | 1.676 | *** | Table 5, col Count, row Human-AI×Recognition |
| T1 | C |  | Task-oriented communication | Recognition |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Task-Oriented, row Human-AI×Recognition |
| T1 | T1 | C | Task-oriented communication | Recognition |  | main | ✓ |  |  |  | 0.061*** | 0.018 | *** | Table 5, col Task-Oriented, row Human-AI×Recognition |
| T1 | C |  | Interpersonal communication | Recognition |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Interpersonal, row Human-AI×Recognition |
| T1 | T1 | C | Interpersonal communication | Recognition |  | main | ✓ |  |  |  | -0.059** | 0.019 | ** | Table 5, col Interpersonal, row Human-AI×Recognition |
| T1 | C |  | Copy edits | Recognition |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Copy Edits, row Human-AI×Recognition |
| T1 | T1 | C | Copy edits | Recognition |  | main | ✓ |  |  |  | 150.632* | 66.08 | * | Table 5, col Copy Edits, row Human-AI×Recognition |
| T1 | C |  | Delegation | Recognition |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Delegation, row Human-AI×Recognition |
| T1 | T1 | C | Delegation | Recognition |  | main | ✓ |  |  |  | 0.056* | 0.023 | * | Table 5, col Delegation, row Human-AI×Recognition |
| T1 | C |  | Individual productivity | Task-Oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI |
| T1 | T1 | C | Individual productivity | Task-Oriented communication |  | main | ✓ |  |  |  | 4.693*** | 1.242 | *** | Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI |
| T1 | C |  | Text quality (Human rating) | Task-Oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI |
| T1 | T1 | C | Text quality (Human rating) | Task-Oriented communication |  | main | ✓ |  |  |  | 0.746*** | 0.206 | *** | Table 6, panel Panel A: Communication, col Text, row Task-Oriented×H-AI |
| T1 | C |  | Image quality (Human rating) | Task-Oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI |
| T1 | T1 | C | Image quality (Human rating) | Task-Oriented communication |  | main | ✓ |  |  |  | 0.506** | 0.173 | ** | Table 6, panel Panel A: Communication, col Image, row Task-Oriented×H-AI |
| T1 | C |  | Click likelihood (Human rating) | Task-Oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI |
| T1 | T1 | C | Click likelihood (Human rating) | Task-Oriented communication |  | main | ✓ |  |  |  | 0.584*** | 0.166 | *** | Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI |
| T1 | C |  | Output diversity | Task-Oriented communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI |
| T1 | T1 | C | Output diversity | Task-Oriented communication |  | main | ✓ |  |  |  | -0.035 | 0.035 |  | Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI |
| T1 | C |  | Individual productivity | Interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI |
| T1 | T1 | C | Individual productivity | Interpersonal communication |  | main | ✓ |  |  |  | -4.799*** | 1.141 | *** | Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI |
| T1 | C |  | Text quality (Human rating) | Interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI |
| T1 | T1 | C | Text quality (Human rating) | Interpersonal communication |  | main | ✓ |  |  |  | -0.685*** | 0.195 | *** | Table 6, panel Panel A: Communication, col Text, row Interpersonal×H-AI |
| T1 | C |  | Image quality (Human rating) | Interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI |
| T1 | T1 | C | Image quality (Human rating) | Interpersonal communication |  | main | ✓ |  |  |  | -0.581*** | 0.168 | *** | Table 6, panel Panel A: Communication, col Image, row Interpersonal×H-AI |
| T1 | C |  | Click likelihood (Human rating) | Interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI |
| T1 | T1 | C | Click likelihood (Human rating) | Interpersonal communication |  | main | ✓ |  |  |  | -0.599*** | 0.161 | *** | Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI |
| T1 | C |  | Output diversity | Interpersonal communication |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI |
| T1 | T1 | C | Output diversity | Interpersonal communication |  | main | ✓ |  |  |  | 0.030 | 0.034 |  | Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI |
| T1 | C |  | Text quality (Human rating) | Human Copy Edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Text, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | Text quality (Human rating) | Human Copy Edits |  | main | ✓ |  |  |  | -0.032 | 0.027 |  | Table G, col Text, row # Human Copy Edits×(H-AI) |
| T1 | C |  | Image quality (Human rating) | Human Copy Edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Image, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | Image quality (Human rating) | Human Copy Edits |  | main | ✓ |  |  |  | -0.001 | 0.027 |  | Table G, col Image, row # Human Copy Edits×(H-AI) |
| T1 | C |  | Click likelihood (Human rating) | Human Copy Edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Click, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | Click likelihood (Human rating) | Human Copy Edits |  | main | ✓ |  |  |  | -0.019 | 0.026 |  | Table G, col Click, row # Human Copy Edits×(H-AI) |
| T1 | C |  | Text quality (Human rating) | Human Image Edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Text, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | Text quality (Human rating) | Human Image Edits |  | main | ✓ |  |  |  | 2.255* | 1.004 | * | Table G, col Text, row # Human Image Edits×(H-AI) |
| T1 | C |  | Image quality (Human rating) | Human Image Edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Image, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | Image quality (Human rating) | Human Image Edits |  | main | ✓ |  |  |  | 2.072* | 0.822 | * | Table G, col Image, row # Human Image Edits×(H-AI) |
| T1 | C |  | Click likelihood (Human rating) | Human Image Edits |  | reference | ✓ |  |  |  |  |  |  | Table G, col Click, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | Click likelihood (Human rating) | Human Image Edits |  | main | ✓ |  |  |  | 1.832* | 0.827 | * | Table G, col Click, row # Human Image Edits×(H-AI) |
| T1 | C |  | Text quality (AI rating) | Human Copy Edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Text, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | Text quality (AI rating) | Human Copy Edits |  | main | ✓ |  |  |  | -0.038* | 0.018 | * | Table H, col Text, row # Human Copy Edits×(H-AI) |
| T1 | C |  | Image quality (AI rating) | Human Copy Edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Image, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | Image quality (AI rating) | Human Copy Edits |  | main | ✓ |  |  |  | 0.004 | 0.018 |  | Table H, col Image, row # Human Copy Edits×(H-AI) |
| T1 | C |  | Click likelihood (AI rating) | Human Copy Edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Click, row # Human Copy Edits×(H-AI) |
| T1 | T1 | C | Click likelihood (AI rating) | Human Copy Edits |  | main | ✓ |  |  |  | -0.061*** | 0.016 | *** | Table H, col Click, row # Human Copy Edits×(H-AI) |
| T1 | C |  | Text quality (AI rating) | Human Image Edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Text, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | Text quality (AI rating) | Human Image Edits |  | main | ✓ |  |  |  | 0.342 | 0.581 |  | Table H, col Text, row # Human Image Edits×(H-AI) |
| T1 | C |  | Image quality (AI rating) | Human Image Edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Image, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | Image quality (AI rating) | Human Image Edits |  | main | ✓ |  |  |  | 2.381*** | 0.507 | *** | Table H, col Image, row # Human Image Edits×(H-AI) |
| T1 | C |  | Click likelihood (AI rating) | Human Image Edits |  | reference | ✓ |  |  |  |  |  |  | Table H, col Click, row # Human Image Edits×(H-AI) |
| T1 | T1 | C | Click likelihood (AI rating) | Human Image Edits |  | main | ✓ |  |  |  | 0.999* | 0.477 | * | Table H, col Click, row # Human Image Edits×(H-AI) |

### Checks: 20 failing, 230 warnings

- **fail** `study.research_design` quote_not_found: quote not found in the PDF text (p. 3): "we conducted a large-scale randomized study of human-AI collaboration on advertising design and creation"
- **fail** `tasks[0].results[100].effect:effect_value` number_not_in_quote: effect_value = 0.03 does not appear in its quote
- **fail** `tasks[0].results[106].effect:effect_value` number_not_in_quote: effect_value = -0.019 does not appear in its quote
- **fail** `tasks[0].results[118].effect:effect_value` number_not_in_quote: effect_value = -0.061 does not appear in its quote
- **fail** `tasks[0].results[124].effect:effect_value` number_not_in_quote: effect_value = 0.999 does not appear in its quote
- **fail** `estimates[E1_3]` source_cell_mismatch: effect 1.954 is not printed in the cited cell “1.925∗∗∗” (Table B, row “Human-AI”, column “Individual (second)”)
- **fail** `estimates[E3_3]` source_cell_mismatch: effect -0.165 is not printed in the cited cell “0.327∗∗∗” (Table G, row “Human-AI”, column “Text (second)”)
- **fail** `estimates[E4_3]` source_cell_mismatch: effect -0.013 is not printed in the cited cell “0.432∗∗∗” (Table G, row “Human-AI”, column “Image (second)”)
- **fail** `estimates[E5_3]` source_cell_mismatch: effect 0.027 is not printed in the cited cell “-0.133∗∗∗” (Table G, row “Human-AI”, column “Click (second)”)
- **fail** `estimates[E10_3]` source_cell_mismatch: effect 0.012 is not printed in the cited cell “0.001” (Table I, row “Human-AI”, column “VTR (third)”)
- **fail** `estimates[E26_2]` source_cell_mismatch: effect -0.114 is not printed in the cited cell “0.128∗∗∗” (Table H, row “Human-AI”, column “Text (second)”)
- **fail** `estimates[E27_2]` source_cell_mismatch: effect 0.071 is not printed in the cited cell “0.120∗∗∗” (Table H, row “Human-AI”, column “Image (second)”)
- **fail** `estimates[E28_2]` source_cell_mismatch: effect 0.04 is not printed in the cited cell “-0.011” (Table H, row “Human-AI”, column “Click (second)”)
- **fail** `estimates[E3_3]` se_differs_from_table: se 0.044 but the table prints “(0.024)”
- **fail** `estimates[E4_3]` se_differs_from_table: se 0.021 but the table prints “(0.052)”
- **fail** `estimates[E5_3]` se_differs_from_table: se 0.044 but the table prints “(0.021)”
- **fail** `estimates[E10_3]` se_differs_from_table: se 0.037 but the table prints “(0.004)”
- **fail** `estimates[E26_2]` se_differs_from_table: se 0.03 but the table prints “(0.015)”
- **fail** `estimates[E27_2]` se_differs_from_table: se 0.013 but the table prints “(0.031)”
- **fail** `estimates[E28_2]` se_differs_from_table: se 0.027 but the table prints “(0.015)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.197 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.197 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 1751 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.315 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.024 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.024 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 45803 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 2034 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1822 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.213 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1962 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 4997 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.037 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.843 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 33.588 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 33.588 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 2233 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.931 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 2234 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.219 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 2228 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 28 of 28
- estimands: 43 in both runs, 12 only here, 0 only in r2
- estimates: 42 stable, 8 with a differing field, 20 without a counterpart in r2, 2 extra in r2 (2 matched by their cell under another estimand)
- design cells equal: study 13/14, tasks 3/4, arms 14/16
- design cells over 0 runs and the primary: 29 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[8]`: estimate E3_2: run r2 gives effect_value=0.432, se=0.052
- `tasks[0].results[16]`: estimate E5_2: run r2 gives effect_value=0.027, se=0.044
- `tasks[0].results[26]`: estimate E9_2: run r2 gives effect_value=0.012, se=0.037
- `tasks[0].results[28]`: estimate E10_1: run r2 gives role=robustness
- `tasks[0].results[29]`: estimate E10_2: run r2 gives role=main
- `tasks[0].results[64]`: estimate E26_2: run r2 gives effect_value=0.12, se=0.031
- `tasks[0].results[67]`: estimate E27_2: run r2 gives role=main
- `tasks[0].results[69]`: estimate E28_1: run r2 gives effect_value=0.04, se=0.027, role=robustness
- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'online_platform_data') (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[0].task_label`: 'other' by 2 of 3 readings; also visual_design (1)
- `tasks[0].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
