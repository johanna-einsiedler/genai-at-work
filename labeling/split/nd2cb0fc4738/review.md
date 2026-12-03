# Split extraction, a trial — Designing Human and Generative AI Collaboration (nd2cb0fc4738)

Four passes run 2026-12-03 05:29 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 93,142 input and 91,630 output tokens, about $1.29. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Creative writing task | Writing 1,000-word stories across two days: without AI on day 1, and with AI (under different collaboration models) on day 2. | 285 students | p. 2 ✓ “285 students participated in a 2-day study, writing 1,000-word stories without AI (day 1) and with AI assistance (day 2).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Day 1 (Without AI) | Writing a 1,000-word story without any AI assistance | students | 285 | p. 2 ✓ “285 students participated in a 2-day study, writing 1,000-word stories without AI (day 1)” | p. 2 ✓ “On day 1... wrote a 1,000-word story without any AI assistance during a session that lasted 105 minutes” |
| C2 | T1 | yes | other_ai | Human Confirmation | the AI handles all four tasks (ideation, outlining, drafting, and editing) and humans confirm or reject the output. | students |  |  | p. 2 ✓ “In Human Confirmation, the AI handles all four tasks (ideation, outlining, drafting, and editing) and humans confirm or reject the output.” |
| T1 | T1 |  |  | Human Creativity | humans perform preproduction (ideation and outlining) without AI assistance, while the AI executes the production phase (drafting and editing) with humans confirming or rejecting AI output | students |  |  | p. 2 ✓ “In Human Creativity, humans perform preproduction (ideation and outlining) without AI assistance, while the AI executes the production phase (drafting and editing)” |
| T2 | T1 |  |  | Copilot | humans and AI collaborate throughout the entire process from ideation all the way to editing. | students |  |  | p. 3 ✓ “In Copilot, humans and AI collaborate throughout the entire process from ideation all the way to editing.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Total completion time |  | down | performance | duration | productivity_time | worker | Self-reported on exit surveys | p. 4 ✓ “A) Graph of mean self-reported completion time (total and across writing stages)” |
| O2 | Drafting time |  | down | performance | duration | productivity_time | worker | Self-reported on exit surveys | p. 4 ✓ “The Copilot group showed smaller day 1-to-day 2 reductions in drafting time” |
| O3 | Editing time |  | down | performance | duration | productivity_time | worker | Self-reported on exit surveys | p. 4 ✓ “but required less editing time” |
| O4 | Outlining time |  | down | performance | duration | productivity_time | worker | Self-reported on exit surveys | p. 4 ✓ “the Human Creativity group invested more time in outlining” |
| O5 | Relationship between day 1 and day 2 completion times | slope | neutral | performance | dispersion | performance_dispersion | worker | Regression coefficient of day 2 time on day 1 time | p. 4 ✓ “The line is the regression line based on raw data for each collaboration group.” |
| O6 | Overall story quality | 1 to 7 scale | up | performance | rating | productivity_quality | output | Evaluated by internal and external raters | p. 3 ✓ “Story quality was evaluated by two internal (fellow participants) and two external raters (recruited from the University) using a 1–7 Likert scale for overall quality” |
| O7 | Originality | 1 to 7 scale | up | performance | rating | productivity_quality | output | Evaluated by internal and external raters | p. 3 ✓ “using a 1–7 Likert scale for overall quality, originality, interestingness, writing quality, and coherence.” |
| O8 | Interestingness | 1 to 7 scale | up | performance | rating | productivity_quality | output | Evaluated by internal and external raters | p. 3 ✓ “using a 1–7 Likert scale for overall quality, originality, interestingness, writing quality, and coherence.” |
| O9 | Writing quality | 1 to 7 scale | up | performance | rating | productivity_quality | output | Evaluated by internal and external raters | p. 3 ✓ “using a 1–7 Likert scale for overall quality, originality, interestingness, writing quality, and coherence.” |
| O10 | Coherence | 1 to 7 scale | up | performance | rating | productivity_quality | output | Evaluated by internal and external raters | p. 3 ✓ “using a 1–7 Likert scale for overall quality, originality, interestingness, writing quality, and coherence.” |
| O11 | Relationship between overall quality on day 1 and on day 2 | slope | neutral | performance | dispersion | performance_dispersion | output | Regression coefficient of day 2 quality on day 1 quality | p. 6 ✓ “Relationship between overall quality on day 1 and on day 2. The line is the regression line” |
| O12 | Relationship between DAT score and overall story quality | slope | neutral | performance | dispersion | performance_dispersion | worker | Regression coefficient of overall quality on DAT score | p. 6 ✓ “Relationship between DAT score and overall story quality for each day.” |
| O13 | Overall satisfaction with the writing process | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported on exit survey | p. 7 ✓ “Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales.” |
| O14 | Writing process flexibility | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported on exit survey | p. 7 ✓ “Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales.” |
| O15 | Process effectiveness | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported on exit survey | p. 7 ✓ “Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales.” |
| O16 | Intent to reuse process | binary | up | subjective |  | secondary_outcome | worker | Self-reported on exit survey | p. 7 ✓ “participants indicated whether they would use the same process again (binary Yes/No)” |
| O17 | Satisfaction with AI assistance | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported on exit survey | p. 7 ✓ “Their satisfaction with AI support was assessed through the question: “How satisfied were you with the AI-human collaboration experience you were asked to follow?”” |
| O18 | AI effectiveness | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported on exit survey | p. 7 ✓ “They rated the effectiveness of AI assistance by answering: “How satisfied are you with the AI’s help in your writing, including the quality of its suggestions and how much it boosted your productivity?”” |
| O19 | AI's contribution | percentage | neutral | subjective |  | adoption_usage | worker | Self-reported on exit survey | p. 7 ✓ “participants quantified AI’s contribution by answering: “Please specify ChatGPT’s contribution to generating the story, using a scale from 0 to 100%” |
| O20 | Number of genres per story | count | neutral | performance | other | output_diversity | output | Classified into nine literary fiction genres by GPT-4o | p. 5 ✓ “the number of genres incorporated in each story rose with the amount of creative work assigned to AI” |
| O21 | Share of stories in specific genres | percentage | neutral | performance | other | output_diversity | output | Classified into nine literary fiction genres by GPT-4o | p. 8 ✓ “Genre distributions across AI assistance types are shown as percentages” |
| O22 | Genre similarity | cosine similarity | neutral | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Cosine similarity of genre vectors within condition | p. 5 ✓ “Genre similarity was calculated using cosine similarity between each story’s genre vector” |
| O23 | Story (semantic) similarity | cosine similarity | neutral | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Cosine similarity of embeddings within condition | p. 5 ✓ “These were calculated using cosine similarity between each story’s embedding and the average embedding PNAS Nexus, 2026, Volume 5, Issue” |
| O24 | AI generated the initial idea | percentage | neutral | behaviour |  | other | worker | Coded from reflection essays by large language model | p. 9 ✓ “Among participants in Human Confirmation, 80.2% explicitly indicated in their reflection that AI generated the initial idea” |
| O25 | AI generated the outline | percentage | neutral | behaviour |  | other | worker | Coded from reflection essays by large language model | p. 9 ✓ “and 54.9% indicated that it generated the outline” |
| O26 | Pride in the final story | percentage | up | subjective |  | secondary_outcome | worker | Coded from reflection essays by large language model | p. 9 ✓ “Participants in Human Confirmation expressed less pride in the final story than participants in Human Creativity and Copilot combined” |
| O27 | Partnership with AI | percentage | up | subjective |  | secondary_outcome | worker | Coded from reflection essays by large language model | p. 9 ✓ “and a weaker sense of partnership with AI (P = 0.0025, surviving a Bonferroni correction across the 10 experience themes” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | C2 vs C | O1 | full sample |  | pre_vs_post |  | Figure 1 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Total completion time, for full sample | p. 4 ✓ “Graph of mean self-reported completion time (total and across writing stages) and 95% CI for collaboration groups, without AI (day 1) and with AI (day 2).” |
| E2 | T1 | T1 vs C | O1 | full sample |  | pre_vs_post |  | Figure 1 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Total completion time, for full sample | p. 4 ✓ “Graph of mean self-reported completion time (total and across writing stages) and 95% CI for collaboration groups, without AI (day 1) and with AI (day 2).” |
| E3 | T1 | T2 vs C | O1 | full sample |  | pre_vs_post |  | Figure 1 | In Creative writing task, Copilot versus Day 1 (Without AI) on Total completion time, for full sample | p. 4 ✓ “Graph of mean self-reported completion time (total and across writing stages) and 95% CI for collaboration groups, without AI (day 1) and with AI (day 2).” |
| E4 | T1 | T1 vs C2 | O1 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Human Creativity versus Human Confirmation on Total completion time, for full sample | p. 4 ✓ “difference-in-differences models with participant fixed effects revealed no statistically significant differences in total completion time across groups” |
| E5 | T1 | T2 vs C2 | O1 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Copilot versus Human Confirmation on Total completion time, for full sample | p. 4 ✓ “difference-in-differences models with participant fixed effects revealed no statistically significant differences in total completion time across groups” |
| E6 | T1 | T2 vs T1 | O1 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Copilot versus Human Creativity on Total completion time, for full sample | p. 4 ✓ “difference-in-differences models with participant fixed effects revealed no statistically significant differences in total completion time across groups” |
| E7 | T1 | C2 vs C | O2 | full sample |  | pre_vs_post |  | Figure 1 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Drafting time, for full sample | p. 4 ✓ “Graph of mean self-reported completion time (total and across writing stages) and 95% CI for collaboration groups, without AI (day 1) and with AI (day 2).” |
| E8 | T1 | T1 vs C | O2 | full sample |  | pre_vs_post |  | Figure 1 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Drafting time, for full sample | p. 4 ✓ “Graph of mean self-reported completion time (total and across writing stages) and 95% CI for collaboration groups, without AI (day 1) and with AI (day 2).” |
| E9 | T1 | T2 vs C | O2 | full sample |  | pre_vs_post |  | Figure 1 | In Creative writing task, Copilot versus Day 1 (Without AI) on Drafting time, for full sample | p. 4 ✓ “Graph of mean self-reported completion time (total and across writing stages) and 95% CI for collaboration groups, without AI (day 1) and with AI (day 2).” |
| E10 | T1 | C2 vs C | O3 | full sample |  | pre_vs_post |  | Figure 1 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Editing time, for full sample | p. 4 ✓ “Graph of mean self-reported completion time (total and across writing stages) and 95% CI for collaboration groups, without AI (day 1) and with AI (day 2).” |
| E11 | T1 | T1 vs C | O3 | full sample |  | pre_vs_post |  | Figure 1 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Editing time, for full sample | p. 4 ✓ “Graph of mean self-reported completion time (total and across writing stages) and 95% CI for collaboration groups, without AI (day 1) and with AI (day 2).” |
| E12 | T1 | T2 vs C | O3 | full sample |  | pre_vs_post |  | Figure 1 | In Creative writing task, Copilot versus Day 1 (Without AI) on Editing time, for full sample | p. 4 ✓ “Graph of mean self-reported completion time (total and across writing stages) and 95% CI for collaboration groups, without AI (day 1) and with AI (day 2).” |
| E13 | T1 | T1 vs C2 | O5 | full sample |  | ai_vs_ai |  | Figure 1 | In Creative writing task, Human Creativity versus Human Confirmation on Relationship between day 1 and day 2 completion times, for full sample | p. 4 ✓ “The relationship between day 1 and day 2 completion times varied significantly across collaboration models.” |
| E14 | T1 | T2 vs C2 | O5 | full sample |  | ai_vs_ai |  | Figure 1 | In Creative writing task, Copilot versus Human Confirmation on Relationship between day 1 and day 2 completion times, for full sample | p. 4 ✓ “The relationship between day 1 and day 2 completion times varied significantly across collaboration models.” |
| E15 | T1 | T2 vs T1 | O5 | full sample |  | ai_vs_ai |  | Figure 1 | In Creative writing task, Copilot versus Human Creativity on Relationship between day 1 and day 2 completion times, for full sample | p. 4 ✓ “The relationship between day 1 and day 2 completion times varied significantly across collaboration models.” |
| E16 | T1 | C2 vs C | O6 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Overall story quality, for full sample | p. 6 ✓ “Means and 95% CIs for overall story quality by collaboration group, without AI (day 1) and with AI (day 2).” |
| E17 | T1 | T1 vs C | O6 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Overall story quality, for full sample | p. 6 ✓ “Means and 95% CIs for overall story quality by collaboration group, without AI (day 1) and with AI (day 2).” |
| E18 | T1 | T2 vs C | O6 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Copilot versus Day 1 (Without AI) on Overall story quality, for full sample | p. 6 ✓ “Means and 95% CIs for overall story quality by collaboration group, without AI (day 1) and with AI (day 2).” |
| E19 | T1 | T2 vs C2 | O6 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Copilot versus Human Confirmation on Overall story quality, for full sample | p. 5 ✓ “difference-in-differences model ... showed that the day 1-to-day 2 change in overall quality was lower under Human Confirmation than under Copilot” |
| E20 | T1 | T1 vs C2 | O6 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Human Creativity versus Human Confirmation on Overall story quality, for full sample | p. 5 ✓ “The corresponding contrast with Human Creativity was smaller (b = -0.271, P = 0.079)” |
| E21 | T1 | T2 vs T1 | O6 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Copilot versus Human Creativity on Overall story quality, for full sample | p. 5 ✓ “The day 1-to-day 2 differences for Human Creativity and Copilot were not statistically distinguishable from one another.” |
| E22 | T1 | C2 vs C | O7 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Originality, for full sample | p. 6 ✓ “Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2).” |
| E23 | T1 | T1 vs C | O7 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Originality, for full sample | p. 6 ✓ “Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2).” |
| E24 | T1 | T2 vs C | O7 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Copilot versus Day 1 (Without AI) on Originality, for full sample | p. 6 ✓ “Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2).” |
| E25 | T1 | C2 vs C | O8 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Interestingness, for full sample | p. 6 ✓ “Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2).” |
| E26 | T1 | T1 vs C | O8 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Interestingness, for full sample | p. 6 ✓ “Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2).” |
| E27 | T1 | T2 vs C | O8 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Copilot versus Day 1 (Without AI) on Interestingness, for full sample | p. 6 ✓ “Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2).” |
| E28 | T1 | C2 vs C | O9 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Writing quality, for full sample | p. 6 ✓ “Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2).” |
| E29 | T1 | T1 vs C | O9 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Writing quality, for full sample | p. 6 ✓ “Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2).” |
| E30 | T1 | T2 vs C | O9 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Copilot versus Day 1 (Without AI) on Writing quality, for full sample | p. 6 ✓ “Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2).” |
| E31 | T1 | C2 vs C | O10 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Coherence, for full sample | p. 6 ✓ “Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2).” |
| E32 | T1 | T1 vs C | O10 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Coherence, for full sample | p. 6 ✓ “Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2).” |
| E33 | T1 | T2 vs C | O10 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Copilot versus Day 1 (Without AI) on Coherence, for full sample | p. 6 ✓ “Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2).” |
| E34 | T1 | T1 vs C2 | O11 | full sample |  | ai_vs_ai |  | Figure 2 | In Creative writing task, Human Creativity versus Human Confirmation on Relationship between overall quality on day 1 and on day 2, for full sample | p. 5 ✓ “writers with stronger day 1 (no-AI) performance were less effective under Human Confirmation than under Human Creativity or Copilot” |
| E35 | T1 | T2 vs C2 | O11 | full sample |  | ai_vs_ai |  | Figure 2 | In Creative writing task, Copilot versus Human Confirmation on Relationship between overall quality on day 1 and on day 2, for full sample | p. 5 ✓ “writers with stronger day 1 (no-AI) performance were less effective under Human Confirmation than under Human Creativity or Copilot” |
| E36 | T1 | C2 vs C | O12 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Relationship between DAT score and overall story quality, for full sample | p. 6 ✓ “Relationship between DAT score and overall story quality for each day.” |
| E37 | T1 | T1 vs C | O12 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Relationship between DAT score and overall story quality, for full sample | p. 6 ✓ “Relationship between DAT score and overall story quality for each day.” |
| E38 | T1 | T2 vs C | O12 | full sample |  | pre_vs_post |  | Figure 2 | In Creative writing task, Copilot versus Day 1 (Without AI) on Relationship between DAT score and overall story quality, for full sample | p. 6 ✓ “Relationship between DAT score and overall story quality for each day.” |
| E39 | T1 | T1 vs C2 | O6 | low DAT scores |  | ai_vs_ai |  | Figure 2 | In Creative writing task, Human Creativity versus Human Confirmation on Overall story quality, for low DAT scores | p. 5 ✓ “Writers in the Average and High DAT groups produced higher-quality stories under Human Creativity and Copilot than under Human Confirmation.” |
| E40 | T1 | T1 vs C2 | O6 | average DAT scores |  | ai_vs_ai |  | Figure 2 | In Creative writing task, Human Creativity versus Human Confirmation on Overall story quality, for average DAT scores | p. 5 ✓ “Writers in the Average and High DAT groups produced higher-quality stories under Human Creativity and Copilot than under Human Confirmation.” |
| E41 | T1 | T1 vs C2 | O6 | high DAT scores |  | ai_vs_ai |  | Figure 2 | In Creative writing task, Human Creativity versus Human Confirmation on Overall story quality, for high DAT scores | p. 5 ✓ “Writers in the Average and High DAT groups produced higher-quality stories under Human Creativity and Copilot than under Human Confirmation.” |
| E42 | T1 | T2 vs C2 | O6 | low DAT scores |  | ai_vs_ai |  | Figure 2 | In Creative writing task, Copilot versus Human Confirmation on Overall story quality, for low DAT scores | p. 5 ✓ “Writers in the Average and High DAT groups produced higher-quality stories under Human Creativity and Copilot than under Human Confirmation.” |
| E43 | T1 | T2 vs C2 | O6 | average DAT scores |  | ai_vs_ai |  | Figure 2 | In Creative writing task, Copilot versus Human Confirmation on Overall story quality, for average DAT scores | p. 5 ✓ “Writers in the Average and High DAT groups produced higher-quality stories under Human Creativity and Copilot than under Human Confirmation.” |
| E44 | T1 | T2 vs C2 | O6 | high DAT scores |  | ai_vs_ai |  | Figure 2 | In Creative writing task, Copilot versus Human Confirmation on Overall story quality, for high DAT scores | p. 5 ✓ “Writers in the Average and High DAT groups produced higher-quality stories under Human Creativity and Copilot than under Human Confirmation.” |
| E45 | T1 | C2 vs C | O13 | full sample |  | pre_vs_post |  | Figure 3 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Overall satisfaction with the writing process, for full sample | p. 7 ✓ “Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales.” |
| E46 | T1 | T1 vs C | O13 | full sample |  | pre_vs_post |  | Figure 3 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Overall satisfaction with the writing process, for full sample | p. 7 ✓ “Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales.” |
| E47 | T1 | T2 vs C | O13 | full sample |  | pre_vs_post |  | Figure 3 | In Creative writing task, Copilot versus Day 1 (Without AI) on Overall satisfaction with the writing process, for full sample | p. 7 ✓ “Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales.” |
| E48 | T1 | T1 vs C2 | O13 | full sample |  | ai_vs_ai |  | Figure 3 | In Creative writing task, Human Creativity versus Human Confirmation on Overall satisfaction with the writing process, for full sample | p. 5 ✓ “The Human Creativity and Copilot groups reported higher levels of satisfaction, perceived flexibility, and effectiveness on day 2 compared to the Human Confirmation group.” |
| E49 | T1 | T2 vs C2 | O13 | full sample |  | ai_vs_ai |  | Figure 3 | In Creative writing task, Copilot versus Human Confirmation on Overall satisfaction with the writing process, for full sample | p. 5 ✓ “The Human Creativity and Copilot groups reported higher levels of satisfaction, perceived flexibility, and effectiveness on day 2 compared to the Human Confirmation group.” |
| E50 | T1 | C2 vs C | O14 | full sample |  | pre_vs_post |  | Figure 3 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Writing process flexibility, for full sample | p. 7 ✓ “Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales.” |
| E51 | T1 | T1 vs C | O14 | full sample |  | pre_vs_post |  | Figure 3 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Writing process flexibility, for full sample | p. 7 ✓ “Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales.” |
| E52 | T1 | T2 vs C | O14 | full sample |  | pre_vs_post |  | Figure 3 | In Creative writing task, Copilot versus Day 1 (Without AI) on Writing process flexibility, for full sample | p. 7 ✓ “Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales.” |
| E53 | T1 | C2 vs C | O15 | full sample |  | pre_vs_post |  | Figure 3 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Process effectiveness, for full sample | p. 7 ✓ “Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales.” |
| E54 | T1 | T1 vs C | O15 | full sample |  | pre_vs_post |  | Figure 3 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Process effectiveness, for full sample | p. 7 ✓ “Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales.” |
| E55 | T1 | T2 vs C | O15 | full sample |  | pre_vs_post |  | Figure 3 | In Creative writing task, Copilot versus Day 1 (Without AI) on Process effectiveness, for full sample | p. 7 ✓ “Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales.” |
| E56 | T1 | T1 vs C2 | O17 | full sample |  | ai_vs_ai |  | Figure 3 | In Creative writing task, Human Creativity versus Human Confirmation on Satisfaction with AI assistance, for full sample | p. 7 ✓ “Participants evaluated aspects of AI support.” |
| E57 | T1 | T2 vs C2 | O17 | full sample |  | ai_vs_ai |  | Figure 3 | In Creative writing task, Copilot versus Human Confirmation on Satisfaction with AI assistance, for full sample | p. 7 ✓ “Participants evaluated aspects of AI support.” |
| E58 | T1 | T1 vs C2 | O18 | full sample |  | ai_vs_ai |  | Figure 3 | In Creative writing task, Human Creativity versus Human Confirmation on AI effectiveness, for full sample | p. 7 ✓ “Participants evaluated aspects of AI support.” |
| E59 | T1 | T2 vs C2 | O18 | full sample |  | ai_vs_ai |  | Figure 3 | In Creative writing task, Copilot versus Human Confirmation on AI effectiveness, for full sample | p. 7 ✓ “Participants evaluated aspects of AI support.” |
| E60 | T1 | C2 vs C | O20 | full sample |  | pre_vs_post |  |  | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Number of genres per story, for full sample | p. 5 ✓ “the number of genres incorporated in each story rose with the amount of creative work assigned to AI” |
| E61 | T1 | T1 vs C | O20 | full sample |  | pre_vs_post |  |  | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Number of genres per story, for full sample | p. 5 ✓ “the number of genres incorporated in each story rose with the amount of creative work assigned to AI” |
| E62 | T1 | T2 vs C | O20 | full sample |  | pre_vs_post |  |  | In Creative writing task, Copilot versus Day 1 (Without AI) on Number of genres per story, for full sample | p. 5 ✓ “the number of genres incorporated in each story rose with the amount of creative work assigned to AI” |
| E63 | T1 | T1 vs C2 | O20 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Human Creativity versus Human Confirmation on Number of genres per story, for full sample | p. 5 ✓ “the number of genres incorporated in each story rose with the amount of creative work assigned to AI” |
| E64 | T1 | T2 vs C2 | O20 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Copilot versus Human Confirmation on Number of genres per story, for full sample | p. 5 ✓ “the number of genres incorporated in each story rose with the amount of creative work assigned to AI” |
| E65 | T1 | C2 vs C | O21 | full sample |  | pre_vs_post |  | Figure 4 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Share of stories in specific genres, for full sample | p. 8 ✓ “Genre distributions across AI assistance types are shown as percentages” |
| E66 | T1 | T1 vs C | O21 | full sample |  | pre_vs_post |  | Figure 4 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Share of stories in specific genres, for full sample | p. 8 ✓ “Genre distributions across AI assistance types are shown as percentages” |
| E67 | T1 | T2 vs C | O21 | full sample |  | pre_vs_post |  | Figure 4 | In Creative writing task, Copilot versus Day 1 (Without AI) on Share of stories in specific genres, for full sample | p. 8 ✓ “Genre distributions across AI assistance types are shown as percentages” |
| E68 | T1 | C2 vs C | O22 | full sample |  | pre_vs_post |  | Figure 4 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Genre similarity, for full sample | p. 8 ✓ “Kernel density plots (left) and means with 95% CIs (right) illustrate genre similarity within conditions.” |
| E69 | T1 | T1 vs C | O22 | full sample |  | pre_vs_post |  | Figure 4 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Genre similarity, for full sample | p. 8 ✓ “Kernel density plots (left) and means with 95% CIs (right) illustrate genre similarity within conditions.” |
| E70 | T1 | T2 vs C | O22 | full sample |  | pre_vs_post |  | Figure 4 | In Creative writing task, Copilot versus Day 1 (Without AI) on Genre similarity, for full sample | p. 8 ✓ “Kernel density plots (left) and means with 95% CIs (right) illustrate genre similarity within conditions.” |
| E71 | T1 | T1 vs C2 | O22 | full sample |  | ai_vs_ai |  | Figure 4 | In Creative writing task, Human Creativity versus Human Confirmation on Genre similarity, for full sample | p. 8 ✓ “Kernel density plots (left) and means with 95% CIs (right) illustrate genre similarity within conditions.” |
| E72 | T1 | T2 vs C2 | O22 | full sample |  | ai_vs_ai |  | Figure 4 | In Creative writing task, Copilot versus Human Confirmation on Genre similarity, for full sample | p. 8 ✓ “Kernel density plots (left) and means with 95% CIs (right) illustrate genre similarity within conditions.” |
| E73 | T1 | C2 vs C | O23 | full sample |  | pre_vs_post |  | Figure 4 | In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Story (semantic) similarity, for full sample | p. 8 ✓ “Kernel density plots (left) and means with 95% CIs (right) illustrate story (semantic) similarity within conditions.” |
| E74 | T1 | T1 vs C | O23 | full sample |  | pre_vs_post |  | Figure 4 | In Creative writing task, Human Creativity versus Day 1 (Without AI) on Story (semantic) similarity, for full sample | p. 8 ✓ “Kernel density plots (left) and means with 95% CIs (right) illustrate story (semantic) similarity within conditions.” |
| E75 | T1 | T2 vs C | O23 | full sample |  | pre_vs_post |  | Figure 4 | In Creative writing task, Copilot versus Day 1 (Without AI) on Story (semantic) similarity, for full sample | p. 8 ✓ “Kernel density plots (left) and means with 95% CIs (right) illustrate story (semantic) similarity within conditions.” |
| E76 | T1 | T1 vs C2 | O23 | full sample |  | ai_vs_ai |  | Figure 4 | In Creative writing task, Human Creativity versus Human Confirmation on Story (semantic) similarity, for full sample | p. 8 ✓ “Kernel density plots (left) and means with 95% CIs (right) illustrate story (semantic) similarity within conditions.” |
| E77 | T1 | T2 vs C2 | O23 | full sample |  | ai_vs_ai |  | Figure 4 | In Creative writing task, Copilot versus Human Confirmation on Story (semantic) similarity, for full sample | p. 8 ✓ “Kernel density plots (left) and means with 95% CIs (right) illustrate story (semantic) similarity within conditions.” |
| E78 | T1 | T1 vs C2 | O24 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Human Creativity versus Human Confirmation on AI generated the initial idea, for full sample | p. 9 ✓ “The analysis revealed that the three collaboration designs differed primarily in who controlled ideation and outlining” |
| E79 | T1 | T2 vs C2 | O24 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Copilot versus Human Confirmation on AI generated the initial idea, for full sample | p. 9 ✓ “The analysis revealed that the three collaboration designs differed primarily in who controlled ideation and outlining” |
| E80 | T1 | T1 vs C2 | O25 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Human Creativity versus Human Confirmation on AI generated the outline, for full sample | p. 9 ✓ “The analysis revealed that the three collaboration designs differed primarily in who controlled ideation and outlining” |
| E81 | T1 | T2 vs C2 | O25 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Copilot versus Human Confirmation on AI generated the outline, for full sample | p. 9 ✓ “The analysis revealed that the three collaboration designs differed primarily in who controlled ideation and outlining” |
| E82 | T1 | T1 vs C2 | O26 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Human Creativity versus Human Confirmation on Pride in the final story, for full sample | p. 9 ✓ “Participants in Human Confirmation expressed less pride in the final story than participants in Human Creativity and Copilot combined” |
| E83 | T1 | T2 vs C2 | O26 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Copilot versus Human Confirmation on Pride in the final story, for full sample | p. 9 ✓ “Participants in Human Confirmation expressed less pride in the final story than participants in Human Creativity and Copilot combined” |
| E84 | T1 | T1 vs C2 | O27 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Human Creativity versus Human Confirmation on Partnership with AI, for full sample | p. 9 ✓ “and a weaker sense of partnership with AI (P = 0.0025, surviving a Bonferroni correction across the 10 experience themes” |
| E85 | T1 | T2 vs C2 | O27 | full sample |  | ai_vs_ai |  |  | In Creative writing task, Copilot versus Human Confirmation on Partnership with AI, for full sample | p. 9 ✓ “and a weaker sense of partnership with AI (P = 0.0025, surviving a Bonferroni correction across the 10 experience themes” |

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
|  | Writing Process Flexibility | 508 | 4.95 | 1.47 |
| (Exit Surveys on day 1 and 2) | Process Effectiveness | 508 | 4.73 | 1.57 |
|  | Intent to Reuse Process | 508 | 0.72 | 0.45 |
| Satisfaction with the | Satisfaction with AI | 248 | 5.47 | 1.42 |
| AI Support | AI Effectiveness | 248 | 5.23 | 1.65 |
| (Exit Survey on day 2) | AI’s Contribution | 248 | 0.76 | 0.17 |

*Notes:* This table presents descriptive statistics for our dataset. N denotes participants for Personal Characteristics and Satisfaction with AI Support, evaluator-story ratings for Quality Metrics, and participant-day responses for Satisfaction with the Writing Process.

### Figure 1 (p. 4) — Completion time by collaboration design and day. A) Graph of mean self-reported completion time (total and across writing stages) and 95% CI for collaboration groups, without AI (day 1) and with AI (day 2). B) Relationship between day 1 and day 2 completion times. The line is the regression line based on raw data for each collaboration group. The slope indicates the relationship: a slope of 1 indicates that the gaps between participants’ day 1 times stayed the same on day 2, while a slope of 0 means day 2 times were unrelated to day 1 times within that design. Also plotted are observations binned by day 1 completion times, with larger markers representing bins with more observations.

Displays self-reported completion time without AI vs with AI, along with the relationship between day 1 and day 2 completion times.

| label | value |
|---|---|
| CI | 95% |
| slope indicating that the gaps between participants' day 1 times stayed the same on day 2 | 1 |
| slope meaning day 2 times were unrelated to day 1 times | 0 |

Numbers found on the page: 3/3.

### Figure 2 (p. 6) — Overall story quality by collaboration design and day. A) Means and 95% CIs for overall story quality by collaboration group, without AI (day 1) and with AI (day 2). B) Relationship between overall quality on day 1 and on day 2. The line is the regression line based on raw data for each collaboration group. A slope of 1 indicates that the gaps between participants’ day 1 quality stayed the same on day 2, while a slope of 0 indicates day 2 quality was unrelated to day 1 quality within that design. Plotted observations are binned by day 1 overall quality. C) Mean values of additional quality metrics and 95% CIs by collaboration group, without AI (day 1) and with AI (day 2). D) Relationship between DAT score and overall story quality for each day. Observations are binned by DAT score, with the line representing a regression line based on raw, unbinned data. E) Mean values and 95% CIs of overall story quality on day 2 (with AI) across collaboration groups, categorized by low, average, and high DAT scores. With a typical range for DAT scores in the general population being 74 to 82 ( 26 ), we defined the “average DAT” group as scores within this range, and the “low” and “high” groups as below 74 and above 82, respectively.

Shows overall story quality metrics by collaboration group and its relationship with day 1 quality and DAT scores.

| label | value |
|---|---|
| CIs | 95% |
| slope indicating that the gaps between participants' day 1 quality stayed the same on day 2 | 1 |
| slope indicating day 2 quality was unrelated to day 1 quality | 0 |
| lower typical range for DAT scores | 74 |
| upper typical range for DAT scores | 82 |

Numbers found on the page: 5/5.

### Figure 3 (p. 7) — Satisfaction with the writing process and with AI support. A) Participants rated their overall satisfaction, flexibility, and process effectiveness on 7-point Likert scales. They responded to three questions: “How would you rate your overall satisfaction with the writing process?,” “Did the writing process allow for flexibility to achieve what you wanted?,” and “Do you feel confident that you will be able to achieve your writing goals with this process?” Additionally, participants indicated whether they would use the same process again (binary Yes/No) by answering: “Did the writing process help to achieve what you wanted? Would you use the same writing process again in the future?” B) Participants evaluated aspects of AI support. They rated the effectiveness of AI assistance by answering: “How satisfied are you with the AI’s help in your writing, including the quality of its suggestions and how much it boosted your productivity?” Their satisfaction with AI support was assessed through the question: “How satisfied were you with the AI-human collaboration experience you were asked to follow?” Lastly, participants quantified AI’s contribution by answering: “Please specify ChatGPT’s contribution to generating the story, using a scale from 0 to 100% (where 0% indicates you contributed 100%, 100% indicates ChatGPT contributed 100%, and 50% indicates an equal contribution from both).”

Details participant satisfaction and evaluation of AI contribution via survey scales.

| label | value |
|---|---|
| Likert scales | 7-point |
| scale minimum | 0 |
| scale maximum | 100% |
| indicates you contributed 100% | 0% |
| you contributed | 100% |
| indicates ChatGPT contributed 100% | 100% |
| indicates an equal contribution | 50% |

Numbers found on the page: 7/7.

### Figure 4 (p. 8) — Content-diversity measures across conditions. (A) Genre distributions across AI assistance types are shown as percentages (above), with differences from non-AI writing displayed as percentage point changes (below). Since stories can belong to more than one genre, the cumulative percentages exceed 100%. (B) Kernel density plots (left) and means with 95% CIs (right) illustrate genre similarity within conditions. (C) Kernel density plots (left) and means with 95% CIs (right) illustrate story (semantic) similarity within conditions. High similarities indicate that the stories share close semantic features, such as narrative structure, themes, and linguistic style.

Shows content-diversity and similarity distributions for genres and semantic features across conditions.

| label | value |
|---|---|
| cumulative percentages exceed | 100% |
| CIs | 95% |

Numbers found on the page: 2/2.

### Numbers stated in the text

- p. 2 ✓ “285 students participated in a 2-day study, writing 1,000-word stories without AI (day 1) and with AI assistance (day 2).” — Participant count and task design.
- p. 2 ✓ “They then wrote a 1,000-word story without any AI assistance during a session that lasted 105 minutes, following a seven-sequence structure commonly used in fiction writing [ Supporting Information (SI) Section B.2.4 ].” — Task word count and time limit.
- p. 3 ✓ “A total of 549 stories were produced, each receiving four evaluations, totaling 2,196 scores ( SI Sections A.1 and B.4 ).” — Total number of stories and scores generated.
- p. 4 ✓ “Total completion time was 36.2% lower on day 2 than on day 1, with the largest change during the drafting stage (68.6% lower).” — Reduction in total and drafting completion times.
- p. 4 ✓ “In the Copilot model, while the productivity gap modestly narrowed, the relative differences in completion times among participants remained significant (b = 0.70, P < 0.001).” — Day 1 to day 2 completion time correlation in Copilot.
- p. 4 ✓ “The Human Creativity model, however, eliminated these productivity differences (b = 0, P = 0.956), with participants achieving similar completion times on day 2 regardless of their day 1 performance.” — Day 1 to day 2 completion time correlation in Human Creativity.
- p. 5 ✓ “The Human Confirmation model demonstrated an intermediate effect ( b = 0.32 , P < 0.05 ), showing a weaker but still significant relationship between day 1 and day 2 completion times.” — Day 1 to day 2 completion time correlation in Human Confirmation.
- p. 5 ✓ “However, a participant-fixed-effects difference-in-differences model showed that the day 1-to-day 2 change in overall quality was lower under Human Confirmation than under Copilot ( b = −0.43 , P = 0.007 ).” — Difference in quality change for Human Confirmation vs Copilot.
- p. 5 ✓ “The corresponding contrast with Human Creativity was smaller ( b = −0.271 , P = 0.079 ), not statistically significant at the 0.05 level.” — Difference in quality change for Human Confirmation vs Human Creativity.
- p. 5 ✓ “Within-person paired tests show the same pattern in absolute terms: under Human Confirmation, interestingness fell below the no-AI baseline (4.96 to 4.72; paired-t P = 0.046 , d = −0.22 ), and overall quality and coherence also declined but were not statistically significant, whereas Human Creativity and Copilot showed no such declines” — Decline in interestingness metric under Human Confirmation.
- p. 5 ✓ “As shown in Fig. 2 D, participants with higher DAT scores initially produced higher quality writing on day 1, without AI assistance (b = 0.014, P < 0.05 ).” — Effect of DAT score on quality without AI.
- p. 5 ✓ “On day 2, the association between DAT score and quality was not statistically distinguishable from zero (b = − 0.001, P = 0.933 ).” — Effect of DAT score on quality with AI.
- p. 5 ✓ “From day 1 to day 2, perceived flexibility showed the clearest within-person decline. Under Human Confirmation it fell from 5.10 to 4.31 (paired-t P = 0.002 , d = −0.39 ), with no comparable decline under Human Creativity or Copilot.” — Decline in perceived flexibility under Human Confirmation.
- p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story (mean = 4.07, 95% CI = [3.90, 4.23]), followed by Copilot (mean = 3.76, 95% CI = [3.60, 3.92]), Human Creativity (mean = 3.55, 95% CI = [3.40, 3.69]), and writing without AI (mean = 3.45, 95% CI = [3.36, 3.53]).” — Average number of genres per story by condition.
- p. 5 ✓ “The Human Confirmation group demonstrated significantly higher genre similarity (mean = 0.592, 95% CI = [0.585, 0.598]) compared to writing without AI (mean = 0.532, 95% CI = [0.530, 0.534]).” — Genre similarity mean scores for Human Confirmation vs non-AI.
- p. 7 ✓ “The Human Confirmation group, where AI had the greatest role, showed the highest similarity (mean = 0.779, 95% CI = [0.767, 0.790]), followed by Copilot (mean = 0.743, 95% CI = [0.731, 0.755]), Human Creativity (mean = 0.710, 95% CI = [0.700, 0.720]), and writing without AI (mean = 0.647, 95% CI = [0.642, 0.653]).” — Semantic similarity of stories across the different test conditions.
- p. 9 ✓ “Among participants in Human Confirmation, 80.2% explicitly indicated in their reflection that AI generated the initial idea and 54.9% indicated that it generated the outline, whereas participants in Human Creativity generated the initial idea and outline themselves in 77.7 and 77.7% of essays, respectively.” — Preproduction roles reported in reflection essays by collaboration model.
- p. 9 ✓ “A stratified random 20% subsample of the essays (n = 54) was independently coded by a human coder using the same rubric.” — Sample size for independent human coding.
- p. 9 ✓ “Participants in Human Confirmation expressed less pride in the final story than participants in Human Creativity and Copilot combined ( P = 0.0052 , nominal) and a weaker sense of partnership with AI ( P = 0.0025 , surviving a Bonferroni correction across the 10 experience themes; Table S21 ).” — Differences in expressed pride and partnership for Human Confirmation.
- p. 11 ✓ “Specifically, 78.5% of participants emphasized idea generation and creativity support, while 58.5% highlighted AI’s ability to streamline routine tasks like drafting, thereby freeing up time for more complex, creative thinking.” — Percentages of participants noting specific benefits of AI.

## c. The estimates mapped to the estimands

### E1 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Total completion time, for full sample

*No estimate mapped.*

### E2 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Total completion time, for full sample

*No estimate mapped.*

### E3 — In Creative writing task, Copilot versus Day 1 (Without AI) on Total completion time, for full sample

*No estimate mapped.*

### E4 — In Creative writing task, Human Creativity versus Human Confirmation on Total completion time, for full sample

*No estimate mapped.*

### E5 — In Creative writing task, Copilot versus Human Confirmation on Total completion time, for full sample

*No estimate mapped.*

### E6 — In Creative writing task, Copilot versus Human Creativity on Total completion time, for full sample

*No estimate mapped.*

### E7 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Drafting time, for full sample

*No estimate mapped.*

### E8 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Drafting time, for full sample

*No estimate mapped.*

### E9 — In Creative writing task, Copilot versus Day 1 (Without AI) on Drafting time, for full sample

*No estimate mapped.*

### E10 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Editing time, for full sample

*No estimate mapped.*

### E11 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Editing time, for full sample

*No estimate mapped.*

### E12 — In Creative writing task, Copilot versus Day 1 (Without AI) on Editing time, for full sample

*No estimate mapped.*

### E13 — In Creative writing task, Human Creativity versus Human Confirmation on Relationship between day 1 and day 2 completion times, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | text | Per-arm regression slopes |  | 0.32 |  |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✗ “In the Copilot model, while the productivity gap modestly narrowed, the relative differences in completion times among participants remained significant (b = 0.70, P < 0.001). The Human Creativity model, however, eliminated these productivity differences (b = 0, P = 0.956), with participants achieving similar completion times on day 2 regardless of their day 1 performance. The Human Confirmation model demonstrated an intermediate effect ( b = 0.32 , P < 0.05 ), showing a weaker but still significant relationship between day 1 and day 2 completion times.” |  |

*Why est_E13 is the main estimate:* Only estimate reported for this estimand

### E14 — In Creative writing task, Copilot versus Human Confirmation on Relationship between day 1 and day 2 completion times, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | text | Per-arm regression slopes |  | 0.32 |  |  | 0.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✗ “In the Copilot model, while the productivity gap modestly narrowed, the relative differences in completion times among participants remained significant (b = 0.70, P < 0.001). The Human Creativity model, however, eliminated these productivity differences (b = 0, P = 0.956), with participants achieving similar completion times on day 2 regardless of their day 1 performance. The Human Confirmation model demonstrated an intermediate effect ( b = 0.32 , P < 0.05 ), showing a weaker but still significant relationship between day 1 and day 2 completion times.” |  |

*Why est_E14 is the main estimate:* Only estimate reported for this estimand

### E15 — In Creative writing task, Copilot versus Human Creativity on Relationship between day 1 and day 2 completion times, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | text | Per-arm regression slopes |  | 0 |  |  | 0.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✗ “In the Copilot model, while the productivity gap modestly narrowed, the relative differences in completion times among participants remained significant (b = 0.70, P < 0.001). The Human Creativity model, however, eliminated these productivity differences (b = 0, P = 0.956), with participants achieving similar completion times on day 2 regardless of their day 1 performance. The Human Confirmation model demonstrated an intermediate effect ( b = 0.32 , P < 0.05 ), showing a weaker but still significant relationship between day 1 and day 2 completion times.” |  |

*Why est_E15 is the main estimate:* Only estimate reported for this estimand

### E16 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Overall story quality, for full sample

*No estimate mapped.*

### E17 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Overall story quality, for full sample

*No estimate mapped.*

### E18 — In Creative writing task, Copilot versus Day 1 (Without AI) on Overall story quality, for full sample

*No estimate mapped.*

### E19 — In Creative writing task, Copilot versus Human Confirmation on Overall story quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | text | Difference-in-differences with participant fixed effects |  |  |  |  |  |  |  | −0.43 | -0.43 | difference_in_differences | points |  |  | 0.007 | 0.007 |  |  | p. 5 ✓ “However, a participant-fixed-effects difference-in-differences model showed that the day 1-to-day 2 change in overall quality was lower under Human Confirmation than under Copilot ( b = −0.43 , P = 0.007 ).” |  |

*Why est_E19 is the main estimate:* Only estimate reported for this estimand

### E20 — In Creative writing task, Human Creativity versus Human Confirmation on Overall story quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | text | Difference-in-differences with participant fixed effects |  |  |  |  |  |  |  | −0.271 | -0.271 | difference_in_differences | points |  |  | 0.079 | 0.079 |  |  | p. 5 ✓ “The corresponding contrast with Human Creativity was smaller ( b = −0.271 , P = 0.079 ), not statistically significant at the 0.05 level.” |  |

*Why est_E20 is the main estimate:* Only estimate reported for this estimand

### E21 — In Creative writing task, Copilot versus Human Creativity on Overall story quality, for full sample

*No estimate mapped.*

### E22 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Originality, for full sample

*No estimate mapped.*

### E23 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Originality, for full sample

*No estimate mapped.*

### E24 — In Creative writing task, Copilot versus Day 1 (Without AI) on Originality, for full sample

*No estimate mapped.*

### E25 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Interestingness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_1 | main | text | Within-person paired test |  | 4.96 |  |  | 4.72 |  |  |  |  |  |  |  |  | 0.046 | 0.046 |  |  | p. 5 ✓ “under Human Confirmation, interestingness fell below the no-AI baseline (4.96 to 4.72; paired-t P = 0.046 , d = −0.22 )” |  |
| est_E25_2 | supporting | text | Cohen's d from paired test |  |  |  |  |  |  |  | −0.22 | -0.22 | standardized_difference | SDs |  |  |  |  |  |  | p. 5 ✓ “under Human Confirmation, interestingness fell below the no-AI baseline (4.96 to 4.72; paired-t P = 0.046 , d = −0.22 )” |  |

*Why est_E25_1 is the main estimate:* Raw means in own units

### E26 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Interestingness, for full sample

*No estimate mapped.*

### E27 — In Creative writing task, Copilot versus Day 1 (Without AI) on Interestingness, for full sample

*No estimate mapped.*

### E28 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Writing quality, for full sample

*No estimate mapped.*

### E29 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Writing quality, for full sample

*No estimate mapped.*

### E30 — In Creative writing task, Copilot versus Day 1 (Without AI) on Writing quality, for full sample

*No estimate mapped.*

### E31 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Coherence, for full sample

*No estimate mapped.*

### E32 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Coherence, for full sample

*No estimate mapped.*

### E33 — In Creative writing task, Copilot versus Day 1 (Without AI) on Coherence, for full sample

*No estimate mapped.*

### E34 — In Creative writing task, Human Creativity versus Human Confirmation on Relationship between overall quality on day 1 and on day 2, for full sample

*No estimate mapped.*

### E35 — In Creative writing task, Copilot versus Human Confirmation on Relationship between overall quality on day 1 and on day 2, for full sample

*No estimate mapped.*

### E36 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Relationship between DAT score and overall story quality, for full sample

*No estimate mapped.*

### E37 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Relationship between DAT score and overall story quality, for full sample

*No estimate mapped.*

### E38 — In Creative writing task, Copilot versus Day 1 (Without AI) on Relationship between DAT score and overall story quality, for full sample

*No estimate mapped.*

### E39 — In Creative writing task, Human Creativity versus Human Confirmation on Overall story quality, for low DAT scores

*No estimate mapped.*

### E40 — In Creative writing task, Human Creativity versus Human Confirmation on Overall story quality, for average DAT scores

*No estimate mapped.*

### E41 — In Creative writing task, Human Creativity versus Human Confirmation on Overall story quality, for high DAT scores

*No estimate mapped.*

### E42 — In Creative writing task, Copilot versus Human Confirmation on Overall story quality, for low DAT scores

*No estimate mapped.*

### E43 — In Creative writing task, Copilot versus Human Confirmation on Overall story quality, for average DAT scores

*No estimate mapped.*

### E44 — In Creative writing task, Copilot versus Human Confirmation on Overall story quality, for high DAT scores

*No estimate mapped.*

### E45 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Overall satisfaction with the writing process, for full sample

*No estimate mapped.*

### E46 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Overall satisfaction with the writing process, for full sample

*No estimate mapped.*

### E47 — In Creative writing task, Copilot versus Day 1 (Without AI) on Overall satisfaction with the writing process, for full sample

*No estimate mapped.*

### E48 — In Creative writing task, Human Creativity versus Human Confirmation on Overall satisfaction with the writing process, for full sample

*No estimate mapped.*

### E49 — In Creative writing task, Copilot versus Human Confirmation on Overall satisfaction with the writing process, for full sample

*No estimate mapped.*

### E50 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Writing process flexibility, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50_1 | main | text | Within-person paired test |  | 5.1 |  |  | 4.31 |  |  |  |  |  |  |  |  | 0.002 | 0.002 |  |  | p. 5 ✓ “Under Human Confirmation it fell from 5.10 to 4.31 (paired-t P = 0.002 , d = −0.39 )” |  |
| est_E50_2 | supporting | text | Cohen's d from paired test |  |  |  |  |  |  |  | −0.39 | -0.39 | standardized_difference | SDs |  |  |  |  |  |  | p. 5 ✓ “Under Human Confirmation it fell from 5.10 to 4.31 (paired-t P = 0.002 , d = −0.39 )” |  |

*Why est_E50_1 is the main estimate:* Raw means in own units

### E51 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Writing process flexibility, for full sample

*No estimate mapped.*

### E52 — In Creative writing task, Copilot versus Day 1 (Without AI) on Writing process flexibility, for full sample

*No estimate mapped.*

### E53 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Process effectiveness, for full sample

*No estimate mapped.*

### E54 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Process effectiveness, for full sample

*No estimate mapped.*

### E55 — In Creative writing task, Copilot versus Day 1 (Without AI) on Process effectiveness, for full sample

*No estimate mapped.*

### E56 — In Creative writing task, Human Creativity versus Human Confirmation on Satisfaction with AI assistance, for full sample

*No estimate mapped.*

### E57 — In Creative writing task, Copilot versus Human Confirmation on Satisfaction with AI assistance, for full sample

*No estimate mapped.*

### E58 — In Creative writing task, Human Creativity versus Human Confirmation on AI effectiveness, for full sample

*No estimate mapped.*

### E59 — In Creative writing task, Copilot versus Human Confirmation on AI effectiveness, for full sample

*No estimate mapped.*

### E60 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Number of genres per story, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E60 | main | text | Group means |  | 3.45 |  |  | 4.07 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story (mean = 4.07, 95% CI = [3.90, 4.23]), followed by Copilot (mean = 3.76, 95% CI = [3.60, 3.92]), Human Creativity (mean = 3.55, 95% CI = [3.40, 3.69]), and writing without AI (mean = 3.45, 95% CI = [3.36, 3.53]).” |  |

*Why est_E60 is the main estimate:* Only estimate reported for this estimand

### E61 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Number of genres per story, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E61 | main | text | Group means |  | 3.45 |  |  | 3.55 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story (mean = 4.07, 95% CI = [3.90, 4.23]), followed by Copilot (mean = 3.76, 95% CI = [3.60, 3.92]), Human Creativity (mean = 3.55, 95% CI = [3.40, 3.69]), and writing without AI (mean = 3.45, 95% CI = [3.36, 3.53]).” |  |

*Why est_E61 is the main estimate:* Only estimate reported for this estimand

### E62 — In Creative writing task, Copilot versus Day 1 (Without AI) on Number of genres per story, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E62 | main | text | Group means |  | 3.45 |  |  | 3.76 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story (mean = 4.07, 95% CI = [3.90, 4.23]), followed by Copilot (mean = 3.76, 95% CI = [3.60, 3.92]), Human Creativity (mean = 3.55, 95% CI = [3.40, 3.69]), and writing without AI (mean = 3.45, 95% CI = [3.36, 3.53]).” |  |

*Why est_E62 is the main estimate:* Only estimate reported for this estimand

### E63 — In Creative writing task, Human Creativity versus Human Confirmation on Number of genres per story, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E63 | main | text | Group means |  | 4.07 |  |  | 3.55 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story (mean = 4.07, 95% CI = [3.90, 4.23]), followed by Copilot (mean = 3.76, 95% CI = [3.60, 3.92]), Human Creativity (mean = 3.55, 95% CI = [3.40, 3.69]), and writing without AI (mean = 3.45, 95% CI = [3.36, 3.53]).” |  |

*Why est_E63 is the main estimate:* Only estimate reported for this estimand

### E64 — In Creative writing task, Copilot versus Human Confirmation on Number of genres per story, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E64 | main | text | Group means |  | 4.07 |  |  | 3.76 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “The Human Confirmation group showed the highest average number of genres per story (mean = 4.07, 95% CI = [3.90, 4.23]), followed by Copilot (mean = 3.76, 95% CI = [3.60, 3.92]), Human Creativity (mean = 3.55, 95% CI = [3.40, 3.69]), and writing without AI (mean = 3.45, 95% CI = [3.36, 3.53]).” |  |

*Why est_E64 is the main estimate:* Only estimate reported for this estimand

### E65 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Share of stories in specific genres, for full sample

*No estimate mapped.*

### E66 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Share of stories in specific genres, for full sample

*No estimate mapped.*

### E67 — In Creative writing task, Copilot versus Day 1 (Without AI) on Share of stories in specific genres, for full sample

*No estimate mapped.*

### E68 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Genre similarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E68 | main | text | Group means |  | 0.532 |  |  | 0.592 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “The Human Confirmation group demonstrated significantly higher genre similarity (mean = 0.592, 95% CI = [0.585, 0.598]) compared to writing without AI (mean = 0.532, 95% CI = [0.530, 0.534]).” |  |

*Why est_E68 is the main estimate:* Only estimate reported for this estimand

### E69 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Genre similarity, for full sample

*No estimate mapped.*

### E70 — In Creative writing task, Copilot versus Day 1 (Without AI) on Genre similarity, for full sample

*No estimate mapped.*

### E71 — In Creative writing task, Human Creativity versus Human Confirmation on Genre similarity, for full sample

*No estimate mapped.*

### E72 — In Creative writing task, Copilot versus Human Confirmation on Genre similarity, for full sample

*No estimate mapped.*

### E73 — In Creative writing task, Human Confirmation versus Day 1 (Without AI) on Story (semantic) similarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E73 | main | text | Group means |  | 0.647 |  |  | 0.779 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The Human Confirmation group, where AI had the greatest role, showed the highest similarity (mean = 0.779, 95% CI = [0.767, 0.790]), followed by Copilot (mean = 0.743, 95% CI = [0.731, 0.755]), Human Creativity (mean = 0.710, 95% CI = [0.700, 0.720]), and writing without AI (mean = 0.647, 95% CI = [0.642, 0.653]).” |  |

*Why est_E73 is the main estimate:* Only estimate reported for this estimand

### E74 — In Creative writing task, Human Creativity versus Day 1 (Without AI) on Story (semantic) similarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E74 | main | text | Group means |  | 0.647 |  |  | 0.71 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The Human Confirmation group, where AI had the greatest role, showed the highest similarity (mean = 0.779, 95% CI = [0.767, 0.790]), followed by Copilot (mean = 0.743, 95% CI = [0.731, 0.755]), Human Creativity (mean = 0.710, 95% CI = [0.700, 0.720]), and writing without AI (mean = 0.647, 95% CI = [0.642, 0.653]).” |  |

*Why est_E74 is the main estimate:* Only estimate reported for this estimand

### E75 — In Creative writing task, Copilot versus Day 1 (Without AI) on Story (semantic) similarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E75 | main | text | Group means |  | 0.647 |  |  | 0.743 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The Human Confirmation group, where AI had the greatest role, showed the highest similarity (mean = 0.779, 95% CI = [0.767, 0.790]), followed by Copilot (mean = 0.743, 95% CI = [0.731, 0.755]), Human Creativity (mean = 0.710, 95% CI = [0.700, 0.720]), and writing without AI (mean = 0.647, 95% CI = [0.642, 0.653]).” |  |

*Why est_E75 is the main estimate:* Only estimate reported for this estimand

### E76 — In Creative writing task, Human Creativity versus Human Confirmation on Story (semantic) similarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E76 | main | text | Group means |  | 0.779 |  |  | 0.71 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The Human Confirmation group, where AI had the greatest role, showed the highest similarity (mean = 0.779, 95% CI = [0.767, 0.790]), followed by Copilot (mean = 0.743, 95% CI = [0.731, 0.755]), Human Creativity (mean = 0.710, 95% CI = [0.700, 0.720]), and writing without AI (mean = 0.647, 95% CI = [0.642, 0.653]).” |  |

*Why est_E76 is the main estimate:* Only estimate reported for this estimand

### E77 — In Creative writing task, Copilot versus Human Confirmation on Story (semantic) similarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E77 | main | text | Group means |  | 0.779 |  |  | 0.743 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The Human Confirmation group, where AI had the greatest role, showed the highest similarity (mean = 0.779, 95% CI = [0.767, 0.790]), followed by Copilot (mean = 0.743, 95% CI = [0.731, 0.755]), Human Creativity (mean = 0.710, 95% CI = [0.700, 0.720]), and writing without AI (mean = 0.647, 95% CI = [0.642, 0.653]).” |  |

*Why est_E77 is the main estimate:* Only estimate reported for this estimand

### E78 — In Creative writing task, Human Creativity versus Human Confirmation on AI generated the initial idea, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E78 | main | text | Reference arm level |  | 80.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Among participants in Human Confirmation, 80.2% explicitly indicated in their reflection that AI generated the initial idea and 54.9% indicated that it generated the outline, whereas participants in Human Creativity generated the initial idea and outline themselves in 77.7 and 77.7% of essays, respectively.” |  |

*Why est_E78 is the main estimate:* Only estimate reported for this estimand

### E79 — In Creative writing task, Copilot versus Human Confirmation on AI generated the initial idea, for full sample

*No estimate mapped.*

### E80 — In Creative writing task, Human Creativity versus Human Confirmation on AI generated the outline, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E80 | main | text | Reference arm level |  | 54.9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Among participants in Human Confirmation, 80.2% explicitly indicated in their reflection that AI generated the initial idea and 54.9% indicated that it generated the outline, whereas participants in Human Creativity generated the initial idea and outline themselves in 77.7 and 77.7% of essays, respectively.” |  |

*Why est_E80 is the main estimate:* Only estimate reported for this estimand

### E81 — In Creative writing task, Copilot versus Human Confirmation on AI generated the outline, for full sample

*No estimate mapped.*

### E82 — In Creative writing task, Human Creativity versus Human Confirmation on Pride in the final story, for full sample

*No estimate mapped.*

### E83 — In Creative writing task, Copilot versus Human Confirmation on Pride in the final story, for full sample

*No estimate mapped.*

### E84 — In Creative writing task, Human Creativity versus Human Confirmation on Partnership with AI, for full sample

*No estimate mapped.*

### E85 — In Creative writing task, Copilot versus Human Confirmation on Partnership with AI, for full sample

*No estimate mapped.*

### Estimands without a number

- E1: Figure 1A plots the means but does not print the numbers.
- E2: Figure 1A plots the means but does not print the numbers.
- E3: Figure 1A plots the means but does not print the numbers.
- E4: The text discusses differences but provides no numbers for this contrast.
- E5: The text discusses differences but provides no numbers for this contrast.
- E6: The text discusses differences but provides no numbers for this contrast.
- E7: Figure 1A plots the means but does not print the numbers.
- E8: Figure 1A plots the means but does not print the numbers.
- E9: Figure 1A plots the means but does not print the numbers.
- E10: Figure 1A plots the means but does not print the numbers.
- E11: Figure 1A plots the means but does not print the numbers.
- E12: Figure 1A plots the means but does not print the numbers.
- E16: The text mentions overall quality declined but prints no numbers.
- E17: Figure 2A plots the means but does not print the numbers.
- E18: Figure 2A plots the means but does not print the numbers.
- E21: The text describes comparisons between Human Creativity and Copilot but gives no specific estimate.
- E22: Figure 2C plots the means but does not print the numbers.
- E23: Figure 2C plots the means but does not print the numbers.
- E24: Figure 2C plots the means but does not print the numbers.
- E26: Figure 2C plots the means but does not print the numbers.
- E27: Figure 2C plots the means but does not print the numbers.
- E28: Figure 2C plots the means but does not print the numbers.
- E29: Figure 2C plots the means but does not print the numbers.
- E30: Figure 2C plots the means but does not print the numbers.
- E31: The text mentions coherence declined but prints no numbers.
- E32: Figure 2C plots the means but does not print the numbers.
- E33: Figure 2C plots the means but does not print the numbers.
- E34: Figure 2B plots the relationship but prints no numbers for this contrast.
- E35: Figure 2B plots the relationship but prints no numbers for this contrast.
- E36: Figure 2D plots the relationships but prints no group-specific numbers.
- E37: Figure 2D plots the relationships but prints no group-specific numbers.
- E38: Figure 2D plots the relationships but prints no group-specific numbers.
- E39: Figure 2E plots the subgroup means but does not print numbers.
- E40: Figure 2E plots the subgroup means but does not print numbers.
- E41: Figure 2E plots the subgroup means but does not print numbers.
- E42: Figure 2E plots the subgroup means but does not print numbers.
- E43: Figure 2E plots the subgroup means but does not print numbers.
- E44: Figure 2E plots the subgroup means but does not print numbers.
- E45: Figure 3A plots the means but does not print the numbers.
- E46: Figure 3A plots the means but does not print the numbers.
- E47: Figure 3A plots the means but does not print the numbers.
- E48: Figure 3A plots the means but does not print the numbers.
- E49: Figure 3A plots the means but does not print the numbers.
- E51: Figure 3A plots the means but does not print the numbers.
- E52: Figure 3A plots the means but does not print the numbers.
- E53: Figure 3A plots the means but does not print the numbers.
- E54: Figure 3A plots the means but does not print the numbers.
- E55: Figure 3A plots the means but does not print the numbers.
- E56: Figure 3B plots the means but does not print the numbers.
- E57: Figure 3B plots the means but does not print the numbers.
- E58: Figure 3B plots the means but does not print the numbers.
- E59: Figure 3B plots the means but does not print the numbers.
- E65: Figure 4A shows distributions but does not print specific tabular numbers for the change.
- E66: Figure 4A shows distributions but does not print specific tabular numbers for the change.
- E67: Figure 4A shows distributions but does not print specific tabular numbers for the change.
- E69: The text states the genre similarity means for Human Creativity and Copilot, but the transcription in pass b omitted this sentence.
- E70: The text states the genre similarity means for Human Creativity and Copilot, but the transcription in pass b omitted this sentence.
- E71: The text states the genre similarity means for Human Creativity, but the transcription omitted them.
- E72: The text states the genre similarity means for Copilot, but the transcription omitted them.
- E79: The text discusses this contrast but provides no number.
- E81: The text discusses this contrast but provides no number.
- E82: The test reported in text compares Human Confirmation to a pooled combination of the other groups rather than a separate arm.
- E83: The test reported in text compares Human Confirmation to a pooled combination of the other groups rather than a separate arm.
- E84: The test reported in text compares Human Confirmation to a pooled combination of the other groups rather than a separate arm.
- E85: The test reported in text compares Human Confirmation to a pooled combination of the other groups rather than a separate arm.

### Effect estimates in the exhibits that belong to no estimand

- text, sentence stating 36.2% lower: Pooled effect of AI on total completion time
- text, sentence stating 68.6% lower: Pooled effect of AI on drafting time
- text, sentence stating b = 0.014: Relationship between DAT and quality without AI (Day 1 arm level)
- text, sentence stating b = -0.001: Pooled relationship between DAT and quality with AI (Day 2 arm level)
- text, sentence stating 77.7% of essays: Share of Human Creativity participants who generated idea and outline themselves
- text, sentence stating P = 0.0052: Effect of Human Confirmation vs pooled other AI arms on pride
- text, sentence stating P = 0.0025: Effect of Human Confirmation vs pooled other AI arms on partnership with AI
- text, sentence stating 78.5% and 58.5%: Percentage of participants highlighting specific AI benefits

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "within_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 285 (p. 2 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 2 ✓) |
| focus_topic | "productivity" (p. 2 ✗) |
| focus_topic_secondary | ["other"] [proposed: creative diversity and human satisfaction] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✗) |
| study_notes | "Participants completed tasks without AI on day 1 and were randomly assigned to collaboration models on day 2." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "writing 1,000-word stories" |
| task_label | "writing_editing" (p. 2 ✓) |
| soc_major_group | "27" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Participants drafted creative fiction. T1 refers to the overall creative writing piece completed over two days." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Day 1 (Without AI)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 2 ✓) |
| sample_population | "students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | 285 (p. 2 ✓) |
| arm_description | "Writing a 1,000-word story without any AI assistance" (p. 2 ✓) |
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
| arm_description | "the AI handles all four tasks (ideation, outlining, drafting, and editing) and humans confirm or reject the output." (p. 2 ✓) |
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
| arm_description | "humans perform preproduction (ideation and outlining) without AI assistance, while the AI executes the production phase (drafting and editing) with humans confirming or rejecting AI output" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 2 ✓) |
| ai_role | "human_review" (p. 3 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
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
| arm_description | "humans and AI collaborate throughout the entire process from ideation all the way to editing." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 34 result row(s) (12 reference-arm rows, 32 marked main). Quotes found: 113/123.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C2 |  | Relationship between day 1 and day 2 completion times | full sample |  | reference | ✓ |  | 0.32 |  |  |  |  | text |
| T1 | T1 | C2 | Relationship between day 1 and day 2 completion times | full sample |  | main | ✓ |  | 0 |  |  |  |  | text |
| T1 | T2 | C2 | Relationship between day 1 and day 2 completion times | full sample |  | main | ✓ |  | 0.7 |  |  |  |  | text |
| T1 | T1 |  | Relationship between day 1 and day 2 completion times | full sample |  | reference | ✓ |  | 0 |  |  |  |  | text |
| T1 | T2 | T1 | Relationship between day 1 and day 2 completion times | full sample |  | main | ✓ |  | 0.7 |  |  |  |  | text |
| T1 | C2 |  | Overall story quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Overall story quality | full sample |  | main | ✓ |  |  |  | −0.43 |  | 0.007 | text |
| T1 | T1 | C2 | Overall story quality | full sample |  | main | ✓ |  |  |  | −0.271 |  | 0.079 | text |
| T1 | C |  | Interestingness | full sample |  | reference | ✓ |  | 4.96 |  |  |  |  | text |
| T1 | C2 | C | Interestingness | full sample |  | main | ✓ |  | 4.72 |  |  |  | 0.046 | text |
| T1 | C2 | C | Interestingness | full sample |  | supporting |  |  |  |  | −0.22 |  |  | text |
| T1 | C |  | Writing process flexibility | full sample |  | reference | ✓ |  | 5.1 |  |  |  |  | text |
| T1 | C2 | C | Writing process flexibility | full sample |  | main | ✓ |  | 4.31 |  |  |  | 0.002 | text |
| T1 | C2 | C | Writing process flexibility | full sample |  | supporting |  |  |  |  | −0.39 |  |  | text |
| T1 | C |  | Number of genres per story | full sample |  | reference | ✓ |  | 3.45 |  |  |  |  | text |
| T1 | C2 | C | Number of genres per story | full sample |  | main | ✓ |  | 4.07 |  |  |  |  | text |
| T1 | T1 | C | Number of genres per story | full sample |  | main | ✓ |  | 3.55 |  |  |  |  | text |
| T1 | T2 | C | Number of genres per story | full sample |  | main | ✓ |  | 3.76 |  |  |  |  | text |
| T1 | C2 |  | Number of genres per story | full sample |  | reference | ✓ |  | 4.07 |  |  |  |  | text |
| T1 | T1 | C2 | Number of genres per story | full sample |  | main | ✓ |  | 3.55 |  |  |  |  | text |
| T1 | T2 | C2 | Number of genres per story | full sample |  | main | ✓ |  | 3.76 |  |  |  |  | text |
| T1 | C |  | Genre similarity | full sample |  | reference | ✓ |  | 0.532 |  |  |  |  | text |
| T1 | C2 | C | Genre similarity | full sample |  | main | ✓ |  | 0.592 |  |  |  |  | text |
| T1 | C |  | Story (semantic) similarity | full sample |  | reference | ✓ |  | 0.647 |  |  |  |  | text |
| T1 | C2 | C | Story (semantic) similarity | full sample |  | main | ✓ |  | 0.779 |  |  |  |  | text |
| T1 | T1 | C | Story (semantic) similarity | full sample |  | main | ✓ |  | 0.71 |  |  |  |  | text |
| T1 | T2 | C | Story (semantic) similarity | full sample |  | main | ✓ |  | 0.743 |  |  |  |  | text |
| T1 | C2 |  | Story (semantic) similarity | full sample |  | reference | ✓ |  | 0.779 |  |  |  |  | text |
| T1 | T1 | C2 | Story (semantic) similarity | full sample |  | main | ✓ |  | 0.71 |  |  |  |  | text |
| T1 | T2 | C2 | Story (semantic) similarity | full sample |  | main | ✓ |  | 0.743 |  |  |  |  | text |
| T1 | C2 |  | AI generated the initial idea | full sample |  | reference | ✓ |  | 80.2 |  |  |  |  | text |
| T1 | T1 | C2 | AI generated the initial idea | full sample |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | C2 |  | AI generated the outline | full sample |  | reference | ✓ |  | 54.9 |  |  |  |  | text |
| T1 | T1 | C2 | AI generated the outline | full sample |  | main | ✓ |  |  |  |  |  |  | text |

### Checks: 10 failing, 39 warnings

- **fail** `study.focus_topic` quote_not_found: quote not found in the PDF text (p. 2): "how can we integrate AI to capture its productivity and quality benefits while avoiding losses in creative diversity and"
- **fail** `study.focus_dimension` quote_not_found: quote not found in the PDF text (p. 2): "how can we integrate AI to capture its productivity and quality benefits while avoiding losses in creative diversity and"
- **fail** `tasks[0].results[0].stats` quote_not_found: quote not found in the PDF text (p. 4): "In the Copilot model, while the productivity gap modestly narrowed, the relative differences in completion times among p"
- **fail** `tasks[0].results[1].stats` quote_not_found: quote not found in the PDF text (p. 4): "In the Copilot model, while the productivity gap modestly narrowed, the relative differences in completion times among p"
- **fail** `tasks[0].results[1].effect` quote_not_found: quote not found in the PDF text (p. 4): "In the Copilot model, while the productivity gap modestly narrowed, the relative differences in completion times among p"
- **fail** `tasks[0].results[2].stats` quote_not_found: quote not found in the PDF text (p. 4): "In the Copilot model, while the productivity gap modestly narrowed, the relative differences in completion times among p"
- **fail** `tasks[0].results[2].effect` quote_not_found: quote not found in the PDF text (p. 4): "In the Copilot model, while the productivity gap modestly narrowed, the relative differences in completion times among p"
- **fail** `tasks[0].results[3].stats` quote_not_found: quote not found in the PDF text (p. 4): "In the Copilot model, while the productivity gap modestly narrowed, the relative differences in completion times among p"
- **fail** `tasks[0].results[4].stats` quote_not_found: quote not found in the PDF text (p. 4): "In the Copilot model, while the productivity gap modestly narrowed, the relative differences in completion times among p"
- **fail** `tasks[0].results[4].effect` quote_not_found: quote not found in the PDF text (p. 4): "In the Copilot model, while the productivity gap modestly narrowed, the relative differences in completion times among p"
- **warn** `tasks[0].arms` several_baselines: 2 reference arms and rows compared with a non-reference arm: ['T1']
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O24
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O26
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O18
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O25
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O27
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O24
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O26
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O18
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O25
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O27
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O9
- **info** `estimates[est_E19]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E20]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 27 of 27
- estimands: 85 in both runs, 0 only here, 0 only in r2
- estimates: 22 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 28/32
- design cells over 0 runs and the primary: 44 agree, 6 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.identification_strategy`: 'difference_in_differences' by 2 of 3 readings; also random_assignment (1)
- `study.focus_topic_secondary`: ('other',) by 2 of 3 readings; also () (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_stated (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_stated (1)
- `tasks[0].arms[2].sample_expertise`: 'novice' by 2 of 3 readings; also not_stated (1)
- `tasks[0].arms[3].sample_expertise`: 'novice' by 2 of 3 readings; also not_stated (1)
