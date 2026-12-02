# Split extraction, a trial — Better Technology, Worse Motivation: Generative Artificial Intelligence’s Mediocrity Trap (2928f8fe3ffd)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 74,533 input and 54,269 output tokens, about $0.80. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Illustration tasks | Participants completed two illustration tasks based on novel excerpts, evaluated by expert judges for quality. | 219 professional and student artists | p. 8 ✓ “The main task was to create illustrations based on textual excerpts from novels.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | completed both tasks without AI | professional and student artists | 51 | p. 7 ✓ “A randomly assigned control group (N=51) completed both tasks without AI” | p. 7 ✓ “A randomly assigned control group (N=51) completed both tasks without AI” |
| T1 | T1 |  |  | Treatment | completed their first illustration task without AI and their second task with free access to an AI tool | professional and student artists | 168 | p. 7 ✓ “the treatment group (N=168) completed their first illustration task without AI and their second task with free access to an AI tool.” | p. 7 ✓ “the treatment group (N=168) completed their first illustration task without AI and their second task with free access to an AI tool.” |
| C2 | T1 | yes | no_ai_prior | Treatment (Task 1) | first illustration task without AI | professional and student artists | 168 | p. 7 ✓ “the treatment group (N=168)” | p. 8 ✓ “The first task, completed by all participants without AI access, served as a baseline.” |
| C3 | T1 | yes | no_ai_prior | Control (Task 1) | first illustration task without AI | professional and student artists in the control group | 51 |  | p. 11 ✓ “With AI (Task 2), the time use of the control group remains unchanged, while the treatment group significantly reduces time.” |
| T2 | T1 |  |  | Adopters | used AI in Task 2 | treated participants who used AI |  |  | p. 17 ✓ ““Adopters” are treated participants who used AI in Task 2, identified by self-report and video verification.” |
| C4 | T1 | yes | no_ai_prior | Adopters (Task 1) | performance without AI | treated participants who used AI in Task 2 |  |  | p. 9 ✓ “comparing their performance without AI (Task 1, blue curve) and with AI (Task 2, red curve).” |
| T3 | T1 |  |  | Nonadopters | chose not to use the AI tool | treated participants who did not use AI |  |  | p. 9 ✓ “Because adoption is voluntary and endogenous, we do not compare outcomes between adopters and nonadopters.” |
| C5 | T1 | yes | no_ai_prior | Nonadopters (Task 1) | baseline before choosing not to use AI | treated participants who did not use AI |  |  | p. 8 ✓ “nonadopters within the treatment group, i.e., those who received the same early access but chose not to use the AI tool, show no systematic change” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_qual_15m | Quality at 15-minute intervals | 0-100 scale | up | performance | rating | productivity_quality | output | evaluated by expert judges (university professors and industry professionals) on a 0–100 scale of overall quality. | p. 9 ✓ “These snapshots captured the states of the work at fixed times and, together with the final outputs, served as the materials for evaluation.” |
| O_qual | Final output quality | normalized score | up | performance | rating | productivity_quality | output | expert score at completion, normalized within judge–topic before averaging | p. 20 ✓ “Quality is the expert score at completion, normalized within judge–topic before averaging.” |
| O_time | Minutes worked | minutes | down | performance | duration | productivity_time | worker | time spent before submission | p. 11 ✓ “Figure 2A plots mean minutes worked by treatment assignment and task. Without AI (Task 1), creators spend 122 minutes on average.” |
| O_inc_qual | Incremental quality gain | points | up | performance | rating | productivity_quality | output | change in rated quality between adjacent snapshots at each 15-minute interval | p. 19 ✓ “mean change in rated quality between adjacent snapshots at each 15-minute interval for the same adopters across tasks.” |
| O_qual_time | Joint change in time and quality | share | neutral | performance | other | other | worker | change in time spent and the change in final quality from Task 1 to Task 2 | p. 21 ✓ “change in time spent (x-axis, minutes) and the change in final quality (y-axis, normalized score points) from Task 1 to Task 2” |
| O_sim | Output similarity | similarity score | neutral | performance | other | output_diversity | output | within-topic cosine similarity between Sentence-BERT embeddings of one-sentence captions | p. 12 ✓ “computing within-topic cosine similarity between Sentence-BERT embeddings of one-sentence captions generated by BLIP-2” |
| O_pers | Performance persistence | slope | neutral | performance | dispersion | performance_dispersion | output | slope from regressing Task-2 quality on Task-1 quality | p. 13 ✓ “In the control group, creators who perform better on the first illustration also tend to perform better on the second; the slope from regressing Task-2 quality on Task-1 quality is 0.26” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T2 vs C4 | O_qual_15m | full sample | Task 2 | pre_vs_post |  | Figure 1 | In Illustration tasks, Adopters versus Adopters (Task 1) on Quality at 15-minute intervals, at Task 2. | p. 9 ✓ “Figure 1A plots average quality scores at 15-minute intervals for the same creators across tasks” |
| E2 | T1 | T1 vs C | O_qual_15m | full sample | Task 2 | ai_vs_no_ai |  | Figure 1 | In Illustration tasks, Treatment versus Control on Quality at 15-minute intervals, at Task 2. | p. 10 ✓ “Figure 1B plots the coefficients of the interactions AI × 15-minute interval from a regression of output quality” |
| E3 | T1 | T1 vs C | O_time | full sample | Task 2 | ai_vs_no_ai |  | Figure 2 | In Illustration tasks, Treatment versus Control on Minutes worked, at Task 2. | p. 18 ✓ “The treatment effect is estimated from a task level difference-in-differences with participant fixed effects” |
| E4 | T1 | T1 vs C2 | O_time | full sample | Task 2 | pre_vs_post |  | Figure 2 | In Illustration tasks, Treatment versus Treatment (Task 1) on Minutes worked, at Task 2. | p. 11 ✓ “Figure 2B highlights the distributional changes among treated participants. Without AI (Task 1), the distribution is unimodal” |
| E5 | T1 | C vs C3 | O_time | full sample | Task 2 | pre_vs_post |  | Figure 2 | In Illustration tasks, Control versus Control (Task 1) on Minutes worked, at Task 2. | p. 18 ✓ “Panel A reports the mean minutes worked to finish each task for the treatment and control groups” |
| E6 | T1 | T2 vs C4 | O_inc_qual | full sample | Task 2 | pre_vs_post |  | Figure 3 | In Illustration tasks, Adopters versus Adopters (Task 1) on Incremental quality gain, at Task 2. | p. 11 ✓ “We calculate the average quality improvement achieved during each 15-minute interval for AI adopters (Figure 3A).” |
| E7 | T1 | T1 vs C | O_qual | full sample | Task 2 | ai_vs_no_ai |  | Figure 4 | In Illustration tasks, Treatment versus Control on Final output quality, at Task 2. | p. 12 ✓ “Figure 4A reports average final quality by task and treatment assignment. On average, the final quality increases by 0.11 SD” |
| E8 | T1 | T1 vs C2 | O_qual | full sample | Task 2 | pre_vs_post |  | Figure 4 | In Illustration tasks, Treatment versus Treatment (Task 1) on Final output quality, at Task 2. | p. 12 ✓ “Figure 4B shows that AI assistance reduces the share of low-quality outputs while simultaneously increasing the proportion of high-quality work.” |
| E9 | T1 | C vs C3 | O_qual | full sample | Task 2 | pre_vs_post |  | Figure 4 | In Illustration tasks, Control versus Control (Task 1) on Final output quality, at Task 2. | p. 20 ✓ “Panel A plots mean final quality for treatment and control groups; error bars are 95% confidence intervals.” |
| E10 | T1 | T1 vs C | O_qual_time | full sample |  | ai_vs_no_ai |  | Figure 5 | In Illustration tasks, Treatment versus Control on Joint change in time and quality. | p. 13 ✓ “A formal comparison confirmed that this joint pattern of changes in time and quality within the treatment group was significantly different from the pattern observed in the control group” |
| E11 | T1 | T1 vs C2 | O_sim | full sample | Task 2 | pre_vs_post |  |  | In Illustration tasks, Treatment versus Treatment (Task 1) on Output similarity, at Task 2. | p. 12 ✓ “The distribution of pairwise cosine similarities is very similar to the baseline, suggesting that collective diversity is preserved” |
| E12 | T1 | T1 vs C | O_time | lower baseline performance quartiles | Task 2 | ai_vs_no_ai |  |  | In Illustration tasks, Treatment versus Control on Minutes worked, for lower baseline performance quartiles, at Task 2. | p. 13 ✓ “the average reduction in time spent is similar across baseline skill quartiles” |
| E13 | T1 | T1 vs C | O_time | higher baseline performance quartiles | Task 2 | ai_vs_no_ai |  |  | In Illustration tasks, Treatment versus Control on Minutes worked, for higher baseline performance quartiles, at Task 2. | p. 13 ✓ “the average reduction in time spent is similar across baseline skill quartiles” |
| E14 | T1 | T1 vs C | O_qual | lower baseline performance quartiles | Task 2 | ai_vs_no_ai |  |  | In Illustration tasks, Treatment versus Control on Final output quality, for lower baseline performance quartiles, at Task 2. | p. 13 ✓ “quality gains from AI are larger for lower baseline performance quartiles” |
| E15 | T1 | T1 vs C | O_qual | higher baseline performance quartiles | Task 2 | ai_vs_no_ai |  |  | In Illustration tasks, Treatment versus Control on Final output quality, for higher baseline performance quartiles, at Task 2. | p. 13 ✓ “although these differences across quartiles are not statistically significant.” |
| E16 | T1 | T1 vs C | O_qual | lower vs higher baseline performance quartiles | Task 2 | interaction |  |  | In Illustration tasks, Treatment versus Control on Final output quality, for lower vs higher baseline performance quartiles, at Task 2. | p. 13 ✓ “although these differences across quartiles are not statistically significant. This pattern is not driven by differential time adjustment” |
| E17 | T1 | T2 vs C | O_pers | full sample |  | ai_vs_no_ai |  |  | In Illustration tasks, Adopters versus Control on Performance persistence. | p. 13 ✓ “In contrast, among AI adopters, this slope falls to just 0.09 and is statistically insignificant” |
| E18 | T1 | T3 vs C5 | O_time | full sample | Task 2 | pre_vs_post |  |  | In Illustration tasks, Nonadopters versus Nonadopters (Task 1) on Minutes worked, at Task 2. | p. 8 ✓ “nonadopters within the treatment group, i.e., those who received the same early access but chose not to use the AI tool, show no systematic change in their time spent” |
| E19 | T1 | T2 vs C4 | O_qual_15m | early stoppers | Task 2 | pre_vs_post |  |  | In Illustration tasks, Adopters versus Adopters (Task 1) on Quality at 15-minute intervals, for early stoppers, at Task 2. | p. 10 ✓ “Both groups show the same pattern of an initial acceleration with AI followed by a faster plateau” |
| E20 | T1 | T2 vs C4 | O_qual_15m | late stoppers | Task 2 | pre_vs_post |  |  | In Illustration tasks, Adopters versus Adopters (Task 1) on Quality at 15-minute intervals, for late stoppers, at Task 2. | p. 10 ✓ “Both groups show the same pattern of an initial acceleration with AI followed by a faster plateau” |
| E21 | T1 | T3 vs C5 | O_qual_15m | full sample | Task 2 | pre_vs_post |  |  | In Illustration tasks, Nonadopters versus Nonadopters (Task 1) on Quality at 15-minute intervals, at Task 2. | p. 10 ✓ “This includes nonadopters in the treatment group... Both groups show stable quality trajectories across their two tasks” |
| E22 | T1 | C vs C3 | O_qual_15m | full sample | Task 2 | pre_vs_post |  |  | In Illustration tasks, Control versus Control (Task 1) on Quality at 15-minute intervals, at Task 2. | p. 10 ✓ “entire control group (which did not have access to AI). Both groups show stable quality trajectories across their two tasks” |

## b. The exhibits as printed

### Table 1 (p. 20) — Summary Statistics

Cells found on the page: 40/40 (table_cells).

| Variables | Control(N=51) | Treatment(N=168) | Difference | p-value |
|---|---|---|---|---|
| Female | 0.76 | 0.77 | –0.01 | 0.90 |
| Age | 22.78 | 23.43 | –0.64 | 0.47 |
| Education (years) | 16.02 | 16.40 | –0.38 | 0.01** |
| Employed | 0.33 | 0.26 | 0.08 | 0.28 |
| Majored in art | 0.73 | 0.68 | 0.04 | 0.58 |
| Took art exam | 0.61 | 0.62 | –0.01 | 0.89 |
| Working experience (years) | 2.35 | 2.25 | 0.10 | 0.59 |
| Ever full-time in art/design | 0.25 | 0.27 | –0.01 | 0.86 |
| Used graphic AI | 0.78 | 0.82 | –0.04 | 0.55 |
| Used LLM | 0.84 | 0.84 | 0.00 | 0.95 |

*Notes:* AI = artificial intelligence, LLM = large language model. Notes: This table reports the raw means for the treatment and control groups, along with the differences in means and corresponding p-values. “Employed” equals 1 if the participant is currently employed. “Took art exam for college” equals 1 if the participant took the art track entrance exam for college, and 0 otherwise. “Ever full-time in art/design” indicates whether the respondent has ever held a full-time job in an art or design-related field. “Used graphic AI” and “Used LLM” refer to self-reported use of generative AI tools for visual and language-based tasks, respectively. Source: Authors’ calculations.

### Figure 1 (p. 21) — Effects of Artificial Intelligence on Quality–Time Trajectory

Shows mean quality at 15-minute intervals and effect of AI access on quality

### Figure 2 (p. 22) — Effects of Artificial Intelligence Access on Time Spent

Shows mean minutes worked and distribution of minutes worked

### Figure 3 (p. 23) — Incremental Quality Gains and Stopping Decisions

Shows mean incremental quality gain and stopping probability versus prior 15-minute quality gain

### Figure 4 (p. 24) — Effects of Artificial Intelligence on Final Output Quality

Shows mean final quality and distribution of final output quality

### Figure 5 (p. 25) — Within-Creator Change in Time and Quality (Task 2 – Task 1)

Scatterplot showing within-creator change in time and quality

### Numbers stated in the text

- p. 6 ✓ “The negative effect on motivation results in shorter work sessions for 77% of illustrators.” — Percentage of illustrators with shorter work sessions
- p. 6 ✓ “Without generative AI, illustrators are most likely to work until the time limit (at the 150-minute mark), creating a single peak in the time distribution.” — Time limit and peak distribution without AI
- p. 6 ✓ “The new peak around the 60-minute mark is precisely where the quality curve associated with generative AI assistance starts to flatten, indicating that additional time yields minimal further improvement.” — New peak distribution with AI
- p. 6 ✓ “For 38% of the illustrators, the detrimental impact of generative AI on motivation outweighs its direct productivity benefits.” — Percentage of illustrators where negative motivation impact outweighs benefits
- p. 6 ✓ “Further analysis reveals that most of these creators (32% of 38%) also shorten their time spent on tasks, pointing to a strategic decision to stop earlier in response to the flattening of the quality curve.” — Creators who shorten time spent and experience lower quality
- p. 7 ✓ “We conducted an experiment involving 219 professional and student artists.” — Total sample size
- p. 7 ✓ “We employed a within-subject design where the treatment group (N=168) completed their first illustration task without AI and their second task with free access to an AI tool.” — Treatment group sample size and design
- p. 7 ✓ “A randomly assigned control group (N=51) completed both tasks without AI to account for potential order effects between tasks.” — Control group sample size and design
- p. 7 ✓ “We implemented a 1:3 allocation ratio (control:treatment) to allow for more detailed analysis within the treatment group, while maintaining sufficient statistical power in the control group to account for potential order effects between the two tasks.” — Allocation ratio
- p. 7 ✓ “Each participant had a 25% probability of being assigned to the control group and a 75% probability of being assigned to the treatment group.” — Assignment probabilities
- p. 8 ✓ “The sample consisted of over 70% female participants, reflecting the gender composition commonly observed in the fields of art and visual design.” — Gender composition of the sample
- p. 8 ✓ “Approximately 74% of the participants were college students majoring in art and design, while the remaining participants were employed full-time.” — Participant occupation/student status
- p. 8 ✓ “On average, the participants had 16 years of education and were 23 years old.” — Average education and age of participants
- p. 8 ✓ “Notably, more than 80% of the participants reported previous experience with AI tools such as large language models and text-to-image systems.” — Participants' prior AI experience
- p. 8 ✓ “We prepared 12 distinct topics based on paragraphs extracted from four well-known novels.” — Number of experimental topics and sources
- p. 8 ✓ “Each task was capped at a 2.5-hour time limit for comparability. 4” — Task time limit
- p. 8 ✓ “We set the limit at 150 minutes to reflect practice.” — Task time limit in minutes
- p. 8 ✓ “To facilitate effective use of the AI tool, participants in the treatment group were granted access to the platform 30 minutes before their second illustration task, while the task topic itself was released only at the official start time.” — AI familiarization window
- p. 9 ✓ “Each participant received a base payment of CNY100, and performance bonuses were awarded for the best submissions: one top prize (CNY10,000), two second-tier prizes (CNY5,000 each) and five third-tier prizes (CNY2,000 each).” — Participant compensation and tournament prizes
- p. 9 ✓ “From each video, we extracted static snapshots at 15-minute intervals.” — Interval for extracting workflow snapshots
- p. 9 ✓ “Illustrations were evaluated by expert judges (university professors and industry professionals) on a 0–100 scale of overall quality.” — Quality evaluation scale
- p. 10 ✓ “Each image (final or snapshot) was rated by at least five independent judges.” — Number of judges per image
- p. 13 ✓ “Within the treatment group, 79% adopted the AI tool during their second task.” — AI adoption rate in the treatment group
- p. 13 ✓ “For quality curve analysis, usable video data are available for 146 participants; 73 participants were excluded due to recording failures or corrupted files.” — Sample size for video analysis and exclusions
- p. 13 ✓ “The single-judge ICC is 0.48; with about 5 judges per picture, the implied reliability of the mean score is about 0.82 (similar when including topic and time interval fixed effects).” — Inter-judge reliability scores
- p. 14 ✓ “There is a rapid, almost immediate surge in quality: AI users reach an average quality score of 50 points in just 15 minutes, a level that requires 60 minutes without AI.” — AI effect on initial quality speed
- p. 14 ✓ “Figure 1B plots the coefficients of the interactions AI × 15-minute interval from a regression of output quality, confirming that AI access significantly increases quality during the first 60 minutes; thereafter, the magnitude of the improvement decreases and becomes statistically insignificant after 90 minutes.” — Duration of significant AI quality effects
- p. 15 ✓ “Without AI (Task 1), creators spend 122 minutes on average.” — Average time spent without AI
- p. 15 ✓ “Using difference-in-differences estimation with creator fixed effects, we find that AI access reduces the time spent by 24 minutes (0.63 SD, p < 0.001).” — Estimated reduction in time spent due to AI access
- p. 15 ✓ “Without AI (Task 1), the distribution is unimodal, with most creators working up to the maximum allowed time of 150 minutes.” — Time distribution pattern without AI
- p. 15 ✓ “With AI (Task 2), the distribution becomes distinctly bimodal, with a new peak emerging around the 60-minute mark.” — Time distribution pattern with AI
- p. 15 ✓ “Without AI, incremental quality gains remain strictly positive until the 120-minute mark.” — Duration of positive incremental quality gains without AI
- p. 15 ✓ “With AI, quality improvements are consistently lower and become statistically indistinguishable from zero by the 60-minute mark.” — Point at which quality gains become zero with AI
- p. 16 ✓ “A small subset (7%) stopped after achieving high incremental gains, suggesting some creators may act as “target earners“ who stop once reaching desired quality levels, a behavior observed primarily in AI-assisted tasks.” — Share of creators stopping after high gains
- p. 16 ✓ “Controlling for creator fixed effects, a 10-point decrease in the prior interval’s quality gain is associated with a 3-percentage-point increase in the probability of stopping ( p < 0.001).” — Effect of lower quality gain on stopping probability
- p. 16 ✓ “On average, the final quality increases by 0.11 SD, a modest and statistically insignificant change ( p = 0.363).” — Average effect of AI on final output quality
- p. 16 ✓ “Without AI, additional time is positively correlated with final quality (approximately 0.3 quality points per 10 minutes, p = 0 .05).” — Correlation between time and quality without AI
- p. 16 ✓ “With AI, this slope drops to nearly zero (0.06 quality points per 10 minutes, p = 0.672), suggesting that the final quality of the output depends mainly on the initial idea generation and conceptualization, rather than on the implementation.” — Correlation between time and quality with AI
- p. 17 ✓ “We find that 77% of creators reduced the time they spent compared to their earlier work without AI, and approximately 62% achieved higher output quality.” — Percentage of creators reducing time and improving quality with AI
- p. 17 ✓ “Among creators who experienced lower quality, the vast majority (32% out of 38%) also reduced their time spent on the task.” — Percentage of creators reducing time among those with lower quality
- p. 17 ✓ “A formal comparison confirmed that this joint pattern of changes in time and quality within the treatment group was significantly different from the pattern observed in the control group (chi-square test, p = 0.007).” — Statistical significance of joint time-quality change differences
- p. 17 ✓ “If creators were randomly deciding how long to spend on the task, around 50% of the creators would reduce their time input, and the other 50% would increase.” — Hypothetical baseline for random time adjustment
- p. 17 ✓ “In the control group, creators who perform better on the first illustration also tend to perform better on the second; the slope from regressing Task-2 quality on Task-1 quality is 0.26 ( p = 0 .09).” — Performance persistence across tasks in control group
- p. 17 ✓ “In contrast, among AI adopters, this slope falls to just 0.09 and is statistically insignificant ( p = 0.343) (Appendix Figures A.7, Panels C and D).” — Performance persistence across tasks among AI adopters

## c. The estimates mapped to the estimands

### E1 — In Illustration tasks, Adopters versus Adopters (Task 1) on Quality at 15-minute intervals, at Task 2.

*No estimate mapped.*

### E2 — In Illustration tasks, Treatment versus Control on Quality at 15-minute intervals, at Task 2.

*No estimate mapped.*

### E3 — In Illustration tasks, Treatment versus Control on Minutes worked, at Task 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | text | Difference-in-differences with creator fixed effects |  | 122 |  |  |  |  |  | 24 | -24 | difference_in_differences | minutes |  |  | 0.001 | < 0.001 |  |  | p. 15 ✓ “Using difference-in-differences estimation with creator fixed effects, we find that AI access reduces the time spent by 24 minutes (0.63 SD, p < 0.001).” |  |
| est_E3_2 | supporting | text | Difference-in-differences with creator fixed effects, standardized |  |  |  |  |  |  |  | 0.63 | -0.63 | standardized_difference | SDs |  |  | 0.001 | < 0.001 |  |  | p. 15 ✓ “Using difference-in-differences estimation with creator fixed effects, we find that AI access reduces the time spent by 24 minutes (0.63 SD, p < 0.001).” |  |

*Why est_E3_1 is the main estimate:* Stated in the main text as the primary estimate of the effect of AI on time spent.

### E4 — In Illustration tasks, Treatment versus Treatment (Task 1) on Minutes worked, at Task 2.

*No estimate mapped.*

### E5 — In Illustration tasks, Control versus Control (Task 1) on Minutes worked, at Task 2.

*No estimate mapped.*

### E6 — In Illustration tasks, Adopters versus Adopters (Task 1) on Incremental quality gain, at Task 2.

*No estimate mapped.*

### E7 — In Illustration tasks, Treatment versus Control on Final output quality, at Task 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | text | Difference-in-differences estimation (implied) |  |  |  |  |  |  |  | 0.11 | 0.11 | standardized_difference | SDs |  |  | 0.363 | 0.363 |  |  | p. 16 ✓ “On average, the final quality increases by 0.11 SD, a modest and statistically insignificant change ( p = 0.363).” |  |

*Why est_E7_1 is the main estimate:* Main text reporting the average treatment effect on final quality.

### E8 — In Illustration tasks, Treatment versus Treatment (Task 1) on Final output quality, at Task 2.

*No estimate mapped.*

### E9 — In Illustration tasks, Control versus Control (Task 1) on Final output quality, at Task 2.

*No estimate mapped.*

### E10 — In Illustration tasks, Treatment versus Control on Joint change in time and quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | text | Chi-square test comparing joint distribution changes |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.007 | 0.007 | chi-square test |  | p. 17 ✓ “A formal comparison confirmed that this joint pattern of changes in time and quality within the treatment group was significantly different from the pattern observed in the control group (chi-square test, p = 0.007).” |  |

*Why est_E10_1 is the main estimate:* Main text reporting the statistical significance of the joint change in time and quality.

### E11 — In Illustration tasks, Treatment versus Treatment (Task 1) on Output similarity, at Task 2.

*No estimate mapped.*

### E12 — In Illustration tasks, Treatment versus Control on Minutes worked, for lower baseline performance quartiles, at Task 2.

*No estimate mapped.*

### E13 — In Illustration tasks, Treatment versus Control on Minutes worked, for higher baseline performance quartiles, at Task 2.

*No estimate mapped.*

### E14 — In Illustration tasks, Treatment versus Control on Final output quality, for lower baseline performance quartiles, at Task 2.

*No estimate mapped.*

### E15 — In Illustration tasks, Treatment versus Control on Final output quality, for higher baseline performance quartiles, at Task 2.

*No estimate mapped.*

### E16 — In Illustration tasks, Treatment versus Control on Final output quality, for lower vs higher baseline performance quartiles, at Task 2.

*No estimate mapped.*

### E17 — In Illustration tasks, Adopters versus Control on Performance persistence.

*No estimate mapped.*

### E18 — In Illustration tasks, Nonadopters versus Nonadopters (Task 1) on Minutes worked, at Task 2.

*No estimate mapped.*

### E19 — In Illustration tasks, Adopters versus Adopters (Task 1) on Quality at 15-minute intervals, for early stoppers, at Task 2.

*No estimate mapped.*

### E20 — In Illustration tasks, Adopters versus Adopters (Task 1) on Quality at 15-minute intervals, for late stoppers, at Task 2.

*No estimate mapped.*

### E21 — In Illustration tasks, Nonadopters versus Nonadopters (Task 1) on Quality at 15-minute intervals, at Task 2.

*No estimate mapped.*

### E22 — In Illustration tasks, Control versus Control (Task 1) on Quality at 15-minute intervals, at Task 2.

*No estimate mapped.*

### Estimands without a number

- E1: Figure 1A plots mean quality at intervals but prints no exact numerical point estimates.
- E2: Figure 1B plots coefficients of the DiD interaction but prints no explicit numerical estimates.
- E4: Figure 2A plots mean minutes worked for each task arm but lacks printed numbers for the bars.
- E5: Figure 2A shows the control group's minutes worked visually without numerical labels.
- E6: Figure 3A plots mean incremental quality gain but does not print the specific numerical values.
- E8: Figure 4A shows final quality changes visually but prints no numerical differences.
- E9: Figure 4A plots control group baseline and follow-up final quality without numbers.
- E11: The text mentions that output similarity remains unchanged but prints no numerical difference.
- E12: Effects by lower baseline performance quartiles are reported in Appendix Figures A.7, which is unavailable.
- E13: Effects by higher baseline performance quartiles are reported in Appendix Figures A.7.
- E14: Final quality by lower baseline skill quartile is reported in Appendix Figures A.7.
- E15: Final quality by higher baseline skill quartile is reported in Appendix Figures A.7.
- E16: The interaction of treatment and baseline skill is explored in Appendix Figures A.7.
- E17: The text reports the persistence slope for both arms separately (0.26 and 0.09) but does not print the estimate of the difference between them.
- E18: Time spent for nonadopters is discussed through Appendix Figure A.5.
- E19: Quality trajectories for early stoppers are plotted in Appendix Figure A.3.
- E20: Quality trajectories for late stoppers are plotted in Appendix Figure A.3.
- E21: Nonadopters' quality trajectories are relegated to Appendix Figure A.4.
- E22: Control group quality trajectories across intervals are shown in Appendix Figure A.4.

### Effect estimates in the exhibits that belong to no estimand

- text, page 14: Time required to reach a quality score of 50 points with and without AI
- text, page 16: Effect of prior interval's quality gain on the probability of stopping work in the next 15 minutes
- text, page 17: Proportion of AI adopters who reduced their time spent relative to Task 1

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "online_rct" (p. 7 ✓) |
| identification_strategy | "random_assignment" (p. 7 ✓) |
| experimental_design | "within_person" (p. 7 ✓) |
| unit_of_analysis | "individual" (p. 7 ✓) |
| data_source | ["experimental_data"] (p. 7 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 8 |
| period_end_year | 2024 (p. 7 ✓) |
| period_end_month | 9 |
| sample_size | 219 (p. 7 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | "productivity" (p. 5 ✓) |
| focus_topic_secondary | ["inequality"] (p. 6 ✓) |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Illustration tasks" |
| task_label | "thinking_creatively" (p. 8 ✓) |
| soc_major_group | "27" (p. 7 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "professional and student artists" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | 51 (p. 7 ✓) |
| arm_description | "completed both tasks without AI" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "professional and student artists" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | 168 (p. 7 ✓) |
| arm_description | "completed their first illustration task without AI and their second task with free access to an AI tool" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "Tiamat" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "optional" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Treatment (Task 1)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 8 ✓) |
| sample_population | "professional and student artists" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | 168 (p. 7 ✓) |
| arm_description | "first illustration task without AI" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Control (Task 1)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 11 ✓) |
| sample_population | "professional and student artists" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | 51 (p. 11 ✓) |
| arm_description | "first illustration task without AI" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Adopters" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "treated participants who used AI" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | null (p. 17 ✓) |
| arm_description | "used AI in Task 2" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "Tiamat" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "optional" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Adopters (Task 1)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 9 ✓) |
| sample_population | "treated participants who used AI" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "performance without AI" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Nonadopters" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "treated participants who did not use AI" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "chose not to use the AI tool" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | "optional" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Nonadopters (Task 1)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 8 ✓) |
| sample_population | "treated participants who did not use AI" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "baseline before choosing not to use AI" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 8 arm(s), 7 result row(s) (3 reference-arm rows, 6 marked main). Quotes found: 115/115.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Minutes worked | full sample | Task 2 | reference | ✓ |  | 122 |  |  |  |  | text |
| T1 | T1 | C | Minutes worked | full sample | Task 2 | main | ✓ |  |  |  | 24 |  | < 0.001 | text |
| T1 | T1 | C | Minutes worked | full sample | Task 2 | supporting |  |  |  |  | 0.63 |  | < 0.001 | text |
| T1 | C |  | Final output quality | full sample | Task 2 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Final output quality | full sample | Task 2 | main | ✓ |  |  |  | 0.11 |  | 0.363 | text |
| T1 | C |  | Joint change in time and quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Joint change in time and quality | full sample |  | main | ✓ |  |  |  |  |  | 0.007 | text |

### Checks: 1 failing, 97 warnings

- **fail** `tasks[0].arms[3].n_arm` number_not_in_quote: n_arm = 51 does not appear in its quote
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_inc_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_pers
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_sim
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_qual_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_inc_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_qual_15m
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_pers
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_qual_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_inc_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_qual_15m
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_pers
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_sim
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_qual_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_inc_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_qual_15m
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_pers
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_sim
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_qual_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_inc_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_qual_15m
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_pers
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_sim
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_qual_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_inc_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_qual_15m
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_sim
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_qual_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_inc_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_qual_15m
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_pers
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_sim
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_qual_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_inc_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_qual_15m
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_pers
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_sim
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_qual_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_pers
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_sim
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C5 on O_qual_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C5 on O_inc_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C5 on O_qual_15m
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C5 on O_time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C5 on O_pers
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C5 on O_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C5 on O_sim
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 8 of 8; outcomes 7 of 7
- estimands: 22 in both runs, 0 only here, 0 only in r2
- estimates: 4 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 52/64
- design cells over 0 runs and the primary: 70 agree, 12 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
- `tasks[0].arms[1].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
- `tasks[0].arms[1].ai_role`: 'human_review' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[2].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
- `tasks[0].arms[3].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
- `tasks[0].arms[4].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
- `tasks[0].arms[4].ai_role`: 'human_review' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[5].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
- `tasks[0].arms[6].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
- `tasks[0].arms[6].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[0].arms[6].ai_measure`: None by 2 of 3 readings; also experimental_access (1)
- `tasks[0].arms[7].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
