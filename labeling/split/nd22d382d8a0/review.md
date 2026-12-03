# Split extraction, a trial — A Cautionary Tale About AI-Generated Goal Suggestions (nd22d382d8a0)

Four passes run 2026-12-03 05:29 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 64,667 input and 69,564 output tokens, about $0.96. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Goal setting | Participants specified candidate goals with milestones, values, and time estimates in a web application to receive goal suggestions, or set their own goals unassisted, and then rated the goals and their motivation to pursue them. | adults recruited on Prolific | p. 2 ✓ “We instructed participants to use our web application to set goals for the next month.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Passive control | Participants listed their goals for next week unassisted and rated the most important one. | adults recruited on Prolific | 86 | p. 2 ✓ “We recruited 86 participants per condition on the online study platform Prolific” | p. 4 ✓ “Participants in the passive control condition were asked to list their goals for next week and to rate the most important one” |
| C2 | T1 | yes | placebo_tool | Active control | Participants received randomly selected goal suggestions from the digital assistant. | adults recruited on Prolific | 86 | p. 2 ✓ “We recruited 86 participants per condition on the online study platform Prolific” | p. 2 ✓ “We ran an experiment that randomly assigned participants to one of three goal-setting interventions that provided AI-powered goal suggestions (experimental condition), randomly selected goal suggestions (active control condition), and no goal suggestions (passive control condition), respectively.” |
| T1 | T1 |  |  | Experimental | Participants received AI-powered goal suggestions optimized by the digital assistant. | adults recruited on Prolific | 86 | p. 2 ✓ “We recruited 86 participants per condition on the online study platform Prolific” | p. 2 ✓ “Our web application then adds an “everything else” task to each goal and sends the user’s anonymous data to a server that uses the AI algorithms” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Satisfaction with goal suggestions | scale from -3 to 3 | up | subjective |  | secondary_outcome | worker | two 9-point Likert scales | p. 3 ✓ “To measure the user’s satisfaction with those suggestions, we asked them to rate their quality and the value of potential improvements” |
| O2 | Goal usefulness | score | up | subjective |  | secondary_outcome | worker | Goal Characteristics Questionnaire (GCQ) | p. 3 ✓ “asked participants to rate them on the selected subscales of the Goal Characteristics Questionnaire (GCQ) [11] summarized in Table 1.” |
| O3 | Goal interestingness | score | up | subjective |  | secondary_outcome | worker | Goal Characteristics Questionnaire (GCQ) | p. 2 ✓ “test whether AI-generated goal suggestions can help people choose goals that are useful (H1), interesting (H2), and far-sighted (H3).” |
| O4 | Goal structure (integration into hierarchy) | score | up | subjective |  | secondary_outcome | worker | Goal Characteristics Questionnaire (GCQ) | p. 4 ✓ “the goals suggested by our digital assistant are less well integrated into the person’s goal hierarchy” |
| O5 | Goal attainability | score | up | subjective |  | secondary_outcome | worker | Goal Characteristics Questionnaire (GCQ) | p. 4 ✓ “we found that the perceived attainability was higher for the goals recommended by our digital assistant” |
| O6 | Motivation to pursue goal | score | up | subjective |  | secondary_outcome | worker | three-item Likert scale | p. 3 ✓ “measuring how likely users are to pursue the suggested goal, how motivated they are to do so, and how strongly they want to prioritize it.” |
| O7 | Self-concordance | score | up | subjective |  | secondary_outcome | worker | self-concordance scale | p. 3 ✓ “we measured the quality of the user’s motivation to pursue the goal using the self-concordance scale [22].” |
| O8 | Intended time to invest | hours | neutral | subjective |  | secondary_outcome | worker | self-report | p. 3 ✓ “we asked them to estimate how many hours they were planning to invest in the goal next week.” |
| O9 | Overall user experience satisfaction | score | up | subjective |  | secondary_outcome | worker | meCue questionnaire | p. 4 ✓ “Our application’s median overall user experience rating was +1.5 on a scale from -5 to +5” |
| O10 | Application usefulness | score | up | subjective |  | secondary_outcome | worker | meCue questionnaire | p. 4 ✓ “The average ratings of our application’s usefulness (4.7/7) and usability (5.2/7) were also favorable.” |
| O11 | Positive emotion | score | up | subjective |  | secondary_outcome | worker | meCue questionnaire | p. 2 ✓ “user’s emotional experience (H4b), and their intention to use our application again in the future” |
| O12 | Negative emotion | score | down | subjective |  | secondary_outcome | worker | meCue questionnaire | p. 4 ✓ “The means and standard deviations of all meCue dimensions are shown in Table 2.” |
| O13 | Intent to use application | score | up | subjective |  | adoption_usage | worker | meCue questionnaire | p. 3 ✓ “use our application again in the future (H4c” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C2 | O1 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Active control on Satisfaction with goal suggestions. | p. 4 ✓ “users were no more satisfied with the optimal goal suggestions than with the randomly generated goal suggestions” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Passive control on Goal usefulness. | p. 4 ✓ “using our digital goal-setting assistant led to goals that participants rated as less useful than goals produced by unassisted goal-setting” |
| E3 | T1 | T1 vs C2 | O2 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Active control on Goal usefulness. | p. 4 ✓ “using our digital goal-setting assistant led to goals that participants rated as less useful than goals produced by unassisted goal-setting (F (1, 323) = 21.22, p < . 0001, η2 = 0.067) and randomly selected goals” |
| E4 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Passive control on Goal interestingness. | p. 4 ✓ “using our digital goal-setting assistant led to goals that people rate as less interesting than unassisted goal-setting” |
| E5 | T1 | T1 vs C2 | O3 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Active control on Goal interestingness. | p. 4 ✓ “using our digital goal-setting assistant led to goals that people rate as less interesting than unassisted goal-setting (F (1, 647) = 24.17, p < . 0001, η2 = 0.030) or selecting goals at random” |
| E6 | T1 | T1 vs C | O3 | low vs high short-term planning |  | interaction |  |  | In Goal setting, Experimental versus Passive control on Goal interestingness, for low vs high short-term planning. | p. 4 ✓ “Moreover, this effect was weaker for people who engage in less short-term planning (F (1, 651) = 6.31, p = .0123, η2 = 0.008).” |
| E7 | T1 | T1 vs C2 | O3 | low vs high short-term planning |  | interaction |  |  | In Goal setting, Experimental versus Active control on Goal interestingness, for low vs high short-term planning. | p. 4 ✓ “Moreover, this effect was weaker for people who engage in less short-term planning (F (1, 651) = 6.31, p = .0123, η2 = 0.008).” |
| E8 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Passive control on Goal structure (integration into hierarchy). | p. 4 ✓ “goals suggested by our digital assistant are less well integrated into the person’s goal hierarchy than goals that they set for themselves” |
| E9 | T1 | T1 vs C2 | O4 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Active control on Goal structure (integration into hierarchy). | p. 4 ✓ “the goals suggested by our digital assistant are less well integrated into the person’s goal hierarchy than goals that they set for themselves (F (1, 323) = 7.13, p = .0080, η2 = 0.020) and randomly selected goals” |
| E10 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Passive control on Goal attainability. | p. 4 ✓ “perceived attainability was higher for the goals recommended by our digital assistant than the goals people set for themselves” |
| E11 | T1 | T1 vs C2 | O5 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Active control on Goal attainability. | p. 4 ✓ “but did not differ between the goals selected by our algorithm and randomly selected goals” |
| E12 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Passive control on Motivation to pursue goal. | p. 4 ✓ “Participants in the passive control condition felt significantly more motivated to pursue the goal that they had chosen for themselves (median: 8/10) than the participants in the experimental condition” |
| E13 | T1 | T1 vs C2 | O6 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Active control on Motivation to pursue goal. | p. 4 ✓ “This motivation did not differ between the experimental and the active control condition” |
| E14 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Passive control on Self-concordance. | p. 4 ✓ “self-concordance score was significantly higher for the passive control condition (median: 4) than for the experimental condition” |
| E15 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Passive control on Intended time to invest. | p. 4 ✓ “participants in the experimental condition intended to devote significantly less time to the pursuit of the suggested goal” |
| E16 | T1 | T1 vs C2 | O9 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Active control on Overall user experience satisfaction. | p. 4 ✓ “whether our application provided AI-generated goal suggestions or randomly selected goal suggestions had no effect on the users’ overall satisfaction” |
| E17 | T1 | T1 vs C2 | O10 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Active control on Application usefulness. | p. 4 ✓ “whether our application provided AI-generated goal suggestions or randomly selected goal suggestions had no effect on the users’ overall satisfaction (F (1, 162) = 0.63, p = .43, η2 = 0.002) or their assessments of the application’s usefulness” |
| E18 | T1 | T1 vs C2 | O11 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Active control on Positive emotion. | p. 4 ✓ “the experimental group experienced less positive emotion and more negative emotion than the active control group” |
| E19 | T1 | T1 vs C2 | O12 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Active control on Negative emotion. | p. 4 ✓ “the experimental group experienced less positive emotion and more negative emotion than the active control group” |
| E20 | T1 | T1 vs C2 | O13 | full sample |  | ai_vs_no_ai |  |  | In Goal setting, Experimental versus Active control on Intent to use application. | p. 4 ✓ “Participants who received the purportedly optimal goal suggestions even reported a significantly lower intent to use our application in the future than participants who received randomly selected goal suggestions” |

## b. The exhibits as printed

### Table 1 (p. 3) — Table 1: Measures of goal characteristics.

Cells found on the page: 0/0 (empty).

| usefulness | interestingness | structure | attainability |
|---|---|---|---|
| long-term utility | value congru- ence, importance | hierarchy- low level | plannability |
| relative utility | vitality, self- congruence | hierarchy- high level | immediate ac- tionability |

### Table 2 (p. 5) — Table 2: Mean ± SD of the meCue user experience ratings for our first prototype (SD: Standard deviation)

Cells found on the page: 9/9 (table_cells).

| usefulness | usability | aesthetics | status | commitment | pos. emotion | neg. emotion | loyalty | intent to use |
|---|---|---|---|---|---|---|---|---|
| 4.3 ± 1.4 | 5 .2 ± 1.3 | 3 .3 ± 1.4 | 2 .9 ± 1.2 | 2 .0 ± 1.1 | 2 .8 ± 1.1 | 3 .2 ± 1.2 | 2 .8 ± 1.2 | 2 .7 ± 1.2 |

*Notes:* (SD: Standard deviation)

### Figure 1 (p. 3) — Figure 1: Screenshots of the goal-setting interface (a) and the goal suggestion page (b) of our digital goal-setting assistant.

Screenshots of the application interface without any printed numerical estimates.

### Numbers stated in the text

- p. 1 ✓ “Each person typically juggles about 15 goals at any given time [ 16].” — Number of goals a person typically juggles concurrently.
- p. 2 ✓ “We recruited 86 participants per condition on the online study platform Prolific (210 female, 43 male; age: 18–50+).” — Sample size per condition and overall demographic distribution.
- p. 2 ✓ “We excluded 7.3% of all participants who failed one or both attention-checks.” — Percentage of participants excluded due to failed attention checks.
- p. 2 ✓ “Participants in the experimental or active control group were paid £3 for about 30 minutes of work.” — Compensation and expected duration for the experimental and active control groups.
- p. 2 ✓ “Participants in the passive control condition were paid £1.5 for about 15 minutes of work.” — Compensation and expected duration for the passive control group.
- p. 2 ✓ “Participants who passed all attention-checks received an additional performance-dependent bonus of £1.2 (experimental condition and active control condition) or £0.6 (passive control condition).” — Performance-dependent bonuses for the experimental, active control, and passive control conditions.
- p. 3 ✓ “To measure the user’s satisfaction with those suggestions, we asked them to rate their quality and the value of potential improvements on two 9-point Likert scales with 8 and 5 items, respectively.” — Characteristics of the scales used to measure user satisfaction.
- p. 3 ✓ “Therefore, we devised a three-item Likert scale, self-report questionnaire measuring how likely users are to pursue the suggested goal, how motivated they are to do so, and how strongly they want to prioritize it.” — Number of items in the Likert scale for measuring likelihood and motivation to pursue goals.
- p. 4 ✓ “On average, the participants in the experimental condition rated their satisfaction with the goal suggestions of our digital assistant as 0.61 on a scale from −3 to 3 (median: 0.88, SD: 1.18) which is significantly greater than zero (t(82) = 4.73, p < . 001, d = 0.52).” — Average satisfaction rating for the AI-generated goal suggestions.
- p. 4 ✓ “However, users were no more satisfied with the optimal goal suggestions than with the randomly generated goal suggestions (M=0.57, SD=1.24, F(1,162)=0.31, p=.58, d=0.03).” — Comparison of satisfaction between optimal and randomly generated goal suggestions.
- p. 4 ✓ “Contrary to Hypotheses 1, using our digital goal-setting assistant led to goals that participants rated as less useful than goals produced by unassisted goal-setting (F (1, 323) = 21.22, p < . 0001, η2 = 0.067) and randomly selected goals (F (1, 323) = 9.62, p = .0021, η2 = 0.027).” — Usefulness ratings of AI-suggested goals compared to unassisted and randomly selected goals.
- p. 4 ✓ “Contrary to Hypotheses 2, using our digital goal-setting assistant led to goals that people rate as less interesting than unassisted goal-setting (F (1, 647) = 24.17, p < . 0001, η2 = 0.030) or selecting goals at random (F (1, 651) = 15.25, p = .0001, η2 = 0.019).” — Interestingness ratings of AI-suggested goals compared to unassisted and randomly selected goals.
- p. 4 ✓ “Moreover, this effect was weaker for people who engage in less short-term planning (F (1, 651) = 6.31, p = .0123, η2 = 0.008).” — Interaction effect of short-term planning propensity on the interestingness of goals.
- p. 4 ✓ “Contrary to Hypotheses 3, the goals suggested by our digital assistant are less well integrated into the person’s goal hierarchy than goals that they set for themselves (F (1, 323) = 7.13, p = .0080, η2 = 0.020) and randomly selected goals (F (325, 1) = 8.7, p = .0034, η2 = 0.024).” — Goal integration into personal hierarchy for AI-suggested goals compared to self-set and random ones.
- p. 4 ✓ “Moreover, we found that the perceived attainability was higher for the goals recommended by our digital assistant than the goals people set for themselves (F (1, 323) = 0.98, p = .0078, η2 = 0.017) but did not differ between the goals selected by our algorithm and randomly selected goals (F (1, 325) = 1.60, p = .21, η2 = 0.003).” — Perceived attainability for AI-recommended goals versus self-set and randomly selected goals.
- p. 4 ✓ “Participants in the passive control condition felt significantly more motivated to pursue the goal that they had chosen for themselves (median: 8/10) than the participants in the experimental condition felt motivated to pursue the goal that our application suggested to them (median: 6.3/10; Z = −5.78, p < . 001, r = −0.45).” — Motivation to pursue self-chosen goals versus AI-suggested goals.
- p. 4 ✓ “This motivation did not differ between the experimental and the active control condition (median: 6/10; Z = 0.47, p = .63, r = 0.04).” — Difference in motivation to pursue goals between the experimental and active control conditions.
- p. 4 ✓ “In addition, the self-concordance score was significantly higher for the passive control condition (median: 4) than for the experimental condition (median: 2; Z = −2.55, p = .01, r = −0.20).” — Comparison of self-concordance scores between passive control and experimental conditions.
- p. 4 ✓ “Moreover, participants in the experimental condition intended to devote significantly less time to the pursuit of the suggested goal (median: 2h, mean: 3.5h, SD: 3.4h) than participants in the passive control condition intended to devote to their self-chosen goal (median: 8h, mean: 16.2h, SD: 19.9h; Z = −6.38, p < . 0001, z = −.050).” — Intended time devoted to suggested goals in the experimental condition versus self-chosen goals in passive control.
- p. 4 ✓ “Our application’s median overall user experience rating was +1.5 on a scale from -5 to +5 (M=0.8, SD=2.6), confirming that the overall reception of our digital goal-setting assistant was significantly positive (t(82) = 2.59, p = .01, d = 0.28, 95% CI: [0.18, 1.35]).” — Overall user experience rating for the digital goal-setting assistant.
- p. 4 ✓ “The average ratings of our application’s usefulness (4.7/7) and usability (5.2/7) were also favorable.” — Average usefulness and usability ratings of the application.
- p. 4 ✓ “Contrary to H4, whether our application provided AI-generated goal suggestions or randomly selected goal suggestions had no effect on the users’ overall satisfaction (F (1, 162) = 0.63, p = .43, η2 = 0.002) or their assessments of the application’s usefulness ( F (1, 325) = 1.3, p = .2746, η2 = 0.003; H4a).” — Effect of AI-generated versus randomly selected goals on overall satisfaction and perceived usefulness.
- p. 4 ✓ “Moreover, the experimental group experienced less positive emotion and more negative emotion than the active control group ( F (3, 651) = 3.17, p = .0240, η2 = 0.006; H4b).” — Emotional experience comparison between the experimental and active control groups.
- p. 4 ✓ “Participants who received the purportedly optimal goal suggestions even reported a significantly lower intent to use our application in the future than participants who received randomly selected goal suggestions ( F (1.325) = 5.31, p = .02, η2 = 0.016; H4c).” — Intent to use the application in the future comparing optimal suggestion and random suggestion groups.
- p. 4 ✓ “Participants with a higher propensity for long-term planning were more inclined to use our application again in the future (F (1, 325) = 5.9, p = .0157, η2 = 0.018).” — Effect of long-term planning propensity on intent to use the application again.
- p. 4 ✓ “On average, participants agreed that they would prefer fewer goals (t(162) = 7.28, p < . 001, d = 0.57) rather than more goals (t(162) = −8.52, p < . 0001, d = −0.67).” — Participant preference for the number of goals suggested.
- p. 5 ✗ “They disagreed with the statement that they would not know how to pursue the proposed goals (t(162) = −9.83, p < . 0001, d = −0.77) and agreed that they would be able to achieve them without a to-do list app (t(162) = 6.43, p < . 0001, d = 0.50) or with a to-do list app (t(162) = 7.71, p < . 0001, d = 0.60).” — Perceptions regarding the ability to pursue and achieve proposed goals with or without an app.
- p. 5 ✓ “Their ratings indicated they did not think a to-do list app could improve their ability to achieve the recommended goals (t(162) = 0.24, p = .81, d = 0.02).” — Beliefs on whether a to-do list app improves the ability to achieve recommended goals.

## c. The estimates mapped to the estimands

### E1 — In Goal setting, Experimental versus Active control on Satisfaction with goal suggestions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | ANOVA / t-test equivalent |  | 0.57 | 1.24 |  |  |  |  | 0.03 | 0.03 | standardized_difference | SDs |  |  | 0.58 | .58 | F(1,162)=0.31 |  | p. 4 ✓ “However, users were no more satisfied with the optimal goal suggestions than with the randomly generated goal suggestions (M=0.57, SD=1.24, F(1,162)=0.31, p=.58, d=0.03).” |  |

*Why E1_1 is the main estimate:* Main estimate in text

### E2 — In Goal setting, Experimental versus Passive control on Goal usefulness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.067 | 0.067 | other | eta squared |  |  | 0.0001 | < . 0001 | F (1, 323) = 21.22 |  | p. 4 ✓ “Contrary to Hypotheses 1, using our digital goal-setting assistant led to goals that participants rated as less useful than goals produced by unassisted goal-setting (F (1, 323) = 21.22, p < . 0001, η2 = 0.067)” |  |

*Why E2_1 is the main estimate:* Main estimate in text

### E3 — In Goal setting, Experimental versus Active control on Goal usefulness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.027 | 0.027 | other | eta squared |  |  | 0.0021 | .0021 | F (1, 323) = 9.62 |  | p. 4 ✓ “and randomly selected goals (F (1, 323) = 9.62, p = .0021, η2 = 0.027).” |  |

*Why E3_1 is the main estimate:* Main estimate in text

### E4 — In Goal setting, Experimental versus Passive control on Goal interestingness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.030 | 0.03 | other | eta squared |  |  | 0.0001 | < . 0001 | F (1, 647) = 24.17 |  | p. 4 ✓ “Contrary to Hypotheses 2, using our digital goal-setting assistant led to goals that people rate as less interesting than unassisted goal-setting (F (1, 647) = 24.17, p < . 0001, η2 = 0.030)” |  |

*Why E4_1 is the main estimate:* Main estimate in text

### E5 — In Goal setting, Experimental versus Active control on Goal interestingness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.019 | 0.019 | other | eta squared |  |  | 0.0001 | .0001 | F (1, 651) = 15.25 |  | p. 4 ✓ “or selecting goals at random (F (1, 651) = 15.25, p = .0001, η2 = 0.019).” |  |

*Why E5_1 is the main estimate:* Main estimate in text

### E6 — In Goal setting, Experimental versus Passive control on Goal interestingness, for low vs high short-term planning.

*No estimate mapped.*

### E7 — In Goal setting, Experimental versus Active control on Goal interestingness, for low vs high short-term planning.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.008 | 0.008 | other | eta squared |  |  | 0.0123 | .0123 | F (1, 651) = 6.31 |  | p. 4 ✓ “Moreover, this effect was weaker for people who engage in less short-term planning (F (1, 651) = 6.31, p = .0123, η2 = 0.008).” |  |

*Why E7_1 is the main estimate:* Main estimate in text

### E8 — In Goal setting, Experimental versus Passive control on Goal structure (integration into hierarchy).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.020 | 0.02 | other | eta squared |  |  | 0.008 | .0080 | F (1, 323) = 7.13 |  | p. 4 ✓ “Contrary to Hypotheses 3, the goals suggested by our digital assistant are less well integrated into the person’s goal hierarchy than goals that they set for themselves (F (1, 323) = 7.13, p = .0080, η2 = 0.020)” |  |

*Why E8_1 is the main estimate:* Main estimate in text

### E9 — In Goal setting, Experimental versus Active control on Goal structure (integration into hierarchy).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.024 | 0.024 | other | eta squared |  |  | 0.0034 | .0034 | F (325, 1) = 8.7 |  | p. 4 ✓ “and randomly selected goals (F (325, 1) = 8.7, p = .0034, η2 = 0.024).” |  |

*Why E9_1 is the main estimate:* Main estimate in text

### E10 — In Goal setting, Experimental versus Passive control on Goal attainability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.017 | 0.017 | other | eta squared |  |  | 0.0078 | .0078 | F (1, 323) = 0.98 |  | p. 4 ✓ “Moreover, we found that the perceived attainability was higher for the goals recommended by our digital assistant than the goals people set for themselves (F (1, 323) = 0.98, p = .0078, η2 = 0.017)” |  |

*Why E10_1 is the main estimate:* Main estimate in text

### E11 — In Goal setting, Experimental versus Active control on Goal attainability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.003 | 0.003 | other | eta squared |  |  | 0.21 | .21 | F (1, 325) = 1.60 |  | p. 4 ✓ “but did not differ between the goals selected by our algorithm and randomly selected goals (F (1, 325) = 1.60, p = .21, η2 = 0.003).” |  |

*Why E11_1 is the main estimate:* Main estimate in text

### E12 — In Goal setting, Experimental versus Passive control on Motivation to pursue goal.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | text | Wilcoxon / nonparametric test |  |  |  |  |  |  |  | −0.45 | -0.45 | other | r |  |  | 0.001 | < . 001 | Z = −5.78 |  | p. 4 ✓ “Participants in the passive control condition felt significantly more motivated to pursue the goal that they had chosen for themselves (median: 8/10) than the participants in the experimental condition felt motivated to pursue the goal that our application suggested to them (median: 6.3/10; Z = −5.78, p < . 001, r = −0.45).” |  |

*Why E12_1 is the main estimate:* Main estimate in text

### E13 — In Goal setting, Experimental versus Active control on Motivation to pursue goal.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | text | Wilcoxon / nonparametric test |  |  |  |  |  |  |  | 0.04 | 0.04 | other | r |  |  | 0.63 | .63 | Z = 0.47 |  | p. 4 ✓ “This motivation did not differ between the experimental and the active control condition (median: 6/10; Z = 0.47, p = .63, r = 0.04).” |  |

*Why E13_1 is the main estimate:* Main estimate in text

### E14 — In Goal setting, Experimental versus Passive control on Self-concordance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | text | Wilcoxon / nonparametric test |  |  |  |  |  |  |  | −0.20 | -0.2 | other | r |  |  | 0.01 | .01 | Z = −2.55 |  | p. 4 ✓ “In addition, the self-concordance score was significantly higher for the passive control condition (median: 4) than for the experimental condition (median: 2; Z = −2.55, p = .01, r = −0.20).” |  |

*Why E14_1 is the main estimate:* Main estimate in text

### E15 — In Goal setting, Experimental versus Passive control on Intended time to invest.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | text | Wilcoxon / nonparametric test |  | 16.2 | 19.9 |  | 3.5 | 3.4 |  | −.050 | -0.05 | other | z |  |  | 0.0001 | < . 0001 | Z = −6.38 |  | p. 4 ✓ “Moreover, participants in the experimental condition intended to devote significantly less time to the pursuit of the suggested goal (median: 2h, mean: 3.5h, SD: 3.4h) than participants in the passive control condition intended to devote to their self-chosen goal (median: 8h, mean: 16.2h, SD: 19.9h; Z = −6.38, p < . 0001, z = −.050).” |  |

*Why E15_1 is the main estimate:* Main estimate in text

### E16 — In Goal setting, Experimental versus Active control on Overall user experience satisfaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.002 | 0.002 | other | eta squared |  |  | 0.43 | .43 | F (1, 162) = 0.63 |  | p. 4 ✓ “Contrary to H4, whether our application provided AI-generated goal suggestions or randomly selected goal suggestions had no effect on the users’ overall satisfaction (F (1, 162) = 0.63, p = .43, η2 = 0.002)” |  |

*Why E16_1 is the main estimate:* Main estimate in text

### E17 — In Goal setting, Experimental versus Active control on Application usefulness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.003 | 0.003 | other | eta squared |  |  | 0.2746 | .2746 | F (1, 325) = 1.3 |  | p. 4 ✓ “or their assessments of the application’s usefulness ( F (1, 325) = 1.3, p = .2746, η2 = 0.003; H4a).” |  |

*Why E17_1 is the main estimate:* Main estimate in text

### E18 — In Goal setting, Experimental versus Active control on Positive emotion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.006 | 0.006 | other | eta squared |  |  | 0.024 | .0240 | F (3, 651) = 3.17 |  | p. 4 ✓ “Moreover, the experimental group experienced less positive emotion and more negative emotion than the active control group ( F (3, 651) = 3.17, p = .0240, η2 = 0.006; H4b).” |  |

*Why E18_1 is the main estimate:* Main estimate in text

### E19 — In Goal setting, Experimental versus Active control on Negative emotion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.006 | 0.006 | other | eta squared |  |  | 0.024 | .0240 | F (3, 651) = 3.17 |  | p. 4 ✓ “Moreover, the experimental group experienced less positive emotion and more negative emotion than the active control group ( F (3, 651) = 3.17, p = .0240, η2 = 0.006; H4b).” |  |

*Why E19_1 is the main estimate:* Main estimate in text

### E20 — In Goal setting, Experimental versus Active control on Intent to use application.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | text | ANOVA |  |  |  |  |  |  |  | 0.016 | 0.016 | other | eta squared |  |  | 0.02 | .02 | F (1.325) = 5.31 |  | p. 4 ✓ “Participants who received the purportedly optimal goal suggestions even reported a significantly lower intent to use our application in the future than participants who received randomly selected goal suggestions ( F (1.325) = 5.31, p = .02, η2 = 0.016; H4c).” |  |

*Why E20_1 is the main estimate:* Main estimate in text

### Estimands without a number

- E6: The text reports the interaction for the active control contrast but does not mention an estimate for the passive control contrast.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 258 (p. 2 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 2 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Goal setting" |
| task_label | "planning" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Passive control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "adults recruited on Prolific" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 86 (p. 2 ✓) |
| arm_description | "Participants listed their goals for next week unassisted and rated the most important one." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Active control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "adults recruited on Prolific" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 86 (p. 2 ✓) |
| arm_description | "Participants received randomly selected goal suggestions from the digital assistant." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "adults recruited on Prolific" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 86 (p. 2 ✓) |
| arm_description | "Participants received AI-powered goal suggestions optimized by the digital assistant." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "AI algorithms developed by Stojcheski et al." (p. 2 ✓) |
| ai_role | "ai_advice" (p. 2 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 38 result row(s) (19 reference-arm rows, 38 marked main). Quotes found: 104/104.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C2 |  | Satisfaction with goal suggestions | full sample |  | reference | ✓ |  | 0.57 | 1.24 |  |  |  | text |
| T1 | T1 | C2 | Satisfaction with goal suggestions | full sample |  | main | ✓ |  |  |  | 0.03 |  | 0.58 | text |
| T1 | C |  | Goal usefulness | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Goal usefulness | full sample |  | main | ✓ |  |  |  | 0.067 |  | < . 0001 | text |
| T1 | C2 |  | Goal usefulness | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Goal usefulness | full sample |  | main | ✓ |  |  |  | 0.027 |  | 0.0021 | text |
| T1 | C |  | Goal interestingness | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Goal interestingness | full sample |  | main | ✓ |  |  |  | 0.030 |  | < . 0001 | text |
| T1 | C2 |  | Goal interestingness | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Goal interestingness | full sample |  | main | ✓ |  |  |  | 0.019 |  | 0.0001 | text |
| T1 | C2 |  | Goal interestingness | low vs high short-term planning |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Goal interestingness | low vs high short-term planning |  | main | ✓ |  |  |  | 0.008 |  | 0.0123 | text |
| T1 | C |  | Goal structure (integration into hierarchy) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Goal structure (integration into hierarchy) | full sample |  | main | ✓ |  |  |  | 0.020 |  | 0.008 | text |
| T1 | C2 |  | Goal structure (integration into hierarchy) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Goal structure (integration into hierarchy) | full sample |  | main | ✓ |  |  |  | 0.024 |  | 0.0034 | text |
| T1 | C |  | Goal attainability | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Goal attainability | full sample |  | main | ✓ |  |  |  | 0.017 |  | 0.0078 | text |
| T1 | C2 |  | Goal attainability | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Goal attainability | full sample |  | main | ✓ |  |  |  | 0.003 |  | 0.21 | text |
| T1 | C |  | Motivation to pursue goal | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Motivation to pursue goal | full sample |  | main | ✓ |  |  |  | −0.45 |  | < . 001 | text |
| T1 | C2 |  | Motivation to pursue goal | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Motivation to pursue goal | full sample |  | main | ✓ |  |  |  | 0.04 |  | 0.63 | text |
| T1 | C |  | Self-concordance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Self-concordance | full sample |  | main | ✓ |  |  |  | −0.20 |  | 0.01 | text |
| T1 | C |  | Intended time to invest | full sample |  | reference | ✓ |  | 16.2 | 19.9 |  |  |  | text |
| T1 | T1 | C | Intended time to invest | full sample |  | main | ✓ |  | 3.5 | 3.4 | −.050 |  | < . 0001 | text |
| T1 | C2 |  | Overall user experience satisfaction | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Overall user experience satisfaction | full sample |  | main | ✓ |  |  |  | 0.002 |  | 0.43 | text |
| T1 | C2 |  | Application usefulness | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Application usefulness | full sample |  | main | ✓ |  |  |  | 0.003 |  | 0.2746 | text |
| T1 | C2 |  | Positive emotion | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Positive emotion | full sample |  | main | ✓ |  |  |  | 0.006 |  | 0.024 | text |
| T1 | C2 |  | Negative emotion | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Negative emotion | full sample |  | main | ✓ |  |  |  | 0.006 |  | 0.024 | text |
| T1 | C2 |  | Intent to use application | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Intent to use application | full sample |  | main | ✓ |  |  |  | 0.016 |  | 0.02 | text |

### Checks: 1 failing, 9 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 258 does not appear in its quote
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **warn** `estimates[E18_1]` duplicate_numbers_across_estimands: the same numbers (effect_value = 0.006, p_value = 0.024) under estimands E18, E19: E18_1, E19_1

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 13 of 13
- estimands: 20 in both runs, 0 only here, 0 only in r2
- estimates: 19 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 24/24
- design cells over 0 runs and the primary: 38 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].arms[0].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[1].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[2].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
