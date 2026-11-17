# Split extraction, a trial — Human direction drives creativity with large language models (499475fb7ae5)

Four passes run 2026-11-17 07:57 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 64,467 input and 90,218 output tokens, about $1.21. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Sample 1 Title generation | Participants generated a creative title for a short story excerpt in a within-subjects design crossing LLM chat versus solo conditions. | Prolific participants | p. 16 ✓ “generating a creative title for a short story excerpt (literary creativity)” |
| T2 | Sample 1 Design solutions | Participants designed a solution to help people with mobility impairments navigate stairs in a within-subjects design. | Prolific participants | p. 16 ✓ “designing a solution to help people with mobility impairments navigate stairs (technical creativity)” |
| T3 | Sample 2 Personal writing | Participants completed four personal writing tasks (social media post, product review, business pitch, and personal challenge response) with ChatGPT. | Prolific participants | p. 17 ✓ “Participants (IV = 205; 195 with complete individual difference data, Prolific) completed four personal writing tasks with ChatGPT” |
| T4 | Sample 3 Personal writing | Participants completed three personal writing tasks (social media post, business pitch, and personal challenge response) with Google Gemini. | Prolific participants | p. 17 ✓ “Participants (N = 157 after exclusions, Prolific) completed three personal writing tasks with Google Gemini in a within-subjects design” |
| T5 | Sample 4 Naturalistic chats | Analysis of real-world ChatGPT creative conversations drawn from the WildChat-1M public corpus. | WildChat users | p. 17 ✓ “We analyzed 6,290 creative conversations from 2,053 unique users drawn from WildChat1M (Zhao et al., 2024), a public corpus of real-world ChatGPT interactions” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | Solo | Completed the creative tasks solo without AI assistance | Prolific participants | 234 | p. 16 ✓ “Participants (NV = 234, Prolific) completed two creative tasks” | p. 16 ✓ “in a within-subjects design crossing task with condition (LLM chat vs. solo).” |
| T1 | T1, T2 |  |  | LLM Chat | Access to GPT-4o to collaborate on the creative tasks | Prolific participants | 234 | p. 16 ✓ “Participants (NV = 234, Prolific) completed two creative tasks” | p. 16 ✓ “In the chat condition, participants used GPT-4o through a custom browser-based conversation interface for human-LLM collaboration.” |
| C2 | T1, T2 | yes | none | Sample 1 No Comparison | Reference arm for single-group associative estimates within Sample 1 | Prolific participants | 234 | p. 16 ✓ “Participants (NV = 234, Prolific) completed two creative tasks” | p. 16 ✓ “Participants (NV = 234, Prolific) completed two creative tasks” |
| C3 | T3 | yes | none | Sample 2 No Comparison | Reference arm for single-group associative estimates within Sample 2 | Prolific participants | 205 | p. 17 ✓ “Participants (IV = 205; 195 with complete individual difference data, Prolific) completed four personal writing tasks with ChatGPT” | p. 17 ✓ “Participants (IV = 205; 195 with complete individual difference data, Prolific) completed four personal writing tasks with ChatGPT” |
| T2 | T3 |  |  | ChatGPT Writing | Access to ChatGPT for four personal writing tasks | Prolific participants | 205 | p. 17 ✓ “Participants (IV = 205; 195 with complete individual difference data, Prolific) completed four personal writing tasks with ChatGPT” | p. 17 ✓ “Participants (IV = 205; 195 with complete individual difference data, Prolific) completed four personal writing tasks with ChatGPT” |
| C4 | T4 | yes | none | Sample 3 No Comparison | Reference arm for single-group associative estimates within Sample 3 | Prolific participants | 157 | p. 17 ✓ “Participants (N = 157 after exclusions, Prolific) completed three personal writing tasks with Google Gemini” | p. 17 ✓ “Participants (N = 157 after exclusions, Prolific) completed three personal writing tasks with Google Gemini in a within-subjects design” |
| T3 | T4 |  |  | Gemini Writing | Access to Google Gemini for three personal writing tasks | Prolific participants | 157 | p. 17 ✓ “Participants (N = 157 after exclusions, Prolific) completed three personal writing tasks with Google Gemini” | p. 17 ✓ “Participants (N = 157 after exclusions, Prolific) completed three personal writing tasks with Google Gemini in a within-subjects design” |
| C5 | T5 | yes | none | Sample 4 No Comparison | Reference arm for single-group associative estimates within Sample 4 | WildChat users | 1941 | p. 18 ✓ “predictive and discriminant validity analyses were conducted on the subset of 1,941 unique users with at least one scorable product turn.” | p. 18 ✓ “predictive and discriminant validity analyses were conducted on the subset of 1,941 unique users with at least one scorable product turn.” |
| T4 | T5 |  |  | WildChat Interactions | Naturalistic interactions engaging creatively with ChatGPT | WildChat users | 1941 | p. 18 ✓ “predictive and discriminant validity analyses were conducted on the subset of 1,941 unique users with at least one scorable product turn.” | p. 18 ✓ “predictive and discriminant validity analyses were conducted on the subset of 1,941 unique users with at least one scorable product turn.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Product creativity | 10-50 scale | up | performance | rating | productivity_quality | output | Scored separately by three additional LLMs on a 10-50 scale anchored by novelty and effectiveness | p. 16 ✓ “Product creativity—the quality of the final ideas or writing produced in each task—was scored separately by three additional LLMs” |
| O2 | Creative Direction (CD) | 1-5 scale | up | behaviour |  | other | worker | Automated scoring by an ensemble of three LLMs interpreting process behaviors from chat transcripts | p. 15 ✓ “Creative Direction (CD) was scored on a 1-5 scale from observable chat transcripts” |
| O3 | Output similarity (homogenization) | pairwise cosine similarity | down | performance | other | output_diversity | output | Mean pairwise cosine similarity of sentence-transformer embeddings to all other participants | p. 18 ✓ “We computed each participant’s mean pairwise similarity to all other participants within their respective CD group in the same task.” |
| O4 | Interaction quantity | turn count | neutral | behaviour |  | adoption_usage | worker | Number of conversational interactions or turns measured from the chat logs | p. 9 ✓ “CD predicted creativity after controlling for the number of interactions (partial r = .20, p = .002)” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  |  | In Sample 1 Title generation, LLM Chat versus Solo on Product creativity, for full sample. | p. 10 ✓ “We found LLM-assisted outputs were rated substantially more creative than solo outputs on both tasks (title generation: paired-samples d, = 0.82; design solutions: paired-samples d, = 2.03; both p < .001)” |
| E2 | T2 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  |  | In Sample 1 Design solutions, LLM Chat versus Solo on Product creativity, for full sample. | p. 10 ✓ “We found LLM-assisted outputs were rated substantially more creative than solo outputs on both tasks (title generation: paired-samples d, = 0.82; design solutions: paired-samples d, = 2.03; both p < .001)” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Sample 1 Title generation, LLM Chat versus Solo on Output similarity (homogenization), for full sample. | p. 10 ✓ “LLM-assisted titles were more diverse than solo titles (.255 vs. .297, d = - 0.25).” |
| E4 | T2 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Sample 1 Design solutions, LLM Chat versus Solo on Output similarity (homogenization), for full sample. | p. 10 ✓ “chat outputs were substantially more homogenized than solo outputs (mean pairwise cosine similarity: .500 vs. .338, d = 1.10)” |
| E5 | T1 | T1 vs C2 | O1 | full sample |  | other |  | Figure 2 | In Sample 1 Title generation, LLM Chat versus Sample 1 No Comparison on Product creativity, for full sample. | p. 7 ✓ “The effect was consistent in magnitude: person-level r = .28 in Sample 1 (N = 234; two creative tasks with ChatGPT)” |
| E6 | T3 | T2 vs C3 | O1 | full sample |  | other |  | Figure 2 | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample. | p. 7 ✓ “r = .26 in Sample 2 (N = 205; four writing tasks with ChatGPT)” |
| E7 | T4 | T3 vs C4 | O1 | full sample |  | other |  | Figure 2 | In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Product creativity, for full sample. | p. 7 ✓ “r = .36 in Sample 3 (N = 157; preregistered replication with Google Gemini)” |
| E8 | T5 | T4 vs C5 | O1 | full sample |  | other |  | Figure 2 | In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Product creativity, for full sample. | p. 7 ✓ “and r = .28 in Sample 4 (WildChat; N” |
| E9 | T1 | T1 vs C2 | O1 | full sample |  | other |  |  | In Sample 1 Title generation, LLM Chat versus Sample 1 No Comparison on Product creativity, for full sample. | p. 9 ✓ “In Sample 1, CD predicted creativity after controlling for the number of interactions (partial r = .20, p = .002)” |
| E10 | T3 | T2 vs C3 | O1 | full sample |  | other |  |  | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample. | p. 9 ✓ “Sample 2 showed the same pattern: CD remained significant (partial r = .20, p = .004), interaction quantity did not (partial r = .07, p > .05).” |
| E11 | T4 | T3 vs C4 | O1 | full sample |  | other |  |  | In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Product creativity, for full sample. | p. 9 ✓ “Sample 3 (Gemini) partially replicated this pattern: CD predicted creativity after controlling for turns (partial r = .26, p = .001)” |
| E12 | T5 | T4 vs C5 | O1 | full sample |  | other |  |  | In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Product creativity, for full sample. | p. 9 ✓ “CD predicted creativity above and beyond turn count in this naturalistic dataset (partial r = .28, p < .001).” |
| E13 | T3 | T2 vs C3 | O3 | high vs low CD |  | other |  |  | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Output similarity (homogenization), for high vs low CD. | p. 11 ✓ “The effect was strongest in the personal challenge task (d = 0.97, p < .001), social media post (d = 0.72, p < .001), and business pitch” |
| E14 | T4 | T3 vs C4 | O3 | above and below the task-level median CD |  | other |  |  | In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Output similarity (homogenization), for above and below the task-level median CD. | p. 11 ✓ “participants above the task-level median CD produced outputs with significantly lower within-group pairwise similarity than those below the median in 2 of 3 tasks” |
| E15 | T5 | T4 vs C5 | O3 | full sample |  | other |  |  | In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Output similarity (homogenization), for full sample. | p. 11 ✓ “after accounting for repeat users in Sample 4, the pooled association between CD and output similarity was nonsignificant (d = 0.06, p = .31” |
| E16 | T1 | T1 vs C2 | O2 | full sample |  | none |  | Figure 4 | In Sample 1 Title generation, LLM Chat versus Sample 1 No Comparison on Creative Direction (CD), for full sample. | p. 11 ✓ “Person-level mean CD was lowest in the two controlled ChatGPT studies (Sample 1: M = 1.71, SD = 0.64” |
| E17 | T3 | T2 vs C3 | O2 | full sample |  | none |  | Figure 4 | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Creative Direction (CD), for full sample. | p. 11 ✓ “Sample 1: M = 1.71, SD = 0.64; Sample 2: M = 2.12, SD = 0.82), higher in” |
| E18 | T4 | T3 vs C4 | O2 | full sample |  | none |  | Figure 4 | In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Creative Direction (CD), for full sample. | p. 11 ✓ “higher in the preregistered Gemini replication (Sample 3: M = 2.66, SD = 0.89)” |
| E19 | T5 | T4 vs C5 | O2 | full sample |  | none |  | Figure 4 | In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Creative Direction (CD), for full sample. | p. 12 ✓ “LLM CREATIVITY 12 naturalistic WildChat use (Sample 4: M = 3.30, SD = 0.89” |
| E20 | T3 | T2 vs C3 | O2 | full sample |  | other |  | Figure 3 | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Creative Direction (CD), for full sample. | p. 9 ✓ “a composite measure of intelligence (g; fluid reasoning, vocabulary, and category fluency) positively predicted CD (r = .35, p < .001)” |
| E21 | T3 | T2 vs C3 | O2 | full sample |  | other |  | Figure 3 | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Creative Direction (CD), for full sample. | p. 9 ✓ “as did a composite measure of creative ability (c; scientific ideation, design, drawing, and metaphor generation; r = .26, p < .001).” |
| E22 | T3 | T2 vs C3 | O1 | full sample |  | other |  | Figure 3 | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample. | p. 10 ✓ “For intelligence, the indirect effect was a * b = 0.053 (95% CI [0.005, 0.110}), accounting for 14.1% of the total effect” |
| E23 | T3 | T2 vs C3 | O1 | full sample |  | other |  | Figure 3 | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample. | p. 10 ✓ “For creative ability, the indirect effect was a X b = 0.043 (95% CI [0.012, 0.091]), accounting for 10.2% of the total effect” |
| E24 | T3 | T2 vs C3 | O1 | full sample |  | other |  |  | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample. | p. 8 ✓ “the latent correlation between CD and product creativity was r = .30 (p < .001), confirming that the association” |
| E25 | T5 | T4 vs C5 | O1 | full sample |  | other |  |  | In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Product creativity, for full sample. | p. 9 ✓ “In Sample 4 (WildChat), turn count alone was unrelated to creativity (r = 01, p > .05)” |
| E26 | T1 | T1 vs C2 | O1 | full sample |  | other |  |  | In Sample 1 Title generation, LLM Chat versus Sample 1 No Comparison on Product creativity, for full sample. | p. 9 ✓ “while interaction quantity did not predict creativity beyond CD (partial r = .09, p > .05).” |
| E27 | T3 | T2 vs C3 | O1 | full sample |  | other |  |  | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample. | p. 9 ✓ “interaction quantity did not (partial r = .07, p > .05).” |
| E28 | T4 | T3 vs C4 | O1 | full sample |  | other |  |  | In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Product creativity, for full sample. | p. 9 ✓ “but turns also contributed independently (partial r = .24, p = .002), suggesting that interaction quantity” |

## b. The exhibits as printed

### Table 1 (p. 6) — Illustrative examples of high and low Creative Direction from Sample 2.

Cells found on the page: 0/0 (empty).

| Delegators (CD = 1.0) | Directors (CD = 4.0-5.0) |
|---|---|
| “Give me an interesting story of something that has happened to me” | “Write a post about a mother crow teaching her [SBdgling to Ly, the [tadgling getting stuck ona roof, and the mother bringing it food” |
| “How do | write something creative” | “That’s making it light and a joke, it was scary and serious” |
| “What is a good business that needs to exist that | can pitch” | “Add athunderstorm” ... “and a funny park mascot” |
| “What can | talk about if | can’t think of anything” | “Make sure to emphasize the mother’s protective nature” |

*Notes:* Note. Real user messages from Sample 2, lightly trimmed for length.

### Figure 1 (p. 7) — Validation of automated scoring against trained human raters in Sample 2. Each point represents one response. (A) Agreement between the LLM ensemble and human consensus for Creative Direction (r = .89). (B) Convergence between human product-creativity ratings and LLM product scores (r = .60).

Scatter plots showing the correlation between LLM ensemble scoring and human consensus for Creative Direction, and between LLM creativity scores and human creativity ratings.

| label | value |
|---|---|
| LLM CD rating (mean of 3 models) | 5 |
| LLM CD rating (mean of 3 models) | 4 |
| LLM CD rating (mean of 3 models) | 3 |
| LLM CD rating (mean of 3 models) | 2 |
| LLM CD rating (mean of 3 models) | 1 |
| LLM creativity score (mean of 3 models) | 25 |
| LLM creativity score (mean of 3 models) | 20 |
| LLM creativity score (mean of 3 models) | 15 |
| LLM creativity score (mean of 3 models) | 10 |
| Human CD rating (mean of 5 raters) | 1 |
| Human CD rating (mean of 5 raters) | 2 |
| Human CD rating (mean of 5 raters) | 3 |
| Human CD rating (mean of 5 raters) | 4 |
| Human CD rating (mean of 5 raters) | 5 |
| Human creativity rating (mean of 5 raters) | 1 |
| Human creativity rating (mean of 5 raters) | 2 |
| Human creativity rating (mean of 5 raters) | 3 |
| Human creativity rating (mean of 5 raters) | 4 |
| Human creativity rating (mean of 5 raters) | 5 |

Numbers found on the page: 19/19.

### Figure 2 (p. 8) — Associations between Creative Direction and product creativity across four samples. Points show sample-specific correlations with 95% confidence intervals; the diamond shows the fixed-effects meta-analytic summary (r = .28, 95% CI [.25, .32], N = 2,537).

Forest plot depicting associations between Creative Direction and product creativity for four individual samples and their meta-analytic summary.

| label | value |
|---|---|
| S1: ChatGPT idea generation | r = 0.28 [0.15, 0.39] N = 234 |
| S2: ChatGPT personal writing | r = 0.26 [0.13, 0.38] N = 205 |
| S3: Gemini, preregistered | r = 0.36 [0.21, 0.49] N = 157 |
| S4: WildChat, naturalistic | r = 0.28 [0.24, 0.32] N = 1,941 |
| Fixed-effects summary | r = 0.28 [0.25, 0.32] N = 2,537 |
| Pearson r (person-level) | 0.0 |
| Pearson r (person-level) | 0.2 |
| Pearson r (person-level) | 0.4 |
| Pearson r (person-level) | 0.6 |
| Pearson r (person-level) | 0.8 |

Numbers found on the page: 8/10.

### Figure 3 (p. 10) — Creative Direction partially mediated the links between intelligence (g), creative ability (c), and product creativity in Sample 2. Path coefficients are standardized. Indirect effects were estimated with 10,000 bias-corrected bootstrap resamples.

Diagram illustrating structural mediation models of intelligence and creative ability on product creativity via creative direction.

### Figure 4 (p. 12) — Distributions of person-level Creative Direction across the four samples. Scores increased from the controlled online studies to the more naturalistic WildChat setting, where users showed the highest direction overall.

Density plots showing the distributions of person-level Creative Direction scores for four different samples.

| label | value |
|---|---|
| S1: ChatGPT, idea generation | (M = 1.71, N = 234) |
| S2: ChatGPT, personal writing | (M = 2.13, N = 205) |
| S3: Gemini, preregistered | (M = 2.66, N = 157) |
| S4: WildChat, naturalistic | (M = 3.30, N = 1941) |
| Creative Direction (person-level mean) | 1.0 |
| Creative Direction (person-level mean) | 1.5 |
| Creative Direction (person-level mean) | 2.0 |
| Creative Direction (person-level mean) | 2.5 |
| Creative Direction (person-level mean) | 3.0 |
| Creative Direction (person-level mean) | 3.5 |
| Creative Direction (person-level mean) | 4.0 |
| Creative Direction (person-level mean) | 4.5 |
| Creative Direction (person-level mean) | 5.0 |

Numbers found on the page: 13/13.

### Numbers stated in the text

- p. 5 ✓ “We apply this framework across four samples varying in ecological context, scale, and model: two controlled experiments in which participants used ChatGPT for creative writing and problem solving (NV = 234 and 205), a preregistered replication with Google Gemini (N = 157), and over 6,000 naturalistic creative chats from the WildChat corpus (Zhao et al., 2024” — Sample sizes of the four included studies.
- p. 5 ✓ “In all samples, CD robustly predicted creative performance (meta-analytic r = .28) beyond simply how much people interacted with the model.” — Meta-analytic effect size of creative direction on performance.
- p. 6 ✓ “Regarding reliability, inter-model agreement was high across all four samples: ICC(2,k) = .915 [.900, .930] in Sample 1, .921 [.910, .930] in Sample 2, .930 [.920, .940] in Sample 3, and .846 [.690, .910] in Sample 4 (SI Appendix, Table $3” — Inter-model agreement scores for LLM ratings.
- p. 6 ✓ “To validate the automated scores against human judgment, five trained raters independently scored all Sample 2 chat transcripts (NV = 656; 4 personal writing tasks) for creative direction, using the same 1-5 scale as the LLM classifiers” — Sample size for human rater validation in Sample 2.
- p. 6 ✓ “Of the 820 possible task observations (205 participants * 4 tasks), 656 yielded chat transcripts with at least one user message and were scored for Creative Direction; 655 of those also had complete product ratings.” — Number of usable chat transcripts and complete product ratings in Sample 2.
- p. 7 ✓ “The mean of five human ratings and the mean of three LLM ratings were strongly correlated at the item level (r = .89, p < .001) and at the participant level (r = .94, p < .001), demonstrating that the LLM raters closely recover human judgment of CD in chat transcripts.” — Correlation between human and LLM ratings for Creative Direction.
- p. 7 ✓ “A separate panel of five human raters scored product creativity (originality /effectiveness of the final ideas or writing) for 655 responses with complete product ratings on a 1-5 scale, converging with LLM product scores at r = .60 (item level) and r = .69 (participant level), both p < .001, further supporting the validity of automated scoring for subsequent analyses (Figure 1).” — Correlation between human and LLM ratings for product creativity.
- p. 8 ✓ “Despite these differences, a fixed-effects meta-analysis yielded a summary effect of r = .28 [.25, .32], N = 2,537, confirming a reliable association between human direction and creative outcomes with LLMs (Figure 2).” — Fixed-effects meta-analytic summary of the effect of creative direction.
- p. 8 ✓ “The model showed acceptable fit (CFI = .968, TLI = .958, RMSEA = .085; see SI Appendix for full model), and the latent correlation between CD and product creativity was r = .30 (p < .001), confirming that the association between creative direction and product creativity holds when both are assessed entirely by human raters.” — CFA model fit and latent correlation between human-rated CD and product creativity.
- p. 9 ✓ “In Sample 1, CD predicted creativity after controlling for the number of interactions (partial r = .20, p = .002), while interaction quantity did not predict creativity beyond CD (partial r = .09, p > .05).” — Partial correlations for CD and interaction quantity predicting creativity in Sample 1.
- p. 9 ✓ “Sample 2 showed the same pattern: CD remained significant (partial r = .20, p = .004), interaction quantity did not (partial r = .07, p > .05).” — Partial correlations for CD and interaction quantity in Sample 2.
- p. 9 ✓ “Sample 3 (Gemini) partially replicated this pattern: CD predicted creativity after controlling for turns (partial r = .26, p = .001), but turns also contributed independently (partial r = .24, p = .002), suggesting that interaction quantity may carry more substantive variance with a different LLM.” — Partial correlations for CD and turns in Sample 3.
- p. 9 ✓ “In Sample 4 (WildChat), turn count alone was unrelated to creativity (r = .01, p > .05), and CD predicted creativity above and beyond turn count in this naturalistic dataset (partial r = .28, p < .001).” — Partial correlations for CD and turn count in Sample 4.
- p. 9 ✓ “Indeed, in Sample 2 (n = 195 with complete data), a composite measure of intelligence (g; fluid reasoning, vocabulary, and category fluency) positively predicted CD (r = .35, p < .001), as did a composite measure of creative ability (c; scientific ideation, design, drawing, and metaphor generation; r = .26, p < .001).” — Correlations between intelligence, creative ability, and Creative Direction in Sample 2.
- p. 10 ✓ “For intelligence, the indirect effect was a * b = 0.053 (95% CI [0.005, 0.110]), accounting for 14.1% of the total effect.” — Indirect effect of intelligence on creativity through Creative Direction.
- p. 10 ✓ “For creative ability, the indirect effect was aX b = 0.043 (95% CI [0.012, 0.091]), accounting for 10.2% of the total effect (SI Appendix, Table $7; Figure 3” — Indirect effect of creative ability on creativity through Creative Direction.
- p. 10 ✓ “We found LLM-assisted outputs were rated substantially more creative than solo outputs on both tasks (title generation: paired-samples d, = 0.82; design solutions: paired-samples d, = 2.03; both p < .001), replicating prior work showing creativity gains with generative AI (Doshi & Hauser, 2024).” — Effect of LLM assistance on creativity in title generation and design tasks.
- p. 10 ✓ “In the open-ended design task—where 48% of participants fully delegated to the LLM—chat outputs were substantially more homogenized than solo outputs (mean pairwise cosine similarity: .500 vs. .338, d = 1.10), consistent with the homogenization effect (Doshi & Hauser, 2024).” — Homogenization effect in the design task.
- p. 10 ✓ “In the title task—where participants interpreted a story excerpt and exercised more creative direction—the pattern reversed: LLM-assisted titles were more diverse than solo titles (.255 vs. .297, d = - 0.25).” — Diversification effect in the title task.
- p. 11 ✓ “The effect was strongest in the personal challenge task (d = 0.97, p < .001), social media post (d = 0.72, p < .001), and business pitch (d = 0.54, p = .002).” — Effect sizes of CD on output distinctiveness across three tasks.
- p. 11 ✓ “The preregistered replication (Sample 3, Gemini) confirmed this pattern: participants above the task-level median CD produced outputs with significantly lower within-group pairwise similarity than those below the median in 2 of 3 tasks—business pitch (d = 0.65, p < .001) and personal challenge (d = 0.48, p = .007)—replicating the diversifying effect of creative direction with a different LLM.” — Diversifying effect of creative direction in Sample 3.
- p. 11 ✓ “Notably, this diversifying effect did not generalize to naturalistic settings: after accounting for repeat users in Sample 4, the pooled association between CD and output similarity was nonsignificant (d = 0.06, p = .31; SI Appendix)—despite the previously reported effect of CD predicting individual creativity (r = .28).” — Association between CD and output similarity in the naturalistic sample.
- p. 16 ✓ “Participants (NV = 234, Prolific) completed two creative tasks—generating a creative title for a short story excerpt (literary creativity) and designing a solution to help people with mobility impairments navigate stairs (technical creativity)—in a within-subjects design crossing task with condition (LLM chat vs. solo” — Sample size and study design for Sample 1.
- p. 17 ✓ “Participants (IV = 205; 195 with complete individual difference data, Prolific) completed four personal writing tasks with ChatGPT: social media post, product review, business pitch, and personal challenge response” — Sample size and tasks for Sample 2.
- p. 17 ✓ “Participants (N = 157 after exclusions, Prolific) completed three personal writing tasks with Google Gemini in a within-subjects design: social media post, business pitch, and personal challenge response.” — Sample size and tasks for Sample 3.
- p. 17 ✓ “We analyzed 6,290 creative conversations from 2,053 unique users drawn from WildChat-1M (Zhao et al., 2024), a public corpus of real-world ChatGPT interactions.” — Number of conversations and unique users in Sample 4.
- p. 17 ✓ “Of these 6,290 conversations, 5,772 yielded a valid LLM-identified product turn and were retained for product-creativity analyses; the remainder were excluded when no scorable” — Number of conversations retained for product-creativity analyses in Sample 4.
- p. 18 ✓ “Predictive and discriminant validity analyses were conducted on the subset of 1,941 unique users with at least one scorable product turn.” — Number of unique users retained for validity analyses.

## c. The estimates mapped to the estimands

### E1 — In Sample 1 Title generation, LLM Chat versus Solo on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | text | Paired-samples t-test |  |  |  |  |  |  |  | 0.82 | 0.82 | standardized_difference |  |  |  |  | < .001 |  |  | p. 10 ✓ “We found LLM-assisted outputs were rated substantially more creative than solo outputs on both tasks (title generation: paired-samples d, = 0.82; design solutions: paired-samples d, = 2.03; both p < .001)” |  |

*Why E1_main is the main estimate:* Main effect of AI access on product creativity in Sample 1 title generation task.

### E2 — In Sample 1 Design solutions, LLM Chat versus Solo on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | text | Paired-samples t-test |  |  |  |  |  |  |  | 2.03 | 2.03 | standardized_difference |  |  |  |  | < .001 |  |  | p. 10 ✓ “We found LLM-assisted outputs were rated substantially more creative than solo outputs on both tasks (title generation: paired-samples d, = 0.82; design solutions: paired-samples d, = 2.03; both p < .001)” |  |

*Why E2_main is the main estimate:* Main effect of AI access on product creativity in Sample 1 design solutions task.

### E3 — In Sample 1 Title generation, LLM Chat versus Solo on Output similarity (homogenization), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | text | Paired-samples comparison |  | 0.297 |  |  | 0.255 |  |  | - 0.25 | -0.25 | standardized_difference |  |  |  |  |  |  |  | p. 10 ✓ “In the title task—where participants interpreted a story excerpt and exercised more creative direction—the pattern reversed: LLM-assisted titles were more diverse than solo titles (.255 vs. .297, d = - 0.25).” |  |

*Why E3_main is the main estimate:* Main effect of AI access on output similarity (diversification) in the title generation task.

### E4 — In Sample 1 Design solutions, LLM Chat versus Solo on Output similarity (homogenization), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | text | Paired-samples comparison |  | 0.338 |  |  | 0.5 |  |  | 1.10 | 1.1 | standardized_difference |  |  |  |  |  |  |  | p. 10 ✓ “In the open-ended design task—where 48% of participants fully delegated to the LLM—chat outputs were substantially more homogenized than solo outputs (mean pairwise cosine similarity: .500 vs. .338, d = 1.10)” |  |

*Why E4_main is the main estimate:* Main effect of AI access on output similarity (homogenization) in the open-ended design task.

### E5 — In Sample 1 Title generation, LLM Chat versus Sample 1 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Figure 2, row S1: ChatGPT idea generation | Pearson correlation |  |  |  |  |  |  | 234 | 0.28 | 0.28 | other |  |  | [0.15, 0.39] |  |  |  |  | p. 12 ✓ “S1: ChatGPT, idea generation (M = 1.71, N = 234” | p. 7 ✓ “person-level r = .28 in Sample 1 (N = 234; two creative tasks with ChatGPT)” |

*Why E5_main is the main estimate:* Main associative estimate presented in Figure 2 for Sample 1.

### E6 — In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Figure 2, row S2: ChatGPT personal writing | Pearson correlation |  |  |  |  |  |  | 205 | 0.26 | 0.26 | other |  |  | [0.13, 0.38] |  |  |  |  | p. 12 ✓ “2: ChatGPT, personal writing (M = 2.13, N = 205” | p. 7 ✓ “r = .26 in Sample 2 (N = 205; four writing tasks with ChatGPT)” |

*Why E6_main is the main estimate:* Main associative estimate presented in Figure 2 for Sample 2.

### E7 — In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Figure 2, row S3: Gemini, preregistered | Pearson correlation |  |  |  |  |  |  | 157 | 0.36 | 0.36 | other |  |  | [0.21, 0.49] |  |  |  |  | p. 12 ✓ “S3: Gemini, preregistered (M = 2.66, N = 157” | p. 7 ✓ “r = .36 in Sample 3 (N = 157; preregistered replication with Google Gemini)” |

*Why E7_main is the main estimate:* Main associative estimate presented in Figure 2 for Sample 3.

### E8 — In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Figure 2, row S4: WildChat, naturalistic | Pearson correlation |  |  |  |  |  |  | 1941 | 0.28 | 0.28 | other |  |  | [0.24, 0.32] |  |  |  |  | p. 12 ✓ “S4: WildChat, naturalistic (M = 3.30, N = 1941” | p. 7 ✓ “r = .28 in Sample 4 (WildChat; N” |

*Why E8_main is the main estimate:* Main associative estimate presented in Figure 2 for Sample 4.

### E9 — In Sample 1 Title generation, LLM Chat versus Sample 1 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_robustness | main | text | Partial correlation |  |  |  |  |  |  |  | .20 | 0.2 | other |  |  |  |  | = .002 |  |  | p. 9 ✓ “In Sample 1, CD predicted creativity after controlling for the number of interactions (partial r = .20, p = .002)” |  |

*Why E9_robustness is the main estimate:* Robustness check controlling for interaction quantity in Sample 1.

### E10 — In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_robustness | main | text | Partial correlation |  |  |  |  |  |  |  | .20 | 0.2 | other |  |  |  |  | = .004 |  |  | p. 9 ✓ “Sample 2 showed the same pattern: CD remained significant (partial r = .20, p = .004)” |  |

*Why E10_robustness is the main estimate:* Robustness check controlling for interaction quantity in Sample 2.

### E11 — In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_robustness | main | text | Partial correlation |  |  |  |  |  |  |  | .26 | 0.26 | other |  |  |  |  | = .001 |  |  | p. 9 ✓ “Sample 3 (Gemini) partially replicated this pattern: CD predicted creativity after controlling for turns (partial r = .26, p = .001)” |  |

*Why E11_robustness is the main estimate:* Robustness check controlling for interaction quantity in Sample 3.

### E12 — In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_robustness | main | text | Partial correlation |  |  |  |  |  |  |  | .28 | 0.28 | other |  |  |  |  | < .001 |  |  | p. 9 ✓ “and CD predicted creativity above and beyond turn count in this naturalistic dataset (partial r = .28, p < .001).” |  |

*Why E12_robustness is the main estimate:* Robustness check controlling for interaction quantity in Sample 4.

### E13 — In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Output similarity (homogenization), for high vs low CD.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | text | Subgroup difference between high and low CD groups |  |  |  |  |  |  |  | 0.97 | 0.97 | standardized_difference |  |  |  |  | < .001 |  |  | p. 11 ✓ “The effect was strongest in the personal challenge task (d = 0.97, p < .001)” |  |
| E13_supp1 | supporting | text | Subgroup difference between high and low CD groups |  |  |  |  |  |  |  | 0.72 | 0.72 | standardized_difference |  |  |  |  | < .001 |  |  | p. 11 ✓ “social media post (d = 0.72, p < .001)” |  |
| E13_supp2 | supporting | text | Subgroup difference between high and low CD groups |  |  |  |  |  |  |  | 0.54 | 0.54 | standardized_difference |  |  |  |  | = .002 |  |  | p. 11 ✓ “and business pitch (d = 0.54, p = .002).” |  |

*Why E13_main is the main estimate:* Primary estimate of diversification by CD in Sample 2 (personal challenge task).

### E14 — In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Output similarity (homogenization), for above and below the task-level median CD.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | text | Subgroup difference between above and below median CD |  |  |  |  |  |  |  | 0.65 | 0.65 | standardized_difference |  |  |  |  | < .001 |  |  | p. 11 ✓ “in 2 of 3 tasks—business pitch (d = 0.65, p < .001)” |  |
| E14_supp1 | supporting | text | Subgroup difference between above and below median CD |  |  |  |  |  |  |  | 0.48 | 0.48 | standardized_difference |  |  |  |  | = .007 |  |  | p. 11 ✓ “and personal challenge (d = 0.48, p = .007)” |  |

*Why E14_main is the main estimate:* Primary estimate of diversification by CD in Sample 3 (business pitch task).

### E15 — In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Output similarity (homogenization), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | text | Subgroup difference between high and low CD |  |  |  |  |  |  |  | 0.06 | 0.06 | standardized_difference |  |  |  |  | = .31 |  |  | p. 11 ✓ “the pooled association between CD and output similarity was nonsignificant (d = 0.06, p = .31; SI Appendix)” |  |

*Why E15_main is the main estimate:* Main estimate of output similarity by CD in the naturalistic Sample 4.

### E16 — In Sample 1 Title generation, LLM Chat versus Sample 1 No Comparison on Creative Direction (CD), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Figure 4, row S1: ChatGPT, idea generation | Descriptive mean |  |  |  | 234 | 1.71 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “S1: ChatGPT, idea generation: (M = 1.71, N = 234)” | p. 11 ✓ “Sample 1: M = 1.71” |

*Why E16_main is the main estimate:* Descriptive statistic of the main independent variable in Sample 1.

### E17 — In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Creative Direction (CD), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Figure 4, row S2: ChatGPT, personal writing | Descriptive mean |  |  |  | 205 | 2.13 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “2: ChatGPT, personal writing (M = 2.13, N = 205” | p. 11 ✓ “Sample 2: M = 2.12” |

*Why E17_main is the main estimate:* Descriptive statistic of the main independent variable in Sample 2.

### E18 — In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Creative Direction (CD), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Figure 4, row S3: Gemini, preregistered | Descriptive mean |  |  |  | 157 | 2.66 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “S3: Gemini, preregistered: (M = 2.66, N = 157)” | p. 11 ✓ “Sample 3: M = 2.66” |

*Why E18_main is the main estimate:* Descriptive statistic of the main independent variable in Sample 3.

### E19 — In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Creative Direction (CD), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Figure 4, row S4: WildChat, naturalistic | Descriptive mean |  |  |  | 1941 | 3.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “S4: WildChat, naturalistic: (M = 3.30, N = 1941)” | p. 12 ✓ “Sample 4: M = 3.30” |

*Why E19_main is the main estimate:* Descriptive statistic of the main independent variable in Sample 4.

### E20 — In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Creative Direction (CD), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | text | Structural correlation |  |  |  |  |  |  |  | .35 | 0.35 | other |  |  |  |  | < .001 |  |  | p. 9 ✓ “Indeed, in Sample 2 (n = 195 with complete data), a composite measure of intelligence (g; fluid reasoning, vocabulary, and category fluency) positively predicted CD (r = .35, p < .001)” |  |

*Why E20_main is the main estimate:* Main path estimate between intelligence and CD from structural model diagram.

### E21 — In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Creative Direction (CD), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | text | Structural correlation |  |  |  |  |  |  |  | .26 | 0.26 | other |  |  |  |  | < .001 |  |  | p. 9 ✓ “as did a composite measure of creative ability (c; scientific ideation, design, drawing, and metaphor generation; r = .26, p < .001).” |  |

*Why E21_main is the main estimate:* Main path estimate between creative ability and CD from structural model diagram.

### E22 — In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | text | Indirect mediation effect |  |  |  |  |  |  |  | 0.053 | 0.053 | other |  |  | [0.005, 0.11] |  |  |  |  | p. 10 ✓ “For intelligence, the indirect effect was a * b = 0.053 (95% CI [0.005, 0.110]), accounting for 14.1% of the total effect.” |  |

*Why E22_main is the main estimate:* Main indirect effect estimate connecting intelligence to product creativity via CD.

### E23 — In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | text | Indirect mediation effect |  |  |  |  |  |  |  | 0.043 | 0.043 | other |  |  | [0.012, 0.091] |  |  |  |  | p. 10 ✓ “For creative ability, the indirect effect was aX b = 0.043 (95% CI [0.012, 0.091]), accounting for 10.2% of the total effect (SI Appendix, Table $7; Figure 3” |  |

*Why E23_main is the main estimate:* Main indirect effect estimate connecting creative ability to product creativity via CD.

### E24 — In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_robustness | main | text | CFA latent correlation |  |  |  |  |  |  |  | .30 | 0.3 | other |  |  |  |  | < .001 |  |  | p. 8 ✓ “The model showed acceptable fit (CFI = .968, TLI = .958, RMSEA = .085; see SI Appendix for full model), and the latent correlation between CD and product creativity was r = .30 (p < .001)” |  |

*Why E24_robustness is the main estimate:* Robustness check establishing the association when both are assessed entirely by human raters.

### E25 — In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_robustness | main | text | Pearson correlation of turn count |  |  |  |  |  |  |  | .01 | 0.01 | other |  |  |  |  | > .05 |  |  | p. 9 ✓ “In Sample 4 (WildChat), turn count alone was unrelated to creativity (r = .01, p > .05)” |  |

*Why E25_robustness is the main estimate:* Check separating the predictive validity of interaction quantity from CD in Sample 4.

### E26 — In Sample 1 Title generation, LLM Chat versus Sample 1 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_robustness | main | text | Partial correlation of interaction quantity |  |  |  |  |  |  |  | .09 | 0.09 | other |  |  |  |  | > .05 |  |  | p. 9 ✓ “while interaction quantity did not predict creativity beyond CD (partial r = .09, p > .05).” |  |

*Why E26_robustness is the main estimate:* Check establishing the effect of interaction quantity independent of CD in Sample 1.

### E27 — In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_robustness | main | text | Partial correlation of interaction quantity |  |  |  |  |  |  |  | .07 | 0.07 | other |  |  |  |  | > .05 |  |  | p. 9 ✓ “interaction quantity did not (partial r = .07, p > .05).” |  |

*Why E27_robustness is the main estimate:* Check establishing the effect of interaction quantity independent of CD in Sample 2.

### E28 — In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Product creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_robustness | main | text | Partial correlation of interaction quantity |  |  |  |  |  |  |  | .24 | 0.24 | other |  |  |  |  | = .002 |  |  | p. 9 ✓ “but turns also contributed independently (partial r = .24, p = .002)” |  |

*Why E28_robustness is the main estimate:* Check establishing the effect of interaction quantity independent of CD in Sample 3.

### Effect estimates in the exhibits that belong to no estimand

- Figure 2, Fixed-effects summary: Meta-analytic summary association between creative direction and product creativity across all samples.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 16 ✓) |
| identification_strategy | "random_assignment" (p. 16 ✓) |
| experimental_design | "within_person" (p. 16 ✓) |
| unit_of_analysis | "individual" (p. 18 ✓) |
| data_source | ["experimental_data", "ai_usage_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 234 (p. 16 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| incentivized | "not_stated" (p. 16 ✓) |
| focus_topic | "substitute_complement" (p. 3 ✓) |
| focus_topic_secondary | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper includes four samples. Sample 1 is a within-subjects experiment comparing LLM chat vs solo. Samples 2 and 3 are single-group studies where all use AI. Sample 4 is observational data from the WildChat corpus." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Sample 1 Title generation" |
| task_label | "writing" (p. 16 ✓) |
| soc_major_group | "27" (p. 16 ✓) |
| task_structure | "open_ended" (p. 16 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | "This is the first task of Sample 1." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Solo" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "Participants (N = 234, Prolific)" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✗) |
| n_arm | 234 (p. 16 ✓) |
| arm_description | "Completed the creative tasks solo without AI assistance" (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 16 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "LLM Chat" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "Participants (N = 234, Prolific)" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✗) |
| n_arm | 234 (p. 16 ✓) |
| arm_description | "Access to GPT-4o to collaborate on the creative tasks" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Sample 1 No Comparison" |
| is_baseline | true |
| control_type | "none" (p. 16 ✓) |
| sample_population | "Participants (N = 234, Prolific)" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✗) |
| n_arm | 234 (p. 16 ✓) |
| arm_description | "Reference arm for single-group associative estimates within Sample 1" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Sample 1 Design solutions" |
| task_label | "ideation" (p. 16 ✓) |
| soc_major_group | "17" (p. 16 ✓) |
| task_structure | "open_ended" (p. 16 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | "This is the second task of Sample 1." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Solo" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "Participants (N = 234, Prolific)" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✗) |
| n_arm | 234 (p. 16 ✓) |
| arm_description | "Completed the creative tasks solo without AI assistance" (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 16 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "LLM Chat" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "Participants (N = 234, Prolific)" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✗) |
| n_arm | 234 (p. 16 ✓) |
| arm_description | "Access to GPT-4o to collaborate on the creative tasks" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Sample 1 No Comparison" |
| is_baseline | true |
| control_type | "none" (p. 16 ✓) |
| sample_population | "Participants (N = 234, Prolific)" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✗) |
| n_arm | 234 (p. 16 ✓) |
| arm_description | "Reference arm for single-group associative estimates within Sample 1" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Sample 2 Personal writing" |
| task_label | "writing" (p. 17 ✓) |
| soc_major_group | "not_applicable" (p. 17 ✓) |
| task_structure | "open_ended" (p. 16 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Sample 2 has only AI condition and studies correlations." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Sample 2 No Comparison" |
| is_baseline | true |
| control_type | "none" (p. 17 ✓) |
| sample_population | "Participants (N = 205; 195 with complete individual difference data, Prolific)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✗) |
| n_arm | 205 (p. 17 ✓) |
| arm_description | "Reference arm for single-group associative estimates within Sample 2" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT Writing" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "Participants (N = 205; 195 with complete individual difference data, Prolific)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✗) |
| n_arm | 205 (p. 17 ✓) |
| arm_description | "Access to ChatGPT for four personal writing tasks" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Sample 3 Personal writing" |
| task_label | "writing" (p. 17 ✓) |
| soc_major_group | "not_applicable" (p. 17 ✓) |
| task_structure | "open_ended" (p. 16 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Sample 3 has only AI condition and studies correlations." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Sample 3 No Comparison" |
| is_baseline | true |
| control_type | "none" (p. 17 ✓) |
| sample_population | "Participants (N = 157 after exclusions, Prolific)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✗) |
| n_arm | 157 (p. 17 ✓) |
| arm_description | "Reference arm for single-group associative estimates within Sample 3" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "Google Gemini" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Gemini Writing" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "Participants (N = 157 after exclusions, Prolific)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✗) |
| n_arm | 157 (p. 17 ✓) |
| arm_description | "Access to Google Gemini for three personal writing tasks" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "Google Gemini" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Sample 4 Naturalistic chats" |
| task_label | "other" [proposed: naturalistic creative chats] (p. 17 ✓) |
| soc_major_group | "not_applicable" (p. 17 ✓) |
| task_structure | "open_ended" (p. 16 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Observational data from WildChat." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Sample 4 No Comparison" |
| is_baseline | true |
| control_type | "none" (p. 18 ✓) |
| sample_population | "unique users drawn from WildChat-1M" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "not_stated" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 1941 (p. 18 ✓) |
| arm_description | "Reference arm for single-group associative estimates within Sample 4" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "observed_usage" (p. 17 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "WildChat Interactions" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "unique users drawn from WildChat-1M" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "not_stated" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 1941 (p. 18 ✓) |
| arm_description | "Naturalistic interactions engaging creatively with ChatGPT" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "observed_usage" (p. 17 ✓) |

## The assembled record and its checks

5 task(s), 12 arm(s), 46 result row(s) (15 reference-arm rows, 43 marked main). Quotes found: 253/267.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Product creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Product creativity | full sample |  | main | ✓ |  |  |  | 0.82 |  | < .001 | text |
| T1 | C |  | Output similarity (homogenization) | full sample |  | reference | ✓ |  | 0.297 |  |  |  |  | text |
| T1 | T1 | C | Output similarity (homogenization) | full sample |  | main | ✓ |  | 0.255 |  | - 0.25 |  |  | text |
| T1 | C2 |  | Product creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 2, row S1: ChatGPT idea generation |
| T1 | T1 | C2 | Product creativity | full sample |  | main | ✓ |  |  |  | 0.28 |  |  | Figure 2, row S1: ChatGPT idea generation |
| T1 | T1 | C2 | Product creativity | full sample |  | main | ✓ |  |  |  | .20 |  | = .002 | text |
| T1 | C2 |  | Creative Direction (CD) | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, row S1: ChatGPT, idea generation |
| T1 | T1 | C2 | Creative Direction (CD) | full sample |  | main | ✓ | 234 | 1.71 |  |  |  |  | Figure 4, row S1: ChatGPT, idea generation |
| T1 | T1 | C2 | Product creativity | full sample |  | main | ✓ |  |  |  | .09 |  | > .05 | text |
| T2 | C |  | Product creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Product creativity | full sample |  | main | ✓ |  |  |  | 2.03 |  | < .001 | text |
| T2 | C |  | Output similarity (homogenization) | full sample |  | reference | ✓ |  | 0.338 |  |  |  |  | text |
| T2 | T1 | C | Output similarity (homogenization) | full sample |  | main | ✓ |  | 0.5 |  | 1.10 |  |  | text |
| T3 | C3 |  | Product creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 2, row S2: ChatGPT personal writing |
| T3 | T2 | C3 | Product creativity | full sample |  | main | ✓ |  |  |  | 0.26 |  |  | Figure 2, row S2: ChatGPT personal writing |
| T3 | T2 | C3 | Product creativity | full sample |  | main | ✓ |  |  |  | .20 |  | = .004 | text |
| T3 | C3 |  | Output similarity (homogenization) | high vs low CD |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T2 | C3 | Output similarity (homogenization) | high vs low CD |  | main | ✓ |  |  |  | 0.97 |  | < .001 | text |
| T3 | T2 | C3 | Output similarity (homogenization) | high vs low CD |  | supporting |  |  |  |  | 0.72 |  | < .001 | text |
| T3 | T2 | C3 | Output similarity (homogenization) | high vs low CD |  | supporting |  |  |  |  | 0.54 |  | = .002 | text |
| T3 | C3 |  | Creative Direction (CD) | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, row S2: ChatGPT, personal writing |
| T3 | T2 | C3 | Creative Direction (CD) | full sample |  | main | ✓ | 205 | 2.13 |  |  |  |  | Figure 4, row S2: ChatGPT, personal writing |
| T3 | T2 | C3 | Creative Direction (CD) | full sample |  | main | ✓ |  |  |  | .35 |  | < .001 | text |
| T3 | T2 | C3 | Creative Direction (CD) | full sample |  | main | ✓ |  |  |  | .26 |  | < .001 | text |
| T3 | T2 | C3 | Product creativity | full sample |  | main | ✓ |  |  |  | 0.053 |  |  | text |
| T3 | T2 | C3 | Product creativity | full sample |  | main | ✓ |  |  |  | 0.043 |  |  | text |
| T3 | T2 | C3 | Product creativity | full sample |  | main | ✓ |  |  |  | .30 |  | < .001 | text |
| T3 | T2 | C3 | Product creativity | full sample |  | main | ✓ |  |  |  | .07 |  | > .05 | text |
| T4 | C4 |  | Product creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 2, row S3: Gemini, preregistered |
| T4 | T3 | C4 | Product creativity | full sample |  | main | ✓ |  |  |  | 0.36 |  |  | Figure 2, row S3: Gemini, preregistered |
| T4 | T3 | C4 | Product creativity | full sample |  | main | ✓ |  |  |  | .26 |  | = .001 | text |
| T4 | C4 |  | Output similarity (homogenization) | above and below the task-level median CD |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T3 | C4 | Output similarity (homogenization) | above and below the task-level median CD |  | main | ✓ |  |  |  | 0.65 |  | < .001 | text |
| T4 | T3 | C4 | Output similarity (homogenization) | above and below the task-level median CD |  | supporting |  |  |  |  | 0.48 |  | = .007 | text |
| T4 | C4 |  | Creative Direction (CD) | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, row S3: Gemini, preregistered |
| T4 | T3 | C4 | Creative Direction (CD) | full sample |  | main | ✓ | 157 | 2.66 |  |  |  |  | Figure 4, row S3: Gemini, preregistered |
| T4 | T3 | C4 | Product creativity | full sample |  | main | ✓ |  |  |  | .24 |  | = .002 | text |
| T5 | C5 |  | Product creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 2, row S4: WildChat, naturalistic |
| T5 | T4 | C5 | Product creativity | full sample |  | main | ✓ |  |  |  | 0.28 |  |  | Figure 2, row S4: WildChat, naturalistic |
| T5 | T4 | C5 | Product creativity | full sample |  | main | ✓ |  |  |  | .28 |  | < .001 | text |
| T5 | C5 |  | Output similarity (homogenization) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T4 | C5 | Output similarity (homogenization) | full sample |  | main | ✓ |  |  |  | 0.06 |  | = .31 | text |
| T5 | C5 |  | Creative Direction (CD) | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, row S4: WildChat, naturalistic |
| T5 | T4 | C5 | Creative Direction (CD) | full sample |  | main | ✓ | 1941 | 3.3 |  |  |  |  | Figure 4, row S4: WildChat, naturalistic |
| T5 | T4 | C5 | Product creativity | full sample |  | main | ✓ |  |  |  | .01 |  | > .05 | text |

### Checks: 31 failing, 9 warnings

- **fail** `tasks[0].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 16): "Prolific"
- **fail** `tasks[0].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 16): "Prolific"
- **fail** `tasks[0].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 16): "Prolific"
- **fail** `tasks[1].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 16): "Prolific"
- **fail** `tasks[1].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 16): "Prolific"
- **fail** `tasks[1].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 16): "Prolific"
- **fail** `tasks[2].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 17): "Prolific"
- **fail** `tasks[2].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 17): "Prolific"
- **fail** `tasks[3].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 17): "Prolific"
- **fail** `tasks[3].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 17): "Prolific"
- **fail** `tasks[3].results[1].stats` quote_not_found: quote not found in the PDF text (p. 8): "Figure 2: S3: Gemini, preregistered: r = 0.36 [0.21, 0.49] N = 157; S1: ChatGPT idea generation: r = 0.28 [0.15, 0.39] N"
- **fail** `tasks[3].results[1].effect` quote_not_found: quote not found in the PDF text (p. 8): "Figure 2: S3: Gemini, preregistered: r = 0.36 [0.21, 0.49] N = 157; S1: ChatGPT idea generation: r = 0.28 [0.15, 0.39] N"
- **fail** `tasks[4].results[1].stats` quote_not_found: quote not found in the PDF text (p. 8): "Figure 2: S4: WildChat, naturalistic: r = 0.28 [0.24, 0.32] N = 1,941; S1: ChatGPT idea generation: r = 0.28 [0.15, 0.39"
- **fail** `tasks[4].results[1].effect` quote_not_found: quote not found in the PDF text (p. 8): "Figure 2: S4: WildChat, naturalistic: r = 0.28 [0.24, 0.32] N = 1,941; S1: ChatGPT idea generation: r = 0.28 [0.15, 0.39"
- **fail** `tasks[0].results[6]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[9]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[2]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[9]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[10]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[11]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[12]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[13]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[14]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[2]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[8]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[4].results[2]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[4].results[7]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[8].contrast_type` not_in_options: 'none' is not a category of contrast_type
- **fail** `tasks[2].results[8].contrast_type` not_in_options: 'none' is not a category of contrast_type
- **fail** `tasks[3].results[7].contrast_type` not_in_options: 'none' is not a category of contrast_type
- **fail** `tasks[4].results[6].contrast_type` not_in_options: 'none' is not a category of contrast_type
- **warn** `tasks[0].arms` baseline_ai_role: a no-AI reference arm has an AI role
- **warn** `tasks[1].arms` baseline_ai_role: a no-AI reference arm has an AI role
- **warn** `tasks[2].arms` baseline_ai_role: a no-AI reference arm has an AI role
- **warn** `tasks[3].arms` baseline_ai_role: a no-AI reference arm has an AI role
- **warn** `tasks[4].arms` baseline_ai_role: a no-AI reference arm has an AI role
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C2 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C2 on O3

## Stability across runs (primary vs r2)

- tasks: 5 of 5 aligned (5 in r2); arms 9 of 9; outcomes 4 of 4
- estimands: 28 in both runs, 0 only here, 0 only in r2
- estimates: 31 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 18/20, arms 74/96
- design cells over 0 runs and the primary: 104 agree, 21 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: ('other',) by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].arms[2].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[0].arms[2].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[0].arms[2].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[1].arms[2].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[1].arms[2].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[1].arms[2].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[2].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 27 (1)
- `tasks[2].arms[0].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[2].arms[0].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[2].arms[0].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[3].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 27 (1)
- `tasks[3].arms[0].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[3].arms[0].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[3].arms[0].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[4].task_label`: 'other' by 2 of 3 readings; also writing (1)
- `tasks[4].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_stated (1)
- `tasks[4].arms[0].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[4].arms[0].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[4].arms[0].ai_measure`: 'observed_usage' by 2 of 3 readings; also None (1)
- `tasks[4].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_stated (1)
