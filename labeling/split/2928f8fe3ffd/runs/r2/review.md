# Split extraction, a trial — Better Technology, Worse Motivation: Generative Artificial Intelligence’s Mediocrity Trap (2928f8fe3ffd)

Four passes run 2026-11-04 01:10 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 34,913 input and 8,027 output tokens, about $0.17. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Illustration task | Creating illustrations based on textual excerpts from novels. | 219 professional and student artists | p. 7 ✓ “Each participant completed two illustrations based on novel excerpts, a creative task familiar from prior academic or professional experience.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Completed both illustration tasks without AI access | Professional and student artists randomly assigned to control | 51 | p. 7 ✓ “A randomly assigned control group (N=51) completed both tasks without AI to account for potential order effects between tasks.” | p. 7 ✓ “A randomly assigned control group (N=51) completed both tasks without AI to account for potential order effects between tasks.” |
| T1 | T1 |  |  | Treatment group | Completed the first illustration task without AI and the second task with free access to an AI tool | Professional and student artists randomly assigned to treatment | 168 | p. 7 ✓ “the treatment group (N=168) completed their first illustration task without AI and their second task with free access to an AI tool.” | p. 7 ✓ “the treatment group (N=168) completed their first illustration task without AI and their second task with free access to an AI tool.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_1 | Quality at 15-minute intervals | score | up | performance | rating | productivity_quality | output | Evaluated by expert judges on a 0-100 scale of overall quality | p. 9 ✓ “From each video, we extracted static snapshots at 15-minute intervals. These snapshots captured the states of the work at fixed times and, together with the final outputs, served as the materials for evaluation.” |
| out_2 | Time spent | minutes | down | performance | duration | productivity_time | worker | Minutes worked to finish each task | p. 22 ✓ “Panel A reports the mean minutes worked to finish each task for the treatment and control groups; error bars are 95% confidence intervals.” |
| out_3 | Incremental quality gain | score points | up | performance | rating | productivity_quality | output | Change in rated quality between adjacent snapshots at each 15-minute interval | p. 23 ✓ “Panel A plots the mean change in rated quality between adjacent snapshots at each 15-minute interval for the same adopters across tasks.” |
| out_4 | Final output quality | normalized score points | up | performance | rating | productivity_quality | output | Expert score at completion, normalized within judge-topic before averaging | p. 24 ✓ “Quality is the expert score at completion, normalized within judge-topic before averaging.” |
| out_5 | Performance persistence between tasks | slope | neutral | performance | dispersion | performance_dispersion | worker | Slope from regressing Task-2 quality on Task-1 quality | p. 13 ✓ “In the control group, creators who perform better on the first illustration also tend to perform better on the second; the slope from regressing Task-2 quality on Task-1 quality is 0.26” |
| out_6 | Collective output diversity | cosine similarity | down | performance |  | output_diversity | output | Within-topic cosine similarity between Sentence-BERT embeddings of one-sentence captions | p. 12 ✓ “The distribution of pairwise cosine similarities is very similar to the baseline, suggesting that collective diversity is preserved despite reduced time spent” |
| out_7 | Slope of final quality on time spent | quality points per 10 minutes | neutral | performance | dispersion | performance_dispersion | worker | Correlation and slope of final quality on time spent | p. 12 ✓ “Without AI, additional time is positively correlated with final quality (approximately 0.3 quality points per 10 minutes, p = 0.05). With AI, this slope drops to nearly zero” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | T1 | T1 vs T1 | out_1 | adopters | at 15-minute intervals | pre_vs_post | per_protocol | Figure 1 | In Illustration task, Treatment group versus Treatment group on Quality at 15-minute intervals, for adopters, at 15-minute intervals. | p. 21 ✓ “Panel A plots mean quality at 15-minute intervals for the same creators with and without AI using the sample of adopters.” |
| est_2 | T1 | T1 vs C | out_1 | full sample | at 15-minute intervals | ai_vs_no_ai | itt | Figure 1 | In Illustration task, Treatment group versus Control group on Quality at 15-minute intervals, for full sample, at 15-minute intervals. | p. 21 ✓ “Panel B reports coefficients from the DID specification with participant and task fixed effects, estimated on the pooled randomized sample (treatment and control).” |
| est_3 | T1 | T1 vs C | out_2 | full sample |  | ai_vs_no_ai | itt | Figure 2 | In Illustration task, Treatment group versus Control group on Time spent, for full sample. | p. 22 ✓ “The treatment effect is estimated from a task level difference-in-differences with participant fixed effects (Treatment × Task 2; intention to treat since treatment is access” |
| est_4 | T1 | T1 vs T1 | out_2 | treatment group | Task 2 vs Task 1 | pre_vs_post | itt | Figure 2 | In Illustration task, Treatment group versus Treatment group on Time spent, for treatment group, at Task 2 vs Task 1. | p. 22 ✓ “Panel B shows the distribution of minutes worked for all participants in the treatment group, comparing Task 1 (without AI) and Task 2 (AI access)” |
| est_5 | T1 | T1 vs T1 | out_3 | adopters | at 15-minute intervals | pre_vs_post | per_protocol | Figure 3 | In Illustration task, Treatment group versus Treatment group on Incremental quality gain, for adopters, at 15-minute intervals. | p. 23 ✓ “Panel A plots the mean change in rated quality between adjacent snapshots at each 15-minute interval for the same adopters across tasks.” |
| est_6 | T1 | T1 vs C | out_4 | full sample |  | ai_vs_no_ai | itt | Figure 4 | In Illustration task, Treatment group versus Control group on Final output quality, for full sample. | p. 24 ✓ “The treatment effect is estimated from a task level difference-in-differences with participant fixed effects (Treatment × Task 2; intent to treat since treatment is access” |
| est_7 | T1 | T1 vs T1 | out_4 | treatment group | Task 2 vs Task 1 | pre_vs_post | itt | Figure 4 | In Illustration task, Treatment group versus Treatment group on Final output quality, for treatment group, at Task 2 vs Task 1. | p. 24 ✓ “Panel B shows the kernel density of final quality for all participants in the treatment group, comparing Task 1 (without AI) and Task 2 (AI access).” |
| est_8 | T1 | T1 vs C | out_2 | baseline skill quartiles |  | interaction | itt |  | In Illustration task, Treatment group versus Control group on Time spent, for baseline skill quartiles. | p. 13 ✓ “Heterogeneity analyses reveal that reductions in time spent on tasks are broadly similar across baseline skill quartiles” |
| est_9 | T1 | T1 vs C | out_4 | baseline skill quartiles |  | interaction | itt |  | In Illustration task, Treatment group versus Control group on Final output quality, for baseline skill quartiles. | p. 13 ✓ “quality gains are directionally larger for lower-skilled creators, although these differences are not statistically significant.” |
| est_10 | T1 | T1 vs C | out_5 | AI adopters vs control group |  | ai_vs_no_ai | per_protocol |  | In Illustration task, Treatment group versus Control group on Performance persistence between tasks, for AI adopters vs control group. | p. 13 ✓ “In the control group, creators who perform better on the first illustration also tend to perform better on the second ... In contrast, among AI adopters, this slope falls to just 0.09” |
| est_11 | T1 | T1 vs T1 | out_6 | treatment group | Task 2 vs Task 1 | pre_vs_post | itt |  | In Illustration task, Treatment group versus Treatment group on Collective output diversity, for treatment group, at Task 2 vs Task 1. | p. 12 ✓ “The distribution of pairwise cosine similarities is very similar to the baseline, suggesting that collective diversity is preserved despite reduced time spent” |
| est_12 | T1 | T1 vs T1 | out_7 | treatment group | Task 2 vs Task 1 | pre_vs_post | itt |  | In Illustration task, Treatment group versus Treatment group on Slope of final quality on time spent, for treatment group, at Task 2 vs Task 1. | p. 12 ✓ “Without AI, additional time is positively correlated with final quality (approximately 0.3 quality points per 10 minutes, p = 0.05). With AI, this slope drops to nearly zero” |

## b. The exhibits as printed

### Table 1 (p. 20) — Table 1: Summary Statistics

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

*Notes:* AI = artificial intelligence, LLM = large language model. Notes. This table reports the raw means for the treatment and control groups, along with the differences in means and corresponding p-values. “Employed” equals 1 if the participant is currently employed. “Took art exam for college” equals 1 if the participant took the art track entrance exam for college, and 0 otherwise. “Ever full-time in art/design” indicates whether the respondent has ever held a full-time job in an art or design-related field. “Used graphic AI” and “Used LLM” refer to self-reported use of generative AI tools for visual and language-based tasks, respectively. Source: Authors’ calculations.

### Figure 1 (p. 21) — Figure 1: Effects of Artificial Intelligence on Quality–Time Trajectory

Panel A plots mean quality at 15-minute intervals for the same creators with and without AI using the sample of adopters. “Adopters” are treated participants who used AI in Task 2, identified by self-report and video verification. Points show means; error bars are 95% confidence intervals. Panel B reports coefficients from the DID specification with participant and task fixed effects, estimated on the pooled randomized sample (treatment and control). Each coefficient is from the AI × time–dummy interaction and measures the effect of AI access on the quality achieved at that interval. Source: Authors’ calculations.

### Figure 2 (p. 22) — Figure 2: Effects of Artificial Intelligence Access on Time Spent

Panel A reports the mean minutes worked to finish each task for the treatment and control groups; error bars are 95% confidence intervals. The treatment effect is estimated from a task level difference-in-differences with participant fixed effects (Treatment × Task 2; intention to treat since treatment is access). Panel B shows the distribution of minutes worked for all participants in the treatment group, comparing Task 1 (without AI) and Task 2 (AI access); curves are kernel density estimates. Source: Authors’ calculations.

### Figure 3 (p. 23) — Figure 3: Incremental Quality Gains and Stopping Decisions

Panel A plots the mean change in rated quality between adjacent snapshots at each 15-minute interval for the same adopters across tasks. “Adopters” are treated participants who used AI in Task 2 (self-report and video verification). Points are means; error bars are 95% confidence intervals. Panel B shows the relationship between the probability of stopping in the next 15 minutes and the prior 15-minute quality gain. Observations are creator–task intervals for all participants; dots are binned means. Source: Authors’ calculations.

### Figure 4 (p. 24) — Figure 4: Effects of Artificial Intelligence on Final Output Quality

Panel A plots mean final quality for treatment and control groups; error bars are 95% confidence intervals. The treatment effect is estimated from a task level difference-in-differences with participant fixed effects (Treatment × Task 2; intent to treat since treatment is access). Quality is the expert score at completion, normalized within judge–topic before averaging. Panel B shows the kernel density of final quality for all participants in the treatment group, comparing Task 1 (without AI) and Task 2 (AI access). Source: Authors’ calculations.

### Figure 5 (p. 25) — Figure 5: Within-Creator Change in Time and Quality (Task 2 – Task 1)

This figure plots the change in time spent (x-axis, minutes) and the change in final quality (y-axis, normalized score points) from Task 1 to Task 2 for each treatment participant. Each point represents one participant. Vertical and horizontal zero lines partition the four quadrants; shares by quadrant reported in text. Source: Authors’ calculations.

### Numbers stated in the text

- p. 6 ✓ “The negative effect on motivation results in shorter work sessions for 77% of illustrators.” — Percentage of illustrators with shorter work sessions due to AI
- p. 6 ✓ “Without generative AI, illustrators are most likely to work until the time limit (at the 150-minute mark), creating a single peak in the time distribution.” — Time limit without generative AI
- p. 6 ✓ “The new peak around the 60-minute mark is precisely where the quality curve associated with generative AI assistance starts to flatten, indicating that additional time yields minimal further improvement.” — Time mark where quality curve flattens
- p. 6 ✓ “For 38% of the illustrators, the detrimental impact of generative AI on motivation outweighs its direct productivity benefits.” — Percentage of illustrators whose final quality is lower with AI
- p. 6 ✓ “Further analysis reveals that most of these creators (32% of 38%) also shorten their time spent on tasks, pointing to a strategic decision to stop earlier in response to the flattening of the quality curve.” — Percentage of creators who shortened time spent among those with lower quality
- p. 7 ✓ “We conducted an experiment involving 219 professional and student artists.” — Total sample size
- p. 7 ✓ “We employed a within-subject design where the treatment group (N=168) completed their first illustration task without AI and their second task with free access to an AI tool.” — Treatment group sample size
- p. 7 ✓ “A randomly assigned control group (N=51) completed both tasks without AI to account for potential order effects between tasks.” — Control group sample size
- p. 7 ✓ “We implemented a 1:3 allocation ratio (control:treatment) to allow for more detailed analysis within the treatment group, while maintaining sufficient statistical power in the control group to account for potential order effects between the two tasks.” — Randomization allocation ratio
- p. 7 ✓ “Each participant had a 25% probability of being assigned to the control group and a 75% probability of being assigned to the treatment group.” — Probability of assignment to treatment and control groups
- p. 8 ✓ “The sample consisted of over 70% female participants, reflecting the gender composition commonly observed in the fields of art and visual design.” — Percentage of female participants
- p. 8 ✓ “Approximately 74% of the participants were college students majoring in art and design, while the remaining participants were employed full-time.” — Percentage of college students in sample
- p. 8 ✓ “On average, the participants had 16 years of education and were 23 years old.” — Average education and age of participants
- p. 8 ✓ “Notably, more than 80% of the participants reported previous experience with AI tools such as large language models and text-to-image systems.” — Percentage of participants with prior AI experience
- p. 8 ✓ “We prepared 12 distinct topics based on paragraphs extracted from four well-known novels.” — Number of distinct topics and novels used
- p. 8 ✓ “Each task was capped at a 2.5-hour time limit for comparability.” — Time limit for each task
- p. 8 ✓ “To facilitate effective use of the AI tool, participants in the treatment group were granted access to the platform 30 minutes before their second illustration task, while the task topic itself was released only at the official start time.” — Advance access time to AI tool
- p. 8 ✓ “We set the limit at 150 minutes to reflect practice.” — Time limit in minutes
- p. 9 ✓ “Each participant received a base payment of CNY100, and performance bonuses were awarded for the best submissions: one top prize (CNY10,000), two second-tier prizes (CNY5,000 each) and five third-tier prizes (CNY2,000 each).” — Base payment and prize structure
- p. 9 ✓ “From each video, we extracted static snapshots at 15-minute intervals.” — Interval for extracting video snapshots
- p. 9 ✓ “Illustrations were evaluated by expert judges (university professors and industry professionals) on a 0–100 scale of overall quality.” — Quality evaluation scale
- p. 10 ✓ “Each image (final or snapshot) was rated by at least five independent judges.” — Number of judges per image
- p. 10 ✓ “For robustness, a smaller group of expert judges also assessed four subdimensions—–originality, logic, technical skill, and emotional expression—–for exploratory purposes.” — Number of subdimensions assessed
- p. 12 ✓ “This analysis uses the within-subject design and compares the same creator’s quality scores at 15-minute intervals without AI (Task 1) and with AI (Task 2).” — Interval for comparing quality scores
- p. 13 ✓ “Within the treatment group, 79% adopted the AI tool during their second task.” — AI tool adoption rate in treatment group
- p. 13 ✓ “For quality curve analysis, usable video data are available for 146 participants; 73 participants were excluded due to recording failures or corrupted files.” — Number of participants with and without usable video data
- p. 13 ✓ “For analyses of the time spent and final quality, we have complete data for all 219 participants.” — Number of participants in time spent and final quality analysis
- p. 13 ✓ “The single-judge ICC is 0.48; with about 5 judges per picture, the implied reliability of the mean score is about 0.82 (similar when including topic and time interval fixed effects).” — Inter-judge reliability scores
- p. 14 ✓ “There is a rapid, almost immediate surge in quality: AI users reach an average quality score of 50 points in just 15 minutes, a level that requires 60 minutes without AI.” — Quality score and time milestones with and without AI
- p. 14 ✓ “Conditional on working the full 150 minutes, the quality differences are no longer statistically significant.” — Time threshold where quality differences are insignificant
- p. 14 ✓ “Figure 1B plots the coefficients of the interactions AI × 15-minute interval from a regression of output quality, confirming that AI access significantly increases quality during the first 60 minutes; thereafter, the magnitude of the improvement decreases and becomes statistically insignificant after 90 minutes.” — Time bounds for significant quality improvement from AI
- p. 15 ✓ “Without AI (Task 1), creators spend 122 minutes on average.” — Average time spent without AI
- p. 15 ✓ “Using difference-in-differences estimation with creator fixed effects, we find that AI access reduces the time spent by 24 minutes (0.63 SD, p < 0.001).” — Reduction in time spent due to AI access
- p. 15 ✓ “Without AI (Task 1), the distribution is unimodal, with most creators working up to the maximum allowed time of 150 minutes.” — Time limit frequently reached without AI
- p. 15 ✓ “With AI (Task 2), the distribution becomes distinctly bimodal, with a new peak emerging around the 60-minute mark.” — New time spent peak with AI
- p. 15 ✓ “Without AI, incremental quality gains remain strictly positive until the 120-minute mark.” — Time mark for positive incremental quality gains without AI
- p. 15 ✓ “With AI, quality improvements are consistently lower and become statistically indistinguishable from zero by the 60-minute mark.” — Time mark where quality improvements become zero with AI
- p. 15 ✓ “Figure3B relates the probability of stopping in the next 15-minute interval to the incremental quality change over the prior 15 minutes.” — Interval for measuring stopping probability and quality change
- p. 16 ✗ “The relationship is clearly negative: creators are significantly more likely to stop working when incremental quality gains are small, with most stopping occurring when gains fall below 10 points.” — Quality gain threshold for stopping
- p. 16 ✓ “A small subset (7%) stopped after achieving high incremental gains, suggesting some creators may act as “target earners“ who stop once reaching desired quality levels, a behavior observed primarily in AI-assisted tasks.” — Percentage of early stoppers with high gains
- p. 16 ✓ “Controlling for creator fixed effects, a 10-point decrease in the prior interval’s quality gain is associated with a 3-percentage-point increase in the probability of stopping ( p < 0.001).” — Effect of quality gain decrease on stopping probability
- p. 16 ✓ “On average, the final quality increases by 0.11 SD, a modest and statistically insignificant change ( p = 0.363).” — Average increase in final quality
- p. 16 ✓ “Without AI, additional time is positively correlated with final quality (approximately 0.3 quality points per 10 minutes, p = 0 .05).” — Correlation between time and quality without AI
- p. 16 ✓ “With AI, this slope drops to nearly zero (0.06 quality points per 10 minutes, p = 0.672), suggesting that the final quality of the output depends mainly on the initial idea generation and conceptualization, rather than on the implementation.” — Correlation between time and quality with AI
- p. 17 ✓ “We find that 77% of creators reduced the time they spent compared to their earlier work without AI, and approximately 62% achieved higher output quality.” — Percentage of creators reducing time and achieving higher quality
- p. 17 ✓ “Among creators who experienced lower quality, the vast majority (32% out of 38%) also reduced their time spent on the task.” — Percentage of creators with lower quality who reduced time
- p. 17 ✓ “A formal comparison confirmed that this joint pattern of changes in time and quality within the treatment group was significantly different from the pattern observed in the control group (chi-square test, p = 0.007).” — P-value for joint change pattern difference
- p. 17 ✓ “If creators were randomly deciding how long to spend on the task, around 50% of the creators would reduce their time input, and the other 50% would increase.” — Hypothetical percentage of creators changing time input randomly
- p. 17 ✓ “In this case, there would probably be more than 62% of creators who would obtain higher quality: after all, the quality curve with AI lies entirely above the curve without AI.” — Hypothetical percentage obtaining higher quality
- p. 17 ✓ “In addition, if creators were solely targeting a specific quality level independent of time considerations, one would expect that half of the creators would experience a quality decline after adopting AI.” — Hypothetical percentage experiencing quality decline
- p. 17 ✓ “In the control group, creators who perform better on the first illustration also tend to perform better on the second; the slope from regressing Task-2 quality on Task-1 quality is 0.26 ( p = 0 .09).” — Slope of Task-2 vs Task-1 quality in control group
- p. 17 ✓ “In contrast, among AI adopters, this slope falls to just 0.09 and is statistically insignificant ( p = 0.343) (Appendix Figures A.7, Panels C and D).” — Slope of Task-2 vs Task-1 quality among AI adopters

## c. The estimates mapped to the estimands

### est_1 — In Illustration task, Treatment group versus Treatment group on Quality at 15-minute intervals, for adopters, at 15-minute intervals.

*No estimate mapped.*

### est_2 — In Illustration task, Treatment group versus Control group on Quality at 15-minute intervals, for full sample, at 15-minute intervals.

*No estimate mapped.*

### est_3 — In Illustration task, Treatment group versus Control group on Time spent, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_main | main | text | Difference-in-differences with creator fixed effects |  |  |  |  |  |  |  | 24 | -24 | difference_in_differences | minutes |  |  |  | < 0.001 |  |  | p. 15 ✓ “Using difference-in-differences estimation with creator fixed effects, we find that AI access reduces the time spent by 24 minutes (0.63 SD, p < 0.001).” |  |
| est_3_sd | supporting | text | Difference-in-differences with creator fixed effects, standardized |  |  |  |  |  |  |  | 0.63 | -0.63 | standardized_difference | SD |  |  |  | < 0.001 |  |  | p. 15 ✓ “Using difference-in-differences estimation with creator fixed effects, we find that AI access reduces the time spent by 24 minutes (0.63 SD, p < 0.001).” |  |

*Why est_3_main is the main estimate:* This is the main difference-in-differences estimate of the effect of AI on time spent presented in the text.

### est_4 — In Illustration task, Treatment group versus Treatment group on Time spent, for treatment group, at Task 2 vs Task 1.

*No estimate mapped.*

### est_5 — In Illustration task, Treatment group versus Treatment group on Incremental quality gain, for adopters, at 15-minute intervals.

*No estimate mapped.*

### est_6 — In Illustration task, Treatment group versus Control group on Final output quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_main | main | text | Difference-in-differences with creator fixed effects |  |  |  |  |  |  |  | 0.11 | 0.11 | difference_in_differences | SD |  |  | 0.363 |  |  |  | p. 16 ✓ “On average, the final quality increases by 0.11 SD, a modest and statistically insignificant change ( p = 0.363).” |  |

*Why est_6_main is the main estimate:* This is the primary difference-in-differences estimate of the effect of AI on final output quality presented in the text.

### est_7 — In Illustration task, Treatment group versus Treatment group on Final output quality, for treatment group, at Task 2 vs Task 1.

*No estimate mapped.*

### est_8 — In Illustration task, Treatment group versus Control group on Time spent, for baseline skill quartiles.

*No estimate mapped.*

### est_9 — In Illustration task, Treatment group versus Control group on Final output quality, for baseline skill quartiles.

*No estimate mapped.*

### est_10 — In Illustration task, Treatment group versus Control group on Performance persistence between tasks, for AI adopters vs control group.

*No estimate mapped.*

### est_11 — In Illustration task, Treatment group versus Treatment group on Collective output diversity, for treatment group, at Task 2 vs Task 1.

*No estimate mapped.*

### est_12 — In Illustration task, Treatment group versus Treatment group on Slope of final quality on time spent, for treatment group, at Task 2 vs Task 1.

*No estimate mapped.*

### Estimands without a number

- est_1: The paper does not report a numerical estimate for the difference in quality at 15-minute intervals between tasks for adopters.
- est_2: Figure 1B plots the DID coefficients graphically but their exact numerical values are not reported in the text or exhibits.
- est_4: The paper discusses average time and proportions graphically and in text, but reports no numerical treatment effect on within-person change in time spent.
- est_5: Figure 3A plots mean incremental quality gains but provides no numerical effect estimates.
- est_7: No numerical effect is reported for the within-person difference in final output quality.
- est_8: The paper discusses heterogeneity in time spent qualitatively but reports no numerical estimates by skill quartiles.
- est_9: The paper mentions heterogeneity in quality gains qualitatively but does not report exact numerical estimates by skill quartiles.
- est_10: The paper reports the slopes for the control group and AI adopters separately, but does not numerically estimate the difference between the two.
- est_11: Output diversity is only discussed qualitatively in the text; no numerical effect is reported.
- est_12: The paper reports the slope of quality on time spent separately for tasks with and without AI, but does not provide an estimate for the difference.

### Effect estimates in the exhibits that belong to no estimand

- text, page 16: Effect of a 10-point decrease in prior interval's quality gain on the probability of stopping

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 7 ✓) |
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
| preregistered | "not_stated" (p. 7 ✓) |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | ["productivity", "inequality"] (p. 5 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The study uses video recordings to trace the quality curve over time and analyzes how AI changes the marginal returns to effort, which affects motivation and time spent." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Illustration task" |
| task_label | "visual_design" (p. 8 ✓) |
| soc_major_group | "27" (p. 8 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Participants completed two illustration tasks sequentially, capped at 2.5 hours each." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "professional and student artists" (p. 7 ✓) |
| sample_population_type | "other" [proposed: art students and professionals] (p. 8 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | 51 (p. 7 ✓) |
| arm_description | "Completed both illustration tasks without AI access" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "professional and student artists" (p. 7 ✓) |
| sample_population_type | "other" [proposed: art students and professionals] (p. 8 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | 168 (p. 7 ✓) |
| arm_description | "Completed the first illustration task without AI and the second task with free access to an AI tool" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "Tiamat" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 5 result row(s) (2 reference-arm rows, 4 marked main). Quotes found: 53/53.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time spent | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | 24 |  | < 0.001 | text |
| T1 | T1 | C | Time spent | full sample |  | supporting |  |  |  |  | 0.63 |  | < 0.001 | text |
| T1 | C |  | Final output quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Final output quality | full sample |  | main | ✓ |  |  |  | 0.11 |  | 0.363 | text |

### Checks: 0 failing, 3 warnings

- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out_3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out_7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out_6
