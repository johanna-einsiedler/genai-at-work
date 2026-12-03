# Split extraction, a trial — The Dynamics of Collective Creativity in Human-AI Hybrid Societies (nd39f5aa044c)

Four passes run 2026-12-03 01:02 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 66,547 input and 60,845 output tokens, about $0.86. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Collective Storytelling Task | Participants were embedded in a 5x5 social network where they selected, modified, and transmitted short stories over 25 iterations. | 879 human participants and 996 GPT-4o calls | p. 3 ✓ “We conducted large-scale online experiments on collective creativity, where participants (either human or AI) were embedded in a 5 ×5 social network and engaged in a creative storytelling task.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-only network | All nodes in the network were occupied by human participants. | Human participants | 625 | p. 3 ✓ “human-only, where all nodes were occupied by human participants (N=625)” | p. 3 ✓ “human-only, where all nodes were occupied by human participants (N=625)” |
| T1 | T1 |  |  | AI-only network | All nodes in the network were simulated using GPT-4o. | GPT-4o agents | 625 | p. 3 ✓ “AI-only, where all nodes were simulated using GPT-4o (625 calls to the OpenAI API” | p. 3 ✓ “AI-only, where all nodes were simulated using GPT-4o (625 calls to the OpenAI API” |
| T2 | T1 |  |  | Human-AI network | Equal distribution of human participants and GPT-4o agents (50% each). | Human participants and GPT-4o agents | 254 | p. 3 ✓ “human-AI, consisting of an equal distribution of human participants (N=254, 50%) and GPT-4o agents (50%).” | p. 3 ✓ “human-AI, consisting of an equal distribution of human participants (N=254, 50%) and GPT-4o agents (50%).” |
| C2 | T1 | yes | none | Descriptive baseline | Zero change over time (used as a reference for within-group gain estimates). | Stories |  |  | p. 4 ✓ “Creativity and diversity gain: The improvement in measured creativity and diversity from the first iteration to the last.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Creativity ratings | 5-point scale | up | performance | rating | productivity_quality | output | Evaluated by a separate group of 100 human participants. | p. 4 ✓ “asked to rate their creativity on a 5-point scale, ranging from 1 (not creative at all) to 5 (extremely creative).” |
| O2 | Diversity of stories | Inverse mean cosine similarity | up | performance |  | output_diversity | output | Calculated pairwise cosine similarity between stories using TF-IDF vectorization. | p. 4 ✓ “Diversity was operationalized as the inverse of the mean cosine similarity, with lower similarity indicating greater diversity.” |
| O3 | Creativity gain | Difference in 5-point scale rating | up | performance | rating | productivity_quality | output | Difference in mean creativity ratings from the first iteration to the last. | p. 4 ✓ “showing a significantly positive gain by the end of the experiment” |
| O4 | Diversity gain | Difference in inverse similarity | up | performance |  | output_diversity | output | Difference in diversity scores from the first iteration to the last. | p. 4 ✓ “over iterations, diversity steadily declined, with a drop of M = -0.034, SD = 0.17, 95% CI: [-0.047, -0.021]” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Collective Storytelling Task, AI-only network versus Human-only network on creativity ratings. | p. 4 ✓ “The AI-only condition exhibited the highest creativity rating ... significantly higher than both Human-only and Human-AI conditions” |
| E2 | T1 | T1 vs T2 | O1 | full sample |  | ai_vs_ai |  | Figure 2 | In Collective Storytelling Task, AI-only network versus Human-AI network on creativity ratings. | p. 4 ✓ “The AI-only condition exhibited the highest creativity rating ... significantly higher than both Human-only and Human-AI conditions” |
| E3 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Collective Storytelling Task, Human-AI network versus Human-only network on creativity ratings. | p. 4 ✓ “The average creativity ratings in the Human-only condition ... were similar to the Human-AI condition” |
| E4 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Collective Storytelling Task, AI-only network versus Human-only network on diversity of stories. | p. 4 ✓ “Here, the AI-only condition exhibited the highest diversity ... followed by Human-AI ..., and Human-only, which showed the lowest diversity” |
| E5 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Collective Storytelling Task, Human-AI network versus Human-only network on diversity of stories. | p. 4 ✓ “Here, the AI-only condition exhibited the highest diversity ... followed by Human-AI ..., and Human-only, which showed the lowest diversity” |
| E6 | T1 | T1 vs T2 | O2 | full sample |  | ai_vs_ai |  | Figure 2 | In Collective Storytelling Task, AI-only network versus Human-AI network on diversity of stories. | p. 4 ✓ “Here, the AI-only condition exhibited the highest diversity ... followed by Human-AI ..., and Human-only, which showed the lowest diversity” |
| E7 | T1 | T1 vs C | O1 | full sample | Initial (iteration 1-5) | ai_vs_no_ai |  | Figure 2 | In Collective Storytelling Task, AI-only network versus Human-only network on creativity ratings, at Initial (iteration 1-5). | p. 4 ✓ “Initially (iteration 1-5), stories in the AI-only network were the highest in creativity and diversity” |
| E8 | T1 | T1 vs T2 | O1 | full sample | Initial (iteration 1-5) | ai_vs_ai |  | Figure 2 | In Collective Storytelling Task, AI-only network versus Human-AI network on creativity ratings, at Initial (iteration 1-5). | p. 4 ✓ “Initially (iteration 1-5), stories in the AI-only network were the highest in creativity and diversity” |
| E9 | T1 | T1 vs C | O2 | full sample | Initial (iteration 1-5) | ai_vs_no_ai |  | Figure 2 | In Collective Storytelling Task, AI-only network versus Human-only network on diversity of stories, at Initial (iteration 1-5). | p. 4 ✓ “Initially (iteration 1-5), stories in the AI-only network were the highest in creativity and diversity” |
| E10 | T1 | T1 vs T2 | O2 | full sample | Initial (iteration 1-5) | ai_vs_ai |  | Figure 2 | In Collective Storytelling Task, AI-only network versus Human-AI network on diversity of stories, at Initial (iteration 1-5). | p. 4 ✓ “Initially (iteration 1-5), stories in the AI-only network were the highest in creativity and diversity” |
| E11 | T1 | T2 vs C | O2 | full sample | Initial (iteration 1-5) | ai_vs_no_ai |  | Figure 2 | In Collective Storytelling Task, Human-AI network versus Human-only network on diversity of stories, at Initial (iteration 1-5). | p. 4 ✓ “In contrast, the Human-AI network started with lower collective diversity (similar levels to Human-only)” |
| E12 | T1 | T2 vs T1 | O2 | full sample | Final iterations | ai_vs_ai |  | Figure 2 | In Collective Storytelling Task, Human-AI network versus AI-only network on diversity of stories, at Final iterations. | p. 4 ✓ “exhibited the largest increase over time ... ultimately achieving the highest overall diversity score in the final iterations.” |
| E13 | T1 | T2 vs C | O2 | full sample | Final iterations | ai_vs_no_ai |  | Figure 2 | In Collective Storytelling Task, Human-AI network versus Human-only network on diversity of stories, at Final iterations. | p. 4 ✓ “exhibited the largest increase over time ... ultimately achieving the highest overall diversity score in the final iterations.” |
| E14 | T1 | T1 vs C2 | O3 | full sample |  | other |  | Figure 2 | In Collective Storytelling Task, AI-only network versus Descriptive baseline on creativity gain. | p. 4 ✓ “AI-only and Human-AI networks consistently improved over time, showing a significantly positive gain by the end of the experiment” |
| E15 | T1 | T2 vs C2 | O3 | full sample |  | other |  | Figure 2 | In Collective Storytelling Task, Human-AI network versus Descriptive baseline on creativity gain. | p. 4 ✓ “AI-only and Human-AI networks consistently improved over time, showing a significantly positive gain by the end of the experiment” |
| E16 | T1 | C vs C2 | O3 | full sample |  | other |  | Figure 2 | In Collective Storytelling Task, Human-only network versus Descriptive baseline on creativity gain. | p. 4 ✓ “but Human-only networks did not improve over time (M = -0.133, SD = 0.067, p = 1.000)” |
| E17 | T1 | T1 vs C2 | O4 | full sample |  | other |  | Figure 2 | In Collective Storytelling Task, AI-only network versus Descriptive baseline on diversity gain. | p. 4 ✓ “over iterations, diversity steadily declined, with a drop of M = -0.034, SD = 0.17, 95% CI: [-0.047, -0.021]” |
| E18 | T1 | T2 vs C2 | O4 | full sample |  | other |  | Figure 2 | In Collective Storytelling Task, Human-AI network versus Descriptive baseline on diversity gain. | p. 4 ✓ “exhibited the largest increase over time ( M = 0.098, SD = 0.039, 95% CI: [0.064, 0.131])” |
| E19 | T1 | T2 vs T1 | O4 | full sample |  | ai_vs_ai |  | Figure 2 | In Collective Storytelling Task, Human-AI network versus AI-only network on diversity gain. | p. 4 ✓ “exhibited the largest increase over time ( M = 0.098, SD = 0.039, 95% CI: [0.064, 0.131])” |
| E20 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Collective Storytelling Task, Human-AI network versus Human-only network on diversity gain. | p. 4 ✓ “exhibited the largest increase over time ( M = 0.098, SD = 0.039, 95% CI: [0.064, 0.131])” |

## b. The exhibits as printed

### Figure 1 (p. 2) — Experimental framework for studying collective creativity. (A) Participants join social networks and engage in a creative writing task where short stories are selected, modified, and transmitted over many iterations (B) We study three network configurations: human-only, AI-only, and human-AI. (C) The creativity of stories is assessed by a separate group of human raters.

Illustrates the experimental design and three network configurations used in the study.

### Figure 2 (p. 4) — The dynamics of collective creativity. (A) Mean creativity ratings of stories over time, as evaluated by human participants. (B) Diversity of stories (inverse similarity) over time. The horizontal axis represents the 25 iterations, grouped into five sets of five iterations each. Error bars represent one standard deviation, computed across participants. (C-D) Creativity and diversity gain: The improvement in measured creativity and diversity from the first iteration to the last.

Displays outcomes for mean creativity and diversity across three conditions over iterations.

| label | value |
|---|---|
| iterations | 25 |
| sets | five |
| iterations each | five |

Numbers found on the page: 1/1.

### Figure 3 (p. 5) — UMAP projection of the shared semantic embedding space, highlighting word clouds for specific clusters.

Displays semantic similarities and clusters of generated stories using a UMAP projection.

### Figure 4 (p. 6) — Term dynamics by condition: Words are plotted along the horizontal axis, and generations are plotted along the vertical axis. A circle at position (x, y) indicates that the word x was used in a story at iteration y. A line denotes that the corresponding word was used by successive iterations. The size of the circle represents the frequency of the word’s appearance in the same iteration.

Shows term prevalence and dynamics across iterations for the experimental conditions.

### Numbers stated in the text

- p. 1 ✓ “A recent systematic review and metaanalysis of 106 experimental studies (Vaccaro et al., 2024) confirmed this divide, though, on average, human-AI teams arXiv:2502.17962v3 [cs.SI] 13 May” — Number of experimental studies included in a systematic review.
- p. 3 ✓ “In total, we recruited 879 human participants and conducted 996 calls to GPT-4o (Hurst et al., 2024), using the version released on September 3, 2024.” — Total count of human participants recruited and AI calls made.
- p. 3 ✓ “Particiapnts provided informed consent in accordance with an approved ethics protocol (Max Planck Ethics Council #202142), and were compensated at a rate of £9 per hour.” — Compensation rate for human participants and protocol number.
- p. 3 ✓ “We conducted large-scale online experiments on collective creativity, where participants (either human or AI) were embedded in a 5 ×5 social network and engaged in a creative storytelling task.” — Dimensions of the social network grid used for the experiments.
- p. 3 ✓ “Participants selected and modified stories from their neighbours in the network, and their creations were presented to other participants over 25 iterations (Figure 1A).” — Number of iterations stories were transmitted and modified.
- p. 3 ✓ “We compared three experimental conditions (Figure 1B): (1) human-only, where all nodes were occupied by human participants (N=625), (2) AI-only, where all nodes were simulated using GPT-4o (625 calls to the OpenAI API, and (3) human-AI, consisting of an equal distribution of human participants (N=254, 50%) and GPT-4o agents (50%).” — Sample sizes and participant composition across the three experimental conditions.
- p. 4 ✓ “To assess the quality of creations across conditions and iterations, we conducted a validation study with a separate group of 100 human participants.” — Sample size of human participants recruited for the validation study.
- p. 4 ✓ “Each participant was presented with a randomized selection of stories from all experimental conditions and iterations and asked to rate their creativity on a 5-point scale, ranging from 1 (not creative at all) to 5 (extremely creative).” — Scale range used by human raters to assess story creativity.
- p. 4 ✓ “The AI-only condition exhibited the highest creativity rating (M = 3.571, SD = 1.026, 95% CI: [3.491, 3.652]), significantly higher than both Human-only and Human-AI conditions ( p < .001).” — Creativity rating outcome and significance for the AI-only condition.
- p. 4 ✓ “The average creativity ratings in the Human-only condition ( M = 2.482, SD = 1.026, 95% CI: [2.389, 2.576]) were similar to the Human-AI condition (M = 2.327, SD = 1.159, 95% CI: [2.184, 2.576]; p < .001).” — Creativity rating outcomes for the Human-only and Human-AI conditions.
- p. 4 ✓ “Interestingly, AI-only and Human-AI networks consistently improved over time, showing a significantly positive gain by the end of the experiment (GPT: M = 0.464, SD = 0.154, p < 0.001, Human-AI: M = 0.264, SD = 0.175, p < 0.001), but Human-only networks did not improve over time (M = −0.133, SD = 0.067, p = 1.000) (Figure 2C).” — Creativity gains measured at the end of the experiment across conditions.
- p. 4 ✓ “Here, the AI-only condition exhibited the highest diversity ( M = 0.880, SD = 0.017, 95% CI: [0.859, 0.900]), followed by Human-AI (M = 0.860, SD = 0.043, 95% CI: [0.806, 0.913]), and Human-only, which showed the lowest diversity ( M = 0.823, SD = 0.019, 95% CI: [0.800, 0.900]).” — Diversity scores of collective creations across all three experimental conditions.
- p. 4 ✓ “Initially (iteration 1-5), stories in the AI-only network were the highest in creativity and diversity, but over iterations, diversity steadily declined, with a drop of M = −0.034, SD = 0.17, 95% CI: [-0.047, -0.021] (Figure 2D).” — Initial iterations and decline in diversity over time for the AI-only network.
- p. 4 ✓ “In contrast, the Human-AI network started with lower collective diversity (similar levels to Human-only) but exhibited the largest increase over time ( M = 0.098, SD = 0.039, 95% CI: [0.064, 0.131]), ultimately achieving the highest overall diversity score in the final iterations.” — Increase in collective diversity measured for the Human-AI network over time.

## c. The estimates mapped to the estimands

### E1 — In Collective Storytelling Task, AI-only network versus Human-only network on creativity ratings.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_est1 | main | text | Raw means |  | 2.482 | 1.026 |  | 3.571 | 1.026 |  |  |  |  |  |  |  |  | < .001 |  |  | p. 4 ✓ “The AI-only condition exhibited the highest creativity rating (M = 3.571, SD = 1.026, 95% CI: [3.491, 3.652]), significantly higher than both Human-only and Human-AI conditions ( p < .001). The average creativity ratings in the Human-only condition ( M = 2.482, SD = 1.026, 95% CI: [2.389, 2.576]) were similar to the Human-AI condition (M = 2.327, SD = 1.159, 95% CI: [2.184, 2.576]; p < .001).” |  |

*Why E1_est1 is the main estimate:* The text reports this as the main finding for creativity ratings across conditions.

### E2 — In Collective Storytelling Task, AI-only network versus Human-AI network on creativity ratings.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_est1 | main | text | Raw means |  | 2.327 | 1.159 |  | 3.571 | 1.026 |  |  |  |  |  |  |  |  | < .001 |  |  | p. 4 ✓ “The AI-only condition exhibited the highest creativity rating (M = 3.571, SD = 1.026, 95% CI: [3.491, 3.652]), significantly higher than both Human-only and Human-AI conditions ( p < .001). The average creativity ratings in the Human-only condition ( M = 2.482, SD = 1.026, 95% CI: [2.389, 2.576]) were similar to the Human-AI condition (M = 2.327, SD = 1.159, 95% CI: [2.184, 2.576]; p < .001).” |  |

*Why E2_est1 is the main estimate:* The text reports this as the main finding for creativity ratings across conditions.

### E3 — In Collective Storytelling Task, Human-AI network versus Human-only network on creativity ratings.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_est1 | main | text | Raw means |  | 2.482 | 1.026 |  | 2.327 | 1.159 |  |  |  |  |  |  |  |  | < .001 |  |  | p. 4 ✓ “The AI-only condition exhibited the highest creativity rating (M = 3.571, SD = 1.026, 95% CI: [3.491, 3.652]), significantly higher than both Human-only and Human-AI conditions ( p < .001). The average creativity ratings in the Human-only condition ( M = 2.482, SD = 1.026, 95% CI: [2.389, 2.576]) were similar to the Human-AI condition (M = 2.327, SD = 1.159, 95% CI: [2.184, 2.576]; p < .001).” |  |

*Why E3_est1 is the main estimate:* The text reports this as the main finding for creativity ratings across conditions.

### E4 — In Collective Storytelling Task, AI-only network versus Human-only network on diversity of stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_est1 | main | text | Raw means |  | 0.823 | 0.019 |  | 0.88 | 0.017 |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Here, the AI-only condition exhibited the highest diversity ( M = 0.880, SD = 0.017, 95% CI: [0.859, 0.900]), followed by Human-AI (M = 0.860, SD = 0.043, 95% CI: [0.806, 0.913]), and Human-only, which showed the lowest diversity ( M = 0.823, SD = 0.019, 95% CI: [0.800, 0.900]).” |  |

*Why E4_est1 is the main estimate:* Main results section reports the overall diversity ratings.

### E5 — In Collective Storytelling Task, Human-AI network versus Human-only network on diversity of stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_est1 | main | text | Raw means |  | 0.823 | 0.019 |  | 0.86 | 0.043 |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Here, the AI-only condition exhibited the highest diversity ( M = 0.880, SD = 0.017, 95% CI: [0.859, 0.900]), followed by Human-AI (M = 0.860, SD = 0.043, 95% CI: [0.806, 0.913]), and Human-only, which showed the lowest diversity ( M = 0.823, SD = 0.019, 95% CI: [0.800, 0.900]).” |  |

*Why E5_est1 is the main estimate:* Main results section reports the overall diversity ratings.

### E6 — In Collective Storytelling Task, AI-only network versus Human-AI network on diversity of stories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_est1 | main | text | Raw means |  | 0.86 | 0.043 |  | 0.88 | 0.017 |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Here, the AI-only condition exhibited the highest diversity ( M = 0.880, SD = 0.017, 95% CI: [0.859, 0.900]), followed by Human-AI (M = 0.860, SD = 0.043, 95% CI: [0.806, 0.913]), and Human-only, which showed the lowest diversity ( M = 0.823, SD = 0.019, 95% CI: [0.800, 0.900]).” |  |

*Why E6_est1 is the main estimate:* Main results section reports the overall diversity ratings.

### E7 — In Collective Storytelling Task, AI-only network versus Human-only network on creativity ratings, at Initial (iteration 1-5).

*No estimate mapped.*

### E8 — In Collective Storytelling Task, AI-only network versus Human-AI network on creativity ratings, at Initial (iteration 1-5).

*No estimate mapped.*

### E9 — In Collective Storytelling Task, AI-only network versus Human-only network on diversity of stories, at Initial (iteration 1-5).

*No estimate mapped.*

### E10 — In Collective Storytelling Task, AI-only network versus Human-AI network on diversity of stories, at Initial (iteration 1-5).

*No estimate mapped.*

### E11 — In Collective Storytelling Task, Human-AI network versus Human-only network on diversity of stories, at Initial (iteration 1-5).

*No estimate mapped.*

### E12 — In Collective Storytelling Task, Human-AI network versus AI-only network on diversity of stories, at Final iterations.

*No estimate mapped.*

### E13 — In Collective Storytelling Task, Human-AI network versus Human-only network on diversity of stories, at Final iterations.

*No estimate mapped.*

### E14 — In Collective Storytelling Task, AI-only network versus Descriptive baseline on creativity gain.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_est1 | main | text | Mean difference over time |  |  |  |  | 0.464 | 0.154 |  |  | 0.464 | mean_difference | points |  |  |  | < 0.001 |  |  | p. 4 ✓ “Interestingly, AI-only and Human-AI networks consistently improved over time, showing a significantly positive gain by the end of the experiment (GPT: M = 0.464, SD = 0.154, p < 0.001, Human-AI: M = 0.264, SD = 0.175, p < 0.001), but Human-only networks did not improve over time (M = −0.133, SD = 0.067, p = 1.000) (Figure 2C).” |  |

*Why E14_est1 is the main estimate:* Main text reporting creativity gains.

### E15 — In Collective Storytelling Task, Human-AI network versus Descriptive baseline on creativity gain.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_est1 | main | text | Mean difference over time |  |  |  |  | 0.264 | 0.175 |  |  | 0.264 | mean_difference | points |  |  |  | < 0.001 |  |  | p. 4 ✓ “Interestingly, AI-only and Human-AI networks consistently improved over time, showing a significantly positive gain by the end of the experiment (GPT: M = 0.464, SD = 0.154, p < 0.001, Human-AI: M = 0.264, SD = 0.175, p < 0.001), but Human-only networks did not improve over time (M = −0.133, SD = 0.067, p = 1.000) (Figure 2C).” |  |

*Why E15_est1 is the main estimate:* Main text reporting creativity gains.

### E16 — In Collective Storytelling Task, Human-only network versus Descriptive baseline on creativity gain.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_est1 | main | text | Mean difference over time |  |  |  |  | -0.133 | 0.067 |  |  | -0.133 | mean_difference | points |  |  |  | 1.000 |  |  | p. 4 ✓ “Interestingly, AI-only and Human-AI networks consistently improved over time, showing a significantly positive gain by the end of the experiment (GPT: M = 0.464, SD = 0.154, p < 0.001, Human-AI: M = 0.264, SD = 0.175, p < 0.001), but Human-only networks did not improve over time (M = −0.133, SD = 0.067, p = 1.000) (Figure 2C).” |  |

*Why E16_est1 is the main estimate:* Main text reporting creativity gains.

### E17 — In Collective Storytelling Task, AI-only network versus Descriptive baseline on diversity gain.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_est1 | main | text | Mean difference over time |  |  |  |  | -0.034 | 0.17 |  |  | -0.034 | mean_difference | inverse mean cosine similarity |  | [-0.047, -0.021] |  |  |  |  | p. 4 ✓ “Initially (iteration 1-5), stories in the AI-only network were the highest in creativity and diversity, but over iterations, diversity steadily declined, with a drop of M = −0.034, SD = 0.17, 95% CI: [-0.047, -0.021] (Figure 2D).” |  |

*Why E17_est1 is the main estimate:* Main text reporting diversity gains.

### E18 — In Collective Storytelling Task, Human-AI network versus Descriptive baseline on diversity gain.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_est1 | main | text | Mean difference over time |  |  |  |  | 0.098 | 0.039 |  |  | 0.098 | mean_difference | inverse mean cosine similarity |  | [0.064, 0.131] |  |  |  |  | p. 4 ✓ “In contrast, the Human-AI network started with lower collective diversity (similar levels to Human-only) but exhibited the largest increase over time ( M = 0.098, SD = 0.039, 95% CI: [0.064, 0.131]), ultimately achieving the highest overall diversity score in the final iterations.” |  |

*Why E18_est1 is the main estimate:* Main text reporting diversity gains.

### E19 — In Collective Storytelling Task, Human-AI network versus AI-only network on diversity gain.

*No estimate mapped.*

### E20 — In Collective Storytelling Task, Human-AI network versus Human-only network on diversity gain.

*No estimate mapped.*

### Estimands without a number

- E7: The text states the AI-only network was highest in creativity initially but prints no number.
- E8: The text states the AI-only network was highest in creativity initially but prints no number.
- E9: The text mentions diversity in the initial iterations but prints no numbers for the comparison.
- E10: The text mentions diversity in the initial iterations but prints no numbers for the comparison.
- E11: The text mentions diversity in the initial iterations but prints no numbers for the comparison.
- E12: The text describes diversity in the final iterations but prints no numbers.
- E13: The text describes diversity in the final iterations but prints no numbers.
- E19: Figure 2 plots the diversity gain differences but does not print the numbers.
- E20: Figure 2 plots the diversity gain differences but does not print the numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 3 ✓) |
| period_start_month | null |
| period_end_year | 2024 (p. 3 ✓) |
| period_end_month | null |
| sample_size | 879 (p. 3 ✓) |
| preregistered | "not_stated" (p. 3 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 3 ✓) |
| focus_topic | "substitute_complement" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "creative storytelling task" |
| task_label | "writing_editing" (p. 3 ✓) |
| soc_major_group | "27" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-only network" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "human participants" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["UK"] (p. 3 ✓) |
| n_arm | 625 (p. 3 ✓) |
| arm_description | "All nodes in the network were occupied by human participants." (p. 3 ✓) |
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
| arm_label | "AI-only network" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "GPT-4o agents" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 625 (p. 3 ✓) |
| arm_description | "All nodes in the network were simulated using GPT-4o." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Human-AI network" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "human participants and GPT-4o agents" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["UK"] (p. 3 ✓) |
| n_arm | 254 (p. 3 ✓) |
| arm_description | "Equal distribution of human participants and GPT-4o agents (50% each)." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 3 ✓) |
| ai_role | "ai_as_counterpart" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Descriptive baseline" |
| is_baseline | true |
| control_type | "none" (p. 4 ✓) |
| sample_population | "Stories" (p. 3 ✓) |
| sample_population_type | "other" [proposed: stories] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Zero change over time (used as a reference for within-group gain estimates)." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 4 arm(s), 17 result row(s) (6 reference-arm rows, 17 marked main). Quotes found: 93/93.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Creativity ratings | full sample |  | reference | ✓ |  | 2.482 | 1.026 |  |  |  | text |
| T1 | T1 | C | Creativity ratings | full sample |  | main | ✓ |  | 3.571 | 1.026 |  |  | < .001 | text |
| T1 | T2 |  | Creativity ratings | full sample |  | reference | ✓ |  | 2.327 | 1.159 |  |  |  | text |
| T1 | T1 | T2 | Creativity ratings | full sample |  | main | ✓ |  | 3.571 | 1.026 |  |  | < .001 | text |
| T1 | T2 | C | Creativity ratings | full sample |  | main | ✓ |  | 2.327 | 1.159 |  |  | < .001 | text |
| T1 | C |  | Diversity of stories | full sample |  | reference | ✓ |  | 0.823 | 0.019 |  |  |  | text |
| T1 | T1 | C | Diversity of stories | full sample |  | main | ✓ |  | 0.88 | 0.017 |  |  |  | text |
| T1 | T2 | C | Diversity of stories | full sample |  | main | ✓ |  | 0.86 | 0.043 |  |  |  | text |
| T1 | T2 |  | Diversity of stories | full sample |  | reference | ✓ |  | 0.86 | 0.043 |  |  |  | text |
| T1 | T1 | T2 | Diversity of stories | full sample |  | main | ✓ |  | 0.88 | 0.017 |  |  |  | text |
| T1 | C2 |  | Creativity gain | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Creativity gain | full sample |  | main | ✓ |  | 0.464 | 0.154 |  |  | < 0.001 | text |
| T1 | T2 | C2 | Creativity gain | full sample |  | main | ✓ |  | 0.264 | 0.175 |  |  | < 0.001 | text |
| T1 | C | C2 | Creativity gain | full sample |  | main | ✓ |  | -0.133 | 0.067 |  |  | 1.000 | text |
| T1 | C2 |  | Diversity gain | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Diversity gain | full sample |  | main | ✓ |  | -0.034 | 0.17 |  |  |  | text |
| T1 | T2 | C2 | Diversity gain | full sample |  | main | ✓ |  | 0.098 | 0.039 |  |  |  | text |

### Checks: 0 failing, 13 warnings

- **warn** `tasks[0].arms` several_baselines: 2 reference arms and rows compared with a non-reference arm: ['T2']
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O2
- **info** `estimates[E14_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E15_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E16_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E17_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E18_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 4 of 4
- estimands: 20 in both runs, 0 only here, 0 only in r2
- estimates: 11 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 10/14, tasks 3/4, arms 32/32
- design cells over 0 runs and the primary: 44 agree, 6 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.unit_of_analysis`: 'other' by 2 of 3 readings; also individual (1)
- `study.period_start_year`: None by 2 of 3 readings; also 2024 (1)
- `study.period_end_year`: None by 2 of 3 readings; also 2024 (1)
- `study.incentivized`: 'no' by 2 of 3 readings; also not_stated (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also substitute_complement (1)
- `tasks[0].task_label`: 'writing_editing' by 2 of 3 readings; also thinking_creatively (1)
