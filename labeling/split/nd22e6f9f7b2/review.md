# Split extraction, a trial — Human-generative AI collaboration enhances task performance but undermines human’s intrinsic motivation (nd22e6f9f7b2)

Four passes run 2026-12-03 05:43 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 210,010 input and 154,892 output tokens, about $2.28. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Study 1 Task 1: Promotional Facebook post | Participants drafted a promotional Facebook post. They later completed an Alternative Uses Test (Task 2) without AI, which is not an outcome here. | 352 native English speakers residing in the UK | p. 24 ✓ “In Task 1, participants undertook a promotional post-writing assignment. They were asked to imagine themselves as marketing specialists at a startup company” |
| T2 | Study 2 Task 1: Performance review report | Participants drafted a performance review report. They later brainstormed product improvements (Task 2) without AI, which is not an outcome here. | 793 native English speakers residing in the UK | p. 25 ✓ “In this task, participants were instructed to imagine themselves as a team leader at Optima Manufacturing, a company specializing in high-quality electronic components.” |
| T3 | Study 3 Task 1: Welcoming email | Participants composed an email introducing a new colleague. They later brainstormed product promotions (Task 2) without AI, which is not an outcome here. | 793 native English speakers residing in the UK | p. 27 ✓ “In this task, participants were assigned the responsibility of team manager and were required to compose a welcoming email to introduce a new colleague” |
| T4 | Study 4: Counterbalanced text-generation tasks | Participants completed two text-generation tasks sequentially (Composing an Email and Composing a Facebook Post), with AI assistance in one, both, or neither. | 1624 native English speakers residing in the UK | p. 15 ✓ “Specifically, we used the 'Composing an Email Task' from Study 3 and the 'Composing a Facebook Post Task' from Study 1, presenting these tasks in random order” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Solo-Solo | Worked independently on the task without any assistance. | Participants in Study 1 working independently | 176 | p. 24 ✓ “human working-alone (N = 176).” | p. 24 ✓ “Those in the human working-alone condition completed the writing task independently.” |
| T1 | T1 |  |  | Collab-Solo | Collaborated with ChatGPT version 3.5 to complete the task. | Participants in Study 1 working with GenAI | 176 | p. 24 ✓ “human-ChatGPT collaboration (N = 176)” | p. 24 ✓ “Participants in the human-ChatGPT collaboration condition were instructed to craft the post with the assistance of ChatGPT version 3.5.” |
| C2 | T2 | yes | no_ai_concurrent | Solo-Solo | Worked independently on the task without any assistance. | Participants in Study 2 working independently | 391 | p. 26 ✓ “human working-alone (N = 391).” | p. 26 ✓ “In contrast, participants in the human-working-alone condition completed this task independently, without any assistance from ChatGPT.” |
| T2 | T2 |  |  | Collab-Solo | Collaborated with ChatGPT to finalize the report. | Participants in Study 2 working with GenAI | 402 | p. 26 ✓ “human-ChatGPT collaboration (N = 402)” | p. 26 ✓ “participants in the human-ChatGPT collaboration condition were guided to collaborate with ChatGPT and finalize their reports.” |
| C3 | T3 | yes | no_ai_concurrent | Solo-Solo | Worked independently on the task without any assistance. | Participants in Study 3 working independently | 388 | p. 27 ✓ “human-working-solo condition (N = 388)” | p. 27 ✓ “In contrast, participants in the human-working-solo condition (N = 388) completed this task independently.” |
| T3 | T3 |  |  | Collab-Solo | Collaborated with ChatGPT to compose the email. | Participants in Study 3 working with GenAI | 405 | p. 27 ✓ “human-ChatGPT condition (N = 405)” | p. 27 ✓ “participants in the human-ChatGPT condition (N = 405) were guided to collaborate with ChatGPT to compose the email.” |
| C4 | T4 | yes | no_ai_concurrent | Solo-Solo | Worked independently in both tasks. | Participants in Study 4 | 428 | p. 15 ✓ “Solo-Solo (N = 428)” | p. 15 ✓ “four experimental conditions: Collab-Collab (N = 456), Collab-Solo (N = 345), Solo-Solo (N = 428), and Solo-Collab (N = 395).” |
| T4 | T4 |  |  | Solo-Collab | Worked independently on Task 1 and collaborated with ChatGPT on Task 2. | Participants in Study 4 | 395 | p. 15 ✓ “Solo-Collab (N = 395).” | p. 2 ✓ “two new conditions were introduced: 'Collab-Collab', in which participants collaborated with ChatGPT for both tasks, and 'Solo-Collab', where participants worked independently on Task 1 and then collaborated with ChatGPT on Task 2” |
| C5 | T4 | yes | no_ai_after | Collab-Solo | Collaborated with ChatGPT on Task 1 and worked independently on Task 2. | Participants in Study 4 | 345 | p. 15 ✓ “Collab-Solo (N = 345)” | p. 2 ✓ “In the first condition, labeled as 'Collab-Solo', participants collaborated with ChatGPT to complete Task 1 and then completed Task 2 on their own” |
| T5 | T4 |  |  | Collab-Collab | Collaborated with ChatGPT on both tasks. | Participants in Study 4 | 456 | p. 15 ✓ “Collab-Collab (N = 456)” | p. 2 ✓ “two new conditions were introduced: “Collab-Collab” , in which participants collaborated with ChatGPT for Scientific Reports” |
| C6 | T4 | yes | no_ai_concurrent | Solo-Solo and Solo-Collab (Pooled) | Worked independently on Task 1. | Participants in Study 4 | 823 | p. 17 ✓ “the Solo-Solo and Solo-Collab conditions, N = 823” | p. 16 ✓ “between participants who worked solo in Task 1 (i.e., the Solo-Solo and Solo-Collab conditions) and participants who collaborated with AI in Task 1” |
| T6 | T4 |  |  | Collab-Solo and Collab-Collab (Pooled) | Collaborated with ChatGPT on Task 1. | Participants in Study 4 | 801 | p. 17 ✓ “the Collab-Solo and Collab-Collab conditions, N = 801” | p. 16 ✓ “between participants who worked solo in Task 1 (i.e., the Solo-Solo and Solo-Collab conditions) and participants who collaborated with AI in Task 1 (i.e., the Collab-Solo and Collab-Collab conditions).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Engaging | Engaging rating | 1 to 5 scale | up | performance | rating | productivity_quality | output | Independent raters evaluated the post based on a five-point scale. | p. 25 ✓ “The Facebook posts were assessed based on two primary dimensions: 'engaging' and 'informative' on a five-point scale” |
| O_Informative | Informative rating | 1 to 5 scale | up | performance | rating | productivity_quality | output | Independent raters evaluated the post based on a five-point scale. | p. 25 ✓ “The 'informative' dimension evaluated the efficacy of the post in conveying pertinent product details” |
| O_OverallQuality | Overall Quality | 1 to 5 scale | up | performance | rating | productivity_quality | output | Computed as the mean of the engaging and informative ratings. | p. 4 ✓ “The overall quality score was computed as the means of these two ratings.” |
| O_WordCount | Word Count | words | up | performance | output_count | productivity_time | output | Quantified using the LIWC text analysis software. | p. 26 ✓ “word count was assessed as an indicator of the performance report's thoroughness.” |
| O_AnalyticalContent | Analytical Content | LIWC score | up | performance | rating | productivity_quality | output | Quantified using the LIWC text analysis software. | p. 26 ✓ “we assessed analytical content, which reflects the extent to which reports provide constructive feedback.” |
| O_ProsocialOrientation | Prosocial Orientation | LIWC score | up | performance | rating | productivity_quality | output | Quantified using the LIWC text analysis software. | p. 26 ✓ “the prosocial dimension captures the extent to which the language used in the reports is supportive and encouraging” |
| O_AffiliationContent | Affiliation Content | LIWC score | up | performance | rating | productivity_quality | output | Quantified using the LIWC text analysis software. | p. 27 ✓ “affiliation-oriented dimension reflects the integration of a new team member positively.” |
| O_SocialOrientation | Social Orientation | LIWC score | up | performance | rating | productivity_quality | output | Quantified using the LIWC text analysis software. | p. 27 ✓ “the social dimension indicates the extent to which an email is warm, welcoming and personable” |
| O_PositiveTone | Positive Tone | LIWC score | up | performance | rating | productivity_quality | output | Quantified using the LIWC text analysis software. | p. 28 ✓ “Positive tone evaluated the degree of engaging, professional, and persuasive communication” |
| O_SenseOfControlChange | Sense of control (change from Task 1 to Task 2) | 7-point scale difference | up | subjective |  | secondary_outcome | worker | Self-reported on a seven-point scale after each task. | p. 24 ✓ “We measured participants' perceived sense of control... after both Task 1 and Task 2, respectively.” |
| O_IntrinsicMotivationChange | Intrinsic motivation (change from Task 1 to Task 2) | 7-point scale difference | up | subjective |  | secondary_outcome | worker | Self-reported on a seven-point scale after each task. | p. 25 ✓ “We used a four-item measure... to assess the extent to which participants found the task interesting, enjoyable, fun, and engaging” |
| O_BoredomChange | Feelings of boredom (change from Task 1 to Task 2) | 7-point scale difference | down | subjective |  | secondary_outcome | worker | Self-reported on a seven-point scale after each task. | p. 25 ✓ “we assessed perceived task boredom using four items. Participants were asked to indicate how they felt while performing the task” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_OverallQuality | full sample |  | ai_vs_no_ai |  | Table 1, Fig. 3 | In Study 1 Task 1: Promotional Facebook post, Collab-Solo versus Solo-Solo on Overall Quality. | p. 3 ✓ “posts from human-GenAI collaboration received higher scores on quality compared to those from participants working independently” |
| E2 | T1 | T1 vs C | O_Engaging | full sample |  | ai_vs_no_ai |  | Table 1, Fig. 3 | In Study 1 Task 1: Promotional Facebook post, Collab-Solo versus Solo-Solo on Engaging rating. | p. 3 ✓ “Specifically, this effect works on producing engaging outputs ( MCollab = 2.89, SDCollab = 0.90 vs. MSolo = 2.68, SDSolo = 0.83” |
| E3 | T1 | T1 vs C | O_Informative | full sample |  | ai_vs_no_ai |  | Table 1, Fig. 3 | In Study 1 Task 1: Promotional Facebook post, Collab-Solo versus Solo-Solo on Informative rating. | p. 3 ✓ “but not on producing informative posts (MCollab = 3.08, SDCollab = 0.79 vs. MSolo = 2.94, SDSolo = 0.75” |
| E4 | T1 | T1 vs C | O_SenseOfControlChange | full sample |  | ai_vs_no_ai |  | Table 3, Fig. 5 | In Study 1 Task 1: Promotional Facebook post, Collab-Solo versus Solo-Solo on Sense of control (change from Task 1 to Task 2). | p. 7 ✓ “The analysis revealed a significant interaction effect between task and condition, F(1, 350) = 7.36” |
| E5 | T1 | T1 vs C | O_IntrinsicMotivationChange | full sample |  | ai_vs_no_ai |  | Table 3, Fig. 5 | In Study 1 Task 1: Promotional Facebook post, Collab-Solo versus Solo-Solo on Intrinsic motivation (change from Task 1 to Task 2). | p. 7 ✓ “The analysis revealed a significant interaction between task and condition, F(1, 350) = 8.41” |
| E6 | T1 | T1 vs C | O_BoredomChange | full sample |  | ai_vs_no_ai |  | Table 3, Fig. 5 | In Study 1 Task 1: Promotional Facebook post, Collab-Solo versus Solo-Solo on Feelings of boredom (change from Task 1 to Task 2). | p. 7 ✓ “A significant interaction between task (Task 1 vs. Task 2) and condition was observed, F(1, 350) = 4.98” |
| E7 | T2 | T2 vs C2 | O_WordCount | full sample |  | ai_vs_no_ai |  | Table 4, Fig. 6 | In Study 2 Task 1: Performance review report, Collab-Solo versus Solo-Solo on Word Count. | p. 7 ✓ “The analysis revealed that reports written in collaboration with ChatGPT were significantly longer, with a mean word count of 289.76” |
| E8 | T2 | T2 vs C2 | O_AnalyticalContent | full sample |  | ai_vs_no_ai |  | Table 4, Fig. 6 | In Study 2 Task 1: Performance review report, Collab-Solo versus Solo-Solo on Analytical Content. | p. 7 ✓ “Analytical content was also higher in collaborative reports ( M = 68.05, SD = 16.10) versus solo” |
| E9 | T2 | T2 vs C2 | O_ProsocialOrientation | full sample |  | ai_vs_no_ai |  | Table 4, Fig. 6 | In Study 2 Task 1: Performance review report, Collab-Solo versus Solo-Solo on Prosocial Orientation. | p. 7 ✓ “Prosocial scores were greater in the collaborative condition ( M = 3.85, SD = 1.76) than in solo work” |
| E10 | T2 | T2 vs C2 | O_SenseOfControlChange | full sample |  | ai_vs_no_ai |  | Table 6, Fig. 8 | In Study 2 Task 1: Performance review report, Collab-Solo versus Solo-Solo on Sense of control (change from Task 1 to Task 2). | p. 9 ✓ “Results revealed a significant interaction effect between task and condition, F(1, 791) = 48.46” |
| E11 | T2 | T2 vs C2 | O_IntrinsicMotivationChange | full sample |  | ai_vs_no_ai |  | Table 6, Fig. 8 | In Study 2 Task 1: Performance review report, Collab-Solo versus Solo-Solo on Intrinsic motivation (change from Task 1 to Task 2). | p. 9 ✓ “Results indicated that the interaction between task and condition was not significant ( F(1, 791) = 1.47, p = .225” |
| E12 | T2 | T2 vs C2 | O_BoredomChange | full sample |  | ai_vs_no_ai |  | Table 6, Fig. 8 | In Study 2 Task 1: Performance review report, Collab-Solo versus Solo-Solo on Feelings of boredom (change from Task 1 to Task 2). | p. 11 ✓ “A marginally significant interaction between task (Task 1 vs. Task 2) and condition was observed, F(1, 791) = 3.52” |
| E13 | T3 | T3 vs C3 | O_WordCount | full sample |  | ai_vs_no_ai |  | Table 7, Fig. 9 | In Study 3 Task 1: Welcoming email, Collab-Solo versus Solo-Solo on Word Count. | p. 11 ✓ “The analysis showed that emails written with the aid of ChatGPT were significantly longer, with a mean word count of 201.66” |
| E14 | T3 | T3 vs C3 | O_AffiliationContent | full sample |  | ai_vs_no_ai |  | Table 7, Fig. 9 | In Study 3 Task 1: Welcoming email, Collab-Solo versus Solo-Solo on Affiliation Content. | p. 11 ✓ “Emails drafted collaboratively with ChatGPT also scored higher in affiliation content ( MCollab = 11.83, SDCollab = 4.07)” |
| E15 | T3 | T3 vs C3 | O_SocialOrientation | full sample |  | ai_vs_no_ai |  | Table 7, Fig. 9 | In Study 3 Task 1: Welcoming email, Collab-Solo versus Solo-Solo on Social Orientation. | p. 11 ✓ “Finally, emails written collaboratively were more socially expressive ( MCollab = 22.54, SDSolo = 4.82 vs. MSolo = 21.42” |
| E16 | T3 | T3 vs C3 | O_SenseOfControlChange | full sample |  | ai_vs_no_ai |  | Table 9, Fig. 11 | In Study 3 Task 1: Welcoming email, Collab-Solo versus Solo-Solo on Sense of control (change from Task 1 to Task 2). | p. 13 ✓ “Results revealed a significant interaction effect between task and condition, F(1, 791) = 39.09” |
| E17 | T3 | T3 vs C3 | O_IntrinsicMotivationChange | full sample |  | ai_vs_no_ai |  | Table 9, Fig. 11 | In Study 3 Task 1: Welcoming email, Collab-Solo versus Solo-Solo on Intrinsic motivation (change from Task 1 to Task 2). | p. 13 ✓ “The analysis revealed a significant interaction between task and condition, F(1, 791) = 5.05” |
| E18 | T3 | T3 vs C3 | O_BoredomChange | full sample |  | ai_vs_no_ai |  | Table 9, Fig. 11 | In Study 3 Task 1: Welcoming email, Collab-Solo versus Solo-Solo on Feelings of boredom (change from Task 1 to Task 2). | p. 15 ✓ “A significant interaction between task (Task 1 vs. Task 2) and condition was observed, F(1, 791) = 4.08” |
| E19 | T4 | T6 vs C6 | O_WordCount | full sample |  | ai_vs_no_ai |  | Table 10, Fig. 12 | In Study 4: Counterbalanced text-generation tasks, Collab-Solo and Collab-Collab (Pooled) versus Solo-Solo and Solo-Collab (Pooled) on Word Count. | p. 15 ✓ “These differences were significant for word count (t(1458.77) = 22.10” |
| E20 | T4 | T6 vs C6 | O_AnalyticalContent | full sample |  | ai_vs_no_ai |  | Table 10, Fig. 12 | In Study 4: Counterbalanced text-generation tasks, Collab-Solo and Collab-Collab (Pooled) versus Solo-Solo and Solo-Collab (Pooled) on Analytical Content. | p. 15 ✓ “analytical content (t(1503.29) = 7.64, p < .001” |
| E21 | T4 | T6 vs C6 | O_PositiveTone | full sample |  | ai_vs_no_ai |  | Table 10, Fig. 12 | In Study 4: Counterbalanced text-generation tasks, Collab-Solo and Collab-Collab (Pooled) versus Solo-Solo and Solo-Collab (Pooled) on Positive Tone. | p. 15 ✓ “and positive tone ( t(1580.71) = 3.53, p < .001” |
| E22 | T4 | T4 vs C4 | O_SenseOfControlChange | full sample |  | ai_vs_no_ai |  | Table 12, Fig. 14 | In Study 4: Counterbalanced text-generation tasks, Solo-Collab versus Solo-Solo on Sense of control (change from Task 1 to Task 2). | p. 17 ✓ “When comparing the Solo-Collab and Solo-Solo conditions, another significant interaction effect was observed, F(1, 738) = 101.02” |
| E23 | T4 | T4 vs C5 | O_SenseOfControlChange | full sample |  | ai_vs_no_ai |  | Table 12, Fig. 14 | In Study 4: Counterbalanced text-generation tasks, Solo-Collab versus Collab-Solo on Sense of control (change from Task 1 to Task 2). | p. 17 ✓ “When comparing the Collab-Solo and Solo-Collab conditions, a significant interaction effect was found, F(1, 738) = 191.91” |
| E24 | T4 | T5 vs C5 | O_SenseOfControlChange | full sample |  | ai_vs_no_ai |  | Table 12, Fig. 14 | In Study 4: Counterbalanced text-generation tasks, Collab-Collab versus Collab-Solo on Sense of control (change from Task 1 to Task 2). | p. 19 ✓ “When comparing the Collab-Solo and Collab-Collab conditions, another significant interaction effect was observed, F(1, 799) = 40.02” |
| E25 | T4 | T4 vs C4 | O_IntrinsicMotivationChange | full sample |  | ai_vs_no_ai |  | Table 12, Fig. 14 | In Study 4: Counterbalanced text-generation tasks, Solo-Collab versus Solo-Solo on Intrinsic motivation (change from Task 1 to Task 2). | p. 19 ✓ “When comparing the Solo-Collab and Solo-Solo conditions, a significant interaction effect was observed, F(1, 821) = 17.36” |
| E26 | T4 | T4 vs C5 | O_IntrinsicMotivationChange | full sample |  | ai_vs_no_ai |  | Table 12, Fig. 14 | In Study 4: Counterbalanced text-generation tasks, Solo-Collab versus Collab-Solo on Intrinsic motivation (change from Task 1 to Task 2). | p. 19 ✓ “However, this difference did not reach statistical significance, F(1, 738) = 2.70, p = .101” |
| E27 | T4 | T5 vs C5 | O_IntrinsicMotivationChange | full sample |  | ai_vs_no_ai |  | Table 12, Fig. 14 | In Study 4: Counterbalanced text-generation tasks, Collab-Collab versus Collab-Solo on Intrinsic motivation (change from Task 1 to Task 2). | p. 20 ✓ “no significant interaction effect was observed, F(1, 799) = 2.53, p = .112” |
| E28 | T4 | T4 vs C4 | O_BoredomChange | full sample |  | ai_vs_no_ai |  | Table 12, Fig. 14 | In Study 4: Counterbalanced text-generation tasks, Solo-Collab versus Solo-Solo on Feelings of boredom (change from Task 1 to Task 2). | p. 22 ✓ “When comparing the Solo-Collab and Solo-Solo conditions, a significant interaction effect was observed, F(1, 821) = 3.92” |
| E29 | T4 | T4 vs C5 | O_BoredomChange | full sample |  | ai_vs_no_ai |  | Table 12, Fig. 14 | In Study 4: Counterbalanced text-generation tasks, Solo-Collab versus Collab-Solo on Feelings of boredom (change from Task 1 to Task 2). | p. 22 ✓ “Next, when comparing the Collab-Solo condition with the Solo-Collab condition, no significant interaction effect was observed, F(1, 738) = 0.36” |
| E30 | T4 | T5 vs C5 | O_BoredomChange | full sample |  | ai_vs_no_ai |  | Table 12, Fig. 14 | In Study 4: Counterbalanced text-generation tasks, Collab-Collab versus Collab-Solo on Feelings of boredom (change from Task 1 to Task 2). | p. 22 ✓ “Finally, the comparison between the Collab-Solo condition and the Collab-Collab condition revealed a significant interaction effect, F(1, 799) = 4.85” |
| E31 | T4 | C5 vs C4 | O_IntrinsicMotivationChange | full sample |  | ai_vs_no_ai |  | Table 12, Fig. 14 | In Study 4: Counterbalanced text-generation tasks, Collab-Solo versus Solo-Solo on Intrinsic motivation (change from Task 1 to Task 2). | p. 19 ✓ “A significant interaction effect between task and condition was observed when comparing the Solo-Solo and Collab-Solo conditions, F(1, 771) = 5.45” |
| E32 | T4 | C5 vs C4 | O_SenseOfControlChange | full sample |  | ai_vs_no_ai |  | Table 12, Fig. 14 | In Study 4: Counterbalanced text-generation tasks, Collab-Solo versus Solo-Solo on Sense of control (change from Task 1 to Task 2). | p. 17 ✓ “A significant interaction effect between task and condition was observed when comparing the Solo-Solo and Collab-Solo conditions, F(1, 771) = 56.36” |
| E33 | T4 | C5 vs C4 | O_BoredomChange | full sample |  | ai_vs_no_ai |  | Table 12, Fig. 14 | In Study 4: Counterbalanced text-generation tasks, Collab-Solo versus Solo-Solo on Feelings of boredom (change from Task 1 to Task 2). | p. 22 ✓ “When comparing the Solo-Solo and Collab-Solo conditions, the analysis did not show a significant interaction effect between task and condition, F(1, 771) = 1.72” |

## b. The exhibits as printed

### Table 1 (p. 4) — Summary of main findings of augmentation effect of collaboration with ChatGPT for Study 1, Task 1 performance.

Cells found on the page: 25/25 (table_cells).

| Condition | Collab-Solo | Solo-Solo | Collab-Solo | Solo-Solo | Collab-Solo | Solo-Solo |
|---|---|---|---|---|---|---|
| DV | Engaging |  | Informative |  | Overall Quality |  |
| Mean | 2.89 | 2.68 | 3.08 | 2.94 | 2.98 | 2.81 |
| SD | 0.90 | 0.83 | 0.79 | 0.75 | 0.79 | 0.72 |
| t (df) | 2.22 (350) |  | 1.72 (350) |  | 2.15 (350) |  |
| p | 0.027 |  | 0.087 |  | 0.032 |  |
| 95% CI | [0.02, 0.39] |  | [-0.02, 0.30] |  | [0.01, 0.33] |  |
| Cohen’s d | 0.25 |  | 0.18 |  | 0.23 |  |

*Notes:* DV = dependent variable, SD = standard deviation, CI = confidence interval, Cohen’s d is the standardized effect size. Comparisons were conducted between Collab-Solo (transitioning from collaboration to solo work) and Solo-Solo (working solo in both tasks) conditions. T-tests were used to evaluate mean differences for each dependent variable. Significant results are bolded for emphasis.

### Table 2 (p. 5) — Summary of main findings of Study 1, Task 2 performance across two conditions.

Cells found on the page: 17/17 (table_cells).

| Condition | Collab-Solo | Solo-Solo | Collab-Solo | Solo-Solo |
|---|---|---|---|---|
| DV | Quantity of Ideas |  | Quality of Ideas |  |
| Mean | 7.46 | 7.39 | 3.34 | 3.17 |
| SD | 3.47 | 4.03 | 0.55 | 0.61 |
| t (df) | 0.17 (350) |  | 2.73 (350) |  |
| p | 0.865 |  | 0.007 |  |
| 95% CI | [-0.72, 0.86] |  | [0.05, 0.29] |  |
| Cohen’s d | 0.02 |  | 0.29 |  |

*Notes:* DV = dependent variable, SD = standard deviation, CI = confidence interval, Cohen’s d is the standardized effect size. Comparisons were conducted between Collab-Solo (transitioning from collaboration to solo work) and Solo-Solo (working solo in both tasks) conditions. T-tests were used to evaluate mean differences for each dependent variable. Significant results are bolded for emphasis.

### Table 3 (p. 5) — Summary of main findings of Study 1 deprivation effect of collaboration with ChatGPT on psychological experiences.

Cells found on the page: 60/60 (table_cells).

| Task | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DV | Sense of Control |  |  |  | Intrinsic Motivation |  |  |  | Feelings of Boredom |  |  |  |
| Condition | Collab-Solo |  | Solo-Solo |  | Collab-Solo |  | Solo-Solo |  | Collab-Solo |  | Solo-Solo |  |
| Mean | 5.57 | 5.78 | 5.67 | 5.52 | 5.08 | 4.39 | 4.86 | 4.62 | 3.43 | 3.91 | 3.42 | 3.64 |
| SD | 1.1 | 1.12 | 1.03 | 1.28 | 1.25 | 1.46 | 1.41 | 1.48 | 0.98 | 0.97 | 0.95 | 1.08 |
| t (df) | -2.20 (175) |  | 1.65 (175) |  | 5.98 (175) |  | 2.35 (175) |  | -5.20 (175) |  | -2.80 (175) |  |
| p | 0.029 |  | 0.101 |  | < 0.001 |  | 0.02 |  | < 0.001 |  | 0.006 |  |
| 95% CI | [-0.38, -0.02] |  | [-0.03, 0.35] |  | [0.46, 0.91] |  | [0.04, 0.44] |  | [-0.66, -0.30] |  | [-0.36, -0.06] |  |
| Cohen’s d | 0.19 |  | -0.13 |  | -0.51 |  | -0.17 |  | 0.49 |  | 0.22 |  |
| F (df1, df2) | 7.36 (1, 350) |  |  |  | 8.41 (1, 350) |  |  |  | 4.98 (1, 350) |  |  |  |
| p | 0.007 |  |  |  | 0.004 |  |  |  | 0.026 |  |  |  |
| partial η2 | 0.021 |  |  |  | 0.023 |  |  |  | 0.014 |  |  |  |
| ω 2 | 0.018 |  |  |  | 0.021 |  |  |  | 0.011 |  |  |  |

*Notes:* DV = dependent variable, SD = standard deviation, CI = confidence interval, Cohen’s d is the standardized effect size, partial η2 and ω 2 indicate effect size in repeated measures ANOV A. Paired samples t-tests were conducted to assess within-individual cross-task differences, while repeated measures ANOV A evaluated interaction effects. All significant results are bolded for emphasis.

### Table 5 (p. 8) — Summary of main findings of Study 2, Task 2 performance across two conditions.

Cells found on the page: 25/25 (table_cells).

| Condition | Collab-Solo | Solo-Solo | Collab-Solo | Solo-Solo | Collab-Solo | Solo-Solo |
|---|---|---|---|---|---|---|
| DV | Idea Quantity |  | Idea Novelty |  | Idea Usefulness |  |
| Mean | 5.26 | 5.14 | 2.28 | 2.23 | 2.49 | 2.47 |
| SD | 3.70 | 3.25 | 0.90 | 0.83 | 0.84 | 0.77 |
| t (df) | 0.48 (791) |  | 0.78 (791) |  | 0.26 (791) |  |
| p | 0.634 |  | 0.436 |  | 0.794 |  |
| 95% CI | [-0.37, 0.60] |  | [-0.07, 0.17] |  | [-0.10, 0.13] |  |
| Cohen’s d | 0.03 |  | 0.06 |  | 0.02 |  |

*Notes:* DV = dependent variable, SD = standard deviation, CI = confidence interval, Cohen’s d is the standardized effect size. Comparisons were conducted between Collab-Solo (transitioning from collaboration to solo work) and Solo-Solo (working solo in both tasks) conditions. T-tests were used to evaluate mean differences for each dependent variable. Significant results are bolded for emphasis.

### Table 4 (p. 8) — Summary of main findings of augmentation effect of collaboration with ChatGPT for Study 2, Task 1 performance.

Cells found on the page: 25/25 (table_cells).

| Condition | Collab-Solo | Solo-Solo | Collab-Solo | Solo-Solo | Collab-Solo | Solo-Solo |
|---|---|---|---|---|---|---|
| DV | Word Count |  | Analytic Content |  | Prosocial Orientation |  |
| Mean | 289.76 | 108.51 | 68.05 | 63.11 | 3.85 | 3.05 |
| SD | 154.26 | 74.69 | 16.10 | 23.48 | 1.76 | 1.75 |
| t (df) | 21.15 (582.78) |  | 3.44 (688.52) |  | 6.45 (791) |  |
| p | < 0.001 |  | 0.001 |  | < 0.001 |  |
| 95% CI | [164.42, 198.09] |  | [2.12, 7.75] |  | [0.56, 1.05] |  |
| Cohen’s d | 1.50 |  | 0.25 |  | 0.46 |  |

*Notes:* DV = dependent variable, SD = standard deviation, CI = confidence interval, Cohen’s d is the standardized effect size. Comparisons were conducted between Collab-Solo (transitioning from collaboration to solo work) and Solo-Solo (working solo in both tasks) conditions. T-tests were used to evaluate mean differences for each dependent variable. Significant results are bolded for emphasis.

### Table 6 (p. 9) — Summary of main findings of Study 2 deprivation effect of collaboration with ChatGPT on psychological experiences.

Cells found on the page: 60/60 (table_cells).

| Task | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DV | Sense of Control |  |  |  | Intrinsic Motivation |  |  |  | Feelings of Boredom |  |  |  |
| Condition | Collab-Solo |  | Solo-Solo |  | Collab-Solo |  | Solo-Solo |  | Collab-Solo |  | Solo-Solo |  |
| Mean | 5.55 | 5.72 | 5.90 | 5.36 | 4.85 | 4.38 | 4.67 | 4.34 | 2.72 | 3.36 | 2.75 | 3.18 |
| SD | 1.16 | 1.13 | 0.98 | 1.35 | 1.36 | 1.56 | 1.42 | 1.53 | 1.26 | 1.57 | 1.30 | 1.46 |
| t (df) | -2.34 (401) |  | 7.53 (390) |  | 5.75 (401) |  | 4.06 (390) |  | -7.96 (401) |  | -5.65 (390) |  |
| p | 0.020 |  | < 0.001 |  | < 0.001 |  | < 0.001 |  | < 0.001 |  | < 0.001 |  |
| 95% CI | [-0.31, -0.03] |  | [0.40, 0.68] |  | [0.31, 0.63] |  | [0.17, 0.49] |  | [-0.80, -0.48] |  | [-0.58, -0.28] |  |
| Cohen’s d | 0.15 |  | -0.46 |  | -0.32 |  | -0.22 |  | 0.45 |  | 0.31 |  |
| F (df1, df2) | 48.46 (1, 791) |  |  |  | 1.47 (1, 791) |  |  |  | 3.52 (1, 791) |  |  |  |
| p | < 0.001 |  |  |  | 0.225 |  |  |  | 0.061 |  |  |  |
| partial η2 | 0.058 |  |  |  | 0.002 |  |  |  | 0.004 |  |  |  |
| ω 2 | 0.057 |  |  |  | 0.001 |  |  |  | 0.003 |  |  |  |

*Notes:* DV = dependent variable, SD = standard deviation, CI = confidence interval, Cohen’s d is the standardized effect size, partial η2 and ω 2 indicate effect size in repeated measures ANOV A. Paired samples t-tests were conducted to assess within-individual cross-task differences, while repeated measures ANOV A evaluated interaction effects. All significant results are bolded for emphasis.

### Table 7 (p. 11) — Summary of main findings of augmentation effect of collaboration with ChatGPT for Study 3, Task 1 performance.

Cells found on the page: 25/25 (table_cells).

| Condition | Collab-Solo | Solo-Solo | Collab-Solo | Solo-Solo | Collab-Solo | Solo-Solo |
|---|---|---|---|---|---|---|
| DV | Word Count |  | Affiliation Content |  | Social Orientation |  |
| Mean | 201.66 | 111.22 | 11.83 | 9.89 | 22.54 | 21.42 |
| SD | 82.30 | 59.58 | 4.07 | 3.77 | 4.82 | 4.82 |
| t (df) | 17.78 (736.70) |  | 6.96 (791) |  | 3.27 (791) |  |
| p | < 0.001 |  | < 0.001 |  | 0.001 |  |
| 95% CI | [80.45, 100.42] |  | [1.39, 2.49] |  | [0.45, 1.79] |  |
| Cohen’s d | 1.26 |  | 0.49 |  | 0.23 |  |

*Notes:* DV = dependent variable, SD = standard deviation, CI = confidence interval, Cohen’s d is the standardized effect size. Comparisons were conducted between Collab-Solo (transitioning from collaboration to solo work) and Solo-Solo (working solo in both tasks) conditions. T-tests were used to evaluate mean differences for each dependent variable. Significant results are bolded for emphasis.

### Table 8 (p. 12) — Summary of main findings of Study 3, Task 2 performance across two conditions.

Cells found on the page: 25/25 (table_cells).

| Condition | Collab-Solo | Solo-Solo | Collab-Solo | Solo-Solo | Collab-Solo | Solo-Solo |
|---|---|---|---|---|---|---|
| DV | Idea Quantity |  | Idea Novelty |  | Idea Usefulness |  |
| Mean | 4.72 | 4.91 | 2.48 | 2.56 | 2.52 | 2.59 |
| SD | 2.77 | 2.92 | 0.87 | 0.86 | 0.75 | 0.74 |
| t (df) | -0.95 (791) |  | -1.37 (791) |  | -1.48 (791) |  |
| p | 0.344 |  | 0.170 |  | 0.140 |  |
| 95% CI | [-0.56, 0.21] |  | [-0.20, 0.04] |  | [-0.18, 0.03] |  |
| Cohen’s d | -0.07 |  | -0.09 |  | -0.09 |  |

*Notes:* DV = dependent variable, SD = standard deviation, CI = confidence interval, Cohen’s d is the standardized effect size. Comparisons were conducted between Collab-Solo (transitioning from collaboration to solo work) and Solo-Solo (working solo in both tasks) conditions. T-tests were used to evaluate mean differences for each dependent variable. Significant results are bolded for emphasis.

### Table 9 (p. 13) — Summary of main findings of Study 3 deprivation effect of collaboration with ChatGPT on psychological experiences.

Cells found on the page: 60/60 (table_cells).

| Task | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DV | Sense of Control |  |  |  | Intrinsic Motivation |  |  |  | Feelings of Boredom |  |  |  |
| Condition | Collab-Solo |  | Solo-Solo |  | Collab-Solo |  | Solo-Solo |  | Collab-Solo |  | Solo-Solo |  |
| Mean | 5.76 | 5.88 | 5.96 | 5.51 | 5.10 | 4.48 | 4.95 | 4.58 | 2.52 | 3.21 | 2.63 | 3.10 |
| SD | 1.01 | 1.06 | 1.02 | 1.20 | 1.29 | 1.52 | 1.24 | 1.56 | 1.20 | 1.49 | 1.17 | 1.52 |
| t (df) | -1.82 (404) |  | 7.01 (387) |  | 7.65 (404) |  | 4.84 (387) |  | -8.50 (404) |  | -6.48 (387) |  |
| p | 0.070 |  | < 0.001 |  | < 0.001 |  | < 0.001 |  | < 0.001 |  | < 0.001 |  |
| 95% CI | [-0.24, 0.01] |  | [0.33, 0.58] |  | [0.47, 0.79] |  | [0.22, 0.53] |  | [-0.85, -0.53] |  | [-0.61, -0.33] |  |
| Cohen’s d | 0.12 |  | -0.40 |  | -0.44 |  | -0.26 |  | 0.51 |  | 0.35 |  |
| F (df1, df2) | 39.09 (1, 791) |  |  |  | 5.05 (1, 791) |  |  |  | 4.08 (1, 791) |  |  |  |
| p | < 0.001 |  |  |  | 0.025 |  |  |  | 0.044 |  |  |  |
| partial η2 | 0.047 |  |  |  | 0.006 |  |  |  | 0.005 |  |  |  |
| ω 2 | 0.046 |  |  |  | 0.005 |  |  |  | 0.004 |  |  |  |

*Notes:* DV = dependent variable, SD = standard deviation, CI = confidence interval, Cohen’s d is the standardized effect size, partial η2 and ω 2 indicate effect size in repeated measures ANOV A. Paired samples t-tests were conducted to assess within-individual cross-task differences, while repeated measures ANOV A evaluated interaction effects. All significant results are bolded for emphasis.

### Table 10 (p. 16) — Summary of main findings of the augmentation effect of collaborating with ChatGPT for Study 4, Task 1 performance.

Cells found on the page: 49/49 (table_cells).

| Condition | Solo-Solo | Solo-Collab | Collab-Solo | Collab-Collab | Solo-Solo | Solo-Collab | Collab-Solo | Collab-Collab | Solo-Solo | Solo-Collab | Collab-Solo | Collab-Collab |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DV | Word Count |  |  |  | Analytical Content |  |  |  | Positive Tone |  |  |  |
| Mean | 91.43 | 93.83 | 150.16 | 162.7 | 69.97 | 69.75 | 76.35 | 77.62 | 7.43 | 7.37 | 8.08 | 7.79 |
| SD | 45.91 | 52.18 | 68.72 | 65.84 | 22.35 | 21.15 | 17.8 | 14.2 | 3.88 | 3.86 | 3.37 | 3.06 |
| Mean | 92.58 |  | 157.30 |  | 69.86 |  | 77.07 |  | 7.40 |  | 8.02 |  |
| SD | 49.00 |  | 67.34 |  | 21.77 |  | 15.85 |  | 3.87 |  | 3.20 |  |
| t (df) | 22.10 (1459.77) |  |  |  | 7.64 (1503.29) |  |  |  | 3.53 (1580.71) |  |  |  |
| p | < 0.001 |  |  |  | < 0.001 |  |  |  | < 0.001 |  |  |  |
| 95% CI | [58.97, 70.46] |  |  |  | [5.36, 9.06] |  |  |  | [0.28, 0.97] |  |  |  |
| Cohen’s d | 1.10 |  |  |  | 0.38 |  |  |  | 0.17 |  |  |  |

*Notes:* DV = dependent variable, SD = standard deviation, CI = confidence interval, Cohen’s d is the standardized effect size. Comparisons were conducted between participants who worked solo in Task 1 (i.e., the Solo-Solo and Solo-Collab conditions) and participants who collaborated with AI in Task 1 (i.e., the Collab-Solo and Collab-Collab conditions). T-tests were used to evaluate mean differences for each dependent variable. Significant results are bolded for emphasis.

### Table 11 (p. 18) — Summary of main findings of Study 4, Task 2 performance across conditions.

Cells found on the page: 37/37 (table_cells).

| Condition | Solo-Solo | Collab-Solo | Solo-Collab | Collab-Collab | Solo-Solo | Collab-Solo | Solo-Collab | Collab-Collab | Solo-Solo | Collab-Solo | Solo-Collab | Collab-Collab |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DV | Word Count |  |  |  | Analytical Content |  |  |  | Positive Tone |  |  |  |
| Mean | 88.47 | 81.77 | 162.49 | 179.97 | 72.21 | 74.32 | 77.67 | 80.34 | 7.53 | 7.10 | 7.82 | 7.43 |
| SD | 50.02 | 42.55 | 68.19 | 62.65 | 21.68 | 21.27 | 15.58 | 12.66 | 4.18 | 3.73 | 3.32 | 2.90 |
| t (df) | -1.98 (771) |  |  |  | 1.35 (771) |  |  |  | -1.53 (762.94) |  |  |  |
| p | 0.048 |  |  |  | 0.177 |  |  |  | 0.128 |  |  |  |
| 95% CI | [-13.35, -0.05] |  |  |  | [-0.95, 5.16] |  |  |  | [-1.00, 0.12] |  |  |  |
| Cohen’s d | 0.14 |  |  |  | 0.10 |  |  |  | 0.11 |  |  |  |

*Notes:* DV = dependent variable, SD = standard deviation, CI = confidence interval, Cohen’s d is the standardized effect size. Comparisons were conducted between Collab-Solo (transitioning from collaboration to solo work) and Solo-Solo (working solo in both tasks) conditions. T-tests were used to evaluate mean differences for each dependent variable. Significant results are bolded for emphasis.

### Table 12 (p. 20) — Summary of main findings of psychological experiences of Study 4.

Cells found on the page: 60/60 (table_cells).

**Panel Sense of Control**

**Sense of Control**
| Task | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 |
|---|---|---|---|---|---|---|---|---|
| Condition | Solo-Solo (1) |  | Collab-Solo (2) |  | Solo-Collab (3) |  | Collab-Collab (4) |  |
| Mean | 5.99 | 5.84 | 5.70 | 6.12 | 6.01 | 5.00 | 5.74 | 5.69 |
| SD | 1.00 | 1.05 | 1.15 | 1.00 | 0.95 | 1.41 | 1.11 | 1.12 |
| t (df) | 3.69 (427) |  | -6.22 (344) |  | 13.23 (394) |  | 1.34 (455) |  |
| p | < 0.001 |  | < 0.001 |  | < 0.001 |  | 0.181 |  |
| 95% CI | [0.07, 0.24] |  | [-0.55, -0.28] |  | [0.86, 1.17] |  | [-0.03, 0.13] |  |
| Cohen’s d | 0.15 |  | -0.39 |  | 0.84 |  | 0.04 |  |
|  | F test (Cond 2 vs. 1) |  | F test (Cond 3 vs. 2) |  | F test (Cond 3 vs. 1) |  | F test (Cond 4 vs. 2) |  |
| F (df1, df2) | 56.36 (1, 771) |  | 191.91 (1, 738) |  | 101.02 (1, 738) |  | 40.02 (1, 799) |  |
| p | < 0.001 |  | < 0.001 |  | < 0.001 |  | < 0.001 |  |
| partial η2 | 0.068 |  | 0.206 |  | 0.110 |  | 0.048 |  |
| ω 2 | 0.067 |  | 0.205 |  | 0.108 |  | 0.046 |  |

**Panel Intrinsic Motivation**

**Intrinsic Motivation**
| Task | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 |
|---|---|---|---|---|---|---|---|---|
| Condition | Solo-Solo (1) |  | Collab-Solo (2) |  | Solo-Collab (3) |  | Collab-Collab (4) |  |
| Mean | 4.99 | 4.79 | 5.06 | 4.65 | 5.09 | 4.49 | 5.16 | 4.88 |
| SD | 1.34 | 1.46 | 1.34 | 1.52 | 1.32 | 1.52 | 1.31 | 1.44 |
| t (df) | 3.39 (427) |  | 5.47 (344) |  | 7.72 (394) |  | 6.00 (455) |  |
| p | 0.001 |  | < 0.001 |  | < 0.001 |  | < 0.001 |  |
| 95% CI | [0.08, 0.31] |  | [0.27, 0.56] |  | [0.44, 0.74] |  | [0.19, 0.37] |  |
| Cohen’s d | 0.14 |  | 0.29 |  | 0.42 |  | 0.20 |  |
|  | F test (Cond 2 vs. 1) |  | F test (Cond 3 vs. 2) |  | F test (Cond 3 vs. 1) |  | F test (Cond 4 vs. 2) |  |
| F (df1, df2) | 5.45 (1, 771) |  | 2.70 (1, 738) |  | 17.36 (1, 821) |  | 2.53 (1, 799) |  |
| p | 0.020 |  | 0.101 |  | < 0.001 |  | 0.112 |  |
| partial η2 | 0.007 |  | 0.004 |  | 0.021 |  | 0.003 |  |
| ω 2 | 0.006 |  | 0.002 |  | 0.019 |  | 0.002 |  |

**Panel Feelings of Boredom**

**Feelings of Boredom**
| Task | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 | Task 1 | Task 2 |
|---|---|---|---|---|---|---|---|---|
| Condition | Solo-Solo (1) |  | Collab-Solo (2) |  | Solo-Collab (3) |  | Collab-Collab (4) |  |
| Mean | 2.68 | 3.00 | 2.61 | 3.05 | 2.57 | 3.07 | 2.50 | 2.75 |
| SD | 1.25 | 1.45 | 1.28 | 1.47 | 1.19 | 1.38 | 1.23 | 1.44 |
| t (df) | -5.44 (427) |  | -5.85 (344) |  | -6.71 (394) |  | -4.88 (455) |  |
| p | < 0.001 |  | < 0.001 |  | < 0.001 |  | < 0.001 |  |
| 95% CI | [-0.43, -0.20] |  | [-0.59, -0.29] |  | [-0.65, -0.35] |  | [-0.35, -0.15] |  |
| Cohen’s d | -0.24 |  | -0.32 |  | -0.39 |  | -0.19 |  |
|  | F test (Cond 2 vs. 1) |  | F test (Cond 3 vs. 2) |  | F test (Cond 3 vs. 1) |  | F test (Cond 4 vs. 2) |  |
| F (df1, df2) | 1.72 (1, 771) |  | 0.36 (1, 738) |  | 3.92 (1, 821) |  | 4.85 (1, 799) |  |
| p | 0.190 |  | 0.551 |  | 0.048 |  | 0.028 |  |
| partial η2 | 0.002 |  | 0.000 |  | 0.005 |  | 0.006 |  |
| ω 2 | 0.001 |  | -0.001 |  | 0.004 |  | 0.005 |  |

*Notes:* DV = dependent variable, SD = standard deviation, CI = confidence interval, Cohen’s d is the standardized effect size, partial η2 and ω 2 indicate effect sizes in repeated measures ANOV As. Paired-samples t-tests were conducted to assess within-individual cross-task differences, while repeated measures ANOV As evaluated interaction effects. All significant results are bolded for emphasis.

### Table 13 (p. 23) — Summary of main findings across studies.

Cells found on the page: 3/3 (table_cells).

| Research Focus | Analysis | Study 1 Findings | Study 2 Findings | Study 3 Findings | Study 4 Findings |
|---|---|---|---|---|---|
| Performance Augmentation | Compare Task 1 performance between the Collab-Solo and Solo-Solo conditions | Collaboration with GenAI enhanced the quality of promotional posts compared to work by human participants alone. | Performance review reports co-created with GenAI were longer, more analytical and more prosocial compared to reports created by human participants alone. | Emails co-created with GenAI were longer, more affiliative and socially expressive compared to those drafted by human participants alone. | Collaboration with GenAI led to better performance in the text-generation task (longer, more analytical, and more positive in tone). |
| Spillover of Performance Augmentation | Compare Task 2 performance between the Collab-Solo and Solo-Solo conditions | GenAI had a performance spillover effect on the idea creativity, but not on the idea quantity in the subsequent alternative uses test task. | GenAI had NO performance spillover effects on the quantity, novelty, or usefulness of ideas in the subsequent product improvement task. | GenAI had NO performance spillover effects in the quantity, novelty, or usefulness of ideas in the subsequent product promotion task. | GenAI had NO performance spillover effects on the text length, analytical content, or positive tone in the subsequent solo task. |
| Psychological Deprivation | Compare changes of psychological experiences from Task 1 to Task 2 between the Collab-Solo and Solo-Solo conditions | Transitioning from working with GenAI to solo work increased sense of control, decreased intrinsic motivation, and increased boredom. | Transitioning from working with GenAI to solo work increased sense of control, decreased intrinsic motivation (n.s.), and increased boredom (marginally significant). | Transitioning from working with GenAI to solo work increased sense of control, decreased intrinsic motivation, and increased boredom. | Transitioning from working with GenAI to solo work increased sense of control, decreased intrinsic motivation, and increased boredom (n.s.). |

### Fig. 1 (p. 2) — Overview of Studies 1 to 3. This figure illustrates the experimental setup across Studies 1 to 3. For each study, participants in the Collab-Solo condition (top flow) worked with ChatGPT on Task 1, then proceeded to work alone on Task 2, whereas participants in the Solo-Solo condition (bottom flow) independently completed both Task 1 and Task 2. Measures taken after each task assessed participants’ sense of control, intrinsic motivation, and feelings of boredom. Each study adopted different tasks.



### Fig. 2 (p. 2) — Study 4 experiment design.



### Fig. 3 (p. 4) — Augmentation effect of collaboration with ChatGPT for Study 1, Task 1 performance. Independent raters assessed how engaging and informative the posts created by participants were. The overall quality score was computed as the means of these two ratings. In contrast to individuals who created Facebook posts on their own, those who collaborated with ChatGPT produced posts that were more engaging and of higher overall quality. Nevertheless, there was no significant difference between the two participant groups in terms of post informativeness. N = 352. *p < .05. Error bars indicate ± 1 SEM.



### Fig. 4 (p. 5) — Study 1, Task 2 performance across two conditions. Independent raters counted the number of ideas; and assessed the quality of these ideas on a five-point scale with endpoints 1 for “poor” and 5 for “excellent” in Task 2 (Alternative Uses Test; AUT). Participants who collaborated with GenAI in Task 1 generated ideas of higher quality in the subsequent human-solo work in Task 2, compared to participants who worked solo in both tasks. No significant difference was found between the two groups in terms of the number of ideas generated in Task 2. N = 352. **p < .01. Error bars indicate ± 1 SEM.



### Fig. 5 (p. 6) — Study 1, Deprivation effect of collaboration with ChatGPT on psychological experiences. Participants reported their sense of control, intrinsic motivation, and feelings of boredom on 7-point scales after Task 1 and Task 2, respectively. For participants who shifted from collaboration with ChatGPT to solo work, we observed a significant change in their sense of control (increased), intrinsic motivation (decreased), and feelings of boredom (increased). Such within-person changes were also significantly different from participants who consistently worked on two tasks alone. N = 352. *p < .05; **p < .01; ***p < .001. Error bars indicate ± 1 SEM.



### Fig. 6 (p. 8) — Augmentation effect of collaboration with ChatGPT for Study 2, Task 1 performance. We analyzed the quality of performance review reports across three dimensions—word count, analytical content, and prosocial orientation—using the LIWC tool. Results suggest collaborating with ChatGPT augments participants’ Task 1 performance. Participants collaborating with ChatGPT produced outputs of higher quality across all three dimensions: They had greater word counts, exhibited more analytical content, and demonstrated enhanced prosocial orientation compared to those working without ChatGPT’s assistance. N = 793. **p < .01; ***p < .001. Error bars indicate ± 1 SEM.



### Fig. 7 (p. 9) — Study 2, Task 2 performance across two conditions. Independent raters counted the number of ideas and assessed their novelty and usefulness on a five-point scale (1 = “poor” , 5 = “excellent”) in Task 2, where participants brainstormed ideas for improving a product. Analysis of data showed no significant differences between the two conditions in terms of idea quantity, novelty, or usefulness, suggesting that collaboration with ChatGPT did not significantly augment performance in the subsequent solo task. N = 793. *p < .05; **p < .01; ***p < .001. Error bars indicate ± 1 SEM.



### Fig. 8 (p. 10) — Study 2, Deprivation effect of collaboration with ChatGPT on psychological experiences. Participants transitioning from collaboration with ChatGPT to solo work reported a significant increase in their sense of control, while those who worked independently on both tasks reported a significant decrease. Additionally, participants in both conditions experienced a notable decrease in intrinsic motivation and an increase in feelings of boredom. However, the differences in these changes between the two conditions were non-significant for intrinsic motivation and only marginally significant for feelings of boredom. N = 793. †p < .10,*p < .05; **p < .01; ***p < .001. Error bars indicate ± 1 SEM.



### Fig. 9 (p. 12) — Augmentation effect of collaboration with ChatGPT for Study 3, Task 1 performance. We analyzed the quality of welcoming emails using LIWC across three dimensions: Word count, affiliation content, and social orientation. Results indicated that collaboration with ChatGPT enhanced Task 1 performance, with participants who used ChatGPT producing outputs that were not only longer but also demonstrated greater affiliation content and higher social orientation compared to those who worked independently. N = 793. *p < .05; **p < .01; ***p < .001. Error bars indicate ± 1 SEM.



### Fig. 10 (p. 13) — Study 3, Task 2 performance across two conditions. Independent raters counted the number of ideas; and evaluated their novelty and usefulness on a five-point scale (1 = “poor” , 5 = “excellent”) in Task 2, where participants brainstormed promotional strategies for a product. The analysis revealed no significant differences between the two conditions in terms of the quantity, novelty, or usefulness of the ideas, indicating that collaboration with ChatGPT did not significantly enhance performance in the subsequent human-solo task. N = 793. *p < .05; **p < .01; ***p < .001. Error bars indicate ± 1 SEM.



### Fig. 11 (p. 14) — Study 3, Deprivation effect of collaboration with ChatGPT on psychological experiences. Participants reported their sense of control, intrinsic motivation, and feelings of boredom on 7-point scales after Task 1 and Task 2, respectively. Those who transitioned from collaboration with ChatGPT to human-solo work showed a marginally significant increase in their sense of control. In contrast, participants who worked solo in both tasks experienced a significant decrease in their sense of control. Additionally, those shifting from collaboration to human-solo work reported significantly decreased intrinsic motivation and increased feelings of boredom, with these changes being significantly different from those who consistently worked solo on both tasks. N = 352. *p < .05; **p < .01; ***p < .001. Error bars indicate ± 1 SEM.



### Fig. 12 (p. 17) — Performance augmentation of ChatGPT of Study 4, Task 1. We analyzed Task 1 performance using LIWC across three dimensions: Word count, analytical content, and positive tone. Results indicated that collaboration with ChatGPT (i.e., the Collab-Solo and Collab-Collab conditions, N = 801) enhanced Task 1 performance significantly, with participants who used ChatGPT producing outputs that were longer, more analytical, and more positive in tone compared to those who worked solo in Task 2 (i.e., the Solo-Solo and Solo-Collab conditions, N = 823). *p < .05, ***p < .001. Error bars indicate ± 1 SEM.



### Fig. 13 (p. 19) — Study 4, Task 3 performance across Collab-Solo and Solo-Solo conditions. Task 2 performance was evaluated based on text length, analytical content, and positive tone of participants’ outputs, analyzed using the LIWC software. Results showed no significant differences between the two conditions in analytical content or positive tone, but a slight difference in text length, with the Solo-Solo condition producing longer texts. These findings suggest that prior collaboration with ChatGPT does not significantly enhance performance in subsequent solo tasks. N = 773. *p < .05. Error bars indicate ± 1 SEM.



### Fig. 14 (p. 21) — Study 4, Changes of psychological experiences from Task 1 to Task 2 across four conditions. Participants rated their sense of control, intrinsic motivation, and feelings of boredom on 7-point scales after completing each task. Those who transitioned from collaboration with ChatGPT to solo work (N = 345) reported an increased sense of control, decreased intrinsic motivation, and increased feelings of boredom. Participants who worked solo in both tasks (N = 428) experienced a decrease in sense of control and intrinsic motivation, and an increase in feelings of boredom, similar to those in the Solo-Collab condition (N = 395), who transitioned from solo work to collaboration with ChatGPT, and those in the Collab-Collab condition (N = 456), who collaborated with ChatGPT in both tasks. Comparisons between the Collab-Solo condition and the other three conditions are illustrated in the figure. *p < .05, **p < .01, ***p < .001. Error bars indicate ± 1 SEM.



### Numbers stated in the text

- p. 3 ✓ “In Study 1 ( N = 352), participants first completed Task 1, which involved drafting a promotional Facebook post with or without ChatGPT’s assistance (Collab-Solo vs. Solo-Solo, respectively).” — Study 1 sample size
- p. 3 ✓ “results revealed that posts from human-GenAI collaboration received higher scores on quality compared to those from participants working independently ( MCollab = 2.98, SDCollab = 0.79 vs. MSolo = 2.81, SDSolo = 0.72; t(350) = 2.15, p = .032, 95% CI = [0.01, 0.33], d = 0.23).” — Effect of GenAI collaboration on Facebook post overall quality
- p. 3 ✓ “Specifically, this effect works on producing engaging outputs ( MCollab = 2.89, SDCollab = 0.90 vs. MSolo = 2.68, SDSolo = 0.83; t(350) = 2.22, p = .027, 95% CI = [0.02, 0.39], d = 0.25), but not on producing informative posts (MCollab = 3.08, SDCollab = 0.79 vs. MSolo = 2.94, SDSolo = 0.75; t(350) = 1.72, p = .087, 95% CI = [-0.02, 0.30], d = 0.18).” — Effect of GenAI collaboration on producing engaging and informative posts
- p. 4 ✓ “Data analysis revealed no significant difference in the quantity of ideas generated between the groups, with both demonstrating comparable performance in terms of idea quantity ( MCollab−Solo = 7.46, SDCollab−Solo = 3.47 vs. MSolo−Solo = 7.39, SDSolo−Solo = 4.03; t(350) = 0.17, p = .865, 95% CI = [-0.72, 0.86], d = 0.02).” — Idea quantity generation in subsequent task
- p. 4 ✓ “Participants who collaborated with GenAI in the initial task produced ideas of notably higher creativity in the subsequent task compared to those who worked independently throughout ( MCollab−Solo = 3.34, SDCollab−Solo = 0.55 vs. MSolo−Solo = 3.17, SDSolo−Solo = 0.61; t(350) = 2.73, p = .007, 95% CI = [0.05, 0.29], d = 0.29).” — Idea creativity in subsequent task
- p. 7 ✓ “The analysis revealed a significant interaction effect between task and condition, F(1, 350) = 7.36, p = .007, partial η2 = 0.021, ω 2 = 0.018.” — Interaction effect on sense of control
- p. 7 ✓ “For participants transitioning from human-GenAI collaboration to solo work, there was a significant increase (small effect size) in their sense of control from Task 1 ( M = 5.57, SD = 1.10) to Task 2 ( M = 5.78, SD = 1.12), t(175) = -2.20, p = .029, 95% CI = [-0.38, -0.02], d = 0.19.” — Sense of control increase in transition to solo work
- p. 7 ✓ “On the other hand, participants who worked independently in both tasks showed a decrease in their sense of control from Task 1 (M = 5.67, SD = 1.03) to Task 2 (M = 5.52, SD = 1.28).” — Sense of control decrease for continuous independent work
- p. 7 ✓ “Nevertheless, this decline was not statistically significant, t(175) = 1.65, p = .101, 95% CI = [-0.03, 0.35], d = -0.13.” — Statistical significance of sense of control decrease
- p. 7 ✓ “The analysis revealed a significant interaction between task and condition, F(1, 350) = 8.41, p = .004, partial η2 = 0.023, ω 2 = 0.021.” — Interaction effect on intrinsic motivation
- p. 7 ✓ “The average score moves from 5.08 (SD = 1.25) in Task 1 to 4.39 (SD = 1.46) in Task 2, t(175) = 5.98, p < .001, 95% CI = [0.46, 0.91], d = − 0.51.” — Intrinsic motivation drop after removing GenAI
- p. 7 ✓ “Their scores dropped from 4.86 ( SD = 1.41) in Task 1 to 4.62 ( SD = 1.48) in Task 2, t(175) = 2.35, p = .020, 95% CI = [0.04, 0.44], d = -0.17.” — Intrinsic motivation drop for consistent solo workers
- p. 7 ✓ “A significant interaction between task (Task 1 vs. Task 2) and condition was observed, F(1, 350) = 4.98, p = .026, partial η2 = 0.014, ω 2 = 0.011.” — Interaction effect on feelings of boredom
- p. 7 ✓ “Their scores went from 3.43 ( SD = 0.98) in Task 1 to 3.91 ( SD = 0.97) in Task 2, t(175) = -5.20, p < .001, 95% CI = [-0.66, -0.30], d = 0.49.” — Boredom increase after transitioning to solo work
- p. 7 ✓ “Their scores shifted from 3.42 ( SD = 0.95) in Task 1 to 3.64 ( SD = 1.08) in Task 2, t(175) = -2.80, p = .006, 95% CI = [-0.36, -0.06], d = 0.22.” — Boredom increase for consistent solo workers
- p. 7 ✓ “In Study 2 (N = 793), participants were first asked to draft a performance review report with or without ChatGPT’s assistance” — Study 2 sample size
- p. 7 ✓ “The analysis revealed that reports written in collaboration with ChatGPT were significantly longer, with a mean word count of 289.76 (SD = 154.26) compared to solo reports at 108.51 ( SD = 74.69; t(582.78) = 21.15, p < .001, 95% CI = [164.42, 198.09], d = 1.50).” — Effect of GenAI collaboration on word count in Study 2
- p. 7 ✓ “Analytical content was also higher in collaborative reports ( M = 68.05, SD = 16.10) versus solo (M = 63.11, SD = 23.48; t(688.52) = 3.44, p = .001, 95% CI = [2.12, 7.75], d = 0.25).” — Effect of GenAI collaboration on analytical content in Study 2
- p. 7 ✓ “Prosocial scores were greater in the collaborative condition ( M = 3.85, SD = 1.76) than in solo work ( M = 3.05, SD = 1.75; t(791) = 6.45, p < .001, 95% CI = [0.56, 1.05], d = 0.46).” — Effect of GenAI collaboration on prosocial scores in Study 2
- p. 9 ✓ “Results revealed a significant interaction effect between task and condition, F(1, 791) = 48.46, p < .001, partial η2 = 0.058, ω 2 = 0.057.” — Interaction effect on sense of control in Study 2
- p. 9 ✓ “For participants transitioning from human-GenAI collaboration to solo work, there was a significant increase in their sense of control from Task 1 (M = 5.55, SD = 1.16) to Task 2 (M = 5.72, SD = 1.13), t(401) = -2.34, p = .020, 95% CI = [-0.31, -0.03], d = 0.15.” — Sense of control increase in transition to solo work in Study 2
- p. 9 ✓ “On the other hand, participants who worked alone in both tasks showed a significant decrease in their sense of control from Task 1 (M = 5.90, SD = 0.98) to Task 2 (M = 5.36, SD = 1.35), t(390) = 7.53, p < .001, 95% CI = [0.40, 0.68], d = -0.46.” — Sense of control decrease for continuous independent work in Study 2
- p. 9 ✓ “Results indicated that the interaction between task and condition was not significant ( F(1, 791) = 1.47, p = .225, partial η2 = 0.002, ω 2 = 0.001).” — Interaction effect on intrinsic motivation in Study 2
- p. 11 ✓ “Participants who transitioned from human-GenAI collaboration in Task 1 to solo work in Task 2 exhibited a marked reduction in intrinsic motivation from Task 1 (M = 4.85, SD = 1.36) to Task 2 (M = 4.38, SD = 1.56), t(401) = 5.75, p < .001, 95% CI = [0.31, 0.63], d = -0.32.” — Intrinsic motivation drop after removing GenAI in Study 2
- p. 11 ✓ “Similarly, there was also a significant decline in intrinsic motivation for those who engaged in both tasks alone, dropping from 4.67 (SD = 1.42) in Task 1 to 4.34 (SD = 1.53) in Task 2, t(390) = 4.06, p < .001, 95% CI = [0.17, 0.49], d = -0.22.” — Intrinsic motivation drop for consistent solo workers in Study 2
- p. 11 ✓ “A marginally significant interaction between task (Task 1 vs. Task 2) and condition was observed, F(1, 791) = 3.52, p = .061, partial η2 = 0.004, ω 2 = 0.003.” — Interaction effect on feelings of boredom in Study 2
- p. 11 ✓ “Their scores went from 2.72 (SD = 1.26) in Task 1 to 3.36 (SD = 1.57) in Task 2, t(401) = -7.96, p < .001, 95% CI = [-0.80, -0.48], d = 0.45.” — Boredom increase after transitioning to solo work in Study 2
- p. 11 ✓ “Their scores increased from 2.75 (SD = 1.30) in Task 1 to 3.18 (SD = 1.46) in Task 2, t(390) = -5.65, p < .001, 95% CI = [-0.58, -0.28], d = 0.31.” — Boredom increase for consistent solo workers in Study 2
- p. 11 ✓ “In Study 3 ( N = 793), participants were instructed to take the role of a team manager and write an email introducing a new colleague to the whole team with or without the assistance from ChatGPT” — Study 3 sample size
- p. 11 ✓ “The analysis showed that emails written with the aid of ChatGPT were significantly longer, with a mean word count of 201.66 (SD = 82.30) compared to independently drafted emails at 111.22 ( SD = 59.58; t(736.70) = 17.78, p < .001, 95% CI = [80.45, 100.42], d = 1.26).” — Effect of GenAI collaboration on word count in Study 3
- p. 11 ✓ “Emails drafted collaboratively with ChatGPT also scored higher in affiliation content ( MCollab = 11.83, SDCollab = 4.07) compared to those drafted independently (M Solo = 9.89, SDSolo = 3.77; t(791) = 6.96, p < .001, 95% CI = [1.39, 2.49], d = 0.49).” — Effect of GenAI collaboration on affiliation content in Study 3
- p. 11 ✓ “Finally, emails written collaboratively were more socially expressive ( MCollab = 22.54, SDSolo = 4.82 vs. MSolo = 21.42, SDSolo = 4.82; t(791) = 3.27, p = .001, 95% CI = [0.45, 1.79], d = 0.23).” — Effect of GenAI collaboration on social expressiveness in Study 3
- p. 13 ✓ “Results revealed a significant interaction effect between task and condition, F(1, 791) = 39.09, p < .001, partial η2 = 0.047, ω 2 = 0.046.” — Interaction effect on sense of control in Study 3
- p. 13 ✓ “For participants transitioning from human-GenAI collaboration to solo work, there was a marginally significant increase in their sense of control from Task 1 (M = 5.76, SD = 1.01) to Task 2 (M = 5.88, SD = 1.06), t(404) = -1.82, p = .070, 95% CI = [-0.24, 0.01], d = 0.12.” — Sense of control increase in transition to solo work in Study 3
- p. 13 ✓ “On the other hand, participants who worked alone in both tasks showed a significant decrease in their sense of control from Task 1 (M = 5.96, SD = 1.02) to Task 2 (M = 5.51, SD = 1.20), t(387) = 7.01, p < .001, 95% CI = [0.33, 0.58], d = -0.40.” — Sense of control decrease for continuous independent work in Study 3
- p. 13 ✓ “The analysis revealed a significant interaction between task and condition, F(1, 791) = 5.05, p = .025, partial η2 = 0.006, ω 2 = 0.005.” — Interaction effect on intrinsic motivation in Study 3
- p. 13 ✓ “Participants transitioning from human-GenAI collaboration in Task 1 to human-solo work in Task 2 experienced a significant drop in intrinsic motivation, from an average score of 5.10 ( SD = 1.29) in Task 1 to 4.48 ( SD = 1.52) in Task 2, t(404) = 7.65, p < .001, 95% CI = [0.47, 0.79], d = -0.44.” — Intrinsic motivation drop after removing GenAI in Study 3
- p. 13 ✓ “Participants working independently on both tasks also showed a decrease in motivation, with scores falling from 4.95 ( SD = 1.24) in Task 1 to 4.58 (SD = 1.56) in Task 2, t(387) = 4.84, p < .001, 95% CI = [0.22, 0.53], d = -0.26.” — Intrinsic motivation drop for consistent solo workers in Study 3
- p. 15 ✓ “A significant interaction between task (Task 1 vs. Task 2) and condition was observed, F(1, 791) = 4.08, p = .044, partial η2 = 0.005, ω 2 = 0.004.” — Interaction effect on feelings of boredom in Study 3
- p. 15 ✓ “Participants who transitioned from collaboration in Task 1 to human-solo work in Task 2 experienced an increase in boredom, with scores rising from 2.52 (SD = 1.20) in Task 1 to 3.21 (SD = 1.49) in Task 2, t(404) = -8.50, p < .001, 95% CI = [-0.85, -0.53], d = 0.51.” — Boredom increase after transitioning to solo work in Study 3
- p. 15 ✓ “Participants who worked solo on both tasks also reported increased boredom, with scores increasing from 2.63 (SD = 1.17) in Task 1 to 3.10 (SD = 1.52) in Task 2, t(387) = -6.48, p < .001, 95% CI = [-0.61, -0.33], d = 0.35.” — Boredom increase for consistent solo workers in Study 3
- p. 15 ✓ “To address this gap, we conducted Study 4 (N = 1,624) using a 2 × 2 mixed factorial design.” — Study 4 sample size
- p. 15 ✓ “The study included one between-subjects factor (Collaboration with ChatGPT vs. Solo) and one within-subjects factor (Task 1 vs. Task 2), resulting in four experimental conditions: Collab-Collab ( N = 456), Collab-Solo (N = 345), Solo-Solo (N = 428), and Solo-Collab ( N = 395).” — Experimental condition sample sizes in Study 4
- p. 15 ✓ “Results suggested that participants who worked with GenAI in Task 1 produced outputs that were longer (M = 157.30, SD = 67.34), more analytical ( M = 77.07, SD = 15.85), and more positive ( M = 8.02, SD = 3.02), whereas participants who worked solo in Task 1 generated outputs that were shorter (M = 92.58, SD = 49.00), less analytical (M = 69.86, SD = 21.77), and less positive ( M = 7.40, SD = 3.87).” — Task performance metrics in Study 4
- p. 15 ✓ “These differences were significant for word count (t(1458.77) = 22.10, p < .001, 95% CI = [58.97, 70.46], d = 1.10), analytical content (t(1503.29) = 7.64, p < .001, 95% CI = [5.36, 9.06], d = 0.38), and positive tone ( t(1580.71) = 3.53, p < .001, 95% CI = [0.28, 0.97], d = 0.17).” — Statistical significance of task performance metrics in Study 4
- p. 15 ✓ “The analysis revealed a significant difference in Task 2 performance in terms of text length, with participants in the Solo-Solo condition producing slightly longer texts ( MSolo−Solo = 88.47, SDSolo−Solo = 50.02) than those transitioning from collaboration ( MCollab−Solo = 81.77, SDCollab−Solo = 42.55; t(771) = -1.98, p = .048, 95% CI = [-13.35, -0.05], d = 0.14).” — Subsequent text length performance in Study 4
- p. 15 ✓ “In addition, no significant differences were observed for analytical content (MCollab−Solo = 74.32, SDCollab−Solo = 21.27 vs. MSolo−Solo = 72.21, SDSolo−Solo = 21.68; t(771) = 1.35, p = .177, 95% CI = [-0.95, 5.16], d = 0.10), or positive tone (MCollab−solo = 7.10, SDCollab−solo = 3.73; MSolo−solo = 7.53, SDSolo−solo = 4.18; t(762.94) = -1.53, p = .128, 95% CI = [-1.00, 0.12], d = 0.11).” — Subsequent analytical and positive tone performance in Study 4
- p. 17 ✓ “For the Solo-Solo condition, participants reported a significant decrease in their sense of control, from Task 1 ( M = 5.99, SD = 1.00) to Task 2 (M = 5.84, SD = 1.05), t(427) = 3.69, p < .001, 95% CI = [0.07, 0.24], d = 0.15.” — Sense of control decrease for Solo-Solo condition in Study 4
- p. 17 ✓ “For the Collab-Solo condition, participants reported a significant increase in their sense of control from Task 1 ( M = 5.70, SD = 1.15) to Task 2 ( M = 6.12, SD = 1.00), t(344) = -6.22, p < .001, 95% CI = [-0.55, -0.29], d = -0.39.” — Sense of control increase for Collab-Solo condition in Study 4
- p. 17 ✓ “For the Solo-Collab condition, participants experienced a significant decrease in the sense of control from Task 1 (M = 6.01, SD = 0.95) to Task 2 (M = 5.00, SD = 1.41), t(394) = 13.23, p < .001, 95% CI = [0.86, 1.17], d = 0.84.” — Sense of control decrease for Solo-Collab condition in Study 4
- p. 17 ✓ “For the Collab-Collab condition, participants experienced a similar level of sense of control from Task 1 (M = 5.74, SD = 1.11) to Task 2 (M = 5.69, SD = 1.12), t(455) = 0.181, p = .181, 95% CI = [-0.03, 0.13], d = 0.04.” — Stable sense of control for Collab-Collab condition in Study 4
- p. 17 ✓ “A significant interaction effect between task and condition was observed when comparing the Solo-Solo and Collab-Solo conditions, F(1, 771) = 56.36, p < .001, partial η2 = 0.068, ω 2 = 0.067.” — Interaction effect comparing Solo-Solo and Collab-Solo on control in Study 4
- p. 17 ✓ “Specifically, participants who initially collaborated with GenAI experienced a significant increase in their sense of control when transitioning to solo work (Δ = 0.42, p < .001), whereas those who worked solo throughout reported a gradual decline ( Δ = -0.15, p < .001).” — Change in sense of control differences in Study 4
- p. 17 ✓ “When comparing the Solo-Collab and Solo-Solo conditions, another significant interaction effect was observed, F(1, 738) = 101.02, p < .001, partial η2 = 0.110, ω 2 = 0.108.” — Interaction effect comparing Solo-Collab and Solo-Solo on control in Study 4
- p. 17 ✓ “Participants who initially worked solo and later collaborated with GenAI reported a sharp decline in their sense of control ( Δ = -1.01, p < .001), whereas those who worked solo throughout experienced a more modest decrease (Δ = -0.15, p < .001).” — Control decline differences between Solo-Collab and Solo-Solo
- p. 17 ✓ “When comparing the Collab-Solo and Solo-Collab conditions, a significant interaction effect was found, F(1, 738) = 191.91, p < .001, partial η2 = 0.206, ω 2 = 0.205.” — Interaction effect comparing Collab-Solo and Solo-Collab on control
- p. 17 ✓ “In contrast, those who started solo and then collaborated with GenAI exhibited a sharp decline in their sense of control ( Δ = -1.01, p < .001).” — Control drop when starting solo and collaborating later
- p. 19 ✓ “When comparing the Collab-Solo and Collab-Collab conditions, another significant interaction effect was observed, F(1, 799) = 40.02, p < .001, partial η2 = 0.048, ω 2 = 0.046.” — Interaction effect comparing Collab-Solo and Collab-Collab on control
- p. 19 ✓ “Participants who initially collaborated with GenAI and subsequently worked solo reported a significant increase in their sense of control, whereas those who collaborated with GenAI consistently across both tasks reported a relatively stable sense of control, with only a slight decrease (Δ = -0.05, p = .181).” — Control change differences between Collab-Solo and Collab-Collab
- p. 19 ✓ “Specifically, for the Solo-Solo condition, intrinsic motivation declined from Task 1 (M = 4.99, SD = 1.34) to Task 2 (M = 4.79, SD = 1.46), t(427) = 3.39, p = .001, 95% CI = [0.08, 0.31], d = 0.14.” — Intrinsic motivation decline for Solo-Solo condition in Study 4
- p. 19 ✓ “For the Collab-Solo condition, participants reported a steeper decline in intrinsic motivation from Task 1 ( M = 5.06, SD = 1.34) to Task 2 (M = 4.65, SD = 1.52), t(344) = 5.47, p < .001, 95% CI = [0.27, 0.56], d = 0.29.” — Intrinsic motivation decline for Collab-Solo condition in Study 4
- p. 19 ✓ “For the Solo-Collab condition, a similar decline was observed, with intrinsic motivation decreasing from Task 1 ( M = 5.09, SD = 1.32) to Task 2 (M = 4.49, SD = 1.52), t(394) = 7.72, p < .001, 95% CI = [0.44, 0.74], d = 0.42.” — Intrinsic motivation decline for Solo-Collab condition in Study 4
- p. 19 ✓ “For the Collab-Collab condition, intrinsic motivation also decreased from Task 1 (M = 5.16, SD = 1.31) to Task 2 (M = 4.88, SD = 1.44), t(455) = 6.00, p < .001, 95% CI = [0.19, 0.37], d = 0.20.” — Intrinsic motivation decline for Collab-Collab condition in Study 4
- p. 19 ✓ “A significant interaction effect between task and condition was observed when comparing the Solo-Solo and Collab-Solo conditions, F(1, 771) = 5.45, p = .020, partial η2 = 0.007, ω 2 = 0.006.” — Interaction effect comparing Solo-Solo and Collab-Solo on motivation
- p. 19 ✓ “Participants in the Collab-Solo condition experienced a greater decline ( Δ = -0.41, p < .001) in intrinsic motivation compared to those in the Solo-Solo condition ( Δ = -0.20, p = .001).” — Motivation decline differences between Collab-Solo and Solo-Solo
- p. 19 ✓ “When comparing the Solo-Collab and Solo-Solo conditions, a significant interaction effect was observed, F(1, 821) = 17.36, p < .001, partial η2 = 0.021, ω 2 = 0.019.” — Interaction effect comparing Solo-Collab and Solo-Solo on motivation
- p. 19 ✓ “Participants who initially worked solo and then transitioned to GenAI collaboration experienced a significantly larger decline in intrinsic motivation (Δ = -0.60, p < .001) compared to those who worked solo throughout ( Δ = -0.20, p = .001).” — Motivation decline differences between Solo-Collab and Solo-Solo
- p. 19 ✓ “While intrinsic motivation declined in both conditions, the decrease was larger in the Solo-Collab condition (Δ = -0.60, p < .001) compared to the Collab-Solo condition (Δ = -0.41, p < .001).” — Motivation decline differences between Solo-Collab and Collab-Solo
- p. 19 ✓ “However, this difference did not reach statistical significance, F(1, 738) = 2.70, p = .101, partial η2 = 0.004, ω 2 = 0.002.” — Statistical significance of motivation decline differences
- p. 20 ✓ “Similarly, for the comparison between the Collab-Solo and Collab-Collab conditions, no significant interaction effect was observed, F(1, 799) = 2.53, p = .112, partial η2 = 0.003, ω 2 = 0.002.” — Interaction effect comparing Collab-Solo and Collab-Collab on motivation
- p. 21 ✓ “Specifically, for the Solo-Solo condition, feelings of boredom significantly increased from Task 1 (M = 2.68, SD = 1.25) to Task 2 (M = 3.00, SD = 1.45), t(427) = -5.44, p < .001, 95% CI = [-0.43, -0.20], d = -0.24.” — Boredom increase for Solo-Solo condition in Study 4
- p. 22 ✓ “For the Collab-Solo condition, participants reported a significant increase in feelings of boredom from Task 1 (M = 2.61, SD = 1.28) to Task 2 (M = 3.05, SD = 1.47), t(344) = -5.85, p < .001, 95% CI = [-0.59, -0.29], d = -0.32.” — Boredom increase for Collab-Solo condition in Study 4
- p. 22 ✓ “For the Solo-Collab condition, a significant increase in boredom was also observed, from Task 1 ( M = 2.57, SD = 1.19) to Task 2 ( M = 3.07, SD = 1.38), t(394) = -6.71, p < .001, 95% CI = [-0.65, -0.35], d = -0.39.” — Boredom increase for Solo-Collab condition in Study 4
- p. 22 ✓ “For the Collab-Collab condition, participants also reported an increase in feelings of boredom from Task 1 ( M = 2.50, SD = 1.23) to Task 2 (M = 2.75, SD = 1.44), t(455) = -4.88, p < .001, 95% CI = [-0.35, -0.15], d = -0.19.” — Boredom increase for Collab-Collab condition in Study 4
- p. 22 ✓ “When comparing the Solo-Solo and Collab-Solo conditions, the analysis did not show a significant interaction effect between task and condition, F(1, 771) = 1.72, p = .190, partial η2 = 0.002, ω 2 = 0.001.” — Interaction effect comparing Solo-Solo and Collab-Solo on boredom
- p. 22 ✓ “This suggests that transitioning from GenAI-assisted collaboration to solo work did not lead to a significantly different change in boredom compared to working solo across both tasks (Δ = 0.44, p < .001 vs. Δ = 0.32, p < .001, respectively).” — Boredom change differences between conditions
- p. 22 ✓ “When comparing the Solo-Collab and Solo-Solo conditions, a significant interaction effect was observed, F(1, 821) = 3.92, p = .048, partial η2 = 0.005, ω 2 = 0.004.” — Interaction effect comparing Solo-Collab and Solo-Solo on boredom
- p. 22 ✓ “Participants who initially worked solo and later collaborated with GenAI experienced a slightly greater increase in boredom ( Δ = 0.50, p < .001) compared to those who worked solo throughout ( Δ = 0.32, p < .001).” — Boredom increase differences between Solo-Collab and Solo-Solo
- p. 22 ✓ “Next, when comparing the Collab-Solo condition with the Solo-Collab condition, no significant interaction effect was observed, F(1, 738) = 0.36, p = .551, partial η2 = 0.000, ω 2 = -0.001).” — Interaction effect comparing Collab-Solo and Solo-Collab on boredom
- p. 22 ✓ “Finally, the comparison between the Collab-Solo condition and the Collab-Collab condition revealed a significant interaction effect, F(1, 799) = 4.85, p = .028, partial η2 = 0.006, ω 2 = 0.005.” — Interaction effect comparing Collab-Solo and Collab-Collab on boredom
- p. 24 ✓ “The analysis (with 1 - β = 0.80, α = 0.05) suggested a sample of 352 participants to detect a small to medium effect of d = 0.30.” — Power analysis suggested sample size
- p. 24 ✓ “We collected responses from 352 participants, with none being excluded from the study.” — Collected sample size
- p. 24 ✓ “Of participants, 50.0% identified as women.” — Gender distribution of sample
- p. 24 ✓ “Approximately 45.5% of respondents held an associate degree or higher.” — Education level of respondents
- p. 24 ✓ “The participants’ average age was 41.02 years ( SD = 14.27), and 73.6% were employed.” — Age and employment status of participants
- p. 24 ✓ “Upon successful survey completion, participants were compensated with 2.25 British pounds.” — Participant compensation amount
- p. 24 ✓ “Participants were randomly assigned to one of two conditions: human-ChatGPT collaboration ( N = 176) or human working-alone ( N = 176).” — Group allocation size
- p. 24 ✓ “A chi-square test of independence revealed a significant relationship between condition and reported collaboration method (χ2 (1) = 218.43, p < .001).” — Manipulation check chi-square test result
- p. 24 ✓ “81.3% of participants in the human-Al collaboration condition reported collaborating with AI compared to only 18.8% in the human-working-alone condition.” — Reported collaboration method compliance
- p. 24 ✓ “Only 3.4% of participants in the human-working-alone condition reported collaborating with AI compared to 96.6% in the human-working-alone condition.” — Reported solo work compliance
- p. 24 ✓ “The reliability of the measure suggested good consistency, with Cronbach’s α values of 0.88 in Task 1 and 0.89 in Task 2.” — Reliability of the sense of control measure
- p. 25 ✓ “The measure demonstrated excellent consistency, with Cronbach’s α values of 0.96 in Task 1 and 0.95 in Task 2.” — Reliability of the intrinsic motivation measure
- p. 25 ✓ “The Cronbach’s α is 0.41 for Task 1 and 0.51 for Task 2, indicating low internal consistency.” — Reliability of the boredom measure
- p. 25 ✓ “The ICC was 0.87 for ratings of “engaging” and 0.86 for ratings of “informative” , indicating good interrater reliability.” — Interrater reliability for engaging and informative ratings
- p. 25 ✓ “The intraclass correlation coefficient (ICC) using a two-way random effects model and a consistency definition was 0.67, suggesting moderately good interrater reliability48,49.” — Interrater reliability for idea creativity ratings
- p. 25 ✓ “To detect this effect with an α error probability of 0.05 and a power (1- β error probability) of 0.80, the estimated sample size required for our replication study is 788.” — Estimated required sample size for Study 2
- p. 25 ✓ “We collected responses from 793 participants, with none being excluded from the study.” — Collected sample size for Study 2
- p. 25 ✓ “Of participants, 49.9% identified as women ( N = 396).” — Gender distribution of Study 2 sample
- p. 25 ✓ “Approximately 74.15% of respondents held an associate degree or higher ( N = 588).” — Education level in Study 2 sample
- p. 25 ✓ “The participants’ average age was 36.18 years (SD = 10.22).” — Average age of Study 2 participants
- p. 25 ✓ “Upon successful survey completion, participants were compensated with 2.25 British pounds.” — Compensation for Study 2 participants
- p. 26 ✓ “Participants were randomly assigned to one of two conditions: human-ChatGPT collaboration (N = 402) or human working-alone (N = 391).” — Group allocation size for Study 2
- p. 26 ✓ “The chi-square test of independence revealed a significant relationship between condition and reported collaboration method (χ2 (1) = 567.74, p < .001).” — Manipulation check chi-square test in Study 2
- p. 26 ✓ “In the human-AI collaboration condition, 92.3% of participants reported collaborating with AI, compared to only 7.7% in the human-working-alone condition.” — Reported collaboration method compliance in Study 2
- p. 26 ✓ “Their ratings met standard cutoffs for interrater reliability (novelty: ICC(1, 5) = 0.82; usefulness: ICC(1, 5) = 0.80), so we averaged to form a unified measure of each response’s novelty and usefulness.” — Interrater reliability for novelty and usefulness ratings
- p. 27 ✓ “We collected responses from 793 participants, with none being excluded from the study.” — Collected sample size for Study 3
- p. 27 ✓ “Of participants, 49.3% identified as women ( N = 391).” — Gender distribution of Study 3 sample
- p. 27 ✓ “Approximately 73.3% of respondents held an associate degree or higher ( N = 581).” — Education level in Study 3 sample
- p. 27 ✓ “The participants’ average age was 38.01 years (SD = 10.11).” — Average age of Study 3 participants
- p. 27 ✓ “Upon successful survey completion, participants were compensated with 2.25 British pounds.” — Compensation for Study 3 participants
- p. 27 ✓ “Building upon the same technique employed in Study 1 and Study 2, participants in the human-ChatGPT condition (N = 405) were guided to collaborate with ChatGPT to compose the email.” — Group allocation size for GenAI condition in Study 3
- p. 27 ✓ “In contrast, participants in the human-working-solo condition ( N = 388) completed this task independently.” — Group allocation size for solo condition in Study 3
- p. 27 ✓ “The chi-square test of independence revealed a significant relationship between condition and reported collaboration method (χ2 (1) = 644.75, p < .001).” — Manipulation check chi-square test in Study 3
- p. 27 ✓ “In the human-AI collaboration condition, 94.6% of participants reported collaborating with AI, compared to only 5.4% in the human-working-alone condition.” — Reported collaboration compliance in Study 3
- p. 27 ✓ “Similarly, in the human-working-alone condition, 95.6% reported no collaboration with AI, with only 4.4% indicating any AI involvement.” — Reported solo work compliance in Study 3
- p. 27 ✓ “The ratings met standard cutoffs for interrater reliability (novelty: ICC(1, 5) = 0.80; usefulness: ICC(1, 5) = 0.69), so we averaged to form a unified measure of each response’s novelty and usefulness.” — Interrater reliability for novelty and usefulness ratings in Study 3
- p. 28 ✓ “Using this effect size, a desired statistical power of 80%, and a significance level of α = 0.05, we calculated a required sample size of 393 participants per group, resulting in a total sample size of 1,572 participants.” — Estimated required sample size for Study 4
- p. 28 ✓ “Data collection was initially halted at 1,572 submissions, which corresponded to the predetermined sample size based on our priori power analysis.” — Initial data collection limit
- p. 28 ✓ “Upon reviewing the data, we identified and excluded 415 submissions (approximately 26%) that failed the integrity check, as these participants reported using artificial intelligence when they were instructed to work independently.” — Submissions excluded in integrity check
- p. 28 ✓ “To bolster our statistical power, we decided to extend data collection to reach beyond the initial sample size, ultimately collecting an additional 600 submissions, of which 133 failed the integrity check (22%).” — Additional submissions collected
- p. 28 ✓ “Consequently, the total number of submissions reached 2,172.” — Total raw submissions collected
- p. 28 ✓ “After rigorously applying the exclusion criteria to remove those who did not adhere to the study’s instructions (548, approximately 25%), we were left with a final sample size of 1,624 participants.” — Final clean sample size for Study 4
- p. 28 ✓ “A chi-square test of independence revealed a significant relationship between condition and reported collaboration method (χ²(1) = 687.97, p < .001).” — Manipulation check chi-square test in Study 4
- p. 28 ✓ “In the Solo-Solo condition, 99.8% of participants reported no collaboration with AI, with only 0.2% indicating AI involvement.” — Reported solo work compliance in Study 4
- p. 28 ✓ “Conversely, in the Collab-Solo condition, 93.9% of participants reported collaborating with GenAI, while 6.1% indicated working independently.” — Reported collaboration compliance in Study 4

## c. The estimates mapped to the estimands

### E1 — In Study 1 Task 1: Promotional Facebook post, Collab-Solo versus Solo-Solo on Overall Quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 1, col Overall Quality, row Mean | Mean difference |  | 2.81 | 0.72 |  | 2.98 | 0.79 |  |  |  | mean_difference | points |  | [0.01, 0.33] | 0.032 | 0.032 | t = 2.15 |  | p. 4 ✓ “Mean \| 2.98 \| 2.81” | p. 3 ✓ “results revealed that posts from human-GenAI collaboration received higher scores on quality compared to those from participants working independently ( MCollab = 2.98, SDCollab = 0.79 vs. MSolo = 2.81, SDSolo = 0.72; t(350) = 2.15, p = .032, 95% CI = [0.01, 0.33], d = 0.23).” |
| E1_d | supporting | Table 1, col Overall Quality, row Cohen’s d | Cohen's d |  | 2.81 | 0.72 |  | 2.98 | 0.79 |  | 0.23 | 0.23 | standardized_difference | SDs |  |  |  |  |  |  | p. 4 ✓ “0.23” | p. 3 ✓ “results revealed that posts from human-GenAI collaboration received higher scores on quality compared to those from participants working independently ( MCollab = 2.98, SDCollab = 0.79 vs. MSolo = 2.81, SDSolo = 0.72; t(350) = 2.15, p = .032, 95% CI = [0.01, 0.33], d = 0.23).” |

*Why E1_main is the main estimate:* Raw difference in means is the primary effect metric reported in text and tables

### E2 — In Study 1 Task 1: Promotional Facebook post, Collab-Solo versus Solo-Solo on Engaging rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 1, col Engaging, row Mean | Mean difference |  | 2.68 | 0.83 |  | 2.89 | 0.9 |  |  |  | mean_difference | points |  | [0.02, 0.39] | 0.027 | 0.027 | t = 2.22 |  | p. 4 ✓ “Mean \| 2.89 \| 2.68” | p. 3 ✓ “Specifically, this effect works on producing engaging outputs ( MCollab = 2.89, SDCollab = 0.90 vs. MSolo = 2.68, SDSolo = 0.83; t(350) = 2.22, p = .027, 95% CI = [0.02, 0.39], d = 0.25)” |
| E2_d | supporting | Table 1, col Engaging, row Cohen’s d | Cohen's d |  | 2.68 | 0.83 |  | 2.89 | 0.9 |  | 0.25 | 0.25 | standardized_difference | SDs |  |  |  |  |  |  | p. 4 ✓ “0.25” | p. 3 ✓ “Specifically, this effect works on producing engaging outputs ( MCollab = 2.89, SDCollab = 0.90 vs. MSolo = 2.68, SDSolo = 0.83; t(350) = 2.22, p = .027, 95% CI = [0.02, 0.39], d = 0.25)” |

*Why E2_main is the main estimate:* Raw difference in means is the primary effect metric reported in text and tables

### E3 — In Study 1 Task 1: Promotional Facebook post, Collab-Solo versus Solo-Solo on Informative rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 1, col Informative, row Mean | Mean difference |  | 2.94 | 0.75 |  | 3.08 | 0.79 |  |  |  | mean_difference | points |  | [-0.02, 0.3] | 0.087 | 0.087 | t = 1.72 |  | p. 4 ✓ “Mean \| 3.08 \| 2.94” | p. 3 ✓ “but not on producing informative posts (MCollab = 3.08, SDCollab = 0.79 vs. MSolo = 2.94, SDSolo = 0.75; t(350) = 1.72, p = .087, 95% CI = [-0.02, 0.30], d = 0.18).” |
| E3_d | supporting | Table 1, col Informative, row Cohen’s d | Cohen's d |  | 2.94 | 0.75 |  | 3.08 | 0.79 |  | 0.18 | 0.18 | standardized_difference | SDs |  |  |  |  |  |  | p. 4 ✓ “0.18” | p. 3 ✓ “but not on producing informative posts (MCollab = 3.08, SDCollab = 0.79 vs. MSolo = 2.94, SDSolo = 0.75; t(350) = 1.72, p = .087, 95% CI = [-0.02, 0.30], d = 0.18).” |

*Why E3_main is the main estimate:* Raw difference in means is the primary effect metric reported in text and tables

### E4 — In Study 1 Task 1: Promotional Facebook post, Collab-Solo versus Solo-Solo on Sense of control (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 3, col Sense of Control, row partial η2 | Repeated measures ANOVA interaction |  |  |  |  |  |  |  | 0.021 | 0.021 | other | partial η2 |  |  | 0.007 | 0.007 | F = 7.36 |  | p. 5 ✓ “0.021” | p. 7 ✓ “The analysis revealed a significant interaction effect between task and condition, F(1, 350) = 7.36, p = .007, partial η2 = 0.021, ω 2 = 0.018.” |

*Why E4_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E5 — In Study 1 Task 1: Promotional Facebook post, Collab-Solo versus Solo-Solo on Intrinsic motivation (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 3, col Intrinsic Motivation, row partial η2 | Repeated measures ANOVA interaction |  |  |  |  |  |  |  | 0.023 | 0.023 | other | partial η2 |  |  | 0.004 | 0.004 | F = 8.41 |  | p. 5 ✓ “0.023” | p. 7 ✓ “The analysis revealed a significant interaction between task and condition, F(1, 350) = 8.41, p = .004, partial η2 = 0.023, ω 2 = 0.021.” |

*Why E5_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E6 — In Study 1 Task 1: Promotional Facebook post, Collab-Solo versus Solo-Solo on Feelings of boredom (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 3, col Feelings of Boredom, row partial η2 | Repeated measures ANOVA interaction |  |  |  |  |  |  |  | 0.014 | 0.014 | other | partial η2 |  |  | 0.026 | 0.026 | F = 4.98 |  | p. 5 ✓ “0.014” | p. 7 ✓ “A significant interaction between task (Task 1 vs. Task 2) and condition was observed, F(1, 350) = 4.98, p = .026, partial η2 = 0.014, ω 2 = 0.011.” |

*Why E6_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E7 — In Study 2 Task 1: Performance review report, Collab-Solo versus Solo-Solo on Word Count.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 4, col Word Count, row Mean | Mean difference |  | 108.51 | 74.69 |  | 289.76 | 154.26 |  |  |  | mean_difference | words |  | [164.42, 198.09] | 0.001 | < 0.001 | t = 21.15 |  | p. 8 ✓ “Mean \| 289.76 \| 108.51” | p. 7 ✓ “The analysis revealed that reports written in collaboration with ChatGPT were significantly longer, with a mean word count of 289.76 (SD = 154.26) compared to solo reports at 108.51 ( SD = 74.69; t(582.78) = 21.15, p < .001, 95% CI = [164.42, 198.09], d = 1.50).” |
| E7_d | supporting | Table 4, col Word Count, row Cohen’s d | Cohen's d |  | 108.51 | 74.69 |  | 289.76 | 154.26 |  | 1.50 | 1.5 | standardized_difference | SDs |  |  |  |  |  |  | p. 8 ✓ “1.50” | p. 7 ✓ “The analysis revealed that reports written in collaboration with ChatGPT were significantly longer, with a mean word count of 289.76 (SD = 154.26) compared to solo reports at 108.51 ( SD = 74.69; t(582.78) = 21.15, p < .001, 95% CI = [164.42, 198.09], d = 1.50).” |

*Why E7_main is the main estimate:* Raw difference in means is the primary effect metric reported in text and tables

### E8 — In Study 2 Task 1: Performance review report, Collab-Solo versus Solo-Solo on Analytical Content.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 4, col Analytic Content, row Mean | Mean difference |  | 63.11 | 23.48 |  | 68.05 | 16.1 |  |  |  | mean_difference | points |  | [2.12, 7.75] | 0.001 | 0.001 | t = 3.44 |  | p. 8 ✓ “Mean \| 68.05 \| 63.11” | p. 7 ✓ “Analytical content was also higher in collaborative reports ( M = 68.05, SD = 16.10) versus solo (M = 63.11, SD = 23.48; t(688.52) = 3.44, p = .001, 95% CI = [2.12, 7.75], d = 0.25).” |
| E8_d | supporting | Table 4, col Analytic Content, row Cohen’s d | Cohen's d |  | 63.11 | 23.48 |  | 68.05 | 16.1 |  | 0.25 | 0.25 | standardized_difference | SDs |  |  |  |  |  |  | p. 8 ✓ “0.25” | p. 7 ✓ “Analytical content was also higher in collaborative reports ( M = 68.05, SD = 16.10) versus solo (M = 63.11, SD = 23.48; t(688.52) = 3.44, p = .001, 95% CI = [2.12, 7.75], d = 0.25).” |

*Why E8_main is the main estimate:* Raw difference in means is the primary effect metric reported in text and tables

### E9 — In Study 2 Task 1: Performance review report, Collab-Solo versus Solo-Solo on Prosocial Orientation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 4, col Prosocial Orientation, row Mean | Mean difference |  | 3.05 | 1.75 |  | 3.85 | 1.76 |  |  |  | mean_difference | points |  | [0.56, 1.05] | 0.001 | < 0.001 | t = 6.45 |  | p. 8 ✓ “Mean \| 3.85 \| 3.05” | p. 7 ✓ “Prosocial scores were greater in the collaborative condition ( M = 3.85, SD = 1.76) than in solo work ( M = 3.05, SD = 1.75; t(791) = 6.45, p < .001, 95% CI = [0.56, 1.05], d = 0.46).” |
| E9_d | supporting | Table 4, col Prosocial Orientation, row Cohen’s d | Cohen's d |  | 3.05 | 1.75 |  | 3.85 | 1.76 |  | 0.46 | 0.46 | standardized_difference | SDs |  |  |  |  |  |  | p. 8 ✓ “0.46” | p. 7 ✓ “Prosocial scores were greater in the collaborative condition ( M = 3.85, SD = 1.76) than in solo work ( M = 3.05, SD = 1.75; t(791) = 6.45, p < .001, 95% CI = [0.56, 1.05], d = 0.46).” |

*Why E9_main is the main estimate:* Raw difference in means is the primary effect metric reported in text and tables

### E10 — In Study 2 Task 1: Performance review report, Collab-Solo versus Solo-Solo on Sense of control (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 6, col Sense of Control, row partial η2 | Repeated measures ANOVA interaction |  |  |  |  |  |  |  | 0.058 | 0.058 | other | partial η2 |  |  | 0.001 | < 0.001 | F = 48.46 |  | p. 9 ✓ “0.058” | p. 9 ✓ “Results revealed a significant interaction effect between task and condition, F(1, 791) = 48.46, p < .001, partial η2 = 0.058, ω 2 = 0.057.” |

*Why E10_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E11 — In Study 2 Task 1: Performance review report, Collab-Solo versus Solo-Solo on Intrinsic motivation (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 6, col Intrinsic Motivation, row partial η2 | Repeated measures ANOVA interaction |  |  |  |  |  |  |  | 0.002 | 0.002 | other | partial η2 |  |  | 0.225 | 0.225 | F = 1.47 |  | p. 9 ✓ “0.002” | p. 9 ✓ “Results indicated that the interaction between task and condition was not significant ( F(1, 791) = 1.47, p = .225, partial η2 = 0.002, ω 2 = 0.001).” |

*Why E11_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E12 — In Study 2 Task 1: Performance review report, Collab-Solo versus Solo-Solo on Feelings of boredom (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 6, col Feelings of Boredom, row partial η2 | Repeated measures ANOVA interaction |  |  |  |  |  |  |  | 0.004 | 0.004 | other | partial η2 |  |  | 0.061 | 0.061 | F = 3.52 |  | p. 9 ✓ “0.004” | p. 11 ✓ “A marginally significant interaction between task (Task 1 vs. Task 2) and condition was observed, F(1, 791) = 3.52, p = .061, partial η2 = 0.004, ω 2 = 0.003.” |

*Why E12_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E13 — In Study 3 Task 1: Welcoming email, Collab-Solo versus Solo-Solo on Word Count.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 7, col Word Count, row Mean | Mean difference |  | 111.22 | 59.58 |  | 201.66 | 82.3 |  |  |  | mean_difference | words |  | [80.45, 100.42] | 0.001 | < 0.001 | t = 17.78 |  | p. 11 ✓ “Mean \| 201.66 \| 111.22” | p. 11 ✓ “The analysis showed that emails written with the aid of ChatGPT were significantly longer, with a mean word count of 201.66 (SD = 82.30) compared to independently drafted emails at 111.22 ( SD = 59.58; t(736.70) = 17.78, p < .001, 95% CI = [80.45, 100.42], d = 1.26).” |
| E13_d | supporting | Table 7, col Word Count, row Cohen’s d | Cohen's d |  | 111.22 | 59.58 |  | 201.66 | 82.3 |  | 1.26 | 1.26 | standardized_difference | SDs |  |  |  |  |  |  | p. 11 ✓ “1.26” | p. 11 ✓ “The analysis showed that emails written with the aid of ChatGPT were significantly longer, with a mean word count of 201.66 (SD = 82.30) compared to independently drafted emails at 111.22 ( SD = 59.58; t(736.70) = 17.78, p < .001, 95% CI = [80.45, 100.42], d = 1.26).” |

*Why E13_main is the main estimate:* Raw difference in means is the primary effect metric reported in text and tables

### E14 — In Study 3 Task 1: Welcoming email, Collab-Solo versus Solo-Solo on Affiliation Content.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table 7, col Affiliation Content, row Mean | Mean difference |  | 9.89 | 3.77 |  | 11.83 | 4.07 |  |  |  | mean_difference | points |  | [1.39, 2.49] | 0.001 | < 0.001 | t = 6.96 |  | p. 11 ✓ “Mean \| 11.83 \| 9.89” | p. 11 ✓ “Emails drafted collaboratively with ChatGPT also scored higher in affiliation content ( MCollab = 11.83, SDCollab = 4.07) compared to those drafted independently (M Solo = 9.89, SDSolo = 3.77; t(791) = 6.96, p < .001, 95% CI = [1.39, 2.49], d = 0.49).” |
| E14_d | supporting | Table 7, col Affiliation Content, row Cohen’s d | Cohen's d |  | 9.89 | 3.77 |  | 11.83 | 4.07 |  | 0.49 | 0.49 | standardized_difference | SDs |  |  |  |  |  |  | p. 11 ✓ “0.49” | p. 11 ✓ “Emails drafted collaboratively with ChatGPT also scored higher in affiliation content ( MCollab = 11.83, SDCollab = 4.07) compared to those drafted independently (M Solo = 9.89, SDSolo = 3.77; t(791) = 6.96, p < .001, 95% CI = [1.39, 2.49], d = 0.49).” |

*Why E14_main is the main estimate:* Raw difference in means is the primary effect metric reported in text and tables

### E15 — In Study 3 Task 1: Welcoming email, Collab-Solo versus Solo-Solo on Social Orientation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table 7, col Social Orientation, row Mean | Mean difference |  | 21.42 | 4.82 |  | 22.54 | 4.82 |  |  |  | mean_difference | points |  | [0.45, 1.79] | 0.001 | 0.001 | t = 3.27 |  | p. 11 ✓ “Mean \| 22.54 \| 21.42” | p. 11 ✓ “Finally, emails written collaboratively were more socially expressive ( MCollab = 22.54, SDSolo = 4.82 vs. MSolo = 21.42, SDSolo = 4.82; t(791) = 3.27, p = .001, 95% CI = [0.45, 1.79], d = 0.23).” |
| E15_d | supporting | Table 7, col Social Orientation, row Cohen’s d | Cohen's d |  | 21.42 | 4.82 |  | 22.54 | 4.82 |  | 0.23 | 0.23 | standardized_difference | SDs |  |  |  |  |  |  | p. 11 ✓ “0.23” | p. 11 ✓ “Finally, emails written collaboratively were more socially expressive ( MCollab = 22.54, SDSolo = 4.82 vs. MSolo = 21.42, SDSolo = 4.82; t(791) = 3.27, p = .001, 95% CI = [0.45, 1.79], d = 0.23).” |

*Why E15_main is the main estimate:* Raw difference in means is the primary effect metric reported in text and tables

### E16 — In Study 3 Task 1: Welcoming email, Collab-Solo versus Solo-Solo on Sense of control (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table 9, col Sense of Control, row partial η2 | Repeated measures ANOVA interaction |  |  |  |  |  |  |  | 0.047 | 0.047 | other | partial η2 |  |  | 0.001 | < 0.001 | F = 39.09 |  | p. 13 ✓ “0.047” | p. 13 ✓ “Results revealed a significant interaction effect between task and condition, F(1, 791) = 39.09, p < .001, partial η2 = 0.047, ω 2 = 0.046.” |

*Why E16_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E17 — In Study 3 Task 1: Welcoming email, Collab-Solo versus Solo-Solo on Intrinsic motivation (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table 9, col Intrinsic Motivation, row partial η2 | Repeated measures ANOVA interaction |  |  |  |  |  |  |  | 0.006 | 0.006 | other | partial η2 |  |  | 0.025 | 0.025 | F = 5.05 |  | p. 13 ✓ “0.006” | p. 13 ✓ “The analysis revealed a significant interaction between task and condition, F(1, 791) = 5.05, p = .025, partial η2 = 0.006, ω 2 = 0.005.” |

*Why E17_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E18 — In Study 3 Task 1: Welcoming email, Collab-Solo versus Solo-Solo on Feelings of boredom (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table 9, col Feelings of Boredom, row partial η2 | Repeated measures ANOVA interaction |  |  |  |  |  |  |  | 0.005 | 0.005 | other | partial η2 |  |  | 0.044 | 0.044 | F = 4.08 |  | p. 13 ✓ “0.005” | p. 15 ✓ “A significant interaction between task (Task 1 vs. Task 2) and condition was observed, F(1, 791) = 4.08, p = .044, partial η2 = 0.005, ω 2 = 0.004.” |

*Why E18_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E19 — In Study 4: Counterbalanced text-generation tasks, Collab-Solo and Collab-Collab (Pooled) versus Solo-Solo and Solo-Collab (Pooled) on Word Count.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table 10, col Word Count, row Mean | Mean difference |  | 92.58 | 49.0 |  | 157.3 | 67.34 |  |  |  | mean_difference | words |  | [58.97, 70.46] | 0.001 | < 0.001 | t = 22.10 |  | p. 16 ✓ “Mean \| 92.58 \| \| 157.30” | p. 15 ✓ “These differences were significant for word count (t(1458.77) = 22.10, p < .001, 95% CI = [58.97, 70.46], d = 1.10)” |
| E19_d | supporting | Table 10, col Word Count, row Cohen’s d | Cohen's d |  | 92.58 | 49.0 |  | 157.3 | 67.34 |  | 1.10 | 1.1 | standardized_difference | SDs |  |  |  |  |  |  | p. 16 ✓ “1.10” | p. 15 ✓ “These differences were significant for word count (t(1458.77) = 22.10, p < .001, 95% CI = [58.97, 70.46], d = 1.10)” |

*Why E19_main is the main estimate:* Raw difference in means is the primary effect metric reported in text and tables

### E20 — In Study 4: Counterbalanced text-generation tasks, Collab-Solo and Collab-Collab (Pooled) versus Solo-Solo and Solo-Collab (Pooled) on Analytical Content.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table 10, col Analytical Content, row Mean | Mean difference |  | 69.86 | 21.77 |  | 77.07 | 15.85 |  |  |  | mean_difference | points |  | [5.36, 9.06] | 0.001 | < 0.001 | t = 7.64 |  | p. 16 ✓ “Mean \| 69.86 \| \| 77.07” | p. 15 ✓ “analytical content (t(1503.29) = 7.64, p < .001, 95% CI = [5.36, 9.06], d = 0.38)” |
| E20_d | supporting | Table 10, col Analytical Content, row Cohen’s d | Cohen's d |  | 69.86 | 21.77 |  | 77.07 | 15.85 |  | 0.38 | 0.38 | standardized_difference | SDs |  |  |  |  |  |  | p. 16 ✓ “0.38” | p. 15 ✓ “analytical content (t(1503.29) = 7.64, p < .001, 95% CI = [5.36, 9.06], d = 0.38)” |

*Why E20_main is the main estimate:* Raw difference in means is the primary effect metric reported in text and tables

### E21 — In Study 4: Counterbalanced text-generation tasks, Collab-Solo and Collab-Collab (Pooled) versus Solo-Solo and Solo-Collab (Pooled) on Positive Tone.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table 10, col Positive Tone, row Mean | Mean difference |  | 7.4 | 3.87 |  | 8.02 | 3.2 |  |  |  | mean_difference | points |  | [0.28, 0.97] | 0.001 | < 0.001 | t = 3.53 |  | p. 16 ✓ “Mean \| 7.40 \| \| 8.02” | p. 15 ✓ “and positive tone ( t(1580.71) = 3.53, p < .001, 95% CI = [0.28, 0.97], d = 0.17).” |
| E21_d | supporting | Table 10, col Positive Tone, row Cohen’s d | Cohen's d |  | 7.4 | 3.87 |  | 8.02 | 3.2 |  | 0.17 | 0.17 | standardized_difference | SDs |  |  |  |  |  |  | p. 16 ✓ “0.17” | p. 15 ✓ “and positive tone ( t(1580.71) = 3.53, p < .001, 95% CI = [0.28, 0.97], d = 0.17).” |

*Why E21_main is the main estimate:* Raw difference in means is the primary effect metric reported in text and tables

### E22 — In Study 4: Counterbalanced text-generation tasks, Solo-Collab versus Solo-Solo on Sense of control (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table 12, panel Sense of Control, row partial η2 | Repeated measures ANOVA interaction Cond 3 vs 1 |  |  |  |  |  |  |  | 0.110 | 0.11 | other | partial η2 |  |  | 0.001 | < 0.001 | F = 101.02 |  | p. 20 ✓ “0.110” | p. 17 ✓ “When comparing the Solo-Collab and Solo-Solo conditions, another significant interaction effect was observed, F(1, 738) = 101.02, p < .001, partial η2 = 0.110, ω 2 = 0.108.” |

*Why E22_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E23 — In Study 4: Counterbalanced text-generation tasks, Solo-Collab versus Collab-Solo on Sense of control (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table 12, panel Sense of Control, row partial η2 | Repeated measures ANOVA interaction Cond 3 vs 2 |  |  |  |  |  |  |  | 0.206 | 0.206 | other | partial η2 |  |  | 0.001 | < 0.001 | F = 191.91 |  | p. 20 ✓ “0.206” | p. 17 ✓ “When comparing the Collab-Solo and Solo-Collab conditions, a significant interaction effect was found, F(1, 738) = 191.91, p < .001, partial η2 = 0.206, ω 2 = 0.205.” |

*Why E23_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E24 — In Study 4: Counterbalanced text-generation tasks, Collab-Collab versus Collab-Solo on Sense of control (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table 12, panel Sense of Control, row partial η2 | Repeated measures ANOVA interaction Cond 4 vs 2 |  |  |  |  |  |  |  | 0.048 | 0.048 | other | partial η2 |  |  | 0.001 | < 0.001 | F = 40.02 |  | p. 20 ✓ “0.048” | p. 19 ✓ “When comparing the Collab-Solo and Collab-Collab conditions, another significant interaction effect was observed, F(1, 799) = 40.02, p < .001, partial η2 = 0.048, ω 2 = 0.046.” |

*Why E24_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E25 — In Study 4: Counterbalanced text-generation tasks, Solo-Collab versus Solo-Solo on Intrinsic motivation (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table 12, panel Intrinsic Motivation, row partial η2 | Repeated measures ANOVA interaction Cond 3 vs 1 |  |  |  |  |  |  |  | 0.021 | 0.021 | other | partial η2 |  |  | 0.001 | < 0.001 | F = 17.36 |  | p. 20 ✓ “0.021” | p. 19 ✓ “When comparing the Solo-Collab and Solo-Solo conditions, a significant interaction effect was observed, F(1, 821) = 17.36, p < .001, partial η2 = 0.021, ω 2 = 0.019.” |

*Why E25_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E26 — In Study 4: Counterbalanced text-generation tasks, Solo-Collab versus Collab-Solo on Intrinsic motivation (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table 12, panel Intrinsic Motivation, row partial η2 | Repeated measures ANOVA interaction Cond 3 vs 2 |  |  |  |  |  |  |  | 0.004 | 0.004 | other | partial η2 |  |  | 0.101 | 0.101 | F = 2.70 |  | p. 20 ✓ “0.004” | p. 19 ✓ “However, this difference did not reach statistical significance, F(1, 738) = 2.70, p = .101, partial η2 = 0.004, ω 2 = 0.002.” |

*Why E26_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E27 — In Study 4: Counterbalanced text-generation tasks, Collab-Collab versus Collab-Solo on Intrinsic motivation (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table 12, panel Intrinsic Motivation, row partial η2 | Repeated measures ANOVA interaction Cond 4 vs 2 |  |  |  |  |  |  |  | 0.003 | 0.003 | other | partial η2 |  |  | 0.112 | 0.112 | F = 2.53 |  | p. 20 ✓ “0.003” | p. 20 ✓ “Similarly, for the comparison between the Collab-Solo and Collab-Collab conditions, no significant interaction effect was observed, F(1, 799) = 2.53, p = .112, partial η2 = 0.003, ω 2 = 0.002.” |

*Why E27_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E28 — In Study 4: Counterbalanced text-generation tasks, Solo-Collab versus Solo-Solo on Feelings of boredom (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table 12, panel Feelings of Boredom, row partial η2 | Repeated measures ANOVA interaction Cond 3 vs 1 |  |  |  |  |  |  |  | 0.005 | 0.005 | other | partial η2 |  |  | 0.048 | 0.048 | F = 3.92 |  | p. 20 ✓ “0.005” | p. 22 ✓ “When comparing the Solo-Collab and Solo-Solo conditions, a significant interaction effect was observed, F(1, 821) = 3.92, p = .048, partial η2 = 0.005, ω 2 = 0.004.” |

*Why E28_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E29 — In Study 4: Counterbalanced text-generation tasks, Solo-Collab versus Collab-Solo on Feelings of boredom (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Table 12, panel Feelings of Boredom, row partial η2 | Repeated measures ANOVA interaction Cond 3 vs 2 |  |  |  |  |  |  |  | 0.000 | 0.0 | other | partial η2 |  |  | 0.551 | 0.551 | F = 0.36 |  | p. 20 ✓ “0.000” | p. 22 ✓ “Next, when comparing the Collab-Solo condition with the Solo-Collab condition, no significant interaction effect was observed, F(1, 738) = 0.36, p = .551, partial η2 = 0.000, ω 2 = -0.001).” |

*Why E29_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E30 — In Study 4: Counterbalanced text-generation tasks, Collab-Collab versus Collab-Solo on Feelings of boredom (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table 12, panel Feelings of Boredom, row partial η2 | Repeated measures ANOVA interaction Cond 4 vs 2 |  |  |  |  |  |  |  | 0.006 | 0.006 | other | partial η2 |  |  | 0.028 | 0.028 | F = 4.85 |  | p. 20 ✓ “0.006” | p. 22 ✓ “Finally, the comparison between the Collab-Solo condition and the Collab-Collab condition revealed a significant interaction effect, F(1, 799) = 4.85, p = .028, partial η2 = 0.006, ω 2 = 0.005.” |

*Why E30_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E31 — In Study 4: Counterbalanced text-generation tasks, Collab-Solo versus Solo-Solo on Intrinsic motivation (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | Table 12, panel Intrinsic Motivation, row partial η2 | Repeated measures ANOVA interaction Cond 2 vs 1 |  |  |  |  |  |  |  | 0.007 | 0.007 | other | partial η2 |  |  | 0.02 | 0.020 | F = 5.45 |  | p. 20 ✓ “0.007” | p. 19 ✓ “A significant interaction effect between task and condition was observed when comparing the Solo-Solo and Collab-Solo conditions, F(1, 771) = 5.45, p = .020, partial η2 = 0.007, ω 2 = 0.006.” |

*Why E31_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E32 — In Study 4: Counterbalanced text-generation tasks, Collab-Solo versus Solo-Solo on Sense of control (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | Table 12, panel Sense of Control, row partial η2 | Repeated measures ANOVA interaction Cond 2 vs 1 |  |  |  |  |  |  |  | 0.068 | 0.068 | other | partial η2 |  |  | 0.001 | < 0.001 | F = 56.36 |  | p. 20 ✓ “0.068” | p. 17 ✓ “A significant interaction effect between task and condition was observed when comparing the Solo-Solo and Collab-Solo conditions, F(1, 771) = 56.36, p < .001, partial η2 = 0.068, ω 2 = 0.067.” |

*Why E32_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### E33 — In Study 4: Counterbalanced text-generation tasks, Collab-Solo versus Solo-Solo on Feelings of boredom (change from Task 1 to Task 2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | Table 12, panel Feelings of Boredom, row partial η2 | Repeated measures ANOVA interaction Cond 2 vs 1 |  |  |  |  |  |  |  | 0.002 | 0.002 | other | partial η2 |  |  | 0.19 | 0.190 | F = 1.72 |  | p. 20 ✓ “0.002” | p. 22 ✓ “When comparing the Solo-Solo and Collab-Solo conditions, the analysis did not show a significant interaction effect between task and condition, F(1, 771) = 1.72, p = .190, partial η2 = 0.002, ω 2 = 0.001.” |

*Why E33_main is the main estimate:* Interaction effect size is the main estimate of the difference in differences

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Row Quantity of Ideas, Column Collab-Solo / Solo-Solo: Effect of GenAI collaboration in Task 1 on Task 2 Idea Quantity (spillover effect)
- Table 2, Row Quality of Ideas, Column Collab-Solo / Solo-Solo: Effect of GenAI collaboration in Task 1 on Task 2 Idea Quality (spillover effect)
- Table 5, Row Idea Quantity, Column Collab-Solo / Solo-Solo: Effect of GenAI collaboration in Task 1 on Task 2 Idea Quantity (spillover effect)
- Table 5, Row Idea Novelty, Column Collab-Solo / Solo-Solo: Effect of GenAI collaboration in Task 1 on Task 2 Idea Novelty (spillover effect)
- Table 5, Row Idea Usefulness, Column Collab-Solo / Solo-Solo: Effect of GenAI collaboration in Task 1 on Task 2 Idea Usefulness (spillover effect)
- Table 8, Row Idea Quantity, Column Collab-Solo / Solo-Solo: Effect of GenAI collaboration in Task 1 on Task 2 Idea Quantity (spillover effect)
- Table 8, Row Idea Novelty, Column Collab-Solo / Solo-Solo: Effect of GenAI collaboration in Task 1 on Task 2 Idea Novelty (spillover effect)
- Table 8, Row Idea Usefulness, Column Collab-Solo / Solo-Solo: Effect of GenAI collaboration in Task 1 on Task 2 Idea Usefulness (spillover effect)
- Table 11, Row Word Count, Column Collab-Solo / Solo-Solo: Effect of GenAI collaboration in Task 1 on Task 2 Word Count (spillover effect)
- Table 11, Row Analytical Content, Column Collab-Solo / Solo-Solo: Effect of GenAI collaboration in Task 1 on Task 2 Analytical Content (spillover effect)
- Table 11, Row Positive Tone, Column Collab-Solo / Solo-Solo: Effect of GenAI collaboration in Task 1 on Task 2 Positive Tone (spillover effect)
- Table 3, Rows t (df), columns Task 1/Task 2 within conditions: Simple within-person changes from Task 1 to Task 2 for each individual condition
- Table 6, Rows t (df), columns Task 1/Task 2 within conditions: Simple within-person changes from Task 1 to Task 2 for each individual condition
- Table 9, Rows t (df), columns Task 1/Task 2 within conditions: Simple within-person changes from Task 1 to Task 2 for each individual condition
- Table 12, Rows t (df), columns Task 1/Task 2 within conditions: Simple within-person changes from Task 1 to Task 2 for each individual condition

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 1624 (p. 28 ✓) |
| preregistered | "yes" (p. 28 ✓) |
| preregistration_id | "https://aspredicted.org/2c56-fvkk.pdf" (p. 28 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 24 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper reports four experimental studies using Prolific users randomly assigned to GenAI vs Solo conditions." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Drafting a promotional Facebook post" |
| task_label | "writing_editing" (p. 3 ✓) |
| soc_major_group | "27" (p. 24 ✓) |
| task_structure | "open_ended" (p. 25 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Task 2 (Alternative Uses Test) outcomes are excluded as per instructions." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Solo-Solo" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "native English speakers residing in the UK" (p. 24 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 23 ✓) |
| sample_expertise | "novice" (p. 24 ✓) |
| sample_representativeness | "non_representative_sample" (p. 24 ✓) |
| countries | ["UK"] (p. 24 ✓) |
| n_arm | 176 (p. 24 ✓) |
| arm_description | "Worked independently on the task without any assistance." (p. 24 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 24 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Collab-Solo" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "native English speakers residing in the UK" (p. 24 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 23 ✓) |
| sample_expertise | "novice" (p. 24 ✓) |
| sample_representativeness | "non_representative_sample" (p. 24 ✓) |
| countries | ["UK"] (p. 24 ✓) |
| n_arm | 176 (p. 24 ✓) |
| arm_description | "Collaborated with ChatGPT version 3.5 to complete the task." (p. 24 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT version 3.5" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| ai_use_required | "required" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Drafting a performance review report" |
| task_label | "writing_editing" (p. 7 ✓) |
| soc_major_group | "11" (p. 25 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Task 2 outcomes (brainstorming product improvements) are excluded as requested." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Solo-Solo" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 26 ✓) |
| sample_population | "employed either part-time or full-time within the age range of 18–60" (p. 25 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 23 ✓) |
| sample_expertise | "novice" (p. 25 ✓) |
| sample_representativeness | "non_representative_sample" (p. 25 ✓) |
| countries | ["UK"] (p. 25 ✓) |
| n_arm | 391 (p. 26 ✓) |
| arm_description | "Worked independently on the task without any assistance." (p. 26 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 26 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Collab-Solo" |
| is_baseline | false |
| control_type | null (p. 26 ✓) |
| sample_population | "employed either part-time or full-time within the age range of 18–60" (p. 25 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 23 ✓) |
| sample_expertise | "novice" (p. 25 ✓) |
| sample_representativeness | "non_representative_sample" (p. 25 ✓) |
| countries | ["UK"] (p. 25 ✓) |
| n_arm | 402 (p. 26 ✓) |
| arm_description | "Collaborated with ChatGPT to finalize the report." (p. 26 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 26 ✓) |
| ai_role | "open_ended_assistance" (p. 26 ✓) |
| ai_use_required | "required" (p. 26 ✓) |
| is_agentic | false (p. 26 ✓) |
| ai_measure | "experimental_access" (p. 26 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Compose a welcoming email to introduce a new colleague" |
| task_label | "writing_editing" (p. 11 ✓) |
| soc_major_group | "11" (p. 11 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Task 2 outcomes (brainstorming product promotion ideas) are excluded as requested." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Solo-Solo" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 27 ✓) |
| sample_population | "employed either part-time or full-time within the age range of 18–60" (p. 27 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 23 ✓) |
| sample_expertise | "novice" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["UK"] (p. 27 ✓) |
| n_arm | 388 (p. 27 ✓) |
| arm_description | "Worked independently on the task without any assistance." (p. 27 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 27 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Collab-Solo" |
| is_baseline | false |
| control_type | null (p. 27 ✓) |
| sample_population | "employed either part-time or full-time within the age range of 18–60" (p. 27 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 23 ✓) |
| sample_expertise | "novice" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["UK"] (p. 27 ✓) |
| n_arm | 405 (p. 27 ✓) |
| arm_description | "Collaborated with ChatGPT to compose the email." (p. 27 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 27 ✓) |
| ai_role | "open_ended_assistance" (p. 27 ✓) |
| ai_use_required | "required" (p. 27 ✓) |
| is_agentic | false (p. 27 ✓) |
| ai_measure | "experimental_access" (p. 27 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Two text-generation tasks" |
| task_label | "writing_editing" (p. 15 ✓) |
| soc_major_group | "11" (p. 15 ✓) |
| task_structure | "open_ended" (p. 15 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "A counterbalanced design of two tasks." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Solo-Solo" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 15 ✓) |
| sample_population | "employed in either full-time or part-time positions, and are aged between 18 and 60 years" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 23 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["UK"] (p. 28 ✓) |
| n_arm | 428 (p. 15 ✓) |
| arm_description | "Worked independently in both tasks." (p. 15 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Solo-Collab" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "employed in either full-time or part-time positions, and are aged between 18 and 60 years" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 23 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["UK"] (p. 28 ✓) |
| n_arm | 395 (p. 15 ✓) |
| arm_description | "Worked independently on Task 1 and collaborated with ChatGPT on Task 2." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Collab-Solo" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 2 ✓) |
| sample_population | "employed in either full-time or part-time positions, and are aged between 18 and 60 years" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 23 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["UK"] (p. 28 ✓) |
| n_arm | 345 (p. 15 ✓) |
| arm_description | "Collaborated with ChatGPT on Task 1 and worked independently on Task 2." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Collab-Collab" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "employed in either full-time or part-time positions, and are aged between 18 and 60 years" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 23 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["UK"] (p. 28 ✓) |
| n_arm | 456 (p. 15 ✓) |
| arm_description | "Collaborated with ChatGPT on both tasks." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Solo-Solo and Solo-Collab (Pooled)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "employed in either full-time or part-time positions, and are aged between 18 and 60 years" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 23 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["UK"] (p. 28 ✓) |
| n_arm | 823 (p. 17 ✓) |
| arm_description | "Worked independently on Task 1." (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 15 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Collab-Solo and Collab-Collab (Pooled)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "employed in either full-time or part-time positions, and are aged between 18 and 60 years" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 23 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["UK"] (p. 28 ✓) |
| n_arm | 801 (p. 17 ✓) |
| arm_description | "Collaborated with ChatGPT on Task 1." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 17 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✓) |
| ai_use_required | "required" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 17 ✓) |

## The assembled record and its checks

4 task(s), 12 arm(s), 72 result row(s) (27 reference-arm rows, 60 marked main). Quotes found: 297/297.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Overall Quality | full sample |  | reference | ✓ |  | 2.81 | 0.72 |  |  |  | Table 1, col Overall Quality, row Mean |
| T1 | T1 | C | Overall Quality | full sample |  | main | ✓ |  | 2.98 | 0.79 |  |  | 0.032 | Table 1, col Overall Quality, row Mean |
| T1 | T1 | C | Overall Quality | full sample |  | supporting |  |  | 2.98 | 0.79 | 0.23 |  |  | Table 1, col Overall Quality, row Cohen’s d |
| T1 | C |  | Engaging rating | full sample |  | reference | ✓ |  | 2.68 | 0.83 |  |  |  | Table 1, col Engaging, row Mean |
| T1 | T1 | C | Engaging rating | full sample |  | main | ✓ |  | 2.89 | 0.9 |  |  | 0.027 | Table 1, col Engaging, row Mean |
| T1 | T1 | C | Engaging rating | full sample |  | supporting |  |  | 2.89 | 0.9 | 0.25 |  |  | Table 1, col Engaging, row Cohen’s d |
| T1 | C |  | Informative rating | full sample |  | reference | ✓ |  | 2.94 | 0.75 |  |  |  | Table 1, col Informative, row Mean |
| T1 | T1 | C | Informative rating | full sample |  | main | ✓ |  | 3.08 | 0.79 |  |  | 0.087 | Table 1, col Informative, row Mean |
| T1 | T1 | C | Informative rating | full sample |  | supporting |  |  | 3.08 | 0.79 | 0.18 |  |  | Table 1, col Informative, row Cohen’s d |
| T1 | C |  | Sense of control (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Sense of Control, row partial η2 |
| T1 | T1 | C | Sense of control (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.021 |  | 0.007 | Table 3, col Sense of Control, row partial η2 |
| T1 | C |  | Intrinsic motivation (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Intrinsic Motivation, row partial η2 |
| T1 | T1 | C | Intrinsic motivation (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.023 |  | 0.004 | Table 3, col Intrinsic Motivation, row partial η2 |
| T1 | C |  | Feelings of boredom (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Feelings of Boredom, row partial η2 |
| T1 | T1 | C | Feelings of boredom (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.014 |  | 0.026 | Table 3, col Feelings of Boredom, row partial η2 |
| T2 | C2 |  | Word Count | full sample |  | reference | ✓ |  | 108.51 | 74.69 |  |  |  | Table 4, col Word Count, row Mean |
| T2 | T2 | C2 | Word Count | full sample |  | main | ✓ |  | 289.76 | 154.26 |  |  | < 0.001 | Table 4, col Word Count, row Mean |
| T2 | T2 | C2 | Word Count | full sample |  | supporting |  |  | 289.76 | 154.26 | 1.50 |  |  | Table 4, col Word Count, row Cohen’s d |
| T2 | C2 |  | Analytical Content | full sample |  | reference | ✓ |  | 63.11 | 23.48 |  |  |  | Table 4, col Analytic Content, row Mean |
| T2 | T2 | C2 | Analytical Content | full sample |  | main | ✓ |  | 68.05 | 16.1 |  |  | 0.001 | Table 4, col Analytic Content, row Mean |
| T2 | T2 | C2 | Analytical Content | full sample |  | supporting |  |  | 68.05 | 16.1 | 0.25 |  |  | Table 4, col Analytic Content, row Cohen’s d |
| T2 | C2 |  | Prosocial Orientation | full sample |  | reference | ✓ |  | 3.05 | 1.75 |  |  |  | Table 4, col Prosocial Orientation, row Mean |
| T2 | T2 | C2 | Prosocial Orientation | full sample |  | main | ✓ |  | 3.85 | 1.76 |  |  | < 0.001 | Table 4, col Prosocial Orientation, row Mean |
| T2 | T2 | C2 | Prosocial Orientation | full sample |  | supporting |  |  | 3.85 | 1.76 | 0.46 |  |  | Table 4, col Prosocial Orientation, row Cohen’s d |
| T2 | C2 |  | Sense of control (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Sense of Control, row partial η2 |
| T2 | T2 | C2 | Sense of control (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.058 |  | < 0.001 | Table 6, col Sense of Control, row partial η2 |
| T2 | C2 |  | Intrinsic motivation (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Intrinsic Motivation, row partial η2 |
| T2 | T2 | C2 | Intrinsic motivation (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.002 |  | 0.225 | Table 6, col Intrinsic Motivation, row partial η2 |
| T2 | C2 |  | Feelings of boredom (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Feelings of Boredom, row partial η2 |
| T2 | T2 | C2 | Feelings of boredom (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.004 |  | 0.061 | Table 6, col Feelings of Boredom, row partial η2 |
| T3 | C3 |  | Word Count | full sample |  | reference | ✓ |  | 111.22 | 59.58 |  |  |  | Table 7, col Word Count, row Mean |
| T3 | T3 | C3 | Word Count | full sample |  | main | ✓ |  | 201.66 | 82.3 |  |  | < 0.001 | Table 7, col Word Count, row Mean |
| T3 | T3 | C3 | Word Count | full sample |  | supporting |  |  | 201.66 | 82.3 | 1.26 |  |  | Table 7, col Word Count, row Cohen’s d |
| T3 | C3 |  | Affiliation Content | full sample |  | reference | ✓ |  | 9.89 | 3.77 |  |  |  | Table 7, col Affiliation Content, row Mean |
| T3 | T3 | C3 | Affiliation Content | full sample |  | main | ✓ |  | 11.83 | 4.07 |  |  | < 0.001 | Table 7, col Affiliation Content, row Mean |
| T3 | T3 | C3 | Affiliation Content | full sample |  | supporting |  |  | 11.83 | 4.07 | 0.49 |  |  | Table 7, col Affiliation Content, row Cohen’s d |
| T3 | C3 |  | Social Orientation | full sample |  | reference | ✓ |  | 21.42 | 4.82 |  |  |  | Table 7, col Social Orientation, row Mean |
| T3 | T3 | C3 | Social Orientation | full sample |  | main | ✓ |  | 22.54 | 4.82 |  |  | 0.001 | Table 7, col Social Orientation, row Mean |
| T3 | T3 | C3 | Social Orientation | full sample |  | supporting |  |  | 22.54 | 4.82 | 0.23 |  |  | Table 7, col Social Orientation, row Cohen’s d |
| T3 | C3 |  | Sense of control (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Sense of Control, row partial η2 |
| T3 | T3 | C3 | Sense of control (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.047 |  | < 0.001 | Table 9, col Sense of Control, row partial η2 |
| T3 | C3 |  | Intrinsic motivation (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Intrinsic Motivation, row partial η2 |
| T3 | T3 | C3 | Intrinsic motivation (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.006 |  | 0.025 | Table 9, col Intrinsic Motivation, row partial η2 |
| T3 | C3 |  | Feelings of boredom (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Feelings of Boredom, row partial η2 |
| T3 | T3 | C3 | Feelings of boredom (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.005 |  | 0.044 | Table 9, col Feelings of Boredom, row partial η2 |
| T4 | C6 |  | Word Count | full sample |  | reference | ✓ |  | 92.58 | 49.0 |  |  |  | Table 10, col Word Count, row Mean |
| T4 | T6 | C6 | Word Count | full sample |  | main | ✓ |  | 157.3 | 67.34 |  |  | < 0.001 | Table 10, col Word Count, row Mean |
| T4 | T6 | C6 | Word Count | full sample |  | supporting |  |  | 157.3 | 67.34 | 1.10 |  |  | Table 10, col Word Count, row Cohen’s d |
| T4 | C6 |  | Analytical Content | full sample |  | reference | ✓ |  | 69.86 | 21.77 |  |  |  | Table 10, col Analytical Content, row Mean |
| T4 | T6 | C6 | Analytical Content | full sample |  | main | ✓ |  | 77.07 | 15.85 |  |  | < 0.001 | Table 10, col Analytical Content, row Mean |
| T4 | T6 | C6 | Analytical Content | full sample |  | supporting |  |  | 77.07 | 15.85 | 0.38 |  |  | Table 10, col Analytical Content, row Cohen’s d |
| T4 | C6 |  | Positive Tone | full sample |  | reference | ✓ |  | 7.4 | 3.87 |  |  |  | Table 10, col Positive Tone, row Mean |
| T4 | T6 | C6 | Positive Tone | full sample |  | main | ✓ |  | 8.02 | 3.2 |  |  | < 0.001 | Table 10, col Positive Tone, row Mean |
| T4 | T6 | C6 | Positive Tone | full sample |  | supporting |  |  | 8.02 | 3.2 | 0.17 |  |  | Table 10, col Positive Tone, row Cohen’s d |
| T4 | C4 |  | Sense of control (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, panel Sense of Control, row partial η2 |
| T4 | T4 | C4 | Sense of control (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.110 |  | < 0.001 | Table 12, panel Sense of Control, row partial η2 |
| T4 | C5 |  | Sense of control (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, panel Sense of Control, row partial η2 |
| T4 | T4 | C5 | Sense of control (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.206 |  | < 0.001 | Table 12, panel Sense of Control, row partial η2 |
| T4 | T5 | C5 | Sense of control (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.048 |  | < 0.001 | Table 12, panel Sense of Control, row partial η2 |
| T4 | C4 |  | Intrinsic motivation (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, panel Intrinsic Motivation, row partial η2 |
| T4 | T4 | C4 | Intrinsic motivation (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.021 |  | < 0.001 | Table 12, panel Intrinsic Motivation, row partial η2 |
| T4 | C5 |  | Intrinsic motivation (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, panel Intrinsic Motivation, row partial η2 |
| T4 | T4 | C5 | Intrinsic motivation (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.004 |  | 0.101 | Table 12, panel Intrinsic Motivation, row partial η2 |
| T4 | T5 | C5 | Intrinsic motivation (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.003 |  | 0.112 | Table 12, panel Intrinsic Motivation, row partial η2 |
| T4 | C4 |  | Feelings of boredom (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, panel Feelings of Boredom, row partial η2 |
| T4 | T4 | C4 | Feelings of boredom (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.005 |  | 0.048 | Table 12, panel Feelings of Boredom, row partial η2 |
| T4 | C5 |  | Feelings of boredom (change from Task 1 to Task 2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, panel Feelings of Boredom, row partial η2 |
| T4 | T4 | C5 | Feelings of boredom (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.000 |  | 0.551 | Table 12, panel Feelings of Boredom, row partial η2 |
| T4 | T5 | C5 | Feelings of boredom (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.006 |  | 0.028 | Table 12, panel Feelings of Boredom, row partial η2 |
| T4 | C5 | C4 | Intrinsic motivation (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.007 |  | 0.02 | Table 12, panel Intrinsic Motivation, row partial η2 |
| T4 | C5 | C4 | Sense of control (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.068 |  | < 0.001 | Table 12, panel Sense of Control, row partial η2 |
| T4 | C5 | C4 | Feelings of boredom (change from Task 1 to Task 2) | full sample |  | main | ✓ |  |  |  | 0.002 |  | 0.19 | Table 12, panel Feelings of Boredom, row partial η2 |

### Checks: 13 failing, 211 warnings

- **fail** `tasks[3].results[0].stats:sd` number_not_in_quote: sd = 49.0 does not appear in its quote
- **fail** `tasks[3].results[1].stats:sd` number_not_in_quote: sd = 67.34 does not appear in its quote
- **fail** `tasks[3].results[2].stats:mean` number_not_in_quote: mean = 157.3 does not appear in its quote
- **fail** `tasks[3].results[2].stats:sd` number_not_in_quote: sd = 67.34 does not appear in its quote
- **fail** `tasks[3].results[3].stats:sd` number_not_in_quote: sd = 21.77 does not appear in its quote
- **fail** `tasks[3].results[4].stats:sd` number_not_in_quote: sd = 15.85 does not appear in its quote
- **fail** `tasks[3].results[5].stats:mean` number_not_in_quote: mean = 77.07 does not appear in its quote
- **fail** `tasks[3].results[5].stats:sd` number_not_in_quote: sd = 15.85 does not appear in its quote
- **fail** `tasks[3].results[6].stats:sd` number_not_in_quote: sd = 3.87 does not appear in its quote
- **fail** `tasks[3].results[7].stats:sd` number_not_in_quote: sd = 3.2 does not appear in its quote
- **fail** `tasks[3].results[8].stats:mean` number_not_in_quote: mean = 8.02 does not appear in its quote
- **fail** `tasks[3].results[8].stats:sd` number_not_in_quote: sd = 3.2 does not appear in its quote
- **fail** `tasks[3].arms` n_arm_exceeds_sample: sum of n_arm 3248 exceeds sample_size 1624
- **warn** `tasks[3].arms` baseline_ai_role: a no-AI reference arm has an AI role
- **warn** `estimates[E1_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Overall Quality', 'row': 'Mean', 'page': 4}
- **warn** `estimates[E1_main]` number_not_in_source_row: ci_low = 0.01 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E1_main]` number_not_in_source_row: ci_high = 0.33 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E1_main]` number_not_in_source_row: p_value = 0.032 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E1_main]` number_not_in_source_row: sd_ref = 0.72 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E1_main]` number_not_in_source_row: sd_treat = 0.79 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E1_d]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Overall Quality', 'row': 'Cohen’s d', 'page': 4}
- **warn** `estimates[E1_d]` number_not_in_source_row: mean_ref = 2.81 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E1_d]` number_not_in_source_row: mean_treat = 2.98 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E1_d]` number_not_in_source_row: sd_ref = 0.72 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E1_d]` number_not_in_source_row: sd_treat = 0.79 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E2_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Engaging', 'row': 'Mean', 'page': 4}
- **warn** `estimates[E2_main]` number_not_in_source_row: ci_low = 0.02 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E2_main]` number_not_in_source_row: ci_high = 0.39 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E2_main]` number_not_in_source_row: p_value = 0.027 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E2_main]` number_not_in_source_row: sd_ref = 0.83 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E2_main]` number_not_in_source_row: sd_treat = 0.9 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E2_d]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Engaging', 'row': 'Cohen’s d', 'page': 4}
- **warn** `estimates[E2_d]` number_not_in_source_row: mean_ref = 2.68 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E2_d]` number_not_in_source_row: mean_treat = 2.89 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E2_d]` number_not_in_source_row: sd_ref = 0.83 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E2_d]` number_not_in_source_row: sd_treat = 0.9 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E3_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Informative', 'row': 'Mean', 'page': 4}
- **warn** `estimates[E3_main]` number_not_in_source_row: ci_low = -0.02 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E3_main]` number_not_in_source_row: ci_high = 0.3 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E3_main]` number_not_in_source_row: p_value = 0.087 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E3_main]` number_not_in_source_row: sd_ref = 0.75 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E3_main]` number_not_in_source_row: sd_treat = 0.79 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E3_d]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Informative', 'row': 'Cohen’s d', 'page': 4}
- **warn** `estimates[E3_d]` number_not_in_source_row: mean_ref = 2.94 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E3_d]` number_not_in_source_row: mean_treat = 3.08 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E3_d]` number_not_in_source_row: sd_ref = 0.75 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E3_d]` number_not_in_source_row: sd_treat = 0.79 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E4_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'Sense of Control', 'row': 'partial η2', 'page': 5}
- **warn** `estimates[E4_main]` number_not_in_source_row: p_value = 0.007 is not in the cited row “partial η2” nor its SE row
- **warn** `estimates[E5_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'Intrinsic Motivation', 'row': 'partial η2', 'page': 5}
- **warn** `estimates[E5_main]` number_not_in_source_row: p_value = 0.004 is not in the cited row “partial η2” nor its SE row
- **warn** `estimates[E6_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'Feelings of Boredom', 'row': 'partial η2', 'page': 5}
- **warn** `estimates[E6_main]` number_not_in_source_row: p_value = 0.026 is not in the cited row “partial η2” nor its SE row
- **warn** `estimates[E7_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'Word Count', 'row': 'Mean', 'page': 8}
- **warn** `estimates[E7_main]` number_not_in_source_row: ci_low = 164.42 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E7_main]` number_not_in_source_row: ci_high = 198.09 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E7_main]` number_not_in_source_row: p_value = 0.001 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E7_main]` number_not_in_source_row: sd_ref = 74.69 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E7_main]` number_not_in_source_row: sd_treat = 154.26 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E7_d]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'Word Count', 'row': 'Cohen’s d', 'page': 8}
- **warn** `estimates[E7_d]` number_not_in_source_row: mean_ref = 108.51 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E7_d]` number_not_in_source_row: mean_treat = 289.76 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E7_d]` number_not_in_source_row: sd_ref = 74.69 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E7_d]` number_not_in_source_row: sd_treat = 154.26 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E8_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'Analytic Content', 'row': 'Mean', 'page': 8}
- **warn** `estimates[E8_main]` number_not_in_source_row: ci_low = 2.12 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E8_main]` number_not_in_source_row: ci_high = 7.75 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E8_main]` number_not_in_source_row: p_value = 0.001 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E8_main]` number_not_in_source_row: sd_ref = 23.48 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E8_main]` number_not_in_source_row: sd_treat = 16.1 is not in the cited row “Mean” nor its SE row
- **warn** `estimates[E8_d]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'Analytic Content', 'row': 'Cohen’s d', 'page': 8}
- **warn** `estimates[E8_d]` number_not_in_source_row: mean_ref = 63.11 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E8_d]` number_not_in_source_row: mean_treat = 68.05 is not in the cited row “Cohen’s d” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 12 of 12; outcomes 12 of 12
- estimands: 33 in both runs, 0 only here, 0 only in r2
- estimates: 45 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 15/16, arms 86/96
- design cells over 0 runs and the primary: 113 agree, 12 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('other',) (1)
- `tasks[0].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also human_review (1)
- `tasks[1].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also human_review (1)
- `tasks[2].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also human_review (1)
- `tasks[3].task_label`: 'writing_editing' by 2 of 3 readings; also None (1)
- `tasks[3].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 11 (1)
- `tasks[3].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also human_review (1)
- `tasks[3].arms[2].ai_role`: 'none' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[3].arms[2].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[3].arms[2].ai_measure`: None by 2 of 3 readings; also experimental_access (1)
- `tasks[3].arms[3].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also human_review (1)
- `tasks[3].arms[5].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also human_review (1)
