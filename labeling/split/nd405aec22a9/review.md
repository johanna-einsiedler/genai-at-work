# Split extraction, a trial — Designing human and generative AI collaboration: Trade-offs in productivity, satisfaction, and creative diversity (nd405aec22a9)

Four passes run 2026-12-03 01:02 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 93,046 input and 82,756 output tokens, about $1.18. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Story writing | Participants wrote a 1,000-word story following a seven-sequence structure, both without AI on day 1 and with assigned AI collaboration models on day 2. | 285 students | p. 2 ✓ “285 students participated in a 2-day study, writing 1,000-word stories without AI (day 1) and with AI assistance (day 2).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Day 1 (No AI) | Wrote a 1,000-word story without any AI assistance. | 285 students | 285 | p. 2 ✓ “285 students participated in a 2-day study, writing 1,000-word stories without AI (day 1)” | p. 2 ✓ “On day 1, participants completed an initial survey... They then wrote a 1,000-word story without any AI assistance” |
| C2 | T1 | yes | other_ai | Human Confirmation | The AI handles all four tasks (ideation, outlining, drafting, and editing) and humans confirm or reject the output. | Random subset of students |  |  | p. 2 ✓ “In Human Confirmation, the AI handles all four tasks (ideation, outlining, drafting, and editing) and humans confirm or reject the output.” |
| T1 | T1 |  |  | Human Creativity | Humans perform preproduction (ideation and outlining) without AI assistance, while the AI executes the production phase (drafting and editing). | Random subset of students |  |  | p. 2 ✓ “In Human Creativity, humans perform preproduction (ideation and outlining) without AI assistance, while the AI executes the production phase (drafting and editing) with humans confirming or rejecting AI output” |
| T2 | T1 |  |  | Copilot | Humans and AI collaborate throughout the entire process from ideation all the way to editing. | Random subset of students |  |  | p. 3 ✓ “In Copilot, humans and AI collaborate throughout the entire process from ideation all the way to editing.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Total completion time | time | down | performance | duration | productivity_time | worker | Self-reported time in exit survey | p. 2 ✓ “exit survey that captured the time spent on each writing stage” |
| O2 | Time spent on outlining stage | time | down | performance | duration | productivity_time | worker | Self-reported time in exit survey | p. 4 ✓ “the Human Creativity group invested more time in outlining” |
| O3 | Time spent on drafting stage | time | down | performance | duration | productivity_time | worker | Self-reported time in exit survey | p. 4 ✓ “The Copilot group showed smaller day 1-to-day 2 reductions in drafting time” |
| O4 | Time spent on editing stage | time | down | performance | duration | productivity_time | worker | Self-reported time in exit survey | p. 4 ✓ “required less editing time” |
| O5 | Slope of day 2 completion time regressed on day 1 completion time | slope | neutral | performance | dispersion | performance_dispersion | worker | Regression coefficient of day 2 time on day 1 time | p. 4 ✓ “regression of day 2 completion time against day 1 completion time with controls” |
| O6 | Overall story quality | 1-7 Likert scale | up | performance | rating | productivity_quality | output | Rated by two internal and two external raters | p. 3 ✓ “evaluated by two internal (fellow participants) and two external raters... using a 1–7 Likert scale for overall quality” |
| O7 | Story originality | 1-7 Likert scale | up | performance | rating | productivity_quality | output | Rated by two internal and two external raters | p. 3 ✓ “using a 1–7 Likert scale for overall quality, originality, interestingness, writing quality, and coherence.” |
| O8 | Story interestingness | 1-7 Likert scale | up | performance | rating | productivity_quality | output | Rated by two internal and two external raters | p. 5 ✓ “under Human Confirmation, interestingness fell below the no-AI baseline” |
| O9 | Story writing quality | 1-7 Likert scale | up | performance | rating | productivity_quality | output | Rated by two internal and two external raters | p. 3 ✓ “using a 1–7 Likert scale for overall quality, originality, interestingness, writing quality, and coherence.” |
| O10 | Story coherence | 1-7 Likert scale | up | performance | rating | productivity_quality | output | Rated by two internal and two external raters | p. 5 ✓ “and overall quality and coherence also declined but were not statistically significant” |
| O11 | Slope of day 2 overall quality regressed on day 1 overall quality | slope | neutral | performance | dispersion | performance_dispersion | output | Regression coefficient of day 2 quality on day 1 quality | p. 5 ✓ “regression of day 2 Overall Quality on day 1 Overall Quality” |
| O12 | Overall satisfaction with the writing process | 1-7 Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported on a 7-point Likert scale in exit survey | p. 7 ✓ “They responded to three questions: “How would you rate your overall satisfaction with the writing process?,”” |
| O13 | Perceived flexibility of the writing process | 1-7 Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported on a 7-point Likert scale in exit survey | p. 7 ✓ ““Did the writing process allow for flexibility to achieve what you wanted?,”” |
| O14 | Perceived effectiveness of the writing process | 1-7 Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported on a 7-point Likert scale in exit survey | p. 7 ✓ ““Do you feel confident that you will be able to achieve your writing goals with this process?”” |
| O15 | Satisfaction with AI support | 1-7 Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported in day 2 exit survey | p. 7 ✓ “Their satisfaction with AI support was assessed through the question: “How satisfied were you with the AI-human collaboration experience” |
| O16 | Perceived effectiveness of AI assistance | 1-7 Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported in day 2 exit survey | p. 7 ✓ “They rated the effectiveness of AI assistance by answering: “How satisfied are you with the AI’s help in your writing” |
| O17 | Perceived AI contribution to the story | Percentage (0-100%) | neutral | subjective |  | secondary_outcome | worker | Self-reported in day 2 exit survey | p. 7 ✓ “participants quantified AI’s contribution by answering: “Please specify ChatGPT’s contribution to generating the story, using a scale from 0 to 100%” |
| O18 | Number of genres incorporated per story | count | neutral | performance | other | output_diversity | output | GPT-4o classification into nine literary genres | p. 5 ✓ “number of genres incorporated in each story rose with the amount of creative work assigned to AI” |
| O19 | Genre similarity within group | cosine similarity | neutral | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Cosine similarity between story genre vector and group average | p. 5 ✓ “Genre similarity was calculated using cosine similarity between each story’s genre vector” |
| O20 | Semantic story similarity within group | cosine similarity | neutral | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Cosine similarity of OpenAI text embeddings within group | p. 5 ✓ “These were calculated using cosine similarity between each story’s embedding and the average embedding PNAS Nexus, 2026, Volume 5, Issue” |
| O21 | Expressed pride in the final story | binary or frequency | up | subjective |  | secondary_outcome | worker | Structured coding analysis of post-study reflection essays by a large language model | p. 9 ✓ “Participants in Human Confirmation expressed less pride in the final story than participants in Human Creativity and Copilot combined” |
| O22 | Sense of partnership with AI | binary or frequency | up | subjective |  | secondary_outcome | worker | Structured coding analysis of post-study reflection essays by a large language model | p. 9 ✓ “and a weaker sense of partnership with AI” |
| O23 | Intent to reuse the writing process | Binary (Yes/No) | up | subjective |  | secondary_outcome | worker | Self-reported in exit survey | p. 7 ✓ “Additionally, participants indicated whether they would use the same process again (binary Yes/No)” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | C2 vs C | O1 | full sample |  | pre_vs_post |  | Figure 1 | In Story writing, Human Confirmation versus Day 1 (No AI) on Total completion time. | p. 4 ✓ “Total completion time was 36.2% lower on day 2 than on day 1” |
| E2 | T1 | T1 vs C | O1 | full sample |  | pre_vs_post |  | Figure 1 | In Story writing, Human Creativity versus Day 1 (No AI) on Total completion time. | p. 4 ✓ “Total completion time was 36.2% lower on day 2 than on day 1” |
| E3 | T1 | T2 vs C | O1 | full sample |  | pre_vs_post |  | Figure 1 | In Story writing, Copilot versus Day 1 (No AI) on Total completion time. | p. 4 ✓ “Total completion time was 36.2% lower on day 2 than on day 1” |
| E4 | T1 | T1 vs C2 | O1 | full sample | Day 2 | ai_variant |  | Figure 1 | In Story writing, Human Creativity versus Human Confirmation on Total completion time, at Day 2. | p. 4 ✓ “total completion times were similar across the three day 2 designs” |
| E5 | T1 | T2 vs C2 | O1 | full sample | Day 2 | ai_variant |  | Figure 1 | In Story writing, Copilot versus Human Confirmation on Total completion time, at Day 2. | p. 4 ✓ “total completion times were similar across the three day 2 designs” |
| E6 | T1 | T1 vs C2 | O2 | full sample | Day 2 | ai_variant |  | Figure 1 | In Story writing, Human Creativity versus Human Confirmation on Time spent on outlining stage, at Day 2. | p. 4 ✓ “while the Human Creativity group invested more time in outlining” |
| E7 | T1 | T2 vs C2 | O2 | full sample | Day 2 | ai_variant |  | Figure 1 | In Story writing, Copilot versus Human Confirmation on Time spent on outlining stage, at Day 2. | p. 4 ✓ “time allocation across writing stages differed by model” |
| E8 | T1 | T1 vs C2 | O3 | full sample | Day 2 | ai_variant |  | Figure 1 | In Story writing, Human Creativity versus Human Confirmation on Time spent on drafting stage, at Day 2. | p. 4 ✓ “while the Human Creativity group invested more time in outlining but showed a larger reduction in drafting time.” |
| E9 | T1 | T2 vs C2 | O3 | full sample | Day 2 | ai_variant |  | Figure 1 | In Story writing, Copilot versus Human Confirmation on Time spent on drafting stage, at Day 2. | p. 4 ✓ “The Copilot group showed smaller day 1-to-day 2 reductions in drafting time” |
| E10 | T1 | T1 vs C2 | O4 | full sample | Day 2 | ai_variant |  | Figure 1 | In Story writing, Human Creativity versus Human Confirmation on Time spent on editing stage, at Day 2. | p. 4 ✓ “time allocation across writing stages differed by model” |
| E11 | T1 | T2 vs C2 | O4 | full sample | Day 2 | ai_variant |  | Figure 1 | In Story writing, Copilot versus Human Confirmation on Time spent on editing stage, at Day 2. | p. 4 ✓ “The Copilot group showed smaller day 1-to-day 2 reductions in drafting time but required less editing time” |
| E12 | T1 | T1 vs C2 | O5 | full sample | Day 2 | ai_variant |  | Figure 1 | In Story writing, Human Creativity versus Human Confirmation on Slope of day 2 completion time regressed on day 1 completion time, at Day 2. | p. 4 ✓ “The relationship between day 1 and day 2 completion times varied significantly across collaboration models.” |
| E13 | T1 | T2 vs C2 | O5 | full sample | Day 2 | ai_variant |  | Figure 1 | In Story writing, Copilot versus Human Confirmation on Slope of day 2 completion time regressed on day 1 completion time, at Day 2. | p. 4 ✓ “The relationship between day 1 and day 2 completion times varied significantly across collaboration models.” |
| E14 | T1 | C2 vs C | O6 | full sample |  | pre_vs_post |  | Figure 2 | In Story writing, Human Confirmation versus Day 1 (No AI) on Overall story quality. | p. 5 ✓ “and overall quality and coherence also declined but were not statistically significant” |
| E15 | T1 | T1 vs C | O6 | full sample |  | pre_vs_post |  | Figure 2 | In Story writing, Human Creativity versus Day 1 (No AI) on Overall story quality. | p. 5 ✓ “Human Creativity and Copilot showed no such declines” |
| E16 | T1 | T2 vs C | O6 | full sample |  | pre_vs_post |  | Figure 2 | In Story writing, Copilot versus Day 1 (No AI) on Overall story quality. | p. 5 ✓ “Human Creativity and Copilot showed no such declines” |
| E17 | T1 | T1 vs C2 | O6 | full sample | Day 2 | ai_variant |  | Figure 2 | In Story writing, Human Creativity versus Human Confirmation on Overall story quality, at Day 2. | p. 5 ✓ “The corresponding contrast with Human Creativity was smaller” |
| E18 | T1 | T2 vs C2 | O6 | full sample | Day 2 | ai_variant |  | Figure 2 | In Story writing, Copilot versus Human Confirmation on Overall story quality, at Day 2. | p. 5 ✓ “change in overall quality was lower under Human Confirmation than under Copilot” |
| E19 | T1 | C2 vs C | O8 | full sample |  | pre_vs_post |  | Figure 2 | In Story writing, Human Confirmation versus Day 1 (No AI) on Story interestingness. | p. 5 ✓ “under Human Confirmation, interestingness fell below the no-AI baseline” |
| E20 | T1 | T1 vs C | O8 | full sample |  | pre_vs_post |  | Figure 2 | In Story writing, Human Creativity versus Day 1 (No AI) on Story interestingness. | p. 5 ✓ “Human Creativity and Copilot showed no such declines” |
| E21 | T1 | T2 vs C | O8 | full sample |  | pre_vs_post |  | Figure 2 | In Story writing, Copilot versus Day 1 (No AI) on Story interestingness. | p. 5 ✓ “Human Creativity and Copilot showed no such declines” |
| E22 | T1 | T1 vs C2 | O8 | full sample | Day 2 | ai_variant |  | Figure 2 | In Story writing, Human Creativity versus Human Confirmation on Story interestingness, at Day 2. | p. 5 ✓ “The lower overall quality under Human Confirmation stems primarily from reduced interestingness and coherence” |
| E23 | T1 | T2 vs C2 | O8 | full sample | Day 2 | ai_variant |  | Figure 2 | In Story writing, Copilot versus Human Confirmation on Story interestingness, at Day 2. | p. 5 ✓ “The lower overall quality under Human Confirmation stems primarily from reduced interestingness and coherence” |
| E24 | T1 | C2 vs C | O10 | full sample |  | pre_vs_post |  | Figure 2 | In Story writing, Human Confirmation versus Day 1 (No AI) on Story coherence. | p. 5 ✓ “and overall quality and coherence also declined but were not statistically significant” |
| E25 | T1 | T1 vs C | O10 | full sample |  | pre_vs_post |  | Figure 2 | In Story writing, Human Creativity versus Day 1 (No AI) on Story coherence. | p. 5 ✓ “Human Creativity and Copilot showed no such declines” |
| E26 | T1 | T2 vs C | O10 | full sample |  | pre_vs_post |  | Figure 2 | In Story writing, Copilot versus Day 1 (No AI) on Story coherence. | p. 5 ✓ “Human Creativity and Copilot showed no such declines” |
| E27 | T1 | T1 vs C2 | O10 | full sample | Day 2 | ai_variant |  | Figure 2 | In Story writing, Human Creativity versus Human Confirmation on Story coherence, at Day 2. | p. 5 ✓ “The lower overall quality under Human Confirmation stems primarily from reduced interestingness and coherence” |
| E28 | T1 | T2 vs C2 | O10 | full sample | Day 2 | ai_variant |  | Figure 2 | In Story writing, Copilot versus Human Confirmation on Story coherence, at Day 2. | p. 5 ✓ “The lower overall quality under Human Confirmation stems primarily from reduced interestingness and coherence” |
| E29 | T1 | T1 vs C2 | O11 | full sample | Day 2 | ai_variant |  | Figure 2 | In Story writing, Human Creativity versus Human Confirmation on Slope of day 2 overall quality regressed on day 1 overall quality, at Day 2. | p. 5 ✓ “writers with stronger day 1 (no-AI) performance were less effective under Human Confirmation than under Human Creativity or Copilot” |
| E30 | T1 | T2 vs C2 | O11 | full sample | Day 2 | ai_variant |  | Figure 2 | In Story writing, Copilot versus Human Confirmation on Slope of day 2 overall quality regressed on day 1 overall quality, at Day 2. | p. 5 ✓ “writers with stronger day 1 (no-AI) performance were less effective under Human Confirmation than under Human Creativity or Copilot” |
| E31 | T1 | T1 vs C2 | O6 | Low DAT score | Day 2 | ai_variant |  | Figure 2 | In Story writing, Human Creativity versus Human Confirmation on Overall story quality, for Low DAT score, at Day 2. | p. 6 ✓ “Mean values and 95% CIs of overall story quality on day 2 (with AI) across collaboration groups, categorized by low, average, and high DAT scores.” |
| E32 | T1 | T2 vs C2 | O6 | Low DAT score | Day 2 | ai_variant |  | Figure 2 | In Story writing, Copilot versus Human Confirmation on Overall story quality, for Low DAT score, at Day 2. | p. 6 ✓ “Mean values and 95% CIs of overall story quality on day 2 (with AI) across collaboration groups, categorized by low, average, and high DAT scores.” |
| E33 | T1 | T1 vs C2 | O6 | Average DAT score | Day 2 | ai_variant |  | Figure 2 | In Story writing, Human Creativity versus Human Confirmation on Overall story quality, for Average DAT score, at Day 2. | p. 5 ✓ “Writers in the Average and High DAT groups produced higher-quality stories under Human Creativity and Copilot than under Human Confirmation.” |
| E34 | T1 | T2 vs C2 | O6 | Average DAT score | Day 2 | ai_variant |  | Figure 2 | In Story writing, Copilot versus Human Confirmation on Overall story quality, for Average DAT score, at Day 2. | p. 5 ✓ “Writers in the Average and High DAT groups produced higher-quality stories under Human Creativity and Copilot than under Human Confirmation.” |
| E35 | T1 | T1 vs C2 | O6 | High DAT score | Day 2 | ai_variant |  | Figure 2 | In Story writing, Human Creativity versus Human Confirmation on Overall story quality, for High DAT score, at Day 2. | p. 5 ✓ “Writers in the Average and High DAT groups produced higher-quality stories under Human Creativity and Copilot than under Human Confirmation.” |
| E36 | T1 | T2 vs C2 | O6 | High DAT score | Day 2 | ai_variant |  | Figure 2 | In Story writing, Copilot versus Human Confirmation on Overall story quality, for High DAT score, at Day 2. | p. 5 ✓ “Writers in the Average and High DAT groups produced higher-quality stories under Human Creativity and Copilot than under Human Confirmation.” |
| E37 | T1 | T1 vs C2 | O12 | full sample | Day 2 | ai_variant |  | Figure 3 | In Story writing, Human Creativity versus Human Confirmation on Overall satisfaction with the writing process, at Day 2. | p. 5 ✓ “The Human Creativity and Copilot groups reported higher levels of satisfaction, perceived flexibility, and effectiveness on day 2 compared to the Human Confirmation group.” |
| E38 | T1 | T2 vs C2 | O12 | full sample | Day 2 | ai_variant |  | Figure 3 | In Story writing, Copilot versus Human Confirmation on Overall satisfaction with the writing process, at Day 2. | p. 5 ✓ “The Human Creativity and Copilot groups reported higher levels of satisfaction, perceived flexibility, and effectiveness on day 2 compared to the Human Confirmation group.” |
| E39 | T1 | C2 vs C | O12 | full sample |  | pre_vs_post |  | Figure 3 | In Story writing, Human Confirmation versus Day 1 (No AI) on Overall satisfaction with the writing process. | p. 5 ✓ “Overall process satisfaction did not improve under Human Confirmation” |
| E40 | T1 | T1 vs C | O12 | full sample |  | pre_vs_post |  | Figure 3 | In Story writing, Human Creativity versus Day 1 (No AI) on Overall satisfaction with the writing process. | p. 5 ✓ “whereas Human Creativity and Copilot improved on several other process items” |
| E41 | T1 | T2 vs C | O12 | full sample |  | pre_vs_post |  | Figure 3 | In Story writing, Copilot versus Day 1 (No AI) on Overall satisfaction with the writing process. | p. 5 ✓ “whereas Human Creativity and Copilot improved on several other process items” |
| E42 | T1 | C2 vs C | O13 | full sample |  | pre_vs_post |  | Figure 3 | In Story writing, Human Confirmation versus Day 1 (No AI) on Perceived flexibility of the writing process. | p. 5 ✓ “Under Human Confirmation it fell... no comparable decline under Human Creativity or Copilot.” |
| E43 | T1 | T1 vs C | O13 | full sample |  | pre_vs_post |  | Figure 3 | In Story writing, Human Creativity versus Day 1 (No AI) on Perceived flexibility of the writing process. | p. 5 ✓ “Under Human Confirmation it fell... no comparable decline under Human Creativity or Copilot.” |
| E44 | T1 | T2 vs C | O13 | full sample |  | pre_vs_post |  | Figure 3 | In Story writing, Copilot versus Day 1 (No AI) on Perceived flexibility of the writing process. | p. 5 ✓ “Under Human Confirmation it fell... no comparable decline under Human Creativity or Copilot.” |
| E45 | T1 | T1 vs C2 | O13 | full sample | Day 2 | ai_variant |  | Figure 3 | In Story writing, Human Creativity versus Human Confirmation on Perceived flexibility of the writing process, at Day 2. | p. 5 ✓ “The Human Creativity and Copilot groups reported higher levels of satisfaction, perceived flexibility, and effectiveness on day 2 compared to the Human Confirmation group.” |
| E46 | T1 | T2 vs C2 | O13 | full sample | Day 2 | ai_variant |  | Figure 3 | In Story writing, Copilot versus Human Confirmation on Perceived flexibility of the writing process, at Day 2. | p. 5 ✓ “The Human Creativity and Copilot groups reported higher levels of satisfaction, perceived flexibility, and effectiveness on day 2 compared to the Human Confirmation group.” |
| E47 | T1 | T1 vs C2 | O14 | full sample | Day 2 | ai_variant |  | Figure 3 | In Story writing, Human Creativity versus Human Confirmation on Perceived effectiveness of the writing process, at Day 2. | p. 5 ✓ “The Human Creativity and Copilot groups reported higher levels of satisfaction, perceived flexibility, and effectiveness on day 2 compared to the Human Confirmation group.” |
| E48 | T1 | T2 vs C2 | O14 | full sample | Day 2 | ai_variant |  | Figure 3 | In Story writing, Copilot versus Human Confirmation on Perceived effectiveness of the writing process, at Day 2. | p. 5 ✓ “The Human Creativity and Copilot groups reported higher levels of satisfaction, perceived flexibility, and effectiveness on day 2 compared to the Human Confirmation group.” |
| E49 | T1 | T1 vs C2 | O15 | full sample | Day 2 | ai_variant |  | Figure 3 | In Story writing, Human Creativity versus Human Confirmation on Satisfaction with AI support, at Day 2. | p. 5 ✓ “but reported lower ratings for both AI effectiveness and satisfaction with AI assistance” |
| E50 | T1 | T2 vs C2 | O15 | full sample | Day 2 | ai_variant |  | Figure 3 | In Story writing, Copilot versus Human Confirmation on Satisfaction with AI support, at Day 2. | p. 5 ✓ “but reported lower ratings for both AI effectiveness and satisfaction with AI assistance” |
| E51 | T1 | T1 vs C2 | O16 | full sample | Day 2 | ai_variant |  | Figure 3 | In Story writing, Human Creativity versus Human Confirmation on Perceived effectiveness of AI assistance, at Day 2. | p. 5 ✓ “but reported lower ratings for both AI effectiveness and satisfaction with AI assistance” |
| E52 | T1 | T2 vs C2 | O16 | full sample | Day 2 | ai_variant |  | Figure 3 | In Story writing, Copilot versus Human Confirmation on Perceived effectiveness of AI assistance, at Day 2. | p. 5 ✓ “but reported lower ratings for both AI effectiveness and satisfaction with AI assistance” |
| E53 | T1 | T1 vs C2 | O17 | full sample | Day 2 | ai_variant |  | Figure 3 | In Story writing, Human Creativity versus Human Confirmation on Perceived AI contribution to the story, at Day 2. | p. 5 ✓ “Human Confirmation group acknowledged greater AI contribution... but reported lower ratings for both AI effectiveness and satisfaction with AI assistance” |
| E54 | T1 | T2 vs C2 | O17 | full sample | Day 2 | ai_variant |  | Figure 3 | In Story writing, Copilot versus Human Confirmation on Perceived AI contribution to the story, at Day 2. | p. 5 ✓ “Human Confirmation group acknowledged greater AI contribution... but reported lower ratings for both AI effectiveness and satisfaction with AI assistance” |
| E55 | T1 | C2 vs C | O18 | full sample |  | pre_vs_post |  | Figure 4 | In Story writing, Human Confirmation versus Day 1 (No AI) on Number of genres incorporated per story. | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story ... followed by Copilot ... Human Creativity ... and writing without AI” |
| E56 | T1 | T1 vs C | O18 | full sample |  | pre_vs_post |  | Figure 4 | In Story writing, Human Creativity versus Day 1 (No AI) on Number of genres incorporated per story. | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story ... followed by Copilot ... Human Creativity ... and writing without AI” |
| E57 | T1 | T2 vs C | O18 | full sample |  | pre_vs_post |  | Figure 4 | In Story writing, Copilot versus Day 1 (No AI) on Number of genres incorporated per story. | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story ... followed by Copilot ... Human Creativity ... and writing without AI” |
| E58 | T1 | T1 vs C2 | O18 | full sample | Day 2 | ai_variant |  | Figure 4 | In Story writing, Human Creativity versus Human Confirmation on Number of genres incorporated per story, at Day 2. | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story ... followed by Copilot ... Human Creativity ... and writing without AI” |
| E59 | T1 | T2 vs C2 | O18 | full sample | Day 2 | ai_variant |  | Figure 4 | In Story writing, Copilot versus Human Confirmation on Number of genres incorporated per story, at Day 2. | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story ... followed by Copilot ... Human Creativity ... and writing without AI” |
| E60 | T1 | C2 vs C | O19 | full sample |  | pre_vs_post |  | Figure 4 | In Story writing, Human Confirmation versus Day 1 (No AI) on Genre similarity within group. | p. 5 ✓ “The Human Confirmation group demonstrated significantly higher genre similarity ... compared to writing without AI” |
| E61 | T1 | T1 vs C | O19 | full sample |  | pre_vs_post |  | Figure 4 | In Story writing, Human Creativity versus Day 1 (No AI) on Genre similarity within group. | p. 5 ✓ “In contrast, other conditions which continued to involve human participation in ideation and outlining showed no statistically significant increases in genre similarity compared to writing without AI” |
| E62 | T1 | T2 vs C | O19 | full sample |  | pre_vs_post |  | Figure 4 | In Story writing, Copilot versus Day 1 (No AI) on Genre similarity within group. | p. 5 ✓ “In contrast, other conditions which continued to involve human participation in ideation and outlining showed no statistically significant increases in genre similarity compared to writing without AI” |
| E63 | T1 | T1 vs C2 | O19 | full sample | Day 2 | ai_variant |  | Figure 4 | In Story writing, Human Creativity versus Human Confirmation on Genre similarity within group, at Day 2. | p. 5 ✓ “Figure 4 B demonstrates that when humans were excluded from preproduction, genre similarity increased within groups.” |
| E64 | T1 | T2 vs C2 | O19 | full sample | Day 2 | ai_variant |  | Figure 4 | In Story writing, Copilot versus Human Confirmation on Genre similarity within group, at Day 2. | p. 5 ✓ “Figure 4 B demonstrates that when humans were excluded from preproduction, genre similarity increased within groups.” |
| E65 | T1 | C2 vs C | O20 | full sample |  | pre_vs_post |  | Figure 4 | In Story writing, Human Confirmation versus Day 1 (No AI) on Semantic story similarity within group. | p. 7 ✓ “All AI-assisted conditions showed higher similarity than the day 1 stories” |
| E66 | T1 | T1 vs C | O20 | full sample |  | pre_vs_post |  | Figure 4 | In Story writing, Human Creativity versus Day 1 (No AI) on Semantic story similarity within group. | p. 7 ✓ “All AI-assisted conditions showed higher similarity than the day 1 stories” |
| E67 | T1 | T2 vs C | O20 | full sample |  | pre_vs_post |  | Figure 4 | In Story writing, Copilot versus Day 1 (No AI) on Semantic story similarity within group. | p. 7 ✓ “All AI-assisted conditions showed higher similarity than the day 1 stories” |
| E68 | T1 | T1 vs C2 | O20 | full sample | Day 2 | ai_variant |  | Figure 4 | In Story writing, Human Creativity versus Human Confirmation on Semantic story similarity within group, at Day 2. | p. 7 ✓ “and among the randomized day 2 designs similarity was highest where AI led ideation.” |
| E69 | T1 | T2 vs C2 | O20 | full sample | Day 2 | ai_variant |  | Figure 4 | In Story writing, Copilot versus Human Confirmation on Semantic story similarity within group, at Day 2. | p. 7 ✓ “and among the randomized day 2 designs similarity was highest where AI led ideation.” |
| E70 | T1 | T1 vs C2 | O21 | full sample | Day 2 | ai_variant |  |  | In Story writing, Human Creativity versus Human Confirmation on Expressed pride in the final story, at Day 2. | p. 9 ✓ “Participants in Human Confirmation expressed less pride in the final story than participants in Human Creativity and Copilot combined” |
| E71 | T1 | T2 vs C2 | O21 | full sample | Day 2 | ai_variant |  |  | In Story writing, Copilot versus Human Confirmation on Expressed pride in the final story, at Day 2. | p. 9 ✓ “Participants in Human Confirmation expressed less pride in the final story than participants in Human Creativity and Copilot combined” |
| E72 | T1 | T1 vs C2 | O22 | full sample | Day 2 | ai_variant |  |  | In Story writing, Human Creativity versus Human Confirmation on Sense of partnership with AI, at Day 2. | p. 9 ✓ “and a weaker sense of partnership with AI” |
| E73 | T1 | T2 vs C2 | O22 | full sample | Day 2 | ai_variant |  |  | In Story writing, Copilot versus Human Confirmation on Sense of partnership with AI, at Day 2. | p. 9 ✓ “and a weaker sense of partnership with AI” |
| E74 | T1 | T1 vs T2 | O21 | full sample | Day 2 | ai_vs_ai |  |  | In Story writing, Human Creativity versus Copilot on Expressed pride in the final story, at Day 2. | p. 9 ✓ “Human Creativity and Copilot did not differ on these dimensions (P = 0.28 for pride; P = 0.11 for partnership).” |
| E75 | T1 | T1 vs T2 | O22 | full sample | Day 2 | ai_vs_ai |  |  | In Story writing, Human Creativity versus Copilot on Sense of partnership with AI, at Day 2. | p. 9 ✓ “Human Creativity and Copilot did not differ on these dimensions (P = 0.28 for pride; P = 0.11 for partnership).” |
| E76 | T1 | T1 vs T2 | O6 | full sample | Day 2 | ai_vs_ai |  |  | In Story writing, Human Creativity versus Copilot on Overall story quality, at Day 2. | p. 5 ✓ “The day 1-to-day 2 differences for Human Creativity and Copilot were not statistically distinguishable from one another.” |

## b. The exhibits as printed

### Table 1 (p. 3) — Descriptive statistics.

Cells found on the page: 51/51 (table_cells).

| Category | Variables | N | Mean | SD |
|---|---|---|---|---|
| Personal Characteristics | DAT Score | 280 | 82.28 | 7.13 |
| (Initial Survey) | Creative Writing Experience | 280 | 1.62 | 0.71 |
|  | Creative Writing Ability | 280 | 1.90 | 0.67 |
|  | English Language Proficiency | 280 | 2.77 | 0.43 |
| Quality Metrics | Overall Quality | 2,196 | 4.91 | 1.35 |
| (Rated by 4 Evaluators per Story) | Originality | 2,196 | 4.97 | 1.38 |
|  | Interestingness | 2,196 | 4.87 | 1.46 |
|  | Writing Quality | 2,196 | 5.21 | 1.37 |
|  | Coherence | 2,196 | 5.20 | 1.36 |
| Satisfaction with the Process | Satisfaction | 508 | 4.90 | 1.53 |
| (Exit Surveys on day 1 and 2) | Writing Process Flexibility | 508 | 4.95 | 1.47 |
|  | Process Effectiveness | 508 | 4.73 | 1.57 |
|  | Intent to Reuse Process | 508 | 0.72 | 0.45 |
| Satisfaction with the | Satisfaction with AI | 248 | 5.47 | 1.42 |
| AI Support | AI Effectiveness | 248 | 5.23 | 1.65 |
| (Exit Survey on day 2) | AI’s Contribution | 248 | 0.76 | 0.17 |

*Notes:* This table presents descriptive statistics for our dataset. N denotes participants for Personal Characteristics and Satisfaction with AI Support, evaluator-story ratings for Quality Metrics, and participant-day responses for Satisfaction with the Writing Process.

### Figure 1 (p. 4) — Completion time by collaboration design and day. A) Graph of mean self-reported completion time (total and across writing stages) and 95% CI for collaboration groups, without AI (day 1) and with AI (day 2). B) Relationship between day 1 and day 2 completion times. The line is the regression line based on raw data for each collaboration group. The slope indicates the relationship: a slope of 1 indicates that the gaps between participants’ day 1 times stayed the same on day 2, while a slope of 0 means day 2 times were unrelated to day 1 times within that design. Also plotted are observations binned by day 1 completion times, with larger markers representing bins with more observations.

Shows completion time by collaboration design without and with AI, and relationship between day 1 and day 2 completion times.

| label | value |
|---|---|
| Confidence Interval | 95 |
| slope representing same gap on day 2 | 1 |
| slope representing unrelated times on day 2 | 0 |

Numbers found on the page: 3/3.

### Figure 2 (p. 6) — Overall story quality by collaboration design and day. A) Means and 95% CIs for overall story quality by collaboration group, without AI (day 1) and with AI (day 2). B) Relationship between overall quality on day 1 and on day 2. The line is the regression line based on raw data for each collaboration group. A slope of 1 indicates that the gaps between participants’ day 1 quality stayed the same on day 2, while a slope of 0 indicates day 2 quality was unrelated to day 1 quality within that design. Plotted observations are binned by day 1 overall quality. C) Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2). D) Relationship between DAT score and overall story quality for each day. Observations are binned by DAT score, with the line representing a regression line based on raw, unbinned data. E) Mean values and 95% CIs of overall story quality on day 2 (with AI) across collaboration groups, categorized by low, average, and high DAT scores. With a typical range for DAT scores in the general population being 74 to 82 ( 26 ), we defined the “average DAT” group as scores within this range, and the “low” and “high” groups as below 74 and above 82, respectively.

Displays overall and additional quality metrics by collaboration design and day, along with relationships with baseline quality and DAT scores.

| label | value |
|---|---|
| Confidence Interval | 95 |
| slope representing same gap on day 2 | 1 |
| slope representing unrelated times on day 2 | 0 |
| typical DAT scores lower bound | 74 |
| typical DAT scores upper bound | 82 |
| reference citation | 26 |
| low DAT group bound | 74 |
| high DAT group bound | 82 |

Numbers found on the page: 8/8.

### Figure 3 (p. 7) — Satisfaction with the writing process and with AI support. A) Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales. They responded to three questions: “How would you rate your overall satisfaction with the writing process?,” “Did the writing process allow for flexibility to achieve what you wanted?,” and “Do you feel confident that you will be able to achieve your writing goals with this process?” Additionally, participants indicated whether they would use the same process again (binary Yes/No) by answering: “Did the writing process help to achieve what you wanted? Would you use the same writing process again in the future?” B) Participants evaluated aspects of AI support. They rated the effectiveness of AI assistance by answering: “How satisfied are you with the AI’s help in your writing, including the quality of its suggestions and how much it boosted your productivity?” Their satisfaction with AI support was assessed through the question: “How satisfied were you with the AI-human collaboration experience you were asked to follow?” Lastly, participants quantified AI’s contribution by answering: “Please specify ChatGPT’s contribution to generating the story, using a scale from 0 to 100% (where 0% indicates you contributed 100%, 100% indicates ChatGPT contributed 100%, and 50% indicates an equal contribution from both).”

Displays satisfaction ratings with writing process and AI support across groups, detailing the survey questions and scales used.

| label | value |
|---|---|
| Likert scale points | 7 |
| AI contribution scale minimum | 0 |
| AI contribution scale maximum | 100 |
| Participant contributed exclusively | 0 |
| Participant contributed exclusively human part | 100 |
| ChatGPT contributed exclusively | 100 |
| ChatGPT contributed exclusively AI part | 100 |
| Equal contribution | 50 |

Numbers found on the page: 8/8.

### Figure 4 (p. 8) — Content-diversity measures across conditions. (A) Genre distributions across AI assistance types are shown as percentages (above), with differences from non-AI writing displayed as percentage point changes (below). Since stories can belong to more than one genre, the cumulative percentages exceed 100%. (B) Kernel density plots (left) and means with 95% CIs (right) illustrate genre similarity within conditions. (C) Kernel density plots (left) and means with 95% CIs (right) illustrate story (semantic) similarity within conditions. High similarities indicate that the stories share close semantic features, such as narrative structure, themes, and linguistic style.

Shows genre distributions, genre similarity, and story semantic similarity across conditions.

| label | value |
|---|---|
| cumulative percentage | 100 |
| Confidence Interval | 95 |

Numbers found on the page: 2/2.

### Numbers stated in the text

- p. 2 ✓ “To study these designs, we conducted an experiment with 285 participants who were asked to complete two 1,000-word writing tasks: one without AI and one with AI under a randomly assigned collaboration model.” — sample size and task structure
- p. 2 ✓ “285 students participated in a 2-day study, writing 1,000-word stories without AI (day 1) and with AI assist - ance (day 2).” — study duration and writing task lengths
- p. 2 ✓ “They then wrote a 1,000-word story without any AI assist - ance during a session that lasted 105 minutes, following a seven- sequence structure commonly used in fiction writing [ Supporting Information (SI) Section B.2.4 ].” — task length and duration
- p. 2 ✓ “On day 2, participants wrote a new 1,000-word story during a 105-min session using ChatGPT 3.5, following their assigned col - laboration model.” — day 2 task length and duration
- p. 3 ✓ “Story qual - ity was evaluated by two internal (fellow participants) and two external raters (recruited from the University) using a 1–7 Likert scale for overall quality, originality, interestingness, writ - ing quality, and coherence.” — rating methodology for story quality
- p. 3 ✓ “A total of 549 stories were produced, each receiving four evaluations, totaling 2,196 scores ( SI Sections A.1 and B.4 ).” — number of stories and total evaluation scores
- p. 3 ✓ “We conducted a randomization check using fourteen baseline variables available before treatment on day 2: four par - ticipant characteristics (Creative Writing Experience, Creative Writing Ability, English Language Proficiency, and DAT Score) and 10 day 1 baseline outcomes (five quality ratings, four process- satisfaction measures, and total completion time).” — randomization check variables and outcomes
- p. 4 ✓ “Total comple- tion time was 36.2% lower on day 2 than on day 1, with the lar- gest change during the drafting stage (68.6% lower).” — percentage change in completion and drafting times
- p. 4 ✓ “In the Copilot model, while the productivity gap modestly nar- rowed, the relative differences in completion times among par- ticipants remained significant (b = 0 .70, P < 0.001).” — completion time regression effect for Copilot
- p. 4 ✓ “The Human Creativity model, however, eliminated these productivity differ- ences (b = 0, P = 0 .956), with participants achieving similar com- pletion times on day 2 regardless of their day 1 performance.” — completion time regression effect for Human Creativity
- p. 5 ✓ “The Human Confirmation model demonstrated an intermediate effect ( b = 0.32 , P < 0.05 ), showing a weaker but still significant rela - tionship between day 1 and day 2 completion times.” — completion time regression effect for Human Confirmation
- p. 5 ✓ “However, a participant-fixed- effects difference-in-differences model showed that the day 1-to- day 2 change in overall quality was lower under Human Confirmation than under Copilot ( b = −0.43 , P = 0.007 ).” — overall quality difference for Human Confirmation vs Copilot
- p. 5 ✓ “The cor - responding contrast with Human Creativity was smaller ( b = −0.271 , P = 0.079 ), not statistically significant at the 0.05 level.” — overall quality difference for Human Confirmation vs Human Creativity
- p. 5 ✓ “Within-person paired tests show the same pattern in absolute terms: under Human Confirmation, interestingness fell below the no-AI base - line (4.96 to 4.72; paired-t P = 0.046 , d = −0.22 ), and overall qual - ity and coherence also declined but were not statistically significant, whereas Human Creativity and Copilot showed no such declines ( SI Table S15 ).” — within-person interestingness decline under Human Confirmation
- p. 5 ✓ “As shown in Fig. 2 D, participants with higher DAT scores initially produced higher quality writing on day 1, without AI assistance (b = 0.014, P < 0.05 ).” — effect of DAT score on non-AI writing quality
- p. 5 ✓ “On day 2, the association be - tween DAT score and quality was not statistically distinguishable from zero (b = − 0.001, P = 0.933 ).” — effect of DAT score on AI-assisted writing quality
- p. 5 ✓ “Under Human Confirmation it fell from 5.10 to 4.31 (paired-t P = 0.002 , d = −0.39 ), with no comparable decline under Human Creativity or Copilot.” — decline in perceived flexibility under Human Confirmation
- p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story (mean = 4.07, 95% CI = [3.90, 4.23]), followed by Copilot (mean = 3.76, 95% CI = [3.60, 3.92]), Human Creativity (mean = 3.55, 95% CI = [3.40, 3.69]), and writing without AI (mean = 3.45, 95% CI = [3.36, 3.53]).” — average genres per story across conditions
- p. 5 ✓ “The Human Confirmation group demonstrated significantly higher genre similarity (mean = 0.592, 95% CI = [0.585, 0.598]) compared to writing without AI (mean = 0.532, 95% CI = [0.530, 0.534]).” — genre similarity in Human Confirmation versus no AI
- p. 5 ✓ “In contrast, other condi - tions which continued to involve human participation in ideation and outlining showed no statistically significant increases in genre similarity compared to writing without AI (Human Creativity: mean = 0.533, 95% CI = [0.526, 0.539]; Copilot: mean = 0.527, 95% CI = [0.521, 0.534]).” — genre similarity in Human Creativity and Copilot
- p. 7 ✓ “The Human Confirmation group, where AI had the greatest role, showed the highest similarity (mean = 0.779, 95% CI = [0.767, 0.790]), followed by Copilot (mean = 0.743, 95% CI = [0.731, 0.755]), Human Creativity (mean = 0.710, 95% CI = [0.700, 0.720]), and writing without AI (mean = 0.647, 95% CI = [0.642, 0.653]).” — semantic similarity metrics across conditions
- p. 9 ✓ “Among participants in Human Confirmation, 80.2% explicitly indicated in their reflection that AI generated the initial idea and 54.9% indicated that it gener - ated the outline, whereas participants in Human Creativity gen - erated the initial idea and outline themselves in 77.7 and 77.7% of essays, respectively.” — idea and outline generation attributions by group
- p. 9 ✓ “A stratified random 20% subsample of the essays (n = 54) was inde - pendently coded by a human coder using the same rubric.” — human coding sample size and fraction
- p. 9 ✓ “Participants in Human Confirmation expressed less pride in the final story than participants in Human Creativity and Copilot combined ( P = 0.0052 , nominal) and a weaker sense of partnership with AI ( P = 0.0025 , surviving a Bonferroni correction across the 10 ex - perience themes; Table S21 ).” — pride and partnership contrasts for Human Confirmation
- p. 9 ✓ “Human Creativity and Copilot did not differ on these dimensions ( P = 0.28 for pride; P = 0.11 for partnership).” — pride and partnership comparisons between Human Creativity and Copilot
- p. 11 ✓ “Specifically, 78.5% of participants emphasized idea generation and creativity support, while 58.5% highlighted AI’s ability to streamline routine tasks like drafting, thereby freeing up time for more complex, creative thinking.” — participant emphasis on AI supporting generation and streamlining tasks

## c. The estimates mapped to the estimands

### E1 — In Story writing, Human Confirmation versus Day 1 (No AI) on Total completion time.

*No estimate mapped.*

### E2 — In Story writing, Human Creativity versus Day 1 (No AI) on Total completion time.

*No estimate mapped.*

### E3 — In Story writing, Copilot versus Day 1 (No AI) on Total completion time.

*No estimate mapped.*

### E4 — In Story writing, Human Creativity versus Human Confirmation on Total completion time, at Day 2.

*No estimate mapped.*

### E5 — In Story writing, Copilot versus Human Confirmation on Total completion time, at Day 2.

*No estimate mapped.*

### E6 — In Story writing, Human Creativity versus Human Confirmation on Time spent on outlining stage, at Day 2.

*No estimate mapped.*

### E7 — In Story writing, Copilot versus Human Confirmation on Time spent on outlining stage, at Day 2.

*No estimate mapped.*

### E8 — In Story writing, Human Creativity versus Human Confirmation on Time spent on drafting stage, at Day 2.

*No estimate mapped.*

### E9 — In Story writing, Copilot versus Human Confirmation on Time spent on drafting stage, at Day 2.

*No estimate mapped.*

### E10 — In Story writing, Human Creativity versus Human Confirmation on Time spent on editing stage, at Day 2.

*No estimate mapped.*

### E11 — In Story writing, Copilot versus Human Confirmation on Time spent on editing stage, at Day 2.

*No estimate mapped.*

### E12 — In Story writing, Human Creativity versus Human Confirmation on Slope of day 2 completion time regressed on day 1 completion time, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | text | Regression of day 2 time on day 1 time |  | 0.32 |  |  | 0.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “The Human Creativity model, however, eliminated these productivity differ- ences (b = 0, P = 0 .956)” |  |

*Why E12_1 is the main estimate:* Only estimate provided in the text.

### E13 — In Story writing, Copilot versus Human Confirmation on Slope of day 2 completion time regressed on day 1 completion time, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | text | Regression of day 2 time on day 1 time |  | 0.32 |  |  | 0.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “In the Copilot model, while the productivity gap modestly nar- rowed, the relative differences in completion times among par- ticipants remained significant (b = 0 .70, P < 0.001).” |  |

*Why E13_1 is the main estimate:* Only estimate provided in the text.

### E14 — In Story writing, Human Confirmation versus Day 1 (No AI) on Overall story quality.

*No estimate mapped.*

### E15 — In Story writing, Human Creativity versus Day 1 (No AI) on Overall story quality.

*No estimate mapped.*

### E16 — In Story writing, Copilot versus Day 1 (No AI) on Overall story quality.

*No estimate mapped.*

### E17 — In Story writing, Human Creativity versus Human Confirmation on Overall story quality, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | text | Participant-fixed-effects difference-in-differences model |  |  |  |  |  |  |  |  | -0.271 | difference_in_differences | points |  |  | 0.079 |  |  |  | p. 5 ✓ “The cor - responding contrast with Human Creativity was smaller ( b = −0.271 , P = 0.079 ), not statistically significant at the 0.05 level.” |  |

*Why E17_1 is the main estimate:* Only estimate provided in the text.

### E18 — In Story writing, Copilot versus Human Confirmation on Overall story quality, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | text | Participant-fixed-effects difference-in-differences model |  |  |  |  |  |  |  |  | -0.43 | difference_in_differences | points |  |  | 0.007 |  |  |  | p. 5 ✓ “However, a participant-fixed- effects difference-in-differences model showed that the day 1-to- day 2 change in overall quality was lower under Human Confirmation than under Copilot ( b = −0.43 , P = 0.007 ).” |  |

*Why E18_1 is the main estimate:* Only estimate provided in the text.

### E19 — In Story writing, Human Confirmation versus Day 1 (No AI) on Story interestingness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | text | Within-person paired test |  | 4.96 |  |  | 4.72 |  |  |  |  |  |  |  |  | 0.046 |  |  |  | p. 5 ✓ “Within-person paired tests show the same pattern in absolute terms: under Human Confirmation, interestingness fell below the no-AI base - line (4.96 to 4.72; paired-t P = 0.046 , d = −0.22 )” |  |
| E19_2 | supporting | text | Within-person paired test |  | 4.96 |  |  | 4.72 |  |  |  | -0.22 | standardized_difference | SDs |  |  | 0.046 |  |  |  | p. 5 ✓ “Within-person paired tests show the same pattern in absolute terms: under Human Confirmation, interestingness fell below the no-AI base - line (4.96 to 4.72; paired-t P = 0.046 , d = −0.22 )” |  |

*Why E19_1 is the main estimate:* Raw difference is preferred as main.

### E20 — In Story writing, Human Creativity versus Day 1 (No AI) on Story interestingness.

*No estimate mapped.*

### E21 — In Story writing, Copilot versus Day 1 (No AI) on Story interestingness.

*No estimate mapped.*

### E22 — In Story writing, Human Creativity versus Human Confirmation on Story interestingness, at Day 2.

*No estimate mapped.*

### E23 — In Story writing, Copilot versus Human Confirmation on Story interestingness, at Day 2.

*No estimate mapped.*

### E24 — In Story writing, Human Confirmation versus Day 1 (No AI) on Story coherence.

*No estimate mapped.*

### E25 — In Story writing, Human Creativity versus Day 1 (No AI) on Story coherence.

*No estimate mapped.*

### E26 — In Story writing, Copilot versus Day 1 (No AI) on Story coherence.

*No estimate mapped.*

### E27 — In Story writing, Human Creativity versus Human Confirmation on Story coherence, at Day 2.

*No estimate mapped.*

### E28 — In Story writing, Copilot versus Human Confirmation on Story coherence, at Day 2.

*No estimate mapped.*

### E29 — In Story writing, Human Creativity versus Human Confirmation on Slope of day 2 overall quality regressed on day 1 overall quality, at Day 2.

*No estimate mapped.*

### E30 — In Story writing, Copilot versus Human Confirmation on Slope of day 2 overall quality regressed on day 1 overall quality, at Day 2.

*No estimate mapped.*

### E31 — In Story writing, Human Creativity versus Human Confirmation on Overall story quality, for Low DAT score, at Day 2.

*No estimate mapped.*

### E32 — In Story writing, Copilot versus Human Confirmation on Overall story quality, for Low DAT score, at Day 2.

*No estimate mapped.*

### E33 — In Story writing, Human Creativity versus Human Confirmation on Overall story quality, for Average DAT score, at Day 2.

*No estimate mapped.*

### E34 — In Story writing, Copilot versus Human Confirmation on Overall story quality, for Average DAT score, at Day 2.

*No estimate mapped.*

### E35 — In Story writing, Human Creativity versus Human Confirmation on Overall story quality, for High DAT score, at Day 2.

*No estimate mapped.*

### E36 — In Story writing, Copilot versus Human Confirmation on Overall story quality, for High DAT score, at Day 2.

*No estimate mapped.*

### E37 — In Story writing, Human Creativity versus Human Confirmation on Overall satisfaction with the writing process, at Day 2.

*No estimate mapped.*

### E38 — In Story writing, Copilot versus Human Confirmation on Overall satisfaction with the writing process, at Day 2.

*No estimate mapped.*

### E39 — In Story writing, Human Confirmation versus Day 1 (No AI) on Overall satisfaction with the writing process.

*No estimate mapped.*

### E40 — In Story writing, Human Creativity versus Day 1 (No AI) on Overall satisfaction with the writing process.

*No estimate mapped.*

### E41 — In Story writing, Copilot versus Day 1 (No AI) on Overall satisfaction with the writing process.

*No estimate mapped.*

### E42 — In Story writing, Human Confirmation versus Day 1 (No AI) on Perceived flexibility of the writing process.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | text | Within-person paired test |  | 5.1 |  |  | 4.31 |  |  |  |  |  |  |  |  | 0.002 |  |  |  | p. 5 ✓ “Under Human Confirmation it fell from 5.10 to 4.31 (paired-t P = 0.002 , d = −0.39 ), with no comparable decline under Human Creativity or Copilot.” |  |
| E42_2 | supporting | text | Within-person paired test |  | 5.1 |  |  | 4.31 |  |  |  | -0.39 | standardized_difference | SDs |  |  | 0.002 |  |  |  | p. 5 ✓ “Under Human Confirmation it fell from 5.10 to 4.31 (paired-t P = 0.002 , d = −0.39 ), with no comparable decline under Human Creativity or Copilot.” |  |

*Why E42_1 is the main estimate:* Raw difference is preferred as main.

### E43 — In Story writing, Human Creativity versus Day 1 (No AI) on Perceived flexibility of the writing process.

*No estimate mapped.*

### E44 — In Story writing, Copilot versus Day 1 (No AI) on Perceived flexibility of the writing process.

*No estimate mapped.*

### E45 — In Story writing, Human Creativity versus Human Confirmation on Perceived flexibility of the writing process, at Day 2.

*No estimate mapped.*

### E46 — In Story writing, Copilot versus Human Confirmation on Perceived flexibility of the writing process, at Day 2.

*No estimate mapped.*

### E47 — In Story writing, Human Creativity versus Human Confirmation on Perceived effectiveness of the writing process, at Day 2.

*No estimate mapped.*

### E48 — In Story writing, Copilot versus Human Confirmation on Perceived effectiveness of the writing process, at Day 2.

*No estimate mapped.*

### E49 — In Story writing, Human Creativity versus Human Confirmation on Satisfaction with AI support, at Day 2.

*No estimate mapped.*

### E50 — In Story writing, Copilot versus Human Confirmation on Satisfaction with AI support, at Day 2.

*No estimate mapped.*

### E51 — In Story writing, Human Creativity versus Human Confirmation on Perceived effectiveness of AI assistance, at Day 2.

*No estimate mapped.*

### E52 — In Story writing, Copilot versus Human Confirmation on Perceived effectiveness of AI assistance, at Day 2.

*No estimate mapped.*

### E53 — In Story writing, Human Creativity versus Human Confirmation on Perceived AI contribution to the story, at Day 2.

*No estimate mapped.*

### E54 — In Story writing, Copilot versus Human Confirmation on Perceived AI contribution to the story, at Day 2.

*No estimate mapped.*

### E55 — In Story writing, Human Confirmation versus Day 1 (No AI) on Number of genres incorporated per story.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | text | Sample means |  | 3.45 |  |  | 4.07 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story (mean = 4.07, 95% CI = [3.90, 4.23]), followed by Copilot (mean = 3.76, 95% CI = [3.60, 3.92]), Human Creativity (mean = 3.55, 95% CI = [3.40, 3.69]), and writing without AI (mean = 3.45, 95% CI = [3.36, 3.53]).” |  |

*Why E55_1 is the main estimate:* Only estimate provided in the text.

### E56 — In Story writing, Human Creativity versus Day 1 (No AI) on Number of genres incorporated per story.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_1 | main | text | Sample means |  | 3.45 |  |  | 3.55 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story (mean = 4.07, 95% CI = [3.90, 4.23]), followed by Copilot (mean = 3.76, 95% CI = [3.60, 3.92]), Human Creativity (mean = 3.55, 95% CI = [3.40, 3.69]), and writing without AI (mean = 3.45, 95% CI = [3.36, 3.53]).” |  |

*Why E56_1 is the main estimate:* Only estimate provided in the text.

### E57 — In Story writing, Copilot versus Day 1 (No AI) on Number of genres incorporated per story.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_1 | main | text | Sample means |  | 3.45 |  |  | 3.76 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story (mean = 4.07, 95% CI = [3.90, 4.23]), followed by Copilot (mean = 3.76, 95% CI = [3.60, 3.92]), Human Creativity (mean = 3.55, 95% CI = [3.40, 3.69]), and writing without AI (mean = 3.45, 95% CI = [3.36, 3.53]).” |  |

*Why E57_1 is the main estimate:* Only estimate provided in the text.

### E58 — In Story writing, Human Creativity versus Human Confirmation on Number of genres incorporated per story, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_1 | main | text | Sample means |  | 4.07 |  |  | 3.55 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story (mean = 4.07, 95% CI = [3.90, 4.23]), followed by Copilot (mean = 3.76, 95% CI = [3.60, 3.92]), Human Creativity (mean = 3.55, 95% CI = [3.40, 3.69]), and writing without AI (mean = 3.45, 95% CI = [3.36, 3.53]).” |  |

*Why E58_1 is the main estimate:* Only estimate provided in the text.

### E59 — In Story writing, Copilot versus Human Confirmation on Number of genres incorporated per story, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_1 | main | text | Sample means |  | 4.07 |  |  | 3.76 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story (mean = 4.07, 95% CI = [3.90, 4.23]), followed by Copilot (mean = 3.76, 95% CI = [3.60, 3.92]), Human Creativity (mean = 3.55, 95% CI = [3.40, 3.69]), and writing without AI (mean = 3.45, 95% CI = [3.36, 3.53]).” |  |

*Why E59_1 is the main estimate:* Only estimate provided in the text.

### E60 — In Story writing, Human Confirmation versus Day 1 (No AI) on Genre similarity within group.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_1 | main | text | Sample means |  | 0.532 |  |  | 0.592 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “The Human Confirmation group demonstrated significantly higher genre similarity (mean = 0.592, 95% CI = [0.585, 0.598]) compared to writing without AI (mean = 0.532, 95% CI = [0.530, 0.534]).” |  |

*Why E60_1 is the main estimate:* Only estimate provided in the text.

### E61 — In Story writing, Human Creativity versus Day 1 (No AI) on Genre similarity within group.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_1 | main | text | Sample means |  | 0.532 |  |  | 0.533 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “In contrast, other condi - tions which continued to involve human participation in ideation and outlining showed no statistically significant increases in genre similarity compared to writing without AI (Human Creativity: mean = 0.533, 95% CI = [0.526, 0.539]; Copilot: mean = 0.527, 95% CI = [0.521, 0.534]).” |  |

*Why E61_1 is the main estimate:* Only estimate provided in the text.

### E62 — In Story writing, Copilot versus Day 1 (No AI) on Genre similarity within group.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_1 | main | text | Sample means |  | 0.532 |  |  | 0.527 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “In contrast, other condi - tions which continued to involve human participation in ideation and outlining showed no statistically significant increases in genre similarity compared to writing without AI (Human Creativity: mean = 0.533, 95% CI = [0.526, 0.539]; Copilot: mean = 0.527, 95% CI = [0.521, 0.534]).” |  |

*Why E62_1 is the main estimate:* Only estimate provided in the text.

### E63 — In Story writing, Human Creativity versus Human Confirmation on Genre similarity within group, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_1 | main | text | Sample means |  | 0.592 |  |  | 0.533 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “In contrast, other condi - tions which continued to involve human participation in ideation and outlining showed no statistically significant increases in genre similarity compared to writing without AI (Human Creativity: mean = 0.533, 95% CI = [0.526, 0.539]; Copilot: mean = 0.527, 95% CI = [0.521, 0.534]).” |  |

*Why E63_1 is the main estimate:* Only estimate provided in the text.

### E64 — In Story writing, Copilot versus Human Confirmation on Genre similarity within group, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_1 | main | text | Sample means |  | 0.592 |  |  | 0.527 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “In contrast, other condi - tions which continued to involve human participation in ideation and outlining showed no statistically significant increases in genre similarity compared to writing without AI (Human Creativity: mean = 0.533, 95% CI = [0.526, 0.539]; Copilot: mean = 0.527, 95% CI = [0.521, 0.534]).” |  |

*Why E64_1 is the main estimate:* Only estimate provided in the text.

### E65 — In Story writing, Human Confirmation versus Day 1 (No AI) on Semantic story similarity within group.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_1 | main | text | Sample means |  | 0.647 |  |  | 0.779 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The Human Confirmation group, where AI had the greatest role, showed the highest similarity (mean = 0.779, 95% CI = [0.767, 0.790]), followed by Copilot (mean = 0.743, 95% CI = [0.731, 0.755]), Human Creativity (mean = 0.710, 95% CI = [0.700, 0.720]), and writing without AI (mean = 0.647, 95% CI = [0.642, 0.653]).” |  |

*Why E65_1 is the main estimate:* Only estimate provided in the text.

### E66 — In Story writing, Human Creativity versus Day 1 (No AI) on Semantic story similarity within group.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_1 | main | text | Sample means |  | 0.647 |  |  | 0.71 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The Human Confirmation group, where AI had the greatest role, showed the highest similarity (mean = 0.779, 95% CI = [0.767, 0.790]), followed by Copilot (mean = 0.743, 95% CI = [0.731, 0.755]), Human Creativity (mean = 0.710, 95% CI = [0.700, 0.720]), and writing without AI (mean = 0.647, 95% CI = [0.642, 0.653]).” |  |

*Why E66_1 is the main estimate:* Only estimate provided in the text.

### E67 — In Story writing, Copilot versus Day 1 (No AI) on Semantic story similarity within group.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_1 | main | text | Sample means |  | 0.647 |  |  | 0.743 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The Human Confirmation group, where AI had the greatest role, showed the highest similarity (mean = 0.779, 95% CI = [0.767, 0.790]), followed by Copilot (mean = 0.743, 95% CI = [0.731, 0.755]), Human Creativity (mean = 0.710, 95% CI = [0.700, 0.720]), and writing without AI (mean = 0.647, 95% CI = [0.642, 0.653]).” |  |

*Why E67_1 is the main estimate:* Only estimate provided in the text.

### E68 — In Story writing, Human Creativity versus Human Confirmation on Semantic story similarity within group, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_1 | main | text | Sample means |  | 0.779 |  |  | 0.71 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The Human Confirmation group, where AI had the greatest role, showed the highest similarity (mean = 0.779, 95% CI = [0.767, 0.790]), followed by Copilot (mean = 0.743, 95% CI = [0.731, 0.755]), Human Creativity (mean = 0.710, 95% CI = [0.700, 0.720]), and writing without AI (mean = 0.647, 95% CI = [0.642, 0.653]).” |  |

*Why E68_1 is the main estimate:* Only estimate provided in the text.

### E69 — In Story writing, Copilot versus Human Confirmation on Semantic story similarity within group, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_1 | main | text | Sample means |  | 0.779 |  |  | 0.743 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The Human Confirmation group, where AI had the greatest role, showed the highest similarity (mean = 0.779, 95% CI = [0.767, 0.790]), followed by Copilot (mean = 0.743, 95% CI = [0.731, 0.755]), Human Creativity (mean = 0.710, 95% CI = [0.700, 0.720]), and writing without AI (mean = 0.647, 95% CI = [0.642, 0.653]).” |  |

*Why E69_1 is the main estimate:* Only estimate provided in the text.

### E70 — In Story writing, Human Creativity versus Human Confirmation on Expressed pride in the final story, at Day 2.

*No estimate mapped.*

### E71 — In Story writing, Copilot versus Human Confirmation on Expressed pride in the final story, at Day 2.

*No estimate mapped.*

### E72 — In Story writing, Human Creativity versus Human Confirmation on Sense of partnership with AI, at Day 2.

*No estimate mapped.*

### E73 — In Story writing, Copilot versus Human Confirmation on Sense of partnership with AI, at Day 2.

*No estimate mapped.*

### E74 — In Story writing, Human Creativity versus Copilot on Expressed pride in the final story, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E74_1 | main | text | Test of difference |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.28 |  |  |  | p. 9 ✓ “Human Creativity and Copilot did not differ on these dimensions ( P = 0.28 for pride; P = 0.11 for partnership).” |  |

*Why E74_1 is the main estimate:* Only estimate provided in the text.

### E75 — In Story writing, Human Creativity versus Copilot on Sense of partnership with AI, at Day 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E75_1 | main | text | Test of difference |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.11 |  |  |  | p. 9 ✓ “Human Creativity and Copilot did not differ on these dimensions ( P = 0.28 for pride; P = 0.11 for partnership).” |  |

*Why E75_1 is the main estimate:* Only estimate provided in the text.

### E76 — In Story writing, Human Creativity versus Copilot on Overall story quality, at Day 2.

*No estimate mapped.*

### Estimands without a number

- E1: Figure 1 provides a graphical representation but prints no exact numbers.
- E2: Figure 1 provides a graphical representation but prints no exact numbers.
- E3: Figure 1 provides a graphical representation but prints no exact numbers.
- E4: Figure 1 provides a graphical representation but prints no exact numbers.
- E5: Figure 1 provides a graphical representation but prints no exact numbers.
- E6: Figure 1 provides a graphical representation but prints no exact numbers.
- E7: Figure 1 provides a graphical representation but prints no exact numbers.
- E8: Figure 1 provides a graphical representation but prints no exact numbers.
- E9: Figure 1 provides a graphical representation but prints no exact numbers.
- E10: Figure 1 provides a graphical representation but prints no exact numbers.
- E11: Figure 1 provides a graphical representation but prints no exact numbers.
- E14: The text mentions a decline but says it was not statistically significant, without printing a number.
- E15: The text mentions there was no such decline under Human Creativity, but prints no exact numbers.
- E16: The text mentions there was no such decline under Copilot, but prints no exact numbers.
- E20: The text mentions there was no such decline under Human Creativity, but prints no exact numbers.
- E21: The text mentions there was no such decline under Copilot, but prints no exact numbers.
- E22: Figure 2 provides a graphical representation but prints no exact numbers.
- E23: Figure 2 provides a graphical representation but prints no exact numbers.
- E24: The text mentions coherence declined but it was not statistically significant, without printing a number.
- E25: The text mentions there was no such decline under Human Creativity, but prints no exact numbers.
- E26: The text mentions there was no such decline under Copilot, but prints no exact numbers.
- E27: Figure 2 provides a graphical representation but prints no exact numbers.
- E28: Figure 2 provides a graphical representation but prints no exact numbers.
- E29: Figure 2 provides a graphical representation but prints no exact numbers.
- E30: Figure 2 provides a graphical representation but prints no exact numbers.
- E31: Figure 2 provides a graphical representation but prints no exact numbers.
- E32: Figure 2 provides a graphical representation but prints no exact numbers.
- E33: Figure 2 provides a graphical representation but prints no exact numbers.
- E34: Figure 2 provides a graphical representation but prints no exact numbers.
- E35: Figure 2 provides a graphical representation but prints no exact numbers.
- E36: Figure 2 provides a graphical representation but prints no exact numbers.
- E37: Figure 3 provides a graphical representation but prints no exact numbers.
- E38: Figure 3 provides a graphical representation but prints no exact numbers.
- E39: The text mentions satisfaction did not improve, but prints no exact numbers.
- E40: The text mentions satisfaction improved on several items, but prints no exact numbers.
- E41: The text mentions satisfaction improved on several items, but prints no exact numbers.
- E43: The text mentions there was no comparable decline, but prints no exact numbers.
- E44: The text mentions there was no comparable decline, but prints no exact numbers.
- E45: Figure 3 provides a graphical representation but prints no exact numbers.
- E46: Figure 3 provides a graphical representation but prints no exact numbers.
- E47: Figure 3 provides a graphical representation but prints no exact numbers.
- E48: Figure 3 provides a graphical representation but prints no exact numbers.
- E49: Figure 3 provides a graphical representation but prints no exact numbers.
- E50: Figure 3 provides a graphical representation but prints no exact numbers.
- E51: Figure 3 provides a graphical representation but prints no exact numbers.
- E52: Figure 3 provides a graphical representation but prints no exact numbers.
- E53: Figure 3 provides a graphical representation but prints no exact numbers.
- E54: Figure 3 provides a graphical representation but prints no exact numbers.
- E70: The text compares the Human Confirmation group to Human Creativity and Copilot combined rather than individually, so the contrast is unestimated.
- E71: The text compares the Human Confirmation group to Human Creativity and Copilot combined rather than individually, so the contrast is unestimated.
- E72: The text compares the Human Confirmation group to Human Creativity and Copilot combined rather than individually, so the contrast is unestimated.
- E73: The text compares the Human Confirmation group to Human Creativity and Copilot combined rather than individually, so the contrast is unestimated.
- E76: The text mentions the differences were not statistically distinguishable but prints no exact numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "within_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 285 (p. 2 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | "arXiv:2412.14199" (p. 11 ✓) |
| incentivized | "no" (p. 2 ✓) |
| focus_topic | "productivity" (p. 1 ✗) |
| focus_topic_secondary | ["substitute_complement"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✗) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "writing a 1,000-word story" |
| task_label | "writing_editing" (p. 2 ✓) |
| soc_major_group | "27" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Day 1 (No AI)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 2 ✓) |
| sample_population | "students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | 285 (p. 2 ✓) |
| arm_description | "Wrote a 1,000-word story without any AI assistance." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Human Confirmation" |
| is_baseline | true |
| control_type | "other_ai" (p. 2 ✓) |
| sample_population | "students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "The AI handles all four tasks (ideation, outlining, drafting, and editing) and humans confirm or reject the output." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 2 ✓) |
| ai_role | "human_review" (p. 2 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Human Creativity" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Humans perform preproduction (ideation and outlining) without AI assistance, while the AI executes the production phase (drafting and editing)." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 2 ✓) |
| ai_role | "human_review" (p. 3 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Copilot" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Humans and AI collaborate throughout the entire process from ideation all the way to editing." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 37 result row(s) (12 reference-arm rows, 35 marked main). Quotes found: 128/130.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C2 |  | Slope of day 2 completion time regressed on day 1 completion time | full sample | Day 2 | reference | ✓ |  | 0.32 |  |  |  |  | text |
| T1 | T1 | C2 | Slope of day 2 completion time regressed on day 1 completion time | full sample | Day 2 | main | ✓ |  | 0.0 |  |  |  |  | text |
| T1 | T2 | C2 | Slope of day 2 completion time regressed on day 1 completion time | full sample | Day 2 | main | ✓ |  | 0.7 |  |  |  |  | text |
| T1 | C2 |  | Overall story quality | full sample | Day 2 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Overall story quality | full sample | Day 2 | main | ✓ |  |  |  |  |  | 0.079 | text |
| T1 | T2 | C2 | Overall story quality | full sample | Day 2 | main | ✓ |  |  |  |  |  | 0.007 | text |
| T1 | C |  | Story interestingness | full sample |  | reference | ✓ |  | 4.96 |  |  |  |  | text |
| T1 | C2 | C | Story interestingness | full sample |  | main | ✓ |  | 4.72 |  |  |  | 0.046 | text |
| T1 | C2 | C | Story interestingness | full sample |  | supporting |  |  | 4.72 |  |  |  | 0.046 | text |
| T1 | C |  | Perceived flexibility of the writing process | full sample |  | reference | ✓ |  | 5.1 |  |  |  |  | text |
| T1 | C2 | C | Perceived flexibility of the writing process | full sample |  | main | ✓ |  | 4.31 |  |  |  | 0.002 | text |
| T1 | C2 | C | Perceived flexibility of the writing process | full sample |  | supporting |  |  | 4.31 |  |  |  | 0.002 | text |
| T1 | C |  | Number of genres incorporated per story | full sample |  | reference | ✓ |  | 3.45 |  |  |  |  | text |
| T1 | C2 | C | Number of genres incorporated per story | full sample |  | main | ✓ |  | 4.07 |  |  |  |  | text |
| T1 | T1 | C | Number of genres incorporated per story | full sample |  | main | ✓ |  | 3.55 |  |  |  |  | text |
| T1 | T2 | C | Number of genres incorporated per story | full sample |  | main | ✓ |  | 3.76 |  |  |  |  | text |
| T1 | C2 |  | Number of genres incorporated per story | full sample | Day 2 | reference | ✓ |  | 4.07 |  |  |  |  | text |
| T1 | T1 | C2 | Number of genres incorporated per story | full sample | Day 2 | main | ✓ |  | 3.55 |  |  |  |  | text |
| T1 | T2 | C2 | Number of genres incorporated per story | full sample | Day 2 | main | ✓ |  | 3.76 |  |  |  |  | text |
| T1 | C |  | Genre similarity within group | full sample |  | reference | ✓ |  | 0.532 |  |  |  |  | text |
| T1 | C2 | C | Genre similarity within group | full sample |  | main | ✓ |  | 0.592 |  |  |  |  | text |
| T1 | T1 | C | Genre similarity within group | full sample |  | main | ✓ |  | 0.533 |  |  |  |  | text |
| T1 | T2 | C | Genre similarity within group | full sample |  | main | ✓ |  | 0.527 |  |  |  |  | text |
| T1 | C2 |  | Genre similarity within group | full sample | Day 2 | reference | ✓ |  | 0.592 |  |  |  |  | text |
| T1 | T1 | C2 | Genre similarity within group | full sample | Day 2 | main | ✓ |  | 0.533 |  |  |  |  | text |
| T1 | T2 | C2 | Genre similarity within group | full sample | Day 2 | main | ✓ |  | 0.527 |  |  |  |  | text |
| T1 | C |  | Semantic story similarity within group | full sample |  | reference | ✓ |  | 0.647 |  |  |  |  | text |
| T1 | C2 | C | Semantic story similarity within group | full sample |  | main | ✓ |  | 0.779 |  |  |  |  | text |
| T1 | T1 | C | Semantic story similarity within group | full sample |  | main | ✓ |  | 0.71 |  |  |  |  | text |
| T1 | T2 | C | Semantic story similarity within group | full sample |  | main | ✓ |  | 0.743 |  |  |  |  | text |
| T1 | C2 |  | Semantic story similarity within group | full sample | Day 2 | reference | ✓ |  | 0.779 |  |  |  |  | text |
| T1 | T1 | C2 | Semantic story similarity within group | full sample | Day 2 | main | ✓ |  | 0.71 |  |  |  |  | text |
| T1 | T2 | C2 | Semantic story similarity within group | full sample | Day 2 | main | ✓ |  | 0.743 |  |  |  |  | text |
| T1 | T2 |  | Expressed pride in the final story | full sample | Day 2 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | T2 | Expressed pride in the final story | full sample | Day 2 | main | ✓ |  |  |  |  |  | 0.28 | text |
| T1 | T2 |  | Sense of partnership with AI | full sample | Day 2 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | T2 | Sense of partnership with AI | full sample | Day 2 | main | ✓ |  |  |  |  |  | 0.11 | text |

### Checks: 3 failing, 37 warnings

- **fail** `study.focus_topic` quote_not_found: quote not found in the PDF text (p. 1): "how can we integrate AI to capture its productivity and quality benefits while avoiding losses in creative diversity and"
- **fail** `study.focus_dimension` quote_not_found: quote not found in the PDF text (p. 1): "how can we integrate AI to capture its productivity and quality benefits while avoiding losses in creative diversity and"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.32 does not appear in its quote
- **warn** `tasks[0].arms` several_baselines: 2 reference arms and rows compared with a non-reference arm: ['T2']
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimates[E12_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E13_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E17_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E17_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E18_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E18_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E58_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E59_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E63_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E64_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E68_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E69_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E74_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E75_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 23 of 23
- estimands: 76 in both runs, 0 only here, 0 only in r2
- estimates: 25 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 3/4, arms 32/32
- design cells over 0 runs and the primary: 47 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.preregistered`: 'not_stated' by 2 of 3 readings; also None (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[0].task_label`: 'writing_editing' by 2 of 3 readings; also thinking_creatively (1)
