# Split extraction, a trial — Human direction drives creativity with large language models (499475fb7ae5)

Four passes run 2026-11-30 23:46 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 28,949 input and 40,837 output tokens, about $0.55. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Title generation | generating a creative title for a short story excerpt | Prolific users | p. 16 ✓ “generating a creative title for a short story excerpt (literary creativity)” |
| T2 | Stair design | designing a solution to help people with mobility impairments navigate stairs | Prolific users | p. 16 ✓ “designing a solution to help people with mobility impairments navigate stairs (technical creativity)” |
| T3 | Sample 1 Pooled | pooled over T1, T2 | Prolific users | p. 7 ✓ “two creative tasks with ChatGPT” |
| T4 | Social media post (Sample 2) | social media post | Prolific users | p. 17 ✓ “four personal writing tasks with ChatGPT: social media post, product review, business pitch, and personal challenge response.” |
| T5 | Product review (Sample 2) | product review | Prolific users | p. 17 ✓ “four personal writing tasks with ChatGPT: social media post, product review, business pitch, and personal challenge response.” |
| T6 | Business pitch (Sample 2) | business pitch | Prolific users | p. 17 ✓ “four personal writing tasks with ChatGPT: social media post, product review, business pitch, and personal challenge response.” |
| T7 | Personal challenge (Sample 2) | personal challenge response | Prolific users | p. 17 ✓ “four personal writing tasks with ChatGPT: social media post, product review, business pitch, and personal challenge response.” |
| T8 | Sample 2 Pooled | pooled over T4, T5, T6, T7 | Prolific users | p. 7 ✓ “four personal writing tasks with ChatGPT” |
| T9 | Social media post (Sample 3) | social media post | Prolific users | p. 17 ✓ “three personal writing tasks with Google Gemini in a within-subjects design: social media post, business pitch, and personal challenge response.” |
| T10 | Business pitch (Sample 3) | business pitch | Prolific users | p. 17 ✓ “three personal writing tasks with Google Gemini in a within-subjects design: social media post, business pitch, and personal challenge response.” |
| T11 | Personal challenge (Sample 3) | personal challenge response | Prolific users | p. 17 ✓ “three personal writing tasks with Google Gemini in a within-subjects design: social media post, business pitch, and personal challenge response.” |
| T12 | Sample 3 Pooled | pooled over T9, T10, T11 | Prolific users | p. 7 ✓ “preregistered replication with Google Gemini” |
| T13 | WildChat | naturalistic creative conversations | WildChat users | p. 17 ✓ “filtered to English, non-toxic, multi-turn creative conversations” |
| T14 | Meta-analysis | pooled over T3, T8, T12, T13 | Prolific and WildChat users | p. 8 ✓ “fixed-effects meta-analytic summary” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | Solo | solo work without AI | Prolific users |  |  | p. 16 ✓ “in a within-subjects design crossing task with condition (LLM chat vs. solo).” |
| T1 | T1, T2, T3 |  |  | LLM chat | GPT-4o chat interface | Prolific users | 234 | p. 16 ✓ “Participants (N = 234, Prolific)” | p. 16 ✓ “In the chat condition, participants used GPT-4o through a custom browser-based conversation interface” |
| C2 | T3 | yes | none | No comparison group | no comparison group | Prolific users | 234 | p. 7 ✓ “Sample 1 (N = 234; two creative tasks with ChatGPT)” | p. 7 ✓ “Sample 1 (N = 234; two creative tasks with ChatGPT)” |
| C3 | T4, T5, T6, T7, T8 | yes | none | No comparison group | no comparison group | Prolific users | 205 | p. 17 ✓ “Participants (N = 205” | p. 17 ✓ “Participants (N = 205; 195 with complete individual difference data, Prolific) completed four personal writing tasks with ChatGPT” |
| T2 | T4, T5, T6, T7, T8 |  |  | ChatGPT | ChatGPT in a custom interface | Prolific users | 205 | p. 17 ✓ “Participants (N = 205” | p. 17 ✓ “Tasks were administered in a custom Replit-based writing interface” |
| C4 | T9, T10, T11, T12 | yes | none | No comparison group | no comparison group | Prolific users | 157 | p. 17 ✓ “Participants (N = 157 after exclusions, Prolific)” | p. 17 ✓ “Participants (N = 157 after exclusions, Prolific) completed three personal writing tasks with Google Gemini” |
| T3 | T9, T10, T11, T12 |  |  | Google Gemini | Google Gemini in a custom interface | Prolific users | 157 | p. 17 ✓ “Participants (N = 157 after exclusions, Prolific)” | p. 17 ✓ “Tasks were administered in the same custom Replit-based writing interface used in Sample 2” |
| C5 | T13 | yes | none | No comparison group | no comparison group | WildChat users | 1941 | p. 18 ✓ “1,941 unique users with at least one scorable product turn.” | p. 17 ✓ “We analyzed 6,290 creative conversations from 2,053 unique users drawn from WildChat-1M” |
| T4 | T13 |  |  | ChatGPT conversations | naturalistic ChatGPT access | WildChat users | 1941 | p. 18 ✓ “1,941 unique users with at least one scorable product turn.” | p. 17 ✓ “a public corpus of real-world ChatGPT interactions.” |
| C6 | T14 | yes | none | No comparison group | no comparison group | Pooled | 2537 | p. 8 ✓ “N = 2,537” | p. 8 ✓ “a fixed-effects meta-analysis yielded a summary effect” |
| T5 | T14 |  |  | LLM | LLM access | Pooled | 2537 | p. 8 ✓ “N = 2,537” | p. 8 ✓ “confirming a reliable association between human direction and creative outcomes with LLMs” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Creative Direction | 1-5 scale | neutral | behaviour |  | other | worker | automated scoring by three LLMs | p. 15 ✓ “Creative Direction (CD) was scored on a 1-5 scale from observable chat transcripts” |
| O3 | Product creativity | 10-50 scale | up | performance | rating | productivity_quality | output | automated scoring by three additional LLMs | p. 16 ✓ “Product creativity—the quality of the final ideas or writing produced in each task—was scored separately by three additional LLMs” |
| O5 | Pairwise cosine similarity | cosine similarity | neutral | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | sentence-transformer embeddings | p. 11 ✓ “We computed pairwise cosine similarities of sentence-transformer embeddings (all-MiniLM-L6-v2) within each task” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T8 | T2 vs C3 | O1 | full sample |  | other |  | Figure 1 | In Sample 2 Pooled, ChatGPT versus No comparison group on Creative Direction. | p. 7 ✓ “The mean of five human ratings and the mean of three LLM ratings were strongly correlated at the item level (r = .89, p < .001)” |
| E2 | T8 | T2 vs C3 | O3 | full sample |  | other |  | Figure 1 | In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity. | p. 7 ✓ “converging with LLM product scores at r = .60 (item level) and r = .69 (participant level), both p < .001” |
| E3 | T8 | T2 vs C3 | O3 | full sample |  | other |  |  | In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity. | p. 8 ✓ “the latent correlation between CD and product creativity was r = .30 (p < .001), confirming that the association between creative direction and product creativity holds” |
| E4 | T3 | T1 vs C2 | O3 | full sample |  | other |  | Figure 2 | In Sample 1 Pooled, LLM chat versus No comparison group on Product creativity. | p. 7 ✓ “The effect was consistent in magnitude: person-level r = .28 in Sample 1 (N = 234; two creative tasks with ChatGPT), r = .26 in Sample 2 (N = 205; four writing tasks with ChatGPT), r = .36 in Sample 3 (N = 157; preregistered replication with Google Gemini), and r = .28 in Sample 4 (WildChat; N = 1,941 users).” |
| E5 | T8 | T2 vs C3 | O3 | full sample |  | other |  | Figure 2 | In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity. | p. 7 ✓ “The effect was consistent in magnitude: person-level r = .28 in Sample 1 (N = 234; two creative tasks with ChatGPT), r = .26 in Sample 2 (N = 205; four writing tasks with ChatGPT), r = .36 in Sample 3 (N = 157; preregistered replication with Google Gemini), and r = .28 in Sample 4 (WildChat; N = 1,941 users).” |
| E6 | T12 | T3 vs C4 | O3 | full sample |  | other |  | Figure 2 | In Sample 3 Pooled, Google Gemini versus No comparison group on Product creativity. | p. 7 ✓ “The effect was consistent in magnitude: person-level r = .28 in Sample 1 (N = 234; two creative tasks with ChatGPT), r = .26 in Sample 2 (N = 205; four writing tasks with ChatGPT), r = .36 in Sample 3 (N = 157; preregistered replication with Google Gemini), and r = .28 in Sample 4 (WildChat; N = 1,941 users).” |
| E7 | T13 | T4 vs C5 | O3 | full sample |  | other |  | Figure 2 | In WildChat, ChatGPT conversations versus No comparison group on Product creativity. | p. 7 ✓ “The effect was consistent in magnitude: person-level r = .28 in Sample 1 (N = 234; two creative tasks with ChatGPT), r = .26 in Sample 2 (N = 205; four writing tasks with ChatGPT), r = .36 in Sample 3 (N = 157; preregistered replication with Google Gemini), and r = .28 in Sample 4 (WildChat; N = 1,941 users).” |
| E8 | T14 | T5 vs C6 | O3 | full sample |  | other |  | Figure 2 | In Meta-analysis, LLM versus No comparison group on Product creativity. | p. 8 ✓ “a fixed-effects meta-analysis yielded a summary effect of r = .28 [.25, .32], N = 2,537, confirming a reliable association between human direction and creative outcomes with LLMs” |
| E9 | T3 | T1 vs C2 | O3 | full sample |  | other |  |  | In Sample 1 Pooled, LLM chat versus No comparison group on Product creativity. | p. 9 ✓ “In Sample 1, CD predicted creativity after controlling for the number of interactions (partial r = .20, p = .002)” |
| E10 | T3 | T1 vs C2 | O3 | full sample |  | other |  |  | In Sample 1 Pooled, LLM chat versus No comparison group on Product creativity. | p. 9 ✓ “while interaction quantity did not predict creativity beyond CD (partial r = .09, p > .05).” |
| E11 | T8 | T2 vs C3 | O3 | full sample |  | other |  |  | In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity. | p. 9 ✓ “Sample 2 showed the same pattern: CD remained significant (partial r = .20, p = .004)” |
| E12 | T8 | T2 vs C3 | O3 | full sample |  | other |  |  | In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity. | p. 9 ✓ “interaction quantity did not (partial r = .07, p > .05).” |
| E13 | T12 | T3 vs C4 | O3 | full sample |  | other |  |  | In Sample 3 Pooled, Google Gemini versus No comparison group on Product creativity. | p. 9 ✓ “Sample 3 (Gemini) partially replicated this pattern: CD predicted creativity after controlling for turns (partial r = .26, p = .001)” |
| E14 | T12 | T3 vs C4 | O3 | full sample |  | other |  |  | In Sample 3 Pooled, Google Gemini versus No comparison group on Product creativity. | p. 9 ✓ “but turns also contributed independently (partial r = .24, p = .002)” |
| E15 | T13 | T4 vs C5 | O3 | full sample |  | other |  |  | In WildChat, ChatGPT conversations versus No comparison group on Product creativity. | p. 9 ✓ “In Sample 4 (WildChat), turn count alone was unrelated to creativity (r = .01, p > .05)” |
| E16 | T13 | T4 vs C5 | O3 | full sample |  | other |  |  | In WildChat, ChatGPT conversations versus No comparison group on Product creativity. | p. 9 ✓ “and CD predicted creativity above and beyond turn count in this naturalistic dataset (partial r = .28, p < .001).” |
| E17 | T8 | T2 vs C3 | O1 | full sample |  | other |  |  | In Sample 2 Pooled, ChatGPT versus No comparison group on Creative Direction. | p. 9 ✓ “a composite measure of intelligence (g; fluid reasoning, vocabulary, and category fluency) positively predicted CD (r = .35, p < .001)” |
| E18 | T8 | T2 vs C3 | O1 | full sample |  | other |  |  | In Sample 2 Pooled, ChatGPT versus No comparison group on Creative Direction. | p. 9 ✓ “as did a composite measure of creative ability (c; scientific ideation, design, drawing, and metaphor generation; r = .26, p < .001).” |
| E19 | T8 | T2 vs C3 | O3 | full sample |  | other |  | Figure 3 | In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity. | p. 10 ✓ “For intelligence, the indirect effect was a × b = 0.053 (95% CI [0.005, 0.110]), accounting for 14.1% of the total effect.” |
| E20 | T8 | T2 vs C3 | O3 | full sample |  | other |  | Figure 3 | In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity. | p. 10 ✓ “For creative ability, the indirect effect was a × b = 0.043 (95% CI [0.012, 0.091]), accounting for 10.2% of the total effect” |
| E21 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Title generation, LLM chat versus Solo on Product creativity. | p. 10 ✓ “We found LLM-assisted outputs were rated substantially more creative than solo outputs on both tasks (title generation: paired-samples d = 0.82” |
| E22 | T2 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Stair design, LLM chat versus Solo on Product creativity. | p. 10 ✓ “design solutions: paired-samples d = 2.03; both p < .001” |
| E23 | T2 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  |  | In Stair design, LLM chat versus Solo on Pairwise cosine similarity. | p. 10 ✓ “In the open-ended design task—where 48% of participants fully delegated to the LLM—chat outputs were substantially more homogenized than solo outputs (mean pairwise cosine similarity: .500 vs. .338, d = 1.10)” |
| E24 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  |  | In Title generation, LLM chat versus Solo on Pairwise cosine similarity. | p. 10 ✓ “In the title task—where participants interpreted a story excerpt and exercised more creative direction—the pattern reversed: LLM-assisted titles were more diverse than solo titles (.255 vs. .297, d = - 0.25).” |
| E25 | T7 | T2 vs C3 | O5 | high CD vs low CD |  | other |  |  | In Personal challenge (Sample 2), ChatGPT versus No comparison group on Pairwise cosine similarity, for high CD vs low CD. | p. 11 ✓ “The effect was strongest in the personal challenge task (d = 0.97, p < .001)” |
| E26 | T4 | T2 vs C3 | O5 | high CD vs low CD |  | other |  |  | In Social media post (Sample 2), ChatGPT versus No comparison group on Pairwise cosine similarity, for high CD vs low CD. | p. 11 ✓ “social media post (d = 0.72, p < .001)” |
| E27 | T6 | T2 vs C3 | O5 | high CD vs low CD |  | other |  |  | In Business pitch (Sample 2), ChatGPT versus No comparison group on Pairwise cosine similarity, for high CD vs low CD. | p. 11 ✓ “and business pitch (d = 0.54, p = .002).” |
| E28 | T10 | T3 vs C4 | O5 | high CD vs low CD |  | other |  |  | In Business pitch (Sample 3), Google Gemini versus No comparison group on Pairwise cosine similarity, for high CD vs low CD. | p. 11 ✓ “business pitch (d = 0.65, p < .001)” |
| E29 | T11 | T3 vs C4 | O5 | high CD vs low CD |  | other |  |  | In Personal challenge (Sample 3), Google Gemini versus No comparison group on Pairwise cosine similarity, for high CD vs low CD. | p. 11 ✓ “and personal challenge (d = 0.48, p = .007)” |
| E30 | T13 | T4 vs C5 | O5 | high CD vs low CD |  | other |  |  | In WildChat, ChatGPT conversations versus No comparison group on Pairwise cosine similarity, for high CD vs low CD. | p. 11 ✓ “after accounting for repeat users in Sample 4, the pooled association between CD and output similarity was nonsignificant (d = 0.06, p = .31” |
| E31 | T3 | T1 vs C2 | O1 | full sample |  | other |  | Figure 4 | In Sample 1 Pooled, LLM chat versus No comparison group on Creative Direction. | p. 11 ✓ “Person-level mean CD was lowest in the two controlled ChatGPT studies (Sample 1: M = 1.71, SD = 0.64” |
| E32 | T8 | T2 vs C3 | O1 | full sample |  | other |  | Figure 4 | In Sample 2 Pooled, ChatGPT versus No comparison group on Creative Direction. | p. 11 ✓ “Sample 2: M = 2.12, SD = 0.82” |
| E33 | T12 | T3 vs C4 | O1 | full sample |  | other |  | Figure 4 | In Sample 3 Pooled, Google Gemini versus No comparison group on Creative Direction. | p. 11 ✓ “higher in the preregistered Gemini replication (Sample 3: M = 2.66, SD = 0.89)” |
| E34 | T13 | T4 vs C5 | O1 | full sample |  | other |  | Figure 4 | In WildChat, ChatGPT conversations versus No comparison group on Creative Direction. | p. 12 ✓ “LLM CREATIVITY 12 naturalistic WildChat use (Sample 4: M = 3.30, SD = 0.89” |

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

- p. 5 ✓ “We apply this framework across four samples varying in ecological context, scale, and model: two controlled experiments in which participants used ChatGPT for creative writing and problem solving (N = 234 and 205), a preregistered replication with Google Gemini (N = 157), and over 6,000 naturalistic creative chats from the WildChat corpus (Zhao et al., 2024).” — Sample sizes of the four included studies.
- p. 5 ✓ “In all samples, CD robustly predicted creative performance (meta-analytic r = .28) beyond simply how much people interacted with the model.” — Meta-analytic effect size of creative direction on performance.
- p. 6 ✓ “Regarding reliability, inter-model agreement was high across all four samples: ICC(2,k) = .915 [.900, .930] in Sample 1, .921 [.910, .930] in Sample 2, .930 [.920, .940] in Sample 3, and .846 [.690, .910] in Sample 4 (SI Appendix, Table S3).” — Inter-model agreement scores for LLM ratings.
- p. 6 ✓ “To validate the automated scores against human judgment, five trained raters independently scored all Sample 2 chat transcripts (N = 656; 4 personal writing tasks) for creative direction, using the same 1-5 scale as the LLM classifiers.” — Sample size for human rater validation in Sample 2.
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
- p. 10 ✓ “For creative ability, the indirect effect was a X b = 0.043 (95% CI [0.012, 0.091]), accounting for 10.2% of the total effect (SI Appendix, Table S7; Figure 3).” — Indirect effect of creative ability on creativity through Creative Direction.
- p. 10 ✓ “We found LLM-assisted outputs were rated substantially more creative than solo outputs on both tasks (title generation: paired-samples d, = 0.82; design solutions: paired-samples d, = 2.03; both p < .001), replicating prior work showing creativity gains with generative AI (Doshi & Hauser, 2024).” — Effect of LLM assistance on creativity in title generation and design tasks.
- p. 10 ✓ “In the open-ended design task—where 48% of participants fully delegated to the LLM—chat outputs were substantially more homogenized than solo outputs (mean pairwise cosine similarity: .500 vs. .338, d = 1.10), consistent with the homogenization effect (Doshi & Hauser, 2024).” — Homogenization effect in the design task.
- p. 10 ✓ “In the title task—where participants interpreted a story excerpt and exercised more creative direction—the pattern reversed: LLM-assisted titles were more diverse than solo titles (.255 vs. .297, d = - 0.25).” — Diversification effect in the title task.
- p. 11 ✓ “The effect was strongest in the personal challenge task (d = 0.97, p < .001), social media post (d = 0.72, p < .001), and business pitch (d = 0.54, p = .002).” — Effect sizes of CD on output distinctiveness across three tasks.
- p. 11 ✓ “The preregistered replication (Sample 3, Gemini) confirmed this pattern: participants above the task-level median CD produced outputs with significantly lower within-group pairwise similarity than those below the median in 2 of 3 tasks—business pitch (d = 0.65, p < .001) and personal challenge (d = 0.48, p = .007)—replicating the diversifying effect of creative direction with a different LLM.” — Diversifying effect of creative direction in Sample 3.
- p. 11 ✓ “Notably, this diversifying effect did not generalize to naturalistic settings: after accounting for repeat users in Sample 4, the pooled association between CD and output similarity was nonsignificant (d = 0.06, p = .31; SI Appendix)—despite the previously reported effect of CD predicting individual creativity (r = .28).” — Association between CD and output similarity in the naturalistic sample.
- p. 16 ✓ “Participants (N = 234, Prolific) completed two creative tasks—generating a creative title for a short story excerpt (literary creativity) and designing a solution to help people with mobility impairments navigate stairs (technical creativity)—in a within-subjects design crossing task with condition (LLM chat vs. solo).” — Sample size and study design for Sample 1.
- p. 17 ✓ “Participants (N = 205; 195 with complete individual difference data, Prolific) completed four personal writing tasks with ChatGPT: social media post, product review, business pitch, and personal challenge response.” — Sample size and tasks for Sample 2.
- p. 17 ✓ “Participants (N = 157 after exclusions, Prolific) completed three personal writing tasks with Google Gemini in a within-subjects design: social media post, business pitch, and personal challenge response.” — Sample size and tasks for Sample 3.
- p. 17 ✓ “We analyzed 6,290 creative conversations from 2,053 unique users drawn from WildChat-1M (Zhao et al., 2024), a public corpus of real-world ChatGPT interactions.” — Number of conversations and unique users in Sample 4.
- p. 17 ✓ “Of these 6,290 conversations, 5,772 yielded a valid LLM-identified product turn and were retained for product-creativity analyses; the remainder were excluded when no scorable product could be extracted.” — Number of conversations retained for product-creativity analyses in Sample 4.
- p. 18 ✓ “Predictive and discriminant validity analyses were conducted on the subset of 1,941 unique users with at least one scorable product turn.” — Number of unique users retained for validity analyses.

## c. The estimates mapped to the estimands

### E1 — In Sample 2 Pooled, ChatGPT versus No comparison group on Creative Direction.

*No estimate mapped.*

### E2 — In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity.

*No estimate mapped.*

### E3 — In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | text | Latent correlation between human-rated CD and product creativity |  |  |  |  |  |  |  | .30 | 0.3 | other | Pearson r |  |  |  | <.001 |  |  | p. 8 ✓ “The model showed acceptable fit (CFI = .968, TLI = .958, RMSEA = .085; see SI Appendix for full model), and the latent correlation between CD and product creativity was r = .30 (p < .001), confirming that the association between creative direction and product creativity holds when both are assessed entirely by human raters.” |  |

*Why est_E3 is the main estimate:* Confirms the main association using human-only ratings.

### E4 — In Sample 1 Pooled, LLM chat versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Figure 2, row S1: ChatGPT idea generation | Pearson correlation between Creative Direction and product creativity |  |  |  |  |  |  | 234 | 0.28 | 0.28 | other | Pearson r |  | [0.15, 0.39] |  |  |  |  | p. 12 ✓ “S1: ChatGPT, idea generation (M = 1.71, N = 234” | p. 7 ✓ “The effect was consistent in magnitude: person-level r = .28 in Sample 1 (N = 234; two creative tasks with ChatGPT)” |

*Why est_E4 is the main estimate:* Main result presented in Figure 2

### E5 — In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Figure 2, row S2: ChatGPT personal writing | Pearson correlation between Creative Direction and product creativity |  |  |  |  |  |  | 205 | 0.26 | 0.26 | other | Pearson r |  | [0.13, 0.38] |  |  |  |  | p. 12 ✓ “2: ChatGPT, personal writing (M = 2.13, N = 205” | p. 7 ✓ “r = .26 in Sample 2 (N = 205; four writing tasks with ChatGPT)” |

*Why est_E5 is the main estimate:* Main result presented in Figure 2

### E6 — In Sample 3 Pooled, Google Gemini versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Figure 2, row S3: Gemini, preregistered | Pearson correlation between Creative Direction and product creativity |  |  |  |  |  |  | 157 | 0.36 | 0.36 | other | Pearson r |  | [0.21, 0.49] |  |  |  |  | p. 12 ✓ “S3: Gemini, preregistered (M = 2.66, N = 157” | p. 7 ✓ “r = .36 in Sample 3 (N = 157; preregistered replication with Google Gemini)” |

*Why est_E6 is the main estimate:* Main result presented in Figure 2

### E7 — In WildChat, ChatGPT conversations versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Figure 2, row S4: WildChat, naturalistic | Pearson correlation between Creative Direction and product creativity |  |  |  |  |  |  | 1941 | 0.28 | 0.28 | other | Pearson r |  | [0.24, 0.32] |  |  |  |  | p. 12 ✓ “S4: WildChat, naturalistic (M = 3.30, N = 1941” | p. 7 ✓ “and r = .28 in Sample 4 (WildChat; N” |

*Why est_E7 is the main estimate:* Main result presented in Figure 2

### E8 — In Meta-analysis, LLM versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | Figure 2, row Fixed-effects summary | Fixed-effects meta-analysis of Pearson correlation |  |  |  |  |  |  | 2537 | 0.28 | 0.28 | other | Pearson r |  | [0.25, 0.32] |  |  |  |  | p. 8 ✓ “Fixed-effects <> r= 0.28 [0.25,0.32] N= 2,537” | p. 8 ✓ “a fixed-effects meta-analysis yielded a summary effect of r = .28 [.25, .32], N = 2,537” |

*Why est_E8 is the main estimate:* Main meta-analytic summary presented in Figure 2

### E9 — In Sample 1 Pooled, LLM chat versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | text | Partial correlation controlling for number of interactions |  |  |  |  |  |  |  | .20 | 0.2 | other | Pearson r |  |  | 0.002 | .002 |  |  | p. 9 ✓ “In Sample 1, CD predicted creativity after controlling for the number of interactions (partial r = .20, p = .002)” |  |

*Why est_E9 is the main estimate:* Supporting check controlling for interaction quantity

### E10 — In Sample 1 Pooled, LLM chat versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | text | Partial correlation controlling for Creative Direction |  |  |  |  |  |  |  | .09 | 0.09 | other | Pearson r |  |  |  | >.05 |  |  | p. 9 ✓ “while interaction quantity did not predict creativity beyond CD (partial r = .09, p > .05).” |  |

*Why est_E10 is the main estimate:* Supporting check on interaction quantity as a predictor

### E11 — In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | text | Partial correlation controlling for number of interactions |  |  |  |  |  |  |  | .20 | 0.2 | other | Pearson r |  |  | 0.004 | .004 |  |  | p. 9 ✓ “Sample 2 showed the same pattern: CD remained significant (partial r = .20, p = .004)” |  |

*Why est_E11 is the main estimate:* Supporting check controlling for interaction quantity

### E12 — In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | text | Partial correlation controlling for Creative Direction |  |  |  |  |  |  |  | .07 | 0.07 | other | Pearson r |  |  |  | >.05 |  |  | p. 9 ✓ “interaction quantity did not (partial r = .07, p > .05).” |  |

*Why est_E12 is the main estimate:* Supporting check on interaction quantity as a predictor

### E13 — In Sample 3 Pooled, Google Gemini versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | text | Partial correlation controlling for turns |  |  |  |  |  |  |  | .26 | 0.26 | other | Pearson r |  |  | 0.001 | .001 |  |  | p. 9 ✓ “Sample 3 (Gemini) partially replicated this pattern: CD predicted creativity after controlling for turns (partial r = .26, p = .001)” |  |

*Why est_E13 is the main estimate:* Supporting check controlling for interaction quantity

### E14 — In Sample 3 Pooled, Google Gemini versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | text | Partial correlation controlling for Creative Direction |  |  |  |  |  |  |  | .24 | 0.24 | other | Pearson r |  |  | 0.002 | .002 |  |  | p. 9 ✓ “but turns also contributed independently (partial r = .24, p = .002)” |  |

*Why est_E14 is the main estimate:* Supporting check on interaction quantity as a predictor

### E15 — In WildChat, ChatGPT conversations versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | text | Partial correlation controlling for turn count |  |  |  |  |  |  |  | .28 | 0.28 | other | Pearson r |  |  |  | <.001 |  |  | p. 9 ✓ “CD predicted creativity above and beyond turn count in this naturalistic dataset (partial r = .28, p < .001).” |  |

*Why est_E15 is the main estimate:* Supporting check controlling for interaction quantity

### E16 — In WildChat, ChatGPT conversations versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | text | Pearson correlation between turn count and creativity |  |  |  |  |  |  |  | .01 | 0.01 | other | Pearson r |  |  |  | >.05 |  |  | p. 9 ✓ “In Sample 4 (WildChat), turn count alone was unrelated to creativity (r = .01, p > .05)” |  |

*Why est_E16 is the main estimate:* Supporting check on interaction quantity as a predictor

### E17 — In Sample 2 Pooled, ChatGPT versus No comparison group on Creative Direction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | text | Pearson correlation between intelligence composite and Creative Direction |  |  |  |  |  |  | 195 | .35 | 0.35 | other | Pearson r |  |  |  | <.001 |  |  | p. 9 ✓ “Indeed, in Sample 2 (n = 195 with complete data), a composite measure of intelligence (g; fluid reasoning, vocabulary, and category fluency) positively predicted CD (r = .35, p < .001)” |  |

*Why est_E17 is the main estimate:* Main finding that individual traits predict Creative Direction

### E18 — In Sample 2 Pooled, ChatGPT versus No comparison group on Creative Direction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | text | Pearson correlation between creative ability composite and Creative Direction |  |  |  |  |  |  |  | .26 | 0.26 | other | Pearson r |  |  |  | <.001 |  |  | p. 9 ✓ “as did a composite measure of creative ability (c; scientific ideation, design, drawing, and metaphor generation; r = .26, p < .001).” |  |

*Why est_E18 is the main estimate:* Main finding that individual traits predict Creative Direction

### E19 — In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | text | Indirect effect of intelligence on product creativity via Creative Direction |  |  |  |  |  |  |  | 0.053 | 0.053 | other | standardized path coefficient |  | [0.005, 0.11] |  |  |  |  | p. 10 ✓ “For intelligence, the indirect effect was a * b = 0.053 (95% CI [0.005, 0.110]), accounting for 14.1% of the total effect.” |  |

*Why est_E19 is the main estimate:* Main mediation result reported in text

### E20 — In Sample 2 Pooled, ChatGPT versus No comparison group on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | text | Indirect effect of creative ability on product creativity via Creative Direction |  |  |  |  |  |  |  | 0.043 | 0.043 | other | standardized path coefficient |  | [0.012, 0.091] |  |  |  |  | p. 10 ✓ “For creative ability, the indirect effect was a X b = 0.043 (95% CI [0.012, 0.091]), accounting for 10.2% of the total effect (SI Appendix, Table S7; Figure 3).” |  |

*Why est_E20 is the main estimate:* Main mediation result reported in text

### E21 — In Title generation, LLM chat versus Solo on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | text | Paired-samples comparison of LLM chat vs Solo |  |  |  |  |  |  |  | 0.82 | 0.82 | standardized_difference | SDs |  |  |  | <.001 |  |  | p. 10 ✓ “We found LLM-assisted outputs were rated substantially more creative than solo outputs on both tasks (title generation: paired-samples d, = 0.82; ... both p < .001)” |  |

*Why est_E21 is the main estimate:* Text reports main finding of LLM condition vs Solo condition

### E22 — In Stair design, LLM chat versus Solo on Product creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | text | Paired-samples comparison of LLM chat vs Solo |  |  |  |  |  |  |  | 2.03 | 2.03 | standardized_difference | SDs |  |  |  | <.001 |  |  | p. 10 ✓ “design solutions: paired-samples d, = 2.03; both p < .001” |  |

*Why est_E22 is the main estimate:* Text reports main finding of LLM condition vs Solo condition

### E23 — In Stair design, LLM chat versus Solo on Pairwise cosine similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23 | main | text | Standardized difference in pairwise similarity between LLM and Solo outputs |  | 0.338 |  |  | 0.5 |  |  | 1.10 | 1.1 | standardized_difference | SDs |  |  |  |  |  |  | p. 10 ✓ “In the open-ended design task... chat outputs were substantially more homogenized than solo outputs (mean pairwise cosine similarity: .500 vs. .338, d = 1.10)” |  |

*Why est_E23 is the main estimate:* Text reports main finding for homogenization effect

### E24 — In Title generation, LLM chat versus Solo on Pairwise cosine similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24 | main | text | Standardized difference in pairwise similarity between LLM and Solo outputs |  | 0.297 |  |  | 0.255 |  |  | - 0.25 | -0.25 | standardized_difference | SDs |  |  |  |  |  |  | p. 10 ✓ “In the title task... the pattern reversed: LLM-assisted titles were more diverse than solo titles (.255 vs. .297, d = - 0.25).” |  |

*Why est_E24 is the main estimate:* Text reports main finding for diversification effect

### E25 — In Personal challenge (Sample 2), ChatGPT versus No comparison group on Pairwise cosine similarity, for high CD vs low CD.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25 | main | text | Welch's t-test comparing similarity between above-median and below-median CD groups |  |  |  |  |  |  |  | 0.97 | 0.97 | standardized_difference | SDs |  |  |  | <.001 |  |  | p. 11 ✓ “The effect was strongest in the personal challenge task (d = 0.97, p < .001)” |  |

*Why est_E25 is the main estimate:* Text reports primary result for high vs low CD on output similarity

### E26 — In Social media post (Sample 2), ChatGPT versus No comparison group on Pairwise cosine similarity, for high CD vs low CD.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26 | main | text | Welch's t-test comparing similarity between above-median and below-median CD groups |  |  |  |  |  |  |  | 0.72 | 0.72 | standardized_difference | SDs |  |  |  | <.001 |  |  | p. 11 ✓ “social media post (d = 0.72, p < .001)” |  |

*Why est_E26 is the main estimate:* Text reports primary result for high vs low CD on output similarity

### E27 — In Business pitch (Sample 2), ChatGPT versus No comparison group on Pairwise cosine similarity, for high CD vs low CD.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27 | main | text | Welch's t-test comparing similarity between above-median and below-median CD groups |  |  |  |  |  |  |  | 0.54 | 0.54 | standardized_difference | SDs |  |  | 0.002 | .002 |  |  | p. 11 ✓ “and business pitch (d = 0.54, p = .002).” |  |

*Why est_E27 is the main estimate:* Text reports primary result for high vs low CD on output similarity

### E28 — In Business pitch (Sample 3), Google Gemini versus No comparison group on Pairwise cosine similarity, for high CD vs low CD.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28 | main | text | Welch's t-test comparing similarity between above-median and below-median CD groups |  |  |  |  |  |  |  | 0.65 | 0.65 | standardized_difference | SDs |  |  |  | <.001 |  |  | p. 11 ✓ “business pitch (d = 0.65, p < .001)” |  |

*Why est_E28 is the main estimate:* Text reports primary result for high vs low CD on output similarity

### E29 — In Personal challenge (Sample 3), Google Gemini versus No comparison group on Pairwise cosine similarity, for high CD vs low CD.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29 | main | text | Welch's t-test comparing similarity between above-median and below-median CD groups |  |  |  |  |  |  |  | 0.48 | 0.48 | standardized_difference | SDs |  |  | 0.007 | .007 |  |  | p. 11 ✓ “and personal challenge (d = 0.48, p = .007)” |  |

*Why est_E29 is the main estimate:* Text reports primary result for high vs low CD on output similarity

### E30 — In WildChat, ChatGPT conversations versus No comparison group on Pairwise cosine similarity, for high CD vs low CD.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30 | main | text | Association between CD and output similarity in naturalistic setting |  |  |  |  |  |  |  | 0.06 | 0.06 | standardized_difference | SDs |  |  | 0.31 | .31 |  |  | p. 11 ✓ “the pooled association between CD and output similarity was nonsignificant (d = 0.06, p = .31; SI Appendix)” |  |

*Why est_E30 is the main estimate:* Text reports primary result for high vs low CD on output similarity

### E31 — In Sample 1 Pooled, LLM chat versus No comparison group on Creative Direction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31 | main | Figure 4, row S1: ChatGPT, idea generation | Descriptive sample mean |  |  |  | 234 | 1.71 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “S1: ChatGPT, idea generation: (M = 1.71, N = 234)” | p. 11 ✓ “Sample 1: M = 1.71” |

*Why est_E31 is the main estimate:* Descriptive means reported as main finding for these samples

### E32 — In Sample 2 Pooled, ChatGPT versus No comparison group on Creative Direction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32 | main | Figure 4, row S2: ChatGPT, personal writing | Descriptive sample mean |  |  |  | 205 | 2.13 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “S2: ChatGPT, personal writing: (M = 2.13, N = 205)” | p. 11 ✓ “Sample 2: M = 2.12” |

*Why est_E32 is the main estimate:* Descriptive means reported as main finding for these samples

### E33 — In Sample 3 Pooled, Google Gemini versus No comparison group on Creative Direction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33 | main | Figure 4, row S3: Gemini, preregistered | Descriptive sample mean |  |  |  | 157 | 2.66 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “S3: Gemini, preregistered: (M = 2.66, N = 157)” | p. 11 ✓ “Sample 3: M = 2.66” |

*Why est_E33 is the main estimate:* Descriptive means reported as main finding for these samples

### E34 — In WildChat, ChatGPT conversations versus No comparison group on Creative Direction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34 | main | Figure 4, row S4: WildChat, naturalistic | Descriptive sample mean |  |  |  | 1941 | 3.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “S4: WildChat, naturalistic: (M = 3.30, N = 1941)” | p. 12 ✓ “Sample 4: M = 3.30” |

*Why est_E34 is the main estimate:* Descriptive means reported as main finding for these samples

### Estimands without a number

- E1: Figure 1 reports the agreement/correlation between automated LLM ratings and human ratings for validation purposes, not an estimate of treatment effect or outcome differences.
- E2: Figure 1 reports the agreement/correlation between automated LLM ratings and human ratings for validation purposes, not an estimate of treatment effect or outcome differences.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 18 ✓) |
| research_design | "online_rct" (p. 16 ✓) |
| identification_strategy | "random_assignment" (p. 16 ✓) |
| experimental_design | "within_person" (p. 16 ✓) |
| unit_of_analysis | "individual" (p. 18 ✓) |
| data_source | ["experimental_data", "online_platform_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 234 (p. 16 ✓) |
| preregistered | "yes" (p. 1 ✓) |
| preregistration_id | "https://aspredicted.org/wv4yv5.pdf" (p. 1 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" (p. 16 ✓) |
| focus_topic | "substitute_complement" (p. 3 ✓) |
| focus_topic_secondary | ["other"] [proposed: homogenization] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "Sample 1 provides the main experimental contrast (with vs without AI). Samples 2, 3, and 4 are observational/correlational analyses among LLM users." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Title generation" |
| task_label | "thinking_creatively" (p. 16 ✓) |
| soc_major_group | "27" (p. 16 ✓) |
| task_structure | "open_ended" (p. 16 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | "Title generation component of Sample 1." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Solo" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "Prolific users" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "solo work without AI" (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 16 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "LLM chat" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "Prolific users" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | 234 (p. 16 ✓) |
| arm_description | "GPT-4o chat interface" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| ai_use_required | "optional" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Stair design" |
| task_label | "thinking_creatively" (p. 16 ✓) |
| soc_major_group | "17" (p. 16 ✓) |
| task_structure | "open_ended" (p. 16 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | "Technical creativity component of Sample 1." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Solo" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "Prolific users" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "solo work without AI" (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 16 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "LLM chat" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "Prolific users" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | 234 (p. 16 ✓) |
| arm_description | "GPT-4o chat interface" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| ai_use_required | "optional" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Sample 1 Pooled" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 16 ✓) |
| task_structure | "open_ended" (p. 16 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | "Analysis pooled over T1 and T2 to evaluate overall process vs outcome correlation." |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "LLM chat" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "Prolific users" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | 234 (p. 16 ✓) |
| arm_description | "GPT-4o chat interface" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| ai_use_required | "optional" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "No comparison group" |
| is_baseline | true |
| control_type | "none" (p. 7 ✓) |
| sample_population | "Prolific users" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 16 ✓) |
| sample_expertise | "novice" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | 234 (p. 7 ✓) |
| arm_description | "no comparison group" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 16 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Social media post (Sample 2)" |
| task_label | "writing_editing" (p. 17 ✓) |
| soc_major_group | "27" (p. 17 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "No comparison group" |
| is_baseline | true |
| control_type | "none" (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 205 (p. 17 ✓) |
| arm_description | "no comparison group" (p. 17 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 17 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 205 (p. 17 ✓) |
| arm_description | "ChatGPT in a custom interface" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✗) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Product review (Sample 2)" |
| task_label | "writing_editing" (p. 17 ✓) |
| soc_major_group | "27" (p. 17 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "No comparison group" |
| is_baseline | true |
| control_type | "none" (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 205 (p. 17 ✓) |
| arm_description | "no comparison group" (p. 17 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 17 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 205 (p. 17 ✓) |
| arm_description | "ChatGPT in a custom interface" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✗) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Business pitch (Sample 2)" |
| task_label | "writing_editing" (p. 17 ✓) |
| soc_major_group | "13" (p. 17 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "No comparison group" |
| is_baseline | true |
| control_type | "none" (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 205 (p. 17 ✓) |
| arm_description | "no comparison group" (p. 17 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 17 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 205 (p. 17 ✓) |
| arm_description | "ChatGPT in a custom interface" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✗) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "Personal challenge (Sample 2)" |
| task_label | "writing_editing" (p. 17 ✓) |
| soc_major_group | "not_applicable" (p. 17 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "No comparison group" |
| is_baseline | true |
| control_type | "none" (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 205 (p. 17 ✓) |
| arm_description | "no comparison group" (p. 17 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 17 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 205 (p. 17 ✓) |
| arm_description | "ChatGPT in a custom interface" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✗) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

### Task T8

| field | value |
|---|---|
| task_id | "T8" |
| task_name | "Sample 2 Pooled" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 17 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Analysis pooled over T4-T7." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "No comparison group" |
| is_baseline | true |
| control_type | "none" (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 205 (p. 17 ✓) |
| arm_description | "no comparison group" (p. 17 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 17 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 205 (p. 17 ✓) |
| arm_description | "ChatGPT in a custom interface" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✗) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

### Task T9

| field | value |
|---|---|
| task_id | "T9" |
| task_name | "Social media post (Sample 3)" |
| task_label | "writing_editing" (p. 17 ✗) |
| soc_major_group | "27" (p. 17 ✗) |
| task_structure | "open_ended" (p. 17 ✗) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "No comparison group" |
| is_baseline | true |
| control_type | "none" (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 157 (p. 17 ✓) |
| arm_description | "no comparison group" (p. 17 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 17 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Google Gemini" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 157 (p. 17 ✓) |
| arm_description | "Google Gemini in a custom interface" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "Google Gemini" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✓) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

### Task T10

| field | value |
|---|---|
| task_id | "T10" |
| task_name | "Business pitch (Sample 3)" |
| task_label | "writing_editing" (p. 17 ✗) |
| soc_major_group | "13" (p. 17 ✗) |
| task_structure | "open_ended" (p. 17 ✗) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "No comparison group" |
| is_baseline | true |
| control_type | "none" (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 157 (p. 17 ✓) |
| arm_description | "no comparison group" (p. 17 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 17 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Google Gemini" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 157 (p. 17 ✓) |
| arm_description | "Google Gemini in a custom interface" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "Google Gemini" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✓) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

### Task T11

| field | value |
|---|---|
| task_id | "T11" |
| task_name | "Personal challenge (Sample 3)" |
| task_label | "writing_editing" (p. 17 ✗) |
| soc_major_group | "not_applicable" (p. 17 ✗) |
| task_structure | "open_ended" (p. 17 ✗) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "No comparison group" |
| is_baseline | true |
| control_type | "none" (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 157 (p. 17 ✓) |
| arm_description | "no comparison group" (p. 17 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 17 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Google Gemini" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 157 (p. 17 ✓) |
| arm_description | "Google Gemini in a custom interface" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "Google Gemini" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✓) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

### Task T12

| field | value |
|---|---|
| task_id | "T12" |
| task_name | "Sample 3 Pooled" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 17 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Analysis pooled over T9-T11." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "No comparison group" |
| is_baseline | true |
| control_type | "none" (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 157 (p. 17 ✓) |
| arm_description | "no comparison group" (p. 17 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 17 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Google Gemini" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "Prolific users" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "novice" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 157 (p. 17 ✓) |
| arm_description | "Google Gemini in a custom interface" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "Google Gemini" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✓) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

### Task T13

| field | value |
|---|---|
| task_id | "T13" |
| task_name | "WildChat" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 17 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Conversations filtered from a dataset of naturalistic ChatGPT use." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "No comparison group" |
| is_baseline | true |
| control_type | "none" (p. 17 ✓) |
| sample_population | "WildChat users" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "not_stated" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 1941 (p. 18 ✓) |
| arm_description | "no comparison group" (p. 17 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 17 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "ChatGPT conversations" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "WildChat users" (p. 17 ✓) |
| sample_population_type | "general_population" (p. 17 ✓) |
| sample_expertise | "not_stated" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 1941 (p. 18 ✓) |
| arm_description | "naturalistic ChatGPT access" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✓) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "observed_usage" (p. 17 ✓) |

### Task T14

| field | value |
|---|---|
| task_id | "T14" |
| task_name | "Meta-analysis" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 8 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Analysis pooled across all study samples." |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "No comparison group" |
| is_baseline | true |
| control_type | "none" (p. 8 ✓) |
| sample_population | "Pooled" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "not_stated" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 2537 (p. 8 ✓) |
| arm_description | "no comparison group" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "LLM" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "Pooled" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "not_stated" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 2537 (p. 8 ✓) |
| arm_description | "LLM access" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "LLM" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

14 task(s), 28 arm(s), 51 result row(s) (19 reference-arm rows, 51 marked main). Quotes found: 481/511.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Product creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Product creativity | full sample |  | main | ✓ |  |  |  | 0.82 |  | <.001 | text |
| T1 | C |  | Pairwise cosine similarity | full sample |  | reference | ✓ |  | 0.297 |  |  |  |  | text |
| T1 | T1 | C | Pairwise cosine similarity | full sample |  | main | ✓ |  | 0.255 |  | - 0.25 |  |  | text |
| T2 | C |  | Product creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Product creativity | full sample |  | main | ✓ |  |  |  | 2.03 |  | <.001 | text |
| T2 | C |  | Pairwise cosine similarity | full sample |  | reference | ✓ |  | 0.338 |  |  |  |  | text |
| T2 | T1 | C | Pairwise cosine similarity | full sample |  | main | ✓ |  | 0.5 |  | 1.10 |  |  | text |
| T3 | C2 |  | Product creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 2, row S1: ChatGPT idea generation |
| T3 | T1 | C2 | Product creativity | full sample |  | main | ✓ |  |  |  | 0.28 |  |  | Figure 2, row S1: ChatGPT idea generation |
| T3 | T1 | C2 | Product creativity | full sample |  | main | ✓ |  |  |  | .20 |  | 0.002 | text |
| T3 | T1 | C2 | Product creativity | full sample |  | main | ✓ |  |  |  | .09 |  | >.05 | text |
| T3 | C2 |  | Creative Direction | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, row S1: ChatGPT, idea generation |
| T3 | T1 | C2 | Creative Direction | full sample |  | main | ✓ | 234 | 1.71 |  |  |  |  | Figure 4, row S1: ChatGPT, idea generation |
| T4 | C3 |  | Pairwise cosine similarity | high CD vs low CD |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T2 | C3 | Pairwise cosine similarity | high CD vs low CD |  | main | ✓ |  |  |  | 0.72 |  | <.001 | text |
| T6 | C3 |  | Pairwise cosine similarity | high CD vs low CD |  | reference | ✓ |  |  |  |  |  |  | text |
| T6 | T2 | C3 | Pairwise cosine similarity | high CD vs low CD |  | main | ✓ |  |  |  | 0.54 |  | 0.002 | text |
| T7 | C3 |  | Pairwise cosine similarity | high CD vs low CD |  | reference | ✓ |  |  |  |  |  |  | text |
| T7 | T2 | C3 | Pairwise cosine similarity | high CD vs low CD |  | main | ✓ |  |  |  | 0.97 |  | <.001 | text |
| T8 | C3 |  | Product creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T8 | T2 | C3 | Product creativity | full sample |  | main | ✓ |  |  |  | .30 |  | <.001 | text |
| T8 | T2 | C3 | Product creativity | full sample |  | main | ✓ |  |  |  | 0.26 |  |  | Figure 2, row S2: ChatGPT personal writing |
| T8 | T2 | C3 | Product creativity | full sample |  | main | ✓ |  |  |  | .20 |  | 0.004 | text |
| T8 | T2 | C3 | Product creativity | full sample |  | main | ✓ |  |  |  | .07 |  | >.05 | text |
| T8 | C3 |  | Creative Direction | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T8 | T2 | C3 | Creative Direction | full sample |  | main | ✓ |  |  |  | .35 |  | <.001 | text |
| T8 | T2 | C3 | Creative Direction | full sample |  | main | ✓ |  |  |  | .26 |  | <.001 | text |
| T8 | T2 | C3 | Product creativity | full sample |  | main | ✓ |  |  |  | 0.053 |  |  | text |
| T8 | T2 | C3 | Product creativity | full sample |  | main | ✓ |  |  |  | 0.043 |  |  | text |
| T8 | T2 | C3 | Creative Direction | full sample |  | main | ✓ | 205 | 2.13 |  |  |  |  | Figure 4, row S2: ChatGPT, personal writing |
| T10 | C4 |  | Pairwise cosine similarity | high CD vs low CD |  | reference | ✓ |  |  |  |  |  |  | text |
| T10 | T3 | C4 | Pairwise cosine similarity | high CD vs low CD |  | main | ✓ |  |  |  | 0.65 |  | <.001 | text |
| T11 | C4 |  | Pairwise cosine similarity | high CD vs low CD |  | reference | ✓ |  |  |  |  |  |  | text |
| T11 | T3 | C4 | Pairwise cosine similarity | high CD vs low CD |  | main | ✓ |  |  |  | 0.48 |  | 0.007 | text |
| T12 | C4 |  | Product creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 2, row S3: Gemini, preregistered |
| T12 | T3 | C4 | Product creativity | full sample |  | main | ✓ |  |  |  | 0.36 |  |  | Figure 2, row S3: Gemini, preregistered |
| T12 | T3 | C4 | Product creativity | full sample |  | main | ✓ |  |  |  | .26 |  | 0.001 | text |
| T12 | T3 | C4 | Product creativity | full sample |  | main | ✓ |  |  |  | .24 |  | 0.002 | text |
| T12 | C4 |  | Creative Direction | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, row S3: Gemini, preregistered |
| T12 | T3 | C4 | Creative Direction | full sample |  | main | ✓ | 157 | 2.66 |  |  |  |  | Figure 4, row S3: Gemini, preregistered |
| T13 | C5 |  | Product creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 2, row S4: WildChat, naturalistic |
| T13 | T4 | C5 | Product creativity | full sample |  | main | ✓ |  |  |  | 0.28 |  |  | Figure 2, row S4: WildChat, naturalistic |
| T13 | T4 | C5 | Product creativity | full sample |  | main | ✓ |  |  |  | .28 |  | <.001 | text |
| T13 | T4 | C5 | Product creativity | full sample |  | main | ✓ |  |  |  | .01 |  | >.05 | text |
| T13 | C5 |  | Pairwise cosine similarity | high CD vs low CD |  | reference | ✓ |  |  |  |  |  |  | text |
| T13 | T4 | C5 | Pairwise cosine similarity | high CD vs low CD |  | main | ✓ |  |  |  | 0.06 |  | 0.31 | text |
| T13 | C5 |  | Creative Direction | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, row S4: WildChat, naturalistic |
| T13 | T4 | C5 | Creative Direction | full sample |  | main | ✓ | 1941 | 3.3 |  |  |  |  | Figure 4, row S4: WildChat, naturalistic |
| T14 | C6 |  | Product creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 2, row Fixed-effects summary |
| T14 | T5 | C6 | Product creativity | full sample |  | main | ✓ |  |  |  | 0.28 |  |  | Figure 2, row Fixed-effects summary |

### Checks: 43 failing, 6 warnings

- **fail** `tasks[3].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 17): "custom Replit-based writing interface that displayed the prompt, a live ChatGPT panel"
- **fail** `tasks[4].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 17): "custom Replit-based writing interface that displayed the prompt, a live ChatGPT panel"
- **fail** `tasks[5].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 17): "custom Replit-based writing interface that displayed the prompt, a live ChatGPT panel"
- **fail** `tasks[6].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 17): "custom Replit-based writing interface that displayed the prompt, a live ChatGPT panel"
- **fail** `tasks[7].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 17): "custom Replit-based writing interface that displayed the prompt, a live ChatGPT panel"
- **fail** `tasks[8].task_label` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post"
- **fail** `tasks[8].soc_major_group` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post"
- **fail** `tasks[8].task_structure` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post"
- **fail** `tasks[8].knowledge_education` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post"
- **fail** `tasks[8].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post"
- **fail** `tasks[8].interdependence` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post"
- **fail** `tasks[8].resources_context` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post"
- **fail** `tasks[9].task_label` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch"
- **fail** `tasks[9].soc_major_group` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch"
- **fail** `tasks[9].task_structure` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch"
- **fail** `tasks[9].knowledge_education` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch"
- **fail** `tasks[9].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch"
- **fail** `tasks[9].interdependence` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch"
- **fail** `tasks[9].resources_context` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch"
- **fail** `tasks[10].task_label` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch, and personal challenge response."
- **fail** `tasks[10].soc_major_group` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch, and personal challenge response."
- **fail** `tasks[10].task_structure` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch, and personal challenge response."
- **fail** `tasks[10].knowledge_education` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch, and personal challenge response."
- **fail** `tasks[10].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch, and personal challenge response."
- **fail** `tasks[10].interdependence` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch, and personal challenge response."
- **fail** `tasks[10].resources_context` quote_not_found: quote not found in the PDF text (p. 17): "three personal writing tasks with Google Gemini: social media post, business pitch, and personal challenge response."
- **fail** `tasks[11].results[1].stats` quote_not_found: quote not found in the PDF text (p. 8): "Figure 2: S3: Gemini, preregistered: r = 0.36 [0.21, 0.49] N = 157 | r = .36 in Sample 3 (N = 157; preregistered replica"
- **fail** `tasks[11].results[1].effect` quote_not_found: quote not found in the PDF text (p. 8): "Figure 2: S3: Gemini, preregistered: r = 0.36 [0.21, 0.49] N = 157 | r = .36 in Sample 3 (N = 157; preregistered replica"
- **fail** `tasks[12].results[1].stats` quote_not_found: quote not found in the PDF text (p. 8): "Figure 2: S4: WildChat, naturalistic: r = 0.28 [0.24, 0.32] N = 1,941; S1: ChatGPT idea generation: r = 0.28 [0.15, 0.39"
- **fail** `tasks[12].results[1].effect` quote_not_found: quote not found in the PDF text (p. 8): "Figure 2: S4: WildChat, naturalistic: r = 0.28 [0.24, 0.32] N = 1,941; S1: ChatGPT idea generation: r = 0.28 [0.15, 0.39"
- **fail** `tasks[2].results[2]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[3]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[7].results[2]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[7].results[3]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[7].results[4]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[7].results[7]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[7].results[8]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[7].results[9]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[7].results[10]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[11].results[2]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[11].results[3]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[12].results[2]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[12].results[3]` duplicate_main: a second main row for the same estimand
- **info** `estimates[est_E30]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **warn** `estimates[est_E3]` several_main_for_one_contrast: 6 main estimates for one task, arm pair, outcome, subgroup and horizon (est_E3, est_E5, est_E11, est_E12, est_E19, est_E20): one of them is not the treatment effect
- **warn** `estimates[est_E4]` several_main_for_one_contrast: 3 main estimates for one task, arm pair, outcome, subgroup and horizon (est_E4, est_E9, est_E10): one of them is not the treatment effect
- **warn** `estimates[est_E6]` several_main_for_one_contrast: 3 main estimates for one task, arm pair, outcome, subgroup and horizon (est_E6, est_E13, est_E14): one of them is not the treatment effect
- **warn** `estimates[est_E7]` several_main_for_one_contrast: 3 main estimates for one task, arm pair, outcome, subgroup and horizon (est_E7, est_E15, est_E16): one of them is not the treatment effect
- **warn** `estimates[est_E17]` several_main_for_one_contrast: 3 main estimates for one task, arm pair, outcome, subgroup and horizon (est_E17, est_E18, est_E32): one of them is not the treatment effect
