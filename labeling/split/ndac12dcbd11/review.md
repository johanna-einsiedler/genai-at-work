# Split extraction, a trial — An empirical investigation of the impact of ChatGPT on creativity (ndac12dcbd11)

Four passes run 2026-12-03 05:34 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 118,715 input and 119,054 output tokens, about $1.67. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Experiment 1 | Come up with a new toy for a child using three items (paper clips, water bottles, and paper bags). | MTurk participants | p. 2 ✓ “They were asked to use three items—paper clips, water bottles and paper bags— to come up with a new toy for a child between 5 and 11 years old” |
| T2 | Experiment 2A | Repurpose unused household items (an old tennis racket and a garden hose) and come up with a new way of using the products. | Prolific participants | p. 2 ✓ “they were asked to repurpose unused household items (an old tennis racket and a garden hose) and come up with a new way of using the products.” |
| T3 | Experiment 2B | Create a toy for a 7-year-old child using three items: a paper bag, a leftover construction brick and an unused fan. | Prolific participants | p. 3 ✓ “Prolific participants were asked to create a toy for a 7-year-old child using three items: a paper bag, a leftover construction brick and an unused fan.” |
| T4 | Experiment 3 | Come up with a creative idea for a dining table that did not exist on the market. | MTurk participants | p. 3 ✓ “The participants were instructed to use either ChatGPT or a Web search to come up with a creative idea for a dining table that did not exist on the market.” |
| T5 | Experiment 4 | Come up with one creative gift idea for a teenage girl, considering either two or six constraints. | Prolific participants | p. 4 ✓ “Prolific participants were assigned to one of the two website conditions and were asked to come up with one creative gift idea for a teenage girl.” |
| T6 | Experiment 5 | Submit one idea to repurpose two unused items (an old flashlight and a hair spray), with or without an empathetic backstory. | Prolific participants | p. 5 ✓ “read a scenario in which they were asked to submit one idea to repurpose two unused items (an old flashlight and a hair spray).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Web-search-assisted condition | Web-search-assisted condition (Google) | MTurk participants |  |  | p. 2 ✓ “By ‘Web search’, we mean traditional search engines—prior to the introduction of AI chatbot functionality such as Gemini.” |
| T1 | T1 |  |  | ChatGPT-assisted condition | ChatGPT-assisted condition | MTurk participants |  |  | p. 2 ✓ “Crucially, the participants were instructed to use either ChatGPT (the ChatGPT-assisted condition) or Google (the Web-search-assisted condition) to help them come up with their idea.” |
| C2 | T2 | yes | placebo_tool | Web-search-assisted condition | Web-search-assisted condition (Google) | Prolific participants | 291 | p. 6 ✓ “This resulted in a final sample of 291 participants (mean age, 39.80 years; 44% female) for analysis.” | p. 2 ✓ “those in the Web-search-assisted condition were told that they could use the Google search engine.” |
| C3 | T2 | yes | no_ai_concurrent | Human-only condition | Human-only condition (no external Web resources) | Prolific participants |  |  | p. 2 ✓ “Participants in the Human-only condition were not provided with any information about external Web resources; they were simply instructed to come up with a creative idea on their own.” |
| T2 | T2 |  |  | ChatGPT-assisted condition | ChatGPT-assisted condition | Prolific participants |  |  | p. 2 ✓ “Participants in the ChatGPT-assisted condition were told that they could use the ChatGPT website” |
| C4 | T3 | yes | no_ai_concurrent | Human-only condition | Human-only condition (no external Web resources) | Prolific participants | 200 | p. 3 ✓ “As in Experiment 2A, we asked the participants (n = 200; mean age, 41.68 years; 52% female) to submit one creative idea.” | p. 3 ✓ “In the Human-only condition, participants were instructed to respond to the task without using any external Web resources.” |
| T3 | T3 |  |  | ChatGPT-assisted condition | ChatGPT-assisted condition (interact with ChatGPT and modify) | Prolific participants |  |  | p. 3 ✓ “Participants in the ChatGPT-assisted condition were instructed to use the ChatGPT website.” |
| T4 | T3 |  |  | ChatGPT-only condition | ChatGPT-only condition (raw initial responses without human editing) | GPT-3.5 | 100 | p. 3 ✓ “For the ChatGPT-only condition, we requested 100 responses from GPT-3.5 by entering the instruction for the ideation task” | p. 3 ✓ “For the ChatGPT-only condition, we requested 100 responses from GPT-3.5 by entering the instruction for the ideation task on the ChatGPT website” |
| C5 | T4 | yes | placebo_tool | Web-search-assisted condition | Web-search-assisted condition | MTurk participants | 194 | p. 7 ✓ “194 participants (mean age, 43.11 years; 50% female) were retained for analysis.” | p. 7 ✓ “MTurk participants in the USA were randomly assigned to one of two experimental conditions: ChatGPT-assisted or Web-search-assisted.” |
| T5 | T4 |  |  | ChatGPT-assisted condition | ChatGPT-assisted condition | MTurk participants |  |  | p. 3 ✓ “The participants were instructed to use either ChatGPT or a Web search to come up with a creative idea for a dining table” |
| C6 | T5 | yes | placebo_tool | Web-search-assisted condition | Web-search-assisted condition | Prolific participants | 400 | p. 7 ✓ “This resulted in the intended sample of 400 participants (mean age, 38.72 years; 34% female) for analysis.” | p. 4 ✓ “Prolific participants were assigned to one of the two website conditions and were asked to come up with one creative gift idea for a teenage girl.” |
| T6 | T5 |  |  | ChatGPT-assisted condition | ChatGPT-assisted condition | Prolific participants |  |  | p. 4 ✓ “This experiment used a two (technology: ChatGPT-assisted versus Web-search-assisted) by two (level of constraint: Low versus High) survey design.” |
| C7 | T6 | yes | placebo_tool | Web-search-assisted condition | Web-search-assisted condition | Prolific participants | 383 | p. 8 ✓ “This resulted in a final sample of 383 participants (mean age, 40.24 years; 47% female) for analysis.” | p. 4 ✓ “assigned to either the ChatGPT-assisted or the Web-search-assisted condition.” |
| T7 | T6 |  |  | ChatGPT-assisted condition | ChatGPT-assisted condition | Prolific participants |  |  | p. 4 ✓ “T o test our prediction, we ran an experiment using a two (technology: ChatGPT-assisted versus Web-search-assisted) by two (empathy: Baseline versus High) between-participants design.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Creativity | Creativity score | 1-7 scale | up | performance | rating | productivity_quality | output | averaged items by external judges | p. 2 ✓ “Their submitted ideas were later rated by external judges on originality and appropriateness sub-dimensions, which were averaged to compute the overall creativity score.” |
| O_Originality | Originality score | 1-7 scale | up | performance | rating | productivity_quality | output | rated on three items by external judges | p. 6 ✓ “Each idea was evaluated using three items for originality (original/innovative/creative; 1, not at all; 4, neutral; 7, very much)” |
| O_Appropriateness | Appropriateness score | 1-7 scale | up | performance | rating | productivity_quality | output | rated on three items by external judges | p. 6 ✓ “and three items for appropriateness (practical/effective/useful; 1, not at all; 4, neutral; 7, very much).” |
| O_Creativity_Expert | Creativity score (expert judges) | 1-7 scale | up | performance | rating | productivity_quality | output | rated by expert judges on originality and appropriateness | p. 6 ✓ “These expert judges evaluated all ideas in terms of creativity using an item for originality (1, not at all original/innovative/creative; 7, very original/innovative/creative) and another item for appropriateness” |
| O_Top_Creativity | Percentage of ideas with top-ranked creativity scores | % | up | performance | pass_rate | productivity_quality | output | percentage of ideas reaching top creativity scores | p. 2 ✓ “Additional analyses revealed that the ChatGPT-assisted condition not only had a higher average creativity score but also had a higher percentage of the ideas with top-ranked creativity scores” |
| O_Num_Ideas | Number of ideas generated | count | up | performance | output_count | productivity_time | worker | count of ideas submitted | p. 6 ✓ “The participants entered around 1.69 ideas on average, and there was no difference in the number of ideas entered between the ChatGPT-assisted and the Web-search-assisted condition” |
| O_Incrementally_New | Incrementally new ideas | categorical rating | up | performance | rating | productivity_quality | output | expert judges classified the ideas as incrementally new | p. 3 ✓ “Expert judges scored ideas as not new at all, incrementally new (that is, providing new combinations of existing ideas) or radically new (that is, going beyond mere new combinations to truly new ideas)” |
| O_Radically_New | Radically new ideas | categorical rating | up | performance | rating | productivity_quality | output | expert judges classified the ideas as radically new | p. 3 ✓ “Analysis of expert judges’ ratings revealed that ChatGPT is particularly effective at generating incrementally new ideas but less effective at generating radically new ideas” |
| O_Exposition_Aid | Idea exposition aid | 1-7 scale | up | subjective |  | secondary_outcome | worker | self-reported on a scale | p. 3 ✓ “we measured our first theoretical mediator by asking them the degree to which they felt that idea exposition was possible through the use of ChatGPT” |
| O_Articulateness | Idea articulateness | 1-7 scale | up | performance | rating | productivity_quality | output | rated by external judges on 5 items | p. 3 ✓ “we also asked these judges to rate how articulate each idea seemed” |
| O_Articulateness_Expert | Idea articulateness (expert) | 1-7 scale | up | performance | rating | productivity_quality | output | rated by expert judges on a scale | p. 6 ✓ “Additionally, these expert judges scored each idea in terms of articulateness (1, low in articulateness; 7, very articulate) and verbosity (1, used appropriate number of words; 7, used more words than necessary).” |
| O_Consider_Aspects | Considered important aspects | scale | up | subjective |  | secondary_outcome | worker | self-reported on three items | p. 7 ✓ “the extent to which ChatGPT (or Web search) helped them consider important aspects of a dining table (three items; α = 0.97)” |
| O_Conversation | Perception of having a conversation | scale | up | subjective |  | secondary_outcome | worker | self-reported on three items | p. 4 ✓ “We also tested for and ruled out potential alternative explanations, such as the perception of having a conversation, task engagement or affect” |
| O_Engagement | Task engagement | scale | up | subjective |  | secondary_outcome | worker | self-reported on three items | p. 4 ✓ “We also tested for and ruled out potential alternative explanations, such as the perception of having a conversation, task engagement or affect” |
| O_Affect | Affect | PANAS scale | up | subjective |  | secondary_outcome | worker | self-reported using the PANAS scale | p. 4 ✓ “We also tested for and ruled out potential alternative explanations, such as the perception of having a conversation, task engagement or affect” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_Creativity | full sample |  | ai_vs_no_ai |  | Table 1 | In Experiment 1, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for full sample. | p. 2 ✓ “ideas from the ChatGPT-assisted condition received higher creativity ratings than those from the” |
| E2 | T1 | T1 vs C | O_Originality | full sample |  | ai_vs_no_ai |  |  | In Experiment 1, ChatGPT-assisted condition versus Web-search-assisted condition on Originality score, for full sample. | p. 2 ✓ “both originality ... and appropriateness ... scores were higher in the ChatGPT-assisted condition than in the Web-search-assisted condition” |
| E3 | T1 | T1 vs C | O_Appropriateness | full sample |  | ai_vs_no_ai |  |  | In Experiment 1, ChatGPT-assisted condition versus Web-search-assisted condition on Appropriateness score, for full sample. | p. 2 ✓ “both originality ... and appropriateness ... scores were higher in the ChatGPT-assisted condition than in the Web-search-assisted condition” |
| E4 | T1 | T1 vs C | O_Top_Creativity | full sample |  | ai_vs_no_ai |  |  | In Experiment 1, ChatGPT-assisted condition versus Web-search-assisted condition on Percentage of ideas with top-ranked creativity scores, for full sample. | p. 2 ✓ “Additional analyses revealed that the ChatGPT-assisted condition not only had a higher average creativity score but also had a higher percentage of the ideas with top-ranked creativity scores” |
| E5 | T1 | T1 vs C | O_Creativity_Expert | full sample |  | ai_vs_no_ai |  |  | In Experiment 1, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score (expert judges), for full sample. | p. 2 ✓ “The results were highly consistent with those from the judges in the online participation pool (MChatGPT-assisted = 3.06, s.d. = 1.40 versus MWeb-search-assisted = 2.65, s.d. = 0.98” |
| E6 | T1 | T1 vs C | O_Num_Ideas | full sample |  | ai_vs_no_ai |  |  | In Experiment 1, ChatGPT-assisted condition versus Web-search-assisted condition on Number of ideas generated, for full sample. | p. 6 ✓ “there was no difference in the number of ideas entered between the ChatGPT-assisted and the Web-search-assisted condition” |
| E7 | T2 | T2 vs C2 | O_Creativity | full sample |  | ai_vs_no_ai |  | Table 1 | In Experiment 2A, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for full sample. | p. 2 ✓ “ideas submitted by participants in the ChatGPT-assisted condition were rated as more creative ... than those in the Web-search-assisted condition” |
| E8 | T2 | T2 vs C3 | O_Creativity | full sample |  | ai_vs_no_ai |  | Table 1 | In Experiment 2A, ChatGPT-assisted condition versus Human-only condition on Creativity score, for full sample. | p. 2 ✓ “ideas submitted by participants in the ChatGPT-assisted condition were rated as more creative ... than those in the ... Human-only condition” |
| E9 | T2 | T2 vs C2 | O_Creativity_Expert | full sample |  | ai_vs_no_ai |  |  | In Experiment 2A, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score (expert judges), for full sample. | p. 2 ✓ “Ideas from the ChatGPT-assisted condition were rated as more creative than those from the Web-search-assisted condition” |
| E10 | T2 | T2 vs C3 | O_Creativity_Expert | full sample |  | ai_vs_no_ai |  |  | In Experiment 2A, ChatGPT-assisted condition versus Human-only condition on Creativity score (expert judges), for full sample. | p. 2 ✓ “although they were not significantly more creative than those from the Human-only condition” |
| E11 | T3 | T3 vs C4 | O_Creativity | full sample |  | ai_vs_no_ai |  | Table 1 | In Experiment 2B, ChatGPT-assisted condition versus Human-only condition on Creativity score, for full sample. | p. 3 ✓ “ideas submitted by participants in the ChatGPT-assisted condition were rated as more creative (MChatGPT-assisted = 4.84, s.d. = 0.47) than those from participants in the Human-only condition” |
| E12 | T3 | T4 vs C4 | O_Creativity | full sample |  | ai_vs_no_ai |  | Table 1 | In Experiment 2B, ChatGPT-only condition versus Human-only condition on Creativity score, for full sample. | p. 3 ✓ “ideas from the ChatGPT-only condition were rated as more creative (MChatGPT-only = 4.83, s.d. = 0.40) than those from the Human-only condition” |
| E13 | T3 | T4 vs T3 | O_Creativity | full sample |  | ai_vs_ai |  | Table 1 | In Experiment 2B, ChatGPT-only condition versus ChatGPT-assisted condition on Creativity score, for full sample. | p. 3 ✓ “we found no credible evidence of a difference between the creativity ratings in the ChatGPT-assisted condition ... and those in the ChatGPT-only condition” |
| E14 | T3 | T3 vs C4 | O_Creativity_Expert | full sample |  | ai_vs_no_ai |  |  | In Experiment 2B, ChatGPT-assisted condition versus Human-only condition on Creativity score (expert judges), for full sample. | p. 3 ✓ “This pattern of findings was replicated when expert judges’ scores were used for the analysis (M ChatGPT-assisted = 3.85 versus MHuman-only = 2.67” |
| E15 | T3 | T4 vs C4 | O_Creativity_Expert | full sample |  | ai_vs_no_ai |  |  | In Experiment 2B, ChatGPT-only condition versus Human-only condition on Creativity score (expert judges), for full sample. | p. 3 ✓ “MChatGPT-only = 3.87 versus MHuman-only = 2.67” |
| E16 | T3 | T3 vs C4 | O_Incrementally_New | full sample |  | ai_vs_no_ai |  |  | In Experiment 2B, ChatGPT-assisted condition versus Human-only condition on Incrementally new ideas, for full sample. | p. 3 ✓ “Analysis of expert judges’ ratings revealed that ChatGPT is particularly effective at generating incrementally new ideas but less effective at generating radically new ideas” |
| E17 | T3 | T3 vs C4 | O_Radically_New | full sample |  | ai_vs_no_ai |  |  | In Experiment 2B, ChatGPT-assisted condition versus Human-only condition on Radically new ideas, for full sample. | p. 3 ✓ “Analysis of expert judges’ ratings revealed that ChatGPT is particularly effective at generating incrementally new ideas but less effective at generating radically new ideas” |
| E18 | T4 | T5 vs C5 | O_Creativity | full sample |  | ai_vs_no_ai |  | Table 1, Fig. 1 | In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for full sample. | p. 3 ✓ “Replicating the previous findings, the ideas from the ChatGPT-assisted (versus Web-search-assisted) condition were rated as more creative” |
| E19 | T4 | T5 vs C5 | O_Exposition_Aid | full sample |  | ai_vs_no_ai |  | Fig. 1 | In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Idea exposition aid, for full sample. | p. 3 ✓ “participants reported that ChatGPT (versus Web search) enabled idea exposition to a greater extent” |
| E20 | T4 | T5 vs C5 | O_Articulateness | full sample |  | ai_vs_no_ai |  | Fig. 1 | In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Idea articulateness, for full sample. | p. 4 ✓ “which in turn improved the external judges’ ratings of the extent to which the submitted ideas were articulate” |
| E21 | T4 | T5 vs C5 | O_Creativity_Expert | full sample |  | ai_vs_no_ai |  |  | In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score (expert judges), for full sample. | p. 4 ✓ “The significant indirect effect was replicated when we repeated the analyses using expert judges’ ratings” |
| E22 | T4 | T5 vs C5 | O_Articulateness_Expert | full sample |  | ai_vs_no_ai |  |  | In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Idea articulateness (expert), for full sample. | p. 4 ✓ “The significant indirect effect was replicated when we repeated the analyses using expert judges’ ratings” |
| E23 | T4 | T5 vs C5 | O_Consider_Aspects | full sample |  | ai_vs_no_ai |  |  | In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Considered important aspects, for full sample. | p. 4 ✓ “We also tested for and ruled out potential alternative explanations, such as the perception of having a conversation, task engagement or affect” |
| E24 | T4 | T5 vs C5 | O_Conversation | full sample |  | ai_vs_no_ai |  |  | In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Perception of having a conversation, for full sample. | p. 4 ✓ “We also tested for and ruled out potential alternative explanations, such as the perception of having a conversation, task engagement or affect” |
| E25 | T4 | T5 vs C5 | O_Engagement | full sample |  | ai_vs_no_ai |  |  | In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Task engagement, for full sample. | p. 4 ✓ “We also tested for and ruled out potential alternative explanations, such as the perception of having a conversation, task engagement or affect” |
| E26 | T4 | T5 vs C5 | O_Affect | full sample |  | ai_vs_no_ai |  |  | In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Affect, for full sample. | p. 4 ✓ “We also tested for and ruled out potential alternative explanations, such as the perception of having a conversation, task engagement or affect” |
| E27 | T5 | T6 vs C6 | O_Creativity | full sample |  | ai_vs_no_ai |  |  | In Experiment 4, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for full sample. | p. 4 ✓ “A 2 × 2 ANOVA on creativity score revealed a significant main effect of ChatGPT (F 1,396 = 5.06, P = 0.025, η p 2 = 0.01).” |
| E28 | T5 | T6 vs C6 | O_Creativity | High constraints |  | ai_vs_no_ai |  | Table 1 | In Experiment 4, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for High constraints. | p. 4 ✓ “participants in the ChatGPT-assisted (versus Web-search-assisted) condition were rated as more creative in both the High constraint conditions” |
| E29 | T5 | T6 vs C6 | O_Creativity | Low constraints |  | ai_vs_no_ai |  | Table 1 | In Experiment 4, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for Low constraints. | p. 4 ✓ “and the Low constraint conditions” |
| E30 | T5 | T6 vs C6 | O_Creativity | High constraints vs Low constraints |  | interaction |  |  | In Experiment 4, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for High constraints vs Low constraints. | p. 4 ✓ “The main effect of the constraint level ... and the interaction ... were not significant.” |
| E31 | T5 | T6 vs C6 | O_Creativity_Expert | full sample |  | ai_vs_no_ai |  |  | In Experiment 4, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score (expert judges), for full sample. | p. 4 ✓ “A robustness check using expert judges again revealed highly similar results (MChatGPT-assisted = 3.30, s.d. = 1.01 versus MWeb-search-assisted = 2.95” |
| E32 | T6 | T7 vs C7 | O_Creativity | full sample |  | ai_vs_no_ai |  |  | In Experiment 5, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for full sample. | p. 5 ✓ “A 2 × 2 ANOVA on creativity score revealed a significant main effect of technology manipulation (F 1,379 = 49.26” |
| E33 | T6 | T7 vs C7 | O_Creativity | High empathy |  | ai_vs_no_ai |  | Table 1 | In Experiment 5, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for High empathy. | p. 5 ✓ “ChatGPT led to an increase in creativity regardless of whether the task was expected to require a high level of empathy” |
| E34 | T6 | T7 vs C7 | O_Creativity | Baseline empathy |  | ai_vs_no_ai |  | Table 1 | In Experiment 5, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for Baseline empathy. | p. 5 ✓ “or not (M ChatGPT-assisted = 4.29, s.d. = 0.68 versus MWeb-search-assisted = 3.45” |
| E35 | T6 | T7 vs C7 | O_Creativity | High empathy vs Baseline empathy |  | interaction |  |  | In Experiment 5, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for High empathy vs Baseline empathy. | p. 5 ✓ “The main effect of the empathy manipulation ... and the interaction (F1,379 = 1.34, P = 0.248, η p 2 < 0.01) were not significant.” |
| E36 | T6 | T7 vs C7 | O_Creativity_Expert | full sample |  | ai_vs_no_ai |  |  | In Experiment 5, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score (expert judges), for full sample. | p. 5 ✓ “The findings were again replicated when the data were coded by expert judges” |

## b. The exhibits as printed

### Table 1 (p. 5) — Table 1 | Summary statistics

Cells found on the page: 60/60 (table_cells).

| Experiment | Condition | Mean | s.d. | Statistic | P | Cohen’s d | 95% CI |
|---|---|---|---|---|---|---|---|
| 1 | ChatGPT-assisted | 4.28 | 0.81 | t231 = 3.68 | 2.87 × 10−4 | 0.49 | (0.22, 0.75) |
|  | Web-search-assisted | 3.89 | 0.80 |  |  |  |  |
| 2A | ChatGPT-assisted | 4.56 | 0.75 |  |  |  |  |
|  | Web-search-assisted | 3.98 | 0.94 | t288 = 4.97 | 1.16 × 10−6 | 0.71 | (0.42, 1.00) |
|  | Human-only | 4.11 | 0.74 | t288 = 3.85 | 1.45 × 10−4 | 0.56 | (0.27, 0.85) |
| 2B | ChatGPT-assisted | 4.84 | 0.47 | t297 = 13.30 | 5.56 × 10−32 | 1.88 | (1.56, 2.20) |
|  | ChatGPT-only | 4.83 | 0.40 | t297 = 13.21 | 1.18 × 10−31 | 1.88 | (1.56, 2.20) |
|  | Human-only | 3.66 | 0.89 |  |  |  |  |
| 3 | ChatGPT-assisted | 4.60 | 0.72 | t192 = 2.59 | 1.03 × 10−2 | 0.37 | (0.09, 0.66) |
|  | Web-search-assisted | 4.35 | 0.59 |  |  |  |  |
| 4 | ChatGPT-assisted × High constraints | 4.73 | 0.66 | t396 = 2.25 | 2.51 × 10−2 | 0.32 | (0.04, 0.60) |
|  | Web-search-assisted × High constraints | 4.53 | 0.68 |  |  |  |  |
|  | ChatGPT-assisted × Low constraints | 4.62 | 0.57 | t396 = 2.40 | 1.68 × 10−2 | 0.34 | (0.06, 0.63) |
|  | ChatGPT-assisted × Low constraints | 4.40 | 0.61 |  |  |  |  |
| 5 | ChatGPT-assisted × High empathy | 4.47 | 0.73 | t379 = 5.26 | 2.44 × 10−7 | 0.77 | (0.48, 1.07) |
|  | Web-search-assisted × High empathy | 3.83 | 0.97 |  |  |  |  |
|  | ChatGPT-assisted × Baseline empathy | 4.29 | 0.68 | t379 = 7.02 | 1.04 × 10−11 | 1.01 | (0.72, 1.30) |
|  | Web-search-assisted × Baseline empathy | 3.45 | 0.96 |  |  |  |  |

*Notes:* Two-sided t-tests were performed without adjustments made for multiple comparisons.

### Fig. 1 (p. 4) — Fig. 1 | Process evidence. A serial mediation model demonstrates that the effect of ChatGPT on creativity is mediated by idea exposition aid and idea articulateness (Experiment 3). The mediation model was tested using the lavaan package (version 0.6.12) for R with 5,000 bootstrap samples. Two-sided Z-tests were performed to test the significance of the coefficients. Path c denotes the total effect, and path c′ denotes the direct effect.

The figure shows the coefficients, significance levels, and confidence intervals of a serial mediation model analyzing paths between ChatGPT usage, idea exposition aid, idea articulateness, and creativity.

| label | value |
|---|---|
| Path from ChatGPT (versus Web search) to Idea exposition aid | β = 2.2 2, Z = 8.6 5 P < 0 . 001 95 % CI, (1. 71 , 2.7 2) |
| Path from Idea exposition aid to Idea articulateness | β = 0.2 7, Z = 2.0 8 P = 0.0 38 95 % CI, (0. 01 , 0.5 2) |
| Path from ChatGPT (versus Web search) to Idea articulateness | β = 0.0 7, Z = 2.2 3 P = 0.0 26 95 % CI, (0. 01 , 0.1 3) |
| Direct effect path c' | c’ : β = –0.0 4, Z = –0 . 58 P = 0.5 60 95 % CI, (–0.1 6, 0.0 9) |
| Path from Idea exposition aid to Creativity | β = –0.0 1, Z = –0 . 66 P = 0.5 07 95 % CI, (–0.0 4, 0.0 2) |
| Path from Idea articulateness to Creativity | β = 0.7 3, Z = 19 .13 P < 0.0 00 1 95 % CI, (0. 65 , 0.8 0) |
| Total effect path c | c: β = 0.2 4, Z = 2.5 8 P = 0.0 10 95 % CI, (0. 06 , 0.4 3) |

Numbers found on the page: 7/7.

### Numbers stated in the text

- p. 1 ✓ “To explore this question, we surveyed lay individuals (n = 100) and discovered that they remain somewhat sceptical about the effectiveness of AI chatbots in creative tasks (Supplementary Note A).” — Sample size of lay individuals surveyed
- p. 1 ✓ “Specifically, although many acknowledge the utility of chatbots in translating languages (74%), programming (46%) and professional writing (24.2%), only a small fraction (7%) see value in their use for generating creative ideas.” — Percentage of individuals seeing value in chatbots
- p. 2 ✓ “In fact, our pilot survey revealed that, when faced with a problem requiring creative thinking, a vast majority (68%) of lay consumers seek assistance from online resources such as Google (Supplementary Note B).” — Percentage of consumers seeking online assistance
- p. 2 ✓ “We recruited MTurk participants (n = 233; mean age, 42.29 years; 52% female) and had them engage in a creative idea contest adapted from prior creativity research 13.” — Sample size and demographics of MTurk participants
- p. 2 ✓ “The participants’ responses from the ChatGPT-assisted condition and the Web-search-assisted condition were evaluated by external judges hired from the same population (n = 331; see Methods for more information), following prior research30.” — Sample size of external judges
- p. 2 ✗ “The results revealed that ideas from the ChatGPT-assisted condition received higher creativity ratings than those from the Web-search-assisted condition (mean for the ChatGPT-assisted condition (MChatGPT-assisted) = 4.28, s.d. = 0.81 versus MWeb-search-assisted = 3.89, s.d. = 0.80; two-sided t -test: t231 = 3.68; P = 2.87 × 10−4 ; Cohen’s d = 0.49; 95% confidence interval (CI), (0.22, 0.75)).” — Creativity ratings comparison between conditions
- p. 2 ✓ “Prolific participants (n = 291; mean age, 39.80 years; 44% female) were randomly assigned to one of the three conditions.” — Sample size and demographics for Experiment 2A
- p. 2 ✓ “Each idea was evaluated by external judges hired from the same population pool (n = 232; mean age, 44.53 years; 54% female).” — Sample size and demographics of external judges
- p. 3 ✓ “As in Experiment 2A, we asked the participants (n = 200; mean age, 41.68 years; 52% female) to submit one creative idea.” — Sample size and demographics for Experiment 2B
- p. 3 ✓ “For the ChatGPT-only condition, we requested 100 responses from GPT-3.5 by entering the instruction for the ideation task on the ChatGPT website, following prior research5: the initial responses were simply collected without editing.” — Number of GPT-3.5 responses collected
- p. 3 ✓ “Indeed, this was confirmed in our main experiment; the majority of participants (98.04%) reported having used GPT-3.5.” — Percentage of participants using GPT-3.5
- p. 3 ✓ “After all ideas were collected, these ideas were evaluated by external judges hired from Prolific (n = 241; mean age, 42.27 years; 56% female).” — Sample size and demographics of external judges
- p. 3 ✓ “To test this idea, we randomly assigned MTurk participants (n = 194; mean age, 43.11 years; 50% female) to either the ChatGPT-assisted or the Web-search-assisted condition.” — Sample size and demographics for Experiment 3
- p. 3 ✓ “Later, ideas were evaluated by external judges hired from MTurk (n = 158; mean age, 43.11 years; 50% female).” — Sample size and demographics of external judges
- p. 3 ✓ “Replicating the previous findings, the ideas from the ChatGPT-assisted (versus Web-search-assisted) condition were rated as more creative (M ChatGPT-assisted = 4.60, s.d. = 0.72 versus MWeb-search-assisted = 4.35, s.d. = 0.59; t192 = 2.59; P = 0.010; d = 0.37; 95% CI, (0.09, 0.66)).” — Creativity ratings in Experiment 3
- p. 4 ✓ “A serial mediation analysis confirmed that the effect of ChatGPT on creativity was mediated by idea exposition aid and idea articulateness (indirect effect, 0.11; 95% 5,000 bootstrap CI, (0.01, 0.22)).” — Indirect effect in serial mediation analysis
- p. 4 ✓ “The creativity of each idea was evaluated by external judges recruited from Prolific (n = 321; mean age, 43.45 years; 51% female).” — Sample size and demographics of external judges
- p. 5 ✓ “Ideas were evaluated by external judges from the same population pool (n = 310; mean age, 43.68 years; 59% female).” — Sample size and demographics of external judges
- p. 5 ✓ “ChatGPT led to an increase in creativity regardless of whether the task was expected to require a high level of empathy (M ChatGPT-assisted = 4.47, s.d. = 0.73 versus MWeb-search-assisted = 3.83, s.d. = 0.97; t379 = 5.26; P = 2.44 × 10−7 ; d = 0.77; 95% CI, (0.48, 1.07)) or not (M ChatGPT-assisted = 4.29, s.d. = 0.68 versus MWeb-search-assisted = 3.45, s.d. = 0.96; t379 = 7.02; P = 1.04 × 10−11 ; d = 1.01; 95% CI, (0.72, 1.30)).” — Creativity ratings in Experiment 5
- p. 6 ✓ “After we removed 27 participants who provided non-sensical responses, 233 participants (mean age, 42.29 years; 52% female) were retained for analysis.” — Exclusions and final sample size in Experiment 1
- p. 6 ✓ “The participants entered around 1.69 ideas on average, and there was no difference in the number of ideas entered between the ChatGPT-assisted and the Web-search-assisted condition (t231 = 1.42, P = 0.149, d = 0.19).” — Average number of ideas entered by participants
- p. 6 ✓ “The ideas submitted by the participants were evaluated by external judges recruited from the same population as the participants (MTurk; n = 331; mean age, 43.11 years; 57% female).” — Sample size and demographics of external judges
- p. 6 ✓ “We requested 300 responses, and 298 complete responses were recorded at the end of data collection.” — Number of requested and recorded responses
- p. 7 ✓ “This resulted in a final sample of 291 participants (mean age, 39.80 years; 44% female) for analysis.” — Final sample size and demographics for Experiment 2A
- p. 7 ✓ “External judges recruited from Prolific (n = 232; mean age, 44.53 years; 54% female) rated the creativity of each idea using the same six-item scale used in Experiment 1, and the creativity score for each idea was computed by averaging the six items as in the previous experiment (α = 0.93).” — External judges sample and scale reliability
- p. 7 ✓ “We concluded data collection upon reaching our target of 200 responses (mean age, 41.68 years; 52% female) from Prolific and 100 responses from ChatGPT-3.5.” — Target response counts reached for Experiment 2B
- p. 7 ✓ “After we removed 1 participant who provided non-sensical responses and 13 participants who failed the attention check, 194 participants (mean age, 43.11 years; 50% female) were retained for analysis.” — Final sample size and demographics for Experiment 3
- p. 7 ✓ “External judges (n = 158; mean age, 43.11 years; 50% female) rated the creativity of each idea using the same six-item scale used in Experiment 1 (α = 0.77).” — External judges and scale reliability for Experiment 3
- p. 7 ✓ “After all participants submitted their ideas, we measured our first theoretical mediator (idea exposition aid) by asking them the degree to which idea exposition was possible through the use of ChatGPT (or Web search) (three items; α = 0.98).” — Scale reliability for idea exposition aid
- p. 7 ✓ “This resulted in the intended sample of 400 participants (mean age, 38.72 years; 34% female) for analysis.” — Final sample size and demographics for Experiment 4
- p. 7 ✓ “External judges (n = 321; mean age, 43.45 years; 51% female) rated the creativity of each idea using the same six-item scale used in Experiment 1 (α = 0.79).” — External judges and scale reliability for Experiment 4
- p. 8 ✓ “This resulted in a final sample of 383 participants (mean age, 40.24 years; 47% female) for analysis.” — Final sample size and demographics for Experiment 5
- p. 8 ✓ “External judges (n = 310; mean age, 43.68 years; 59% female) rated the creativity of each idea using the same six-item scale used in Experiment 1 (α = 0.92).” — External judges and scale reliability for Experiment 5
- p. 10 ✓ “In Experiment 1, 1021 individuals clicked the survey link and 260 finished the survey.” — Participant retention in Experiment 1
- p. 10 ✓ “In Experiment 2A, 395 individuals clicked the survey link and 298 finished the survey.” — Participant retention in Experiment 2A
- p. 10 ✓ “In Experiment 2B, 356 clicked the survey link and 216 finished the survey.” — Participant retention in Experiment 2B
- p. 10 ✓ “In Experiment 3, 479 clicked the survey link and 208 finished the survey.” — Participant retention in Experiment 3
- p. 10 ✓ “In Experiment 4, 542 clicked the survey link and 405 finished the survey.” — Participant retention in Experiment 4
- p. 10 ✓ “In Experiment 5, 554 clicked the survey link and 394 finished the survey.” — Participant retention in Experiment 5
- p. 10 ✓ “This resulted in removing 27 participants in Experiment 1, 7 in Experiment 2A, 14 in Experiment 3, 5 in Experiment 4, and 11 in Experiment 5.” — Number of participants excluded from each experiment

## c. The estimates mapped to the estimands

### E1 — In Experiment 1, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | Table 1, col Cohen’s d, row 1 \| ChatGPT-assisted | Raw standardized difference |  | 3.89 | 0.8 |  | 4.28 | 0.81 |  | 0.49 | 0.49 | standardized_difference | SDs |  | [0.22, 0.75] | 0.000287 | 2.87 × 10−4 | t231 = 3.68 |  | p. 5 ✓ “1 \| ChatGPT-assisted \| 4.28 \| 0.81 \| t231 = 3.68 \| 2.87 × 10−4 \| 0.49 \| (0.22, 0.75)” | p. 2 ✓ “mean for the ChatGPT-assisted condition (MChatGPT-assisted) = 4.28, s.d. = 0.81 versus MWeb-search-assisted = 3.89, s.d. = 0.80; two-sided t -test: t231 = 3.68; P = 2.87 × 10−4 ; Cohen’s d = 0.49; 95% confidence interval (CI), (0.22, 0.75)” |

*Why est_E1 is the main estimate:* This is the primary effect of the tool in Experiment 1.

### E2 — In Experiment 1, ChatGPT-assisted condition versus Web-search-assisted condition on Originality score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | text | Standardized difference |  |  |  |  |  |  |  | 0.45 | 0.45 | standardized_difference | SDs |  | [0.18, 0.71] | 0.000823 | 8.23 × 10−4 | t231 = 3.39 |  | p. 2 ✓ “originality (t231 = 3.39; P = 8.23 × 10−4 ; d = 0.45; 95% CI, (0.18, 0.71))” |  |

*Why est_E2 is the main estimate:* Reports the effect on a sub-dimension of creativity.

### E3 — In Experiment 1, ChatGPT-assisted condition versus Web-search-assisted condition on Appropriateness score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | text | Standardized difference |  |  |  |  |  |  |  | 0.46 | 0.46 | standardized_difference | SDs |  | [0.2, 0.72] | 0.00058 | 5.80 × 10−4 | t231 = 3.49 |  | p. 2 ✓ “appropriateness (t 231 = 3.49; P = 5.80 × 10−4 ; d = 0.46; 95% CI, (0.20, 0.72))” |  |

*Why est_E3 is the main estimate:* Reports the effect on a sub-dimension of creativity.

### E4 — In Experiment 1, ChatGPT-assisted condition versus Web-search-assisted condition on Percentage of ideas with top-ranked creativity scores, for full sample.

*No estimate mapped.*

### E5 — In Experiment 1, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score (expert judges), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | text | Standardized difference |  | 2.65 | 0.98 |  | 3.06 | 1.4 |  | 0.34 | 0.34 | standardized_difference | SDs |  | [0.08, 0.61] | 0.01 | 0.010 | t231 = 2.61 |  | p. 2 ✓ “(MChatGPT-assisted = 3.06, s.d. = 1.40 versus MWeb-search-assisted = 2.65, s.d. = 0.98; t231 = 2.61; P = 0.010; d = 0.34; 95% CI, (0.08, 0.61))” |  |

*Why est_E5 is the main estimate:* Described as a robustness check scored by expert judges.

### E6 — In Experiment 1, ChatGPT-assisted condition versus Web-search-assisted condition on Number of ideas generated, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | text | Standardized difference |  |  |  |  |  |  |  | 0.19 | 0.19 | standardized_difference | SDs |  |  | 0.149 | 0.149 | t231 = 1.42 |  | p. 6 ✓ “there was no difference in the number of ideas entered between the ChatGPT-assisted and the Web-search-assisted condition (t231 = 1.42, P = 0.149, d = 0.19)” |  |

*Why est_E6 is the main estimate:* A check on the quantity of ideas generated.

### E7 — In Experiment 2A, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Table 1, col Cohen’s d, row 2A \| Web-search-assisted | Raw standardized difference |  | 3.98 | 0.94 |  | 4.56 | 0.75 |  | 0.71 | 0.71 | standardized_difference | SDs |  | [0.42, 1.0] | 1.16e-06 | 1.16 × 10−6 | t288 = 4.97 |  | p. 5 ✓ “2A \| Web-search-assisted \| 3.98 \| 0.94 \| t288 = 4.97 \| 1.16 × 10−6 \| 0.71 \| (0.42, 1.00)” |  |

*Why est_E7 is the main estimate:* Primary comparison against the Web-search baseline in Experiment 2A.

### E8 — In Experiment 2A, ChatGPT-assisted condition versus Human-only condition on Creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | Table 1, col Cohen’s d, row 2A \| Human-only | Raw standardized difference |  | 4.11 | 0.74 |  | 4.56 | 0.75 |  | 0.56 | 0.56 | standardized_difference | SDs |  | [0.27, 0.85] | 0.000145 | 1.45 × 10−4 | t288 = 3.85 |  | p. 5 ✓ “2A \| Human-only \| 4.11 \| 0.74 \| t288 = 3.85 \| 1.45 × 10−4 \| 0.56 \| (0.27, 0.85)” |  |

*Why est_E8 is the main estimate:* Primary comparison against the human-only baseline in Experiment 2A.

### E9 — In Experiment 2A, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score (expert judges), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | text | Standardized difference |  |  |  |  |  |  |  | 0.50 | 0.5 | standardized_difference | SDs |  | [0.22, 0.79] | 0.000522 | 5.22 × 10−4 | t 288 = 3.51 |  | p. 2 ✓ “Ideas from the ChatGPT-assisted condition were rated as more creative than those from the Web-search-assisted condition (t 288 = 3.51; P = 5.22 × 10−4 ; d = 0.50; 95% CI, (0.22, 0.79); Bayes factor, 33.3)” |  |

*Why est_E9 is the main estimate:* Robustness check with expert judges.

### E10 — In Experiment 2A, ChatGPT-assisted condition versus Human-only condition on Creativity score (expert judges), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | text | Standardized difference |  |  |  |  |  |  |  | 0.26 | 0.26 | standardized_difference | SDs |  | [-0.03, 0.54] | 0.075 | 0.075 | t288 = 1.79 |  | p. 2 ✓ “although they were not significantly more creative than those from the Human-only condition (t288 = 1.79; P = 0.075; d = 0.26; 95% CI, (−0.03, 0.54); Bayes factor, 0.71” |  |

*Why est_E10 is the main estimate:* Robustness check with expert judges.

### E11 — In Experiment 2B, ChatGPT-assisted condition versus Human-only condition on Creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | Table 1, col Cohen’s d, row 2B \| ChatGPT-assisted | Raw standardized difference |  | 3.66 | 0.89 |  | 4.84 | 0.47 |  | 1.88 | 1.88 | standardized_difference | SDs |  | [1.56, 2.2] | 5.56e-32 | 5.56 × 10−32 | t297 = 13.30 |  | p. 5 ✓ “2B \| ChatGPT-assisted \| 4.84 \| 0.47 \| t297 = 13.30 \| 5.56 × 10−32 \| 1.88 \| (1.56, 2.20)” |  |

*Why est_E11 is the main estimate:* Primary comparison against human-only baseline.

### E12 — In Experiment 2B, ChatGPT-only condition versus Human-only condition on Creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | Table 1, col Cohen’s d, row 2B \| ChatGPT-only | Raw standardized difference |  | 3.66 | 0.89 |  | 4.83 | 0.4 |  | 1.88 | 1.88 | standardized_difference | SDs |  | [1.56, 2.2] | 1.18e-31 | 1.18 × 10−31 | t297 = 13.21 |  | p. 5 ✓ “2.20) ChatGPT-only 4.83 0.40 t297 = 13.21 1.18 × 10−31 1.88 (1.56, 2.20” |  |

*Why est_E12 is the main estimate:* Primary evaluation of the tool used without human intervention.

### E13 — In Experiment 2B, ChatGPT-only condition versus ChatGPT-assisted condition on Creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | text | Standardized difference |  | 4.84 | 0.47 |  | 4.83 | 0.3 |  | <0.01 | 0.01 | standardized_difference | SDs |  | [-0.27, 0.28] | 0.98 | 0.980 | t297 = 0.03 |  | p. 3 ✓ “(MChatGPT-assisted = 4.84, s.d. = 0.47) and those in the ChatGPT-only condition (M ChatGPT-only = 4.83, s.d. = 0.30; t297 = 0.03; P = 0.980; d < 0.01; 95% CI, (−0.27, 0.28)” |  |

*Why est_E13 is the main estimate:* Primary comparison assessing if human modification adds value over raw AI outputs.

### E14 — In Experiment 2B, ChatGPT-assisted condition versus Human-only condition on Creativity score (expert judges), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | text | Standardized difference |  | 2.67 |  |  | 3.85 |  |  | 1.77 | 1.77 | standardized_difference | SDs |  | [1.46, 2.09] | 3.22e-29 | 3.22 × 10−29 | t297 = 12.54 |  | p. 3 ✓ “(M ChatGPT-assisted = 3.85 versus MHuman-only = 2.67; t297 = 12.54; P = 3.22 × 10−29 ; d = 1.77; 95% CI, (1.46, 2.09)” |  |

*Why est_E14 is the main estimate:* Robustness check with expert judges.

### E15 — In Experiment 2B, ChatGPT-only condition versus Human-only condition on Creativity score (expert judges), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | text | Standardized difference |  | 2.67 |  |  | 3.87 |  |  | 1.81 | 1.81 | standardized_difference | SDs |  | [1.49, 2.12] | 7.77e-30 | 7.77 × 10−30 | t297 = 12.71 |  | p. 3 ✓ “MChatGPT-only = 3.87 versus MHuman-only = 2.67; t297 = 12.71; P = 7.77 × 10−30 ; d = 1.81; 95% CI, (1.49, 2.12)” |  |

*Why est_E15 is the main estimate:* Robustness check with expert judges.

### E16 — In Experiment 2B, ChatGPT-assisted condition versus Human-only condition on Incrementally new ideas, for full sample.

*No estimate mapped.*

### E17 — In Experiment 2B, ChatGPT-assisted condition versus Human-only condition on Radically new ideas, for full sample.

*No estimate mapped.*

### E18 — In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | Table 1, col Cohen’s d, row 3 \| ChatGPT-assisted | Raw standardized difference |  | 4.35 | 0.59 |  | 4.6 | 0.72 |  | 0.37 | 0.37 | standardized_difference | SDs |  | [0.09, 0.66] | 0.0103 | 1.03 × 10−2 | t192 = 2.59 |  | p. 5 ✓ “3 \| ChatGPT-assisted \| 4.60 \| 0.72 \| t192 = 2.59 \| 1.03 × 10−2 \| 0.37 \| (0.09, 0.66)” | p. 3 ✓ “(M ChatGPT-assisted = 4.60, s.d. = 0.72 versus MWeb-search-assisted = 4.35, s.d. = 0.59; t192 = 2.59; P = 0.010; d = 0.37; 95% CI, (0.09, 0.66))” |
| est_E18_2 | supporting | Fig. 1, row Total effect path c | Total effect path coefficient in a mediation model |  |  |  |  |  |  |  | 0.2 4 | 0.24 | regression_coefficient | outcome_units |  | [0.06, 0.43] | 0.01 | 0.0 10 | Z = 2.5 8 |  | p. 4 ✓ “Total effect path c: c: β = 0.2 4, Z = 2.5 8 P = 0.0 10 95 % CI, (0. 06 , 0.4 3)” |  |
| est_E18_3 | robustness | Fig. 1, row Direct effect path c' | Direct effect path coefficient in a mediation model |  |  |  |  |  |  |  | –0.0 4 | -0.04 | regression_coefficient | outcome_units |  | [-0.16, 0.09] | 0.56 | 0.5 60 | Z = –0 . 58 |  | p. 4 ✓ “Direct effect path c': c’ : β = –0.0 4, Z = –0 . 58 P = 0.5 60 95 % CI, (–0.1 6, 0.0 9)” |  |
| est_E18_4 | supporting | text | Indirect effect in a serial mediation analysis |  |  |  |  |  |  |  | 0.11 | 0.11 | other | outcome_units |  | [0.01, 0.22] |  |  |  |  | p. 4 ✓ “(indirect effect, 0.11; 95% 5,000 bootstrap CI, (0.01, 0.22))” |  |

*Why est_E18_1 is the main estimate:* Primary comparison against the Web-search baseline in Experiment 3.

### E19 — In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Idea exposition aid, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_1 | main | text | Standardized difference |  | 2.94 | 1.59 |  | 5.16 | 1.96 |  | 1.25 | 1.25 | standardized_difference | SDs |  | [0.94, 1.56] | 1.54e-15 | 1.54 × 10−15 | t192 = 8.69 |  | p. 3 ✗ “(MChatGPT-assisted = 5.16, s.d. = 1.96 versus MWeb-search-assisted = 2.94, s.d. = 1.59; t192 = 8.69; P = 1.54 × 10−15 ; d = 1.25; 95% CI, (0.94, 1.56))” |  |
| est_E19_2 | supporting | Fig. 1, row Path from ChatGPT (versus Web search) to Idea exposition aid | Path coefficient in a mediation model |  |  |  |  |  |  |  | 2.2 2 | 2.22 | regression_coefficient | outcome_units |  | [1.71, 2.72] |  | < 0 . 001 | Z = 8.6 5 |  | p. 4 ✓ “Path from ChatGPT (versus Web search) to Idea exposition aid: β = 2.2 2, Z = 8.6 5 P < 0 . 001 95 % CI, (1. 71 , 2.7 2)” |  |

*Why est_E19_1 is the main estimate:* Provides the raw comparison on the proposed mediator.

### E20 — In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Idea articulateness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_1 | main | text | Standardized difference |  | 4.38 | 0.58 |  | 4.8 | 0.9 |  | 0.55 | 0.55 | standardized_difference | SDs |  | [0.27, 0.84] | 0.000153 | 1.53 × 10−4 | t192 = 3.86 |  | p. 4 ✓ “(M ChatGPT-assisted = 4.80, s.d. = 0.90 versus MWeb-search-assisted = 4.38, s.d. = 0.58; t192 = 3.86; P = 1.53 × 10−4 ; d = 0.55; 95% CI, (0.27, 0.84))” |  |
| est_E20_2 | supporting | Fig. 1, row Path from ChatGPT (versus Web search) to Idea articulateness | path model controlling for idea exposition aid |  |  |  |  |  |  |  | 0.0 7 | 0.07 | regression_coefficient | outcome_units |  | [0.01, 0.13] | 0.026 | 0.0 26 | Z = 2.2 3 |  | p. 4 ✓ “Path from ChatGPT (versus Web search) to Idea articulateness: β = 0.0 7, Z = 2.2 3 P = 0.0 26 95 % CI, (0. 01 , 0.1 3)” |  |

*Why est_E20_1 is the main estimate:* Provides the unadjusted comparison on the second mediator.

### E21 — In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score (expert judges), for full sample.

*No estimate mapped.*

### E22 — In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Idea articulateness (expert), for full sample.

*No estimate mapped.*

### E23 — In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Considered important aspects, for full sample.

*No estimate mapped.*

### E24 — In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Perception of having a conversation, for full sample.

*No estimate mapped.*

### E25 — In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Task engagement, for full sample.

*No estimate mapped.*

### E26 — In Experiment 3, ChatGPT-assisted condition versus Web-search-assisted condition on Affect, for full sample.

*No estimate mapped.*

### E27 — In Experiment 4, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27 | main | text | ANOVA main effect |  |  |  |  |  |  |  | 0.01 | 0.01 | other | other |  |  | 0.025 | 0.025 | F 1,396 = 5.06 |  | p. 4 ✓ “(F 1,396 = 5.06, P = 0.025, η p 2 = 0.01)” |  |

*Why est_E27 is the main estimate:* Main effect of the tool collapsing across constraints in Experiment 4.

### E28 — In Experiment 4, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for High constraints.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28 | main | Table 1, col Cohen’s d, row 4 \| ChatGPT-assisted × High constraints | Raw standardized difference |  | 4.53 | 0.68 |  | 4.73 | 0.66 |  | 0.32 | 0.32 | standardized_difference | SDs |  | [0.04, 0.6] | 0.0251 | 2.51 × 10−2 | t396 = 2.25 |  | p. 5 ✓ “4 ChatGPT-assisted × 4.73 0.66 t396 = 2.25 2.51 × 10−2 0.32 (0.04, 0.60” |  |

*Why est_E28 is the main estimate:* Subgroup comparison by task constraint.

### E29 — In Experiment 4, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for Low constraints.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29 | main | Table 1, col Cohen’s d, row 4 \| ChatGPT-assisted × Low constraints | Raw standardized difference |  | 4.4 | 0.61 |  | 4.62 | 0.57 |  | 0.34 | 0.34 | standardized_difference | SDs |  | [0.06, 0.63] | 0.0168 | 1.68 × 10−2 | t396 = 2.40 |  | p. 5 ✓ “ChatGPT-assisted × 4.62 0.57 t396 = 2.40 1.68 × 10−2 0.34 (0.06, 0.63” |  |

*Why est_E29 is the main estimate:* Subgroup comparison by task constraint.

### E30 — In Experiment 4, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for High constraints vs Low constraints.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30 | main | text | ANOVA interaction term |  |  |  |  |  |  |  | <0.01 | 0.01 | other | other |  |  | 0.904 | 0.904 | F 1,396 = 0.01 |  | p. 4 ✓ “the interaction (F 1,396 = 0.01, P = 0.904, η p 2 < 0.01) were not significant.” |  |

*Why est_E30 is the main estimate:* Reports the interaction term assessing heterogeneous treatment effects.

### E31 — In Experiment 4, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score (expert judges), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31 | main | text | Standardized difference |  | 2.95 | 1.05 |  | 3.3 | 1.01 |  | 0.35 | 0.35 | standardized_difference | SDs |  | [0.15, 0.55] | 0.000487 | 4.87 × 10−4 | t396 = 3.52 |  | p. 4 ✓ “(MChatGPT-assisted = 3.30, s.d. = 1.01 versus MWeb-search-assisted = 2.95, s.d. = 1.05; t396 = 3.52; P = 4.87 × 10−4 ; d = 0.35; 95% CI, (0.15, 0.55)” |  |

*Why est_E31 is the main estimate:* Robustness check scored by expert judges in Experiment 4.

### E32 — In Experiment 5, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32 | main | text | ANOVA main effect |  |  |  |  |  |  |  | 0.12 | 0.12 | other | other |  |  | 1.04e-11 | 1.04 × 10−11 | F 1,379 = 49.26 |  | p. 5 ✓ “(F 1,379 = 49.26, P = 1.04 × 10−11 , η p 2 = 0.12)” |  |

*Why est_E32 is the main estimate:* Main effect of the tool in Experiment 5.

### E33 — In Experiment 5, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for High empathy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33 | main | Table 1, col Cohen’s d, row 5 \| ChatGPT-assisted × High empathy | Raw standardized difference |  | 3.83 | 0.97 |  | 4.47 | 0.73 |  | 0.77 | 0.77 | standardized_difference | SDs |  | [0.48, 1.07] | 2.44e-07 | 2.44 × 10−7 | t379 = 5.26 |  | p. 5 ✓ “5 ChatGPT-assisted × 4.47 0.73 t379 = 5.26 2.44 × 10−7 0.77 (0.48, 1.07” |  |

*Why est_E33 is the main estimate:* Subgroup comparison by empathy.

### E34 — In Experiment 5, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for Baseline empathy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34 | main | Table 1, col Cohen’s d, row 5 \| ChatGPT-assisted × Baseline empathy | Raw standardized difference |  | 3.45 | 0.96 |  | 4.29 | 0.68 |  | 1.01 | 1.01 | standardized_difference | SDs |  | [0.72, 1.3] | 1.04e-11 | 1.04 × 10−11 | t379 = 7.02 |  | p. 5 ✓ “ChatGPT-assisted × 4.29 0.68 t 379 = 7.02 1.04 × 10−11 1.01 (0.72, 1.30” |  |

*Why est_E34 is the main estimate:* Subgroup comparison by empathy.

### E35 — In Experiment 5, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score, for High empathy vs Baseline empathy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35 | main | text | ANOVA interaction term |  |  |  |  |  |  |  | <0.01 | 0.01 | other | other |  |  | 0.248 | 0.248 | F1,379 = 1.34 |  | p. 5 ✓ “the interaction (F1,379 = 1.34, P = 0.248, η p 2 < 0.01) were not significant.” |  |

*Why est_E35 is the main estimate:* Reports the interaction term indicating if empathy modifies the effect.

### E36 — In Experiment 5, ChatGPT-assisted condition versus Web-search-assisted condition on Creativity score (expert judges), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36 | main | text | Standardized difference |  | 3.2 | 0.96 |  | 3.96 | 0.96 |  | 0.79 | 0.79 | standardized_difference | SDs |  | [0.58, 1.0] | 1.37e-13 | 1.37 × 10−13 | t379 = 7.68 |  | p. 5 ✓ “(M ChatGPT-assisted = 3.96, s.d. = 0.96 versus MWeb-search-assisted = 3.20, s.d. = 0.96; t379 = 7.68; P = 1.37 × 10−13 ; d = 0.79; 95% CI, (0.58, 1.00)” |  |

*Why est_E36 is the main estimate:* Robustness check with expert judges for Experiment 5.

### Estimands without a number

- E4: Text directs the reader to Supplementary Note F for additional analysis on top-ranked creativity scores.
- E16: Text directs the reader to Supplementary Note G for details on incrementally new ideas.
- E17: Text directs the reader to Supplementary Note G for details on radically new ideas.
- E21: Text only says that the significant indirect effect was replicated using expert judges’ ratings and directs the reader to Supplementary Note G for the details.
- E22: Expert articulateness ratings were used in a robustness check detailed in Supplementary Note G.
- E23: Text directs the reader to Supplementary Note I for items and means.
- E24: Text directs the reader to Supplementary Note I for items and means.
- E25: Text directs the reader to Supplementary Note I for items and means.
- E26: Text directs the reader to Supplementary Note I for items and means.

### Effect estimates in the exhibits that belong to no estimand

- Fig. 1, Path from Idea exposition aid to Idea articulateness: observational association between mediators
- Fig. 1, Path from Idea exposition aid to Creativity: observational association between mediator and outcome
- Fig. 1, Path from Idea articulateness to Creativity: observational association between mediator and outcome

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "online_rct" (p. 6 ✓) |
| identification_strategy | "random_assignment" (p. 11 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 6 ✓) |
| data_source | ["experimental_data"] (p. 11 ✓) |
| period_start_year | 2023 (p. 11 ✓) |
| period_start_month | 2 |
| period_end_year | 2024 (p. 11 ✓) |
| period_end_month | 1 |
| sample_size | 400 (p. 7 ✓) |
| preregistered | "yes" (p. 7 ✓) |
| preregistration_id | "https://aspredicted.org/FYM_VRZ" (p. 7 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" (p. 5 ✓) |
| focus_topic | "other" [proposed: creativity] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper distinguishes its focus on creativity from productivity explicitly." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "creative idea generation for a child's toy" |
| task_label | "thinking_creatively" (p. 5 ✓) |
| soc_major_group | "27" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Web-search-assisted condition" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "MTurk participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["USA"] (p. 5 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Web-search-assisted condition (Google)" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT-assisted condition" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "MTurk participants" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["USA"] (p. 5 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "ChatGPT-assisted condition" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "repurposing unused household items" |
| task_label | "thinking_creatively" (p. 2 ✓) |
| soc_major_group | "27" (p. 2 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Web-search-assisted condition" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "Prolific participants" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["USA"] (p. 6 ✓) |
| n_arm | 291 (p. 6 ✓) |
| arm_description | "Web-search-assisted condition (Google)" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Human-only condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "Prolific participants" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["USA"] (p. 6 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Human-only condition (no external Web resources)" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT-assisted condition" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "Prolific participants" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["USA"] (p. 6 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "ChatGPT-assisted condition" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "creating a toy from everyday items" |
| task_label | "thinking_creatively" (p. 3 ✓) |
| soc_major_group | "27" (p. 3 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Human-only condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "Prolific participants" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["USA"] (p. 7 ✓) |
| n_arm | 200 (p. 3 ✓) |
| arm_description | "Human-only condition (no external Web resources)" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "ChatGPT-assisted condition" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Prolific participants" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["USA"] (p. 7 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "ChatGPT-assisted condition (interact with ChatGPT and modify)" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "ChatGPT-only condition" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "GPT-3.5" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 100 (p. 3 ✓) |
| arm_description | "ChatGPT-only condition (raw initial responses without human editing)" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| ai_use_required | "not_stated" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "creative idea for a dining table" |
| task_label | "thinking_creatively" (p. 3 ✓) |
| soc_major_group | "27" (p. 3 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Web-search-assisted condition" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 7 ✓) |
| sample_population | "MTurk participants" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["USA"] (p. 7 ✓) |
| n_arm | 194 (p. 7 ✓) |
| arm_description | "Web-search-assisted condition" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "ChatGPT-assisted condition" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "MTurk participants" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["USA"] (p. 7 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "ChatGPT-assisted condition" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "creative gift idea with constraints" |
| task_label | "thinking_creatively" (p. 4 ✓) |
| soc_major_group | "27" (p. 4 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Web-search-assisted condition" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 4 ✓) |
| sample_population | "Prolific participants" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["USA"] (p. 7 ✓) |
| n_arm | 400 (p. 7 ✓) |
| arm_description | "Web-search-assisted condition" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "ChatGPT-assisted condition" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Prolific participants" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["USA"] (p. 7 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "ChatGPT-assisted condition" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "repurposing items with an empathetic backstory" |
| task_label | "thinking_creatively" (p. 5 ✓) |
| soc_major_group | "27" (p. 5 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | null |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Web-search-assisted condition" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 4 ✓) |
| sample_population | "Prolific participants" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["USA"] (p. 7 ✓) |
| n_arm | 383 (p. 8 ✓) |
| arm_description | "Web-search-assisted condition" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "ChatGPT-assisted condition" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Prolific participants" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["USA"] (p. 7 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "ChatGPT-assisted condition" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

6 task(s), 14 arm(s), 57 result row(s) (25 reference-arm rows, 52 marked main). Quotes found: 302/305.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Creativity score | full sample |  | reference | ✓ |  | 3.89 | 0.8 |  |  |  | Table 1, col Cohen’s d, row 1 \| ChatGPT-assisted |
| T1 | T1 | C | Creativity score | full sample |  | main | ✓ |  | 4.28 | 0.81 | 0.49 |  | 0.000287 | Table 1, col Cohen’s d, row 1 \| ChatGPT-assisted |
| T1 | C |  | Originality score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Originality score | full sample |  | main | ✓ |  |  |  | 0.45 |  | 0.000823 | text |
| T1 | C |  | Appropriateness score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Appropriateness score | full sample |  | main | ✓ |  |  |  | 0.46 |  | 0.00058 | text |
| T1 | C |  | Creativity score (expert judges) | full sample |  | reference | ✓ |  | 2.65 | 0.98 |  |  |  | text |
| T1 | T1 | C | Creativity score (expert judges) | full sample |  | main | ✓ |  | 3.06 | 1.4 | 0.34 |  | 0.01 | text |
| T1 | C |  | Number of ideas generated | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Number of ideas generated | full sample |  | main | ✓ |  |  |  | 0.19 |  | 0.149 | text |
| T2 | C2 |  | Creativity score | full sample |  | reference | ✓ |  | 3.98 | 0.94 |  |  |  | Table 1, col Cohen’s d, row 2A \| Web-search-assisted |
| T2 | T2 | C2 | Creativity score | full sample |  | main | ✓ |  | 4.56 | 0.75 | 0.71 |  | 1.16e-06 | Table 1, col Cohen’s d, row 2A \| Web-search-assisted |
| T2 | C3 |  | Creativity score | full sample |  | reference | ✓ |  | 4.11 | 0.74 |  |  |  | Table 1, col Cohen’s d, row 2A \| Human-only |
| T2 | T2 | C3 | Creativity score | full sample |  | main | ✓ |  | 4.56 | 0.75 | 0.56 |  | 0.000145 | Table 1, col Cohen’s d, row 2A \| Human-only |
| T2 | C2 |  | Creativity score (expert judges) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Creativity score (expert judges) | full sample |  | main | ✓ |  |  |  | 0.50 |  | 0.000522 | text |
| T2 | C3 |  | Creativity score (expert judges) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C3 | Creativity score (expert judges) | full sample |  | main | ✓ |  |  |  | 0.26 |  | 0.075 | text |
| T3 | C4 |  | Creativity score | full sample |  | reference | ✓ |  | 3.66 | 0.89 |  |  |  | Table 1, col Cohen’s d, row 2B \| ChatGPT-assisted |
| T3 | T3 | C4 | Creativity score | full sample |  | main | ✓ |  | 4.84 | 0.47 | 1.88 |  | 5.56e-32 | Table 1, col Cohen’s d, row 2B \| ChatGPT-assisted |
| T3 | T4 | C4 | Creativity score | full sample |  | main | ✓ |  | 4.83 | 0.4 | 1.88 |  | 1.18e-31 | Table 1, col Cohen’s d, row 2B \| ChatGPT-only |
| T3 | T3 |  | Creativity score | full sample |  | reference | ✓ |  | 4.84 | 0.47 |  |  |  | text |
| T3 | T4 | T3 | Creativity score | full sample |  | main | ✓ |  | 4.83 | 0.3 | <0.01 |  | 0.98 | text |
| T3 | C4 |  | Creativity score (expert judges) | full sample |  | reference | ✓ |  | 2.67 |  |  |  |  | text |
| T3 | T3 | C4 | Creativity score (expert judges) | full sample |  | main | ✓ |  | 3.85 |  | 1.77 |  | 3.22e-29 | text |
| T3 | T4 | C4 | Creativity score (expert judges) | full sample |  | main | ✓ |  | 3.87 |  | 1.81 |  | 7.77e-30 | text |
| T4 | C5 |  | Creativity score | full sample |  | reference | ✓ |  | 4.35 | 0.59 |  |  |  | Table 1, col Cohen’s d, row 3 \| ChatGPT-assisted |
| T4 | T5 | C5 | Creativity score | full sample |  | main | ✓ |  | 4.6 | 0.72 | 0.37 |  | 0.0103 | Table 1, col Cohen’s d, row 3 \| ChatGPT-assisted |
| T4 | T5 | C5 | Creativity score | full sample |  | supporting |  |  |  |  | 0.2 4 |  | 0.01 | Fig. 1, row Total effect path c |
| T4 | T5 | C5 | Creativity score | full sample |  | robustness |  |  |  |  | –0.0 4 |  | 0.56 | Fig. 1, row Direct effect path c' |
| T4 | T5 | C5 | Creativity score | full sample |  | supporting |  |  |  |  | 0.11 |  |  | text |
| T4 | C5 |  | Idea exposition aid | full sample |  | reference | ✓ |  | 2.94 | 1.59 |  |  |  | text |
| T4 | T5 | C5 | Idea exposition aid | full sample |  | main | ✓ |  | 5.16 | 1.96 | 1.25 |  | 1.54e-15 | text |
| T4 | T5 | C5 | Idea exposition aid | full sample |  | supporting |  |  |  |  | 2.2 2 |  | < 0 . 001 | Fig. 1, row Path from ChatGPT (versus Web search) to Idea exposition aid |
| T4 | C5 |  | Idea articulateness | full sample |  | reference | ✓ |  | 4.38 | 0.58 |  |  |  | text |
| T4 | T5 | C5 | Idea articulateness | full sample |  | main | ✓ |  | 4.8 | 0.9 | 0.55 |  | 0.000153 | text |
| T4 | T5 | C5 | Idea articulateness | full sample |  | supporting |  |  |  |  | 0.0 7 |  | 0.026 | Fig. 1, row Path from ChatGPT (versus Web search) to Idea articulateness |
| T5 | C6 |  | Creativity score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T6 | C6 | Creativity score | full sample |  | main | ✓ |  |  |  | 0.01 |  | 0.025 | text |
| T5 | C6 |  | Creativity score | High constraints |  | reference | ✓ |  | 4.53 | 0.68 |  |  |  | Table 1, col Cohen’s d, row 4 \| ChatGPT-assisted × High constraints |
| T5 | T6 | C6 | Creativity score | High constraints |  | main | ✓ |  | 4.73 | 0.66 | 0.32 |  | 0.0251 | Table 1, col Cohen’s d, row 4 \| ChatGPT-assisted × High constraints |
| T5 | C6 |  | Creativity score | Low constraints |  | reference | ✓ |  | 4.4 | 0.61 |  |  |  | Table 1, col Cohen’s d, row 4 \| ChatGPT-assisted × Low constraints |
| T5 | T6 | C6 | Creativity score | Low constraints |  | main | ✓ |  | 4.62 | 0.57 | 0.34 |  | 0.0168 | Table 1, col Cohen’s d, row 4 \| ChatGPT-assisted × Low constraints |
| T5 | C6 |  | Creativity score | High constraints vs Low constraints |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T6 | C6 | Creativity score | High constraints vs Low constraints |  | main | ✓ |  |  |  | <0.01 |  | 0.904 | text |
| T5 | C6 |  | Creativity score (expert judges) | full sample |  | reference | ✓ |  | 2.95 | 1.05 |  |  |  | text |
| T5 | T6 | C6 | Creativity score (expert judges) | full sample |  | main | ✓ |  | 3.3 | 1.01 | 0.35 |  | 0.000487 | text |
| T6 | C7 |  | Creativity score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T6 | T7 | C7 | Creativity score | full sample |  | main | ✓ |  |  |  | 0.12 |  | 1.04e-11 | text |
| T6 | C7 |  | Creativity score | High empathy |  | reference | ✓ |  | 3.83 | 0.97 |  |  |  | Table 1, col Cohen’s d, row 5 \| ChatGPT-assisted × High empathy |
| T6 | T7 | C7 | Creativity score | High empathy |  | main | ✓ |  | 4.47 | 0.73 | 0.77 |  | 2.44e-07 | Table 1, col Cohen’s d, row 5 \| ChatGPT-assisted × High empathy |
| T6 | C7 |  | Creativity score | Baseline empathy |  | reference | ✓ |  | 3.45 | 0.96 |  |  |  | Table 1, col Cohen’s d, row 5 \| ChatGPT-assisted × Baseline empathy |
| T6 | T7 | C7 | Creativity score | Baseline empathy |  | main | ✓ |  | 4.29 | 0.68 | 1.01 |  | 1.04e-11 | Table 1, col Cohen’s d, row 5 \| ChatGPT-assisted × Baseline empathy |
| T6 | C7 |  | Creativity score | High empathy vs Baseline empathy |  | reference | ✓ |  |  |  |  |  |  | text |
| T6 | T7 | C7 | Creativity score | High empathy vs Baseline empathy |  | main | ✓ |  |  |  | <0.01 |  | 0.248 | text |
| T6 | C7 |  | Creativity score (expert judges) | full sample |  | reference | ✓ |  | 3.2 | 0.96 |  |  |  | text |
| T6 | T7 | C7 | Creativity score (expert judges) | full sample |  | main | ✓ |  | 3.96 | 0.96 | 0.79 |  | 1.37e-13 | text |

### Checks: 36 failing, 33 warnings

- **fail** `tasks[3].results[5].stats` quote_not_found: quote not found in the PDF text (p. 3): "(MChatGPT-assisted = 5.16, s.d. = 1.96 versus MWeb-search-assisted = 2.94, s.d. = 1.59; t192 = 8.69; P = 1.54 × 10−15 ; "
- **fail** `tasks[3].results[6].stats` quote_not_found: quote not found in the PDF text (p. 3): "(MChatGPT-assisted = 5.16, s.d. = 1.96 versus MWeb-search-assisted = 2.94, s.d. = 1.59; t192 = 8.69; P = 1.54 × 10−15 ; "
- **fail** `tasks[3].results[6].effect` quote_not_found: quote not found in the PDF text (p. 3): "(MChatGPT-assisted = 5.16, s.d. = 1.96 versus MWeb-search-assisted = 2.94, s.d. = 1.59; t192 = 8.69; P = 1.54 × 10−15 ; "
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 0.8 does not appear in its quote
- **fail** `tasks[0].results[1].effect:p_value` number_not_in_quote: p_value = 0.000287 does not appear in its quote
- **fail** `tasks[0].results[3].effect:p_value` number_not_in_quote: p_value = 0.000823 does not appear in its quote
- **fail** `tasks[0].results[5].effect:p_value` number_not_in_quote: p_value = 0.00058 does not appear in its quote
- **fail** `tasks[1].results[1].stats:mean` number_not_in_quote: mean = 4.56 does not appear in its quote
- **fail** `tasks[1].results[1].stats:sd` number_not_in_quote: sd = 0.75 does not appear in its quote
- **fail** `tasks[1].results[1].effect:p_value` number_not_in_quote: p_value = 1.16e-06 does not appear in its quote
- **fail** `tasks[1].results[3].stats:mean` number_not_in_quote: mean = 4.56 does not appear in its quote
- **fail** `tasks[1].results[3].stats:sd` number_not_in_quote: sd = 0.75 does not appear in its quote
- **fail** `tasks[1].results[3].effect:p_value` number_not_in_quote: p_value = 0.000145 does not appear in its quote
- **fail** `tasks[1].results[5].effect:p_value` number_not_in_quote: p_value = 0.000522 does not appear in its quote
- **fail** `tasks[2].results[0].stats:sd` number_not_in_quote: sd = 0.89 does not appear in its quote
- **fail** `tasks[3].results[0].stats:sd` number_not_in_quote: sd = 0.59 does not appear in its quote
- **fail** `tasks[3].results[2].effect:effect_value` number_not_in_quote: effect_value = 0.24 does not appear in its quote
- **fail** `tasks[3].results[2].effect:ci_high` number_not_in_quote: ci_high = 0.43 does not appear in its quote
- **fail** `tasks[3].results[3].effect:ci_low` number_not_in_quote: ci_low = -0.16 does not appear in its quote
- **fail** `tasks[3].results[7].effect:effect_value` number_not_in_quote: effect_value = 2.22 does not appear in its quote
- **fail** `tasks[3].results[7].effect:ci_low` number_not_in_quote: ci_low = 1.71 does not appear in its quote
- **fail** `tasks[3].results[7].effect:ci_high` number_not_in_quote: ci_high = 2.72 does not appear in its quote
- **fail** `tasks[3].results[9].effect:p_value` number_not_in_quote: p_value = 0.000153 does not appear in its quote
- **fail** `tasks[3].results[10].effect:p_value` number_not_in_quote: p_value = 0.026 does not appear in its quote
- **fail** `tasks[4].results[2].stats:mean` number_not_in_quote: mean = 4.53 does not appear in its quote
- **fail** `tasks[4].results[2].stats:sd` number_not_in_quote: sd = 0.68 does not appear in its quote
- **fail** `tasks[4].results[4].stats:mean` number_not_in_quote: mean = 4.4 does not appear in its quote
- **fail** `tasks[4].results[4].stats:sd` number_not_in_quote: sd = 0.61 does not appear in its quote
- **fail** `tasks[4].results[9].effect:p_value` number_not_in_quote: p_value = 0.000487 does not appear in its quote
- **fail** `tasks[5].results[2].stats:mean` number_not_in_quote: mean = 3.83 does not appear in its quote
- **fail** `tasks[5].results[2].stats:sd` number_not_in_quote: sd = 0.97 does not appear in its quote
- **fail** `tasks[5].results[3].effect:p_value` number_not_in_quote: p_value = 2.44e-07 does not appear in its quote
- **fail** `tasks[5].results[4].stats:mean` number_not_in_quote: mean = 3.45 does not appear in its quote
- **fail** `tasks[5].results[4].stats:sd` number_not_in_quote: sd = 0.96 does not appear in its quote
- **fail** `estimates[est_E18_2]` effect_reported_mismatch: effect_value 0.24 is not in effect_reported “0.2 4”
- **fail** `estimates[est_E19_2]` effect_reported_mismatch: effect_value 2.22 is not in effect_reported “2.2 2”
- **warn** `tasks[2].results[1].effect:p_value` number_on_page_not_in_quote: p_value = 5.56e-32 is on the cited page but not in the quote
- **warn** `tasks[2].results[2].effect:p_value` number_on_page_not_in_quote: p_value = 1.18e-31 is on the cited page but not in the quote
- **warn** `tasks[2].results[6].effect:p_value` number_on_page_not_in_quote: p_value = 3.22e-29 is on the cited page but not in the quote
- **warn** `tasks[2].results[7].effect:p_value` number_on_page_not_in_quote: p_value = 7.77e-30 is on the cited page but not in the quote
- **warn** `tasks[3].results[2].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.06 is on the cited page but not in the quote
- **warn** `tasks[3].results[3].effect:p_value` number_on_page_not_in_quote: p_value = 0.56 is on the cited page but not in the quote
- **warn** `tasks[3].results[6].effect:p_value` number_on_page_not_in_quote: p_value = 1.54e-15 is on the cited page but not in the quote
- **warn** `tasks[3].results[10].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.13 is on the cited page but not in the quote
- **warn** `tasks[5].results[1].effect:p_value` number_on_page_not_in_quote: p_value = 1.04e-11 is on the cited page but not in the quote
- **warn** `tasks[5].results[5].effect:p_value` number_on_page_not_in_quote: p_value = 1.04e-11 is on the cited page but not in the quote
- **warn** `tasks[5].results[9].effect:p_value` number_on_page_not_in_quote: p_value = 1.37e-13 is on the cited page but not in the quote
- **warn** `estimates[est_E1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Cohen’s d', 'row': '1 | ChatGPT-assisted', 'page': 5}
- **warn** `estimates[est_E7]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Cohen’s d', 'row': '2A | Web-search-assisted', 'page': 5}
- **warn** `estimates[est_E8]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Cohen’s d', 'row': '2A | Human-only', 'page': 5}
- **warn** `estimates[est_E11]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Cohen’s d', 'row': '2B | ChatGPT-assisted', 'page': 5}
- **warn** `estimates[est_E12]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Cohen’s d', 'row': '2B | ChatGPT-only', 'page': 5}
- **warn** `estimates[est_E18_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Cohen’s d', 'row': '3 | ChatGPT-assisted', 'page': 5}
- **warn** `estimates[est_E28]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Cohen’s d', 'row': '4 | ChatGPT-assisted × High constraints', 'page': 5}
- **warn** `estimates[est_E29]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Cohen’s d', 'row': '4 | ChatGPT-assisted × Low constraints', 'page': 5}
- **warn** `estimates[est_E33]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Cohen’s d', 'row': '5 | ChatGPT-assisted × High empathy', 'page': 5}
- **warn** `estimates[est_E34]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Cohen’s d', 'row': '5 | ChatGPT-assisted × Baseline empathy', 'page': 5}
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T4 vs C4 on O_Radically_New
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T4 vs C4 on O_Incrementally_New
- **info** `estimates[est_E18_2]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E18_3]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E19_2]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E20_2]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E28]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E29]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E30]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E33]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E34]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E35]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 6 of 6 aligned (6 in r2); arms 14 of 14; outcomes 15 of 15
- estimands: 36 in both runs, 0 only here, 0 only in r2
- estimates: 32 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 18/24, arms 110/112
- design cells over 0 runs and the primary: 139 agree, 10 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'worker_household_survey') (1)
- `study.incentivized`: 'yes' by 2 of 3 readings; also not_stated (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 27 (1)
- `tasks[1].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 27 (1)
- `tasks[2].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 27 (1)
- `tasks[2].arms[2].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[3].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 27 (1)
- `tasks[4].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 27 (1)
- `tasks[5].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 27 (1)
