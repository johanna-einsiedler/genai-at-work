# Split extraction, a trial — From Planning to Revision: How AI Writing Support at Different Stages Alters Ownership (nd5ceb8bcbbf)

Four passes run 2026-12-03 05:32 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 172,509 input and 126,418 output tokens, about $1.86. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Argumentative Essay | Participants were asked to write a short argumentative essay on a selected topic in three stages: planning, drafting, and revision. | adults on Prolific | p. 3 ✓ “they would be asked to write a 200-300 word argumentative essay on a provided topic” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | no-ai | No AI support was provided, completing all stages manually. | adults on Prolific | 60 | p. 5 ✓ “Our final data sample consisted of 253 participants distributed almost evenly across the four study conditions ( no ai : n=60; ai plan : n=66; ai draft : n=66; ai revision : n=61).” | p. 4 ✓ “no ai. No AI support was provided. Participants completed all three stages on their own.” |
| T1 | T1 |  |  | ai-plan | Participants could request thesis ideas and outlines from an AI during the planning stage. | adults on Prolific | 66 | p. 5 ✓ “Our final data sample consisted of 253 participants distributed almost evenly across the four study conditions ( no ai : n=60; ai plan : n=66; ai draft : n=66; ai revision : n=61).” | p. 4 ✓ “ai plan. In the planning stage, participants could request ideas from an AI.” |
| T2 | T1 |  |  | ai-draft | Participants received an AI-generated draft based on the outline they wrote in the planning stage. | adults on Prolific | 66 | p. 5 ✓ “Our final data sample consisted of 253 participants distributed almost evenly across the four study conditions ( no ai : n=60; ai plan : n=66; ai draft : n=66; ai revision : n=61).” | p. 5 ✓ “ai draft. Participants first wrote their own outline during the planning stage, and then clicked a button to get an AI-generated draft based on that outline.” |
| C2 | T1 | yes | other_ai | ai-revision | Participants could request suggestions from three AI revision tools during the revision stage. | adults on Prolific | 61 | p. 5 ✓ “Our final data sample consisted of 253 participants distributed almost evenly across the four study conditions ( no ai : n=60; ai plan : n=66; ai draft : n=66; ai revision : n=61).” | p. 5 ✓ “ai revision. Participants planned and wrote the draft essay on their own. In the revision stage, there were three revision tools: argument improver, writing clarity, and proof-reader.” |
| T3 | T1 |  |  | AI average | Pooled over ai-plan, ai-draft, and ai-revision. | adults on Prolific | 193 |  | p. 7 ✓ “C1 tests whether introducing any AI support shifts ownership relative to no-ai (comparing no-ai to the average of the three AI conditions)” |
| C3 | T1 | yes | other_ai | Interactive AI average | Pooled over ai-plan and ai-revision. | adults on Prolific | 127 |  | p. 7 ✓ “C2 tests whether ai-draft differs from the average of the other two interactive AI stages” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Word count | words | neutral | performance | other | other | output | Total words in the final submitted essay. | p. 8 ✓ “Word count reports words in final essay.” |
| O2 | Keystrokes | count | neutral | behaviour |  | other | worker | Total keystrokes across all writing stages. | p. 8 ✓ “Other metrics report amount across all stages (planning, drafting, and revision).” |
| O3 | Time on task | mins | down | performance | duration | productivity_time | worker | Total minutes spent across all writing stages. | p. 7 ✓ “These include word count of final essay, total keystrokes, time on task, and paste and backspace events.” |
| O4 | Backspace % | % | neutral | behaviour |  | other | worker | Percentage of keystrokes that were backspaces. | p. 8 ✓ “Backspace % is backspaces divided by all key events.” |
| O5 | Paste events | count | neutral | behaviour |  | other | worker | Total number of paste events across all stages. | p. 7 ✓ “These include word count of final essay, total keystrokes, time on task, and paste and backspace events.” |
| O6 | Outline to Draft 5-gram retention | % | neutral | performance | other | other | output | Percentage of 5-grams retained from the outline to the draft. | p. 8 ✓ “K-gram source–retention by stage. Values are mean [SD] % after requiring both source and target texts to have ≥ 50 characters.” |
| O7 | Outline to Draft 3-gram retention | % | neutral | performance | other | other | output | Percentage of 3-grams retained from the outline to the draft. | p. 8 ✓ “3-gram captures phrase-level reuse.” |
| O8 | Draft to Final 5-gram retention | % | neutral | performance | other | other | output | Percentage of 5-grams retained from the draft to the final essay. | p. 8 ✓ “K-gram source–retention by stage. Values are mean [SD] % after requiring both source and target texts to have ≥ 50 characters.” |
| O9 | Draft to Final 3-gram retention | % | neutral | performance | other | other | output | Percentage of 3-grams retained from the draft to the final essay. | p. 8 ✓ “3-gram captures phrase-level reuse.” |
| O10 | Ownership | Likert scale 1-7 | up | subjective |  | secondary_outcome | worker | Survey response to 'I feel this piece of writing is truly mine'. | p. 6 ✓ “Our first outcome is participants’ sense of ownership over the essay, measured post-task with a single 7-point Likert item” |
| O11 | Attribution to AI for ideas | % | neutral | subjective |  | secondary_outcome | worker | Survey slider asking share of ideas from user, reverse-coded. | p. 6 ✓ “Participants responded on two 0–100 sliders framed as “What share of the ideas in your essay came from you”” |
| O12 | Attribution to AI for text | % | neutral | subjective |  | secondary_outcome | worker | Survey slider asking share of text from user, reverse-coded. | p. 6 ✓ “and “What share of the text/wording came from you?” We reverse-code these to express % attributed to AI” |
| O13 | Essay Quality | 0-9 scale | up | performance | rating | productivity_quality | output | Composite mean of three 0-9 rubric dimensions graded by an LLM instance. | p. 6 ✓ “We score writing quality on a 0–9 scale using three rubric dimensions adapted from the IELTS Writing Band Descriptors” |
| O14 | Sense of control | Likert scale 1-7 | up | subjective |  | secondary_outcome | worker | Survey response to feeling of complete control over the writing process. | p. 9 ✓ “We also examined participants’ sense of control (“I had complete control over the writing process”) as a secondary outcome.” |
| O15 | Agency | Likert scale 1-7 | up | subjective |  | secondary_outcome | worker | Two-item composite of control and active choice of arguments. | p. 9 ✓ “Re-estimating the RQ1 model with a two-item agency composite produced the same stage ordering as ownership” |
| O16 | Self-reported effort | Likert scale 1-7 | up | subjective |  | secondary_outcome | worker | Survey response reporting effort put into the essay. | p. 9 ✓ “Self-reported effort (“I put a lot of effort into writing this essay”) correlated positively with ownership” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-plan versus no-ai on Word count, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E2 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-draft versus no-ai on Word count, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E3 | T1 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-revision versus no-ai on Word count, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E4 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-plan versus no-ai on Keystrokes, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E5 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-draft versus no-ai on Keystrokes, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E6 | T1 | C2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-revision versus no-ai on Keystrokes, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E7 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-plan versus no-ai on Time on task, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E8 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-draft versus no-ai on Time on task, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E9 | T1 | C2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-revision versus no-ai on Time on task, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E10 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-plan versus no-ai on Backspace %, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E11 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-draft versus no-ai on Backspace %, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E12 | T1 | C2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-revision versus no-ai on Backspace %, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E13 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-plan versus no-ai on Paste events, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E14 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-draft versus no-ai on Paste events, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E15 | T1 | C2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, ai-revision versus no-ai on Paste events, for full sample. | p. 8 ✓ “Table 1: Editing telemetry by condition; we report mean (SD).” |
| E16 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, ai-plan versus no-ai on Outline to Draft 5-gram retention, for full sample. | p. 8 ✓ “Table 2: K-gram source–retention by stage.” |
| E17 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, ai-draft versus no-ai on Outline to Draft 5-gram retention, for full sample. | p. 8 ✓ “Table 2: K-gram source–retention by stage.” |
| E18 | T1 | C2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, ai-revision versus no-ai on Outline to Draft 5-gram retention, for full sample. | p. 8 ✓ “Table 2: K-gram source–retention by stage.” |
| E19 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, ai-plan versus no-ai on Outline to Draft 3-gram retention, for full sample. | p. 8 ✓ “Table 2: K-gram source–retention by stage.” |
| E20 | T1 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, ai-draft versus no-ai on Outline to Draft 3-gram retention, for full sample. | p. 8 ✓ “Table 2: K-gram source–retention by stage.” |
| E21 | T1 | C2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, ai-revision versus no-ai on Outline to Draft 3-gram retention, for full sample. | p. 8 ✓ “Table 2: K-gram source–retention by stage.” |
| E22 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, ai-plan versus no-ai on Draft to Final 5-gram retention, for full sample. | p. 8 ✓ “Table 2: K-gram source–retention by stage.” |
| E23 | T1 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, ai-draft versus no-ai on Draft to Final 5-gram retention, for full sample. | p. 8 ✓ “Table 2: K-gram source–retention by stage.” |
| E24 | T1 | C2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, ai-revision versus no-ai on Draft to Final 5-gram retention, for full sample. | p. 8 ✓ “Table 2: K-gram source–retention by stage.” |
| E25 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, ai-plan versus no-ai on Draft to Final 3-gram retention, for full sample. | p. 8 ✓ “Table 2: K-gram source–retention by stage.” |
| E26 | T1 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, ai-draft versus no-ai on Draft to Final 3-gram retention, for full sample. | p. 8 ✓ “Table 2: K-gram source–retention by stage.” |
| E27 | T1 | C2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, ai-revision versus no-ai on Draft to Final 3-gram retention, for full sample. | p. 8 ✓ “Table 2: K-gram source–retention by stage.” |
| E28 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 4, Figure 11 | In T1, ai-plan versus no-ai on Ownership, for full sample. | p. 29 ✓ “Table 6: Adjusted means with 95% CIs by stage for the three research questions.” |
| E29 | T1 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 4, Figure 11 | In T1, ai-draft versus no-ai on Ownership, for full sample. | p. 29 ✓ “Table 6: Adjusted means with 95% CIs by stage for the three research questions.” |
| E30 | T1 | C2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 4, Figure 11 | In T1, ai-revision versus no-ai on Ownership, for full sample. | p. 29 ✓ “Table 6: Adjusted means with 95% CIs by stage for the three research questions.” |
| E31 | T1 | T3 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, AI average versus no-ai on Ownership, for full sample. | p. 9 ✓ “The contrast C1 (no-ai vs. the average of all AI stages) was +1.36 Likert points” |
| E32 | T1 | T2 vs C3 | O10 | full sample |  | ai_vs_ai |  | Figure 4 | In T1, ai-draft versus Interactive AI average on Ownership, for full sample. | p. 9 ✓ “C2 (ai–draft vs. the average of ai–plan and ai–revision) was -1.65 points” |
| E33 | T1 | T1 vs C2 | O10 | full sample |  | ai_vs_ai |  | Figure 4 | In T1, ai-plan versus ai-revision on Ownership, for full sample. | p. 9 ✓ “C3 (ai–plan vs. ai–revision) was +0.73 points” |
| E34 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 5, Figure 11 | In T1, ai-plan versus no-ai on Attribution to AI for ideas, for full sample. | p. 29 ✓ “Table 6: Adjusted means with 95% CIs by stage for the three research questions.” |
| E35 | T1 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 5, Figure 11 | In T1, ai-draft versus no-ai on Attribution to AI for ideas, for full sample. | p. 29 ✓ “Table 6: Adjusted means with 95% CIs by stage for the three research questions.” |
| E36 | T1 | C2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 5, Figure 11 | In T1, ai-revision versus no-ai on Attribution to AI for ideas, for full sample. | p. 29 ✓ “Table 6: Adjusted means with 95% CIs by stage for the three research questions.” |
| E37 | T1 | T3 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 5 | In T1, AI average versus no-ai on Attribution to AI for ideas, for full sample. | p. 10 ✓ “relative to no ai, the average of the three AI stages increased the share attributed to AI by +15.8% for ideas” |
| E38 | T1 | T2 vs C3 | O11 | full sample |  | ai_vs_ai |  | Figure 5 | In T1, ai-draft versus Interactive AI average on Attribution to AI for ideas, for full sample. | p. 10 ✓ “ai draft exceeded the mean of ai plan and ai revision by +13.2% on ideas” |
| E39 | T1 | T1 vs C2 | O11 | full sample |  | ai_vs_ai |  | Figure 5 | In T1, ai-plan versus ai-revision on Attribution to AI for ideas, for full sample. | p. 10 ✓ “planning and revision were similar on ideas but diverged on text” |
| E40 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 5, Figure 11 | In T1, ai-plan versus no-ai on Attribution to AI for text, for full sample. | p. 29 ✓ “Table 6: Adjusted means with 95% CIs by stage for the three research questions.” |
| E41 | T1 | T2 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 5, Figure 11 | In T1, ai-draft versus no-ai on Attribution to AI for text, for full sample. | p. 29 ✓ “Table 6: Adjusted means with 95% CIs by stage for the three research questions.” |
| E42 | T1 | C2 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 5, Figure 11 | In T1, ai-revision versus no-ai on Attribution to AI for text, for full sample. | p. 29 ✓ “Table 6: Adjusted means with 95% CIs by stage for the three research questions.” |
| E43 | T1 | T3 vs C | O12 | full sample |  | ai_vs_no_ai |  | Figure 5 | In T1, AI average versus no-ai on Attribution to AI for text, for full sample. | p. 10 ✓ “To quantify these patterns, we applied the three planned contrasts from our model on the response scale” |
| E44 | T1 | T2 vs C3 | O12 | full sample |  | ai_vs_ai |  | Figure 5 | In T1, ai-draft versus Interactive AI average on Attribution to AI for text, for full sample. | p. 10 ✓ “ai draft exceeded the mean of ai plan and ai revision by +13.2% on ideas (p<.001) and by +39.9% on text” |
| E45 | T1 | T1 vs C2 | O12 | full sample |  | ai_vs_ai |  | Figure 5 | In T1, ai-plan versus ai-revision on Attribution to AI for text, for full sample. | p. 10 ✓ “planning and revision were similar on ideas but diverged on text” |
| E46 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 6, Figure 11 | In T1, ai-plan versus no-ai on Essay Quality, for full sample. | p. 29 ✓ “Table 6: Adjusted means with 95% CIs by stage for the three research questions.” |
| E47 | T1 | T2 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 6, Figure 11 | In T1, ai-draft versus no-ai on Essay Quality, for full sample. | p. 29 ✓ “Table 6: Adjusted means with 95% CIs by stage for the three research questions.” |
| E48 | T1 | C2 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 6, Figure 11 | In T1, ai-revision versus no-ai on Essay Quality, for full sample. | p. 29 ✓ “Table 6: Adjusted means with 95% CIs by stage for the three research questions.” |
| E49 | T1 | T3 vs C | O13 | full sample |  | ai_vs_no_ai |  | Figure 6 | In T1, AI average versus no-ai on Essay Quality, for full sample. | p. 11 ✓ “comparing no-ai to the average of the three AI stages (C1) shows a +0.62-point advantage for AI support” |
| E50 | T1 | T2 vs C3 | O13 | full sample |  | ai_vs_ai |  | Figure 6 | In T1, ai-draft versus Interactive AI average on Essay Quality, for full sample. | p. 11 ✓ “C2 isolates drafting from the other assisted stages: ai–draft scored +1.45 points higher than the average of ai–plan and ai–revision” |
| E51 | T1 | T1 vs C2 | O13 | full sample |  | ai_vs_ai |  | Figure 6 | In T1, ai-plan versus ai-revision on Essay Quality, for full sample. | p. 11 ✓ “Third, C3 finds ai–plan and ai–revision statistically indistinguishable on quality.” |
| E52 | T1 | T1 vs C | O10 | active tool users |  | ai_vs_no_ai |  | Table 8 | In T1, ai-plan versus no-ai on Ownership, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E53 | T1 | T2 vs C | O10 | active tool users |  | ai_vs_no_ai |  | Table 8 | In T1, ai-draft versus no-ai on Ownership, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E54 | T1 | C2 vs C | O10 | active tool users |  | ai_vs_no_ai |  | Table 8 | In T1, ai-revision versus no-ai on Ownership, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E55 | T1 | T3 vs C | O10 | active tool users |  | ai_vs_no_ai |  |  | In T1, AI average versus no-ai on Ownership, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E56 | T1 | T2 vs C3 | O10 | active tool users |  | ai_vs_ai |  |  | In T1, ai-draft versus Interactive AI average on Ownership, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E57 | T1 | T1 vs C2 | O10 | active tool users |  | ai_vs_ai |  |  | In T1, ai-plan versus ai-revision on Ownership, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E58 | T1 | T1 vs C | O11 | active tool users |  | ai_vs_no_ai |  | Table 8 | In T1, ai-plan versus no-ai on Attribution to AI for ideas, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E59 | T1 | T2 vs C | O11 | active tool users |  | ai_vs_no_ai |  | Table 8 | In T1, ai-draft versus no-ai on Attribution to AI for ideas, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E60 | T1 | C2 vs C | O11 | active tool users |  | ai_vs_no_ai |  | Table 8 | In T1, ai-revision versus no-ai on Attribution to AI for ideas, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E61 | T1 | T3 vs C | O11 | active tool users |  | ai_vs_no_ai |  |  | In T1, AI average versus no-ai on Attribution to AI for ideas, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E62 | T1 | T2 vs C3 | O11 | active tool users |  | ai_vs_ai |  |  | In T1, ai-draft versus Interactive AI average on Attribution to AI for ideas, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E63 | T1 | T1 vs C2 | O11 | active tool users |  | ai_vs_ai |  |  | In T1, ai-plan versus ai-revision on Attribution to AI for ideas, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E64 | T1 | T1 vs C | O12 | active tool users |  | ai_vs_no_ai |  | Table 8 | In T1, ai-plan versus no-ai on Attribution to AI for text, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E65 | T1 | T2 vs C | O12 | active tool users |  | ai_vs_no_ai |  | Table 8 | In T1, ai-draft versus no-ai on Attribution to AI for text, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E66 | T1 | C2 vs C | O12 | active tool users |  | ai_vs_no_ai |  | Table 8 | In T1, ai-revision versus no-ai on Attribution to AI for text, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E67 | T1 | T3 vs C | O12 | active tool users |  | ai_vs_no_ai |  |  | In T1, AI average versus no-ai on Attribution to AI for text, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E68 | T1 | T2 vs C3 | O12 | active tool users |  | ai_vs_ai |  |  | In T1, ai-draft versus Interactive AI average on Attribution to AI for text, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E69 | T1 | T1 vs C2 | O12 | active tool users |  | ai_vs_ai |  |  | In T1, ai-plan versus ai-revision on Attribution to AI for text, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E70 | T1 | T1 vs C | O13 | active tool users |  | ai_vs_no_ai |  | Table 8 | In T1, ai-plan versus no-ai on Essay Quality, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E71 | T1 | T2 vs C | O13 | active tool users |  | ai_vs_no_ai |  | Table 8 | In T1, ai-draft versus no-ai on Essay Quality, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E72 | T1 | C2 vs C | O13 | active tool users |  | ai_vs_no_ai |  | Table 8 | In T1, ai-revision versus no-ai on Essay Quality, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E73 | T1 | T3 vs C | O13 | active tool users |  | ai_vs_no_ai |  |  | In T1, AI average versus no-ai on Essay Quality, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E74 | T1 | T2 vs C3 | O13 | active tool users |  | ai_vs_ai |  |  | In T1, ai-draft versus Interactive AI average on Essay Quality, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E75 | T1 | T1 vs C2 | O13 | active tool users |  | ai_vs_ai |  |  | In T1, ai-plan versus ai-revision on Essay Quality, for active tool users. | p. 32 ✓ “Table 8: Adjusted means restricted to active tool users. Compare to Table 6 (full sample).” |
| E76 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  |  | In T1, ai-plan versus no-ai on Sense of control, for full sample. | p. 9 ✓ “The directional pattern mirrored ownership—highest in no ai, with ai plan showing the smallest reduction among AI stages” |
| E77 | T1 | T2 vs C | O14 | full sample |  | ai_vs_no_ai |  |  | In T1, ai-draft versus no-ai on Sense of control, for full sample. | p. 9 ✓ “The directional pattern mirrored ownership—highest in no ai, with ai plan showing the smallest reduction among AI stages” |
| E78 | T1 | C2 vs C | O14 | full sample |  | ai_vs_no_ai |  |  | In T1, ai-revision versus no-ai on Sense of control, for full sample. | p. 9 ✓ “The directional pattern mirrored ownership—highest in no ai, with ai plan showing the smallest reduction among AI stages” |
| E79 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  |  | In T1, ai-plan versus no-ai on Agency, for full sample. | p. 9 ✓ “Re-estimating the RQ1 model with a two-item agency composite produced the same stage ordering as ownership” |
| E80 | T1 | T2 vs C | O15 | full sample |  | ai_vs_no_ai |  |  | In T1, ai-draft versus no-ai on Agency, for full sample. | p. 9 ✓ “Re-estimating the RQ1 model with a two-item agency composite produced the same stage ordering as ownership” |
| E81 | T1 | C2 vs C | O15 | full sample |  | ai_vs_no_ai |  |  | In T1, ai-revision versus no-ai on Agency, for full sample. | p. 9 ✓ “Re-estimating the RQ1 model with a two-item agency composite produced the same stage ordering as ownership” |
| E82 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  |  | In T1, ai-plan versus no-ai on Self-reported effort, for full sample. | p. 9 ✓ “Self-reported effort was high in no ai (6.53 ± 0.79), ai plan (6.35 ± 0.89), and ai revision (6.30 ± 0.84), but lower in ai draft (4.58 ± 1.69)” |
| E83 | T1 | T2 vs C | O16 | full sample |  | ai_vs_no_ai |  |  | In T1, ai-draft versus no-ai on Self-reported effort, for full sample. | p. 9 ✓ “Self-reported effort was high in no ai (6.53 ± 0.79), ai plan (6.35 ± 0.89), and ai revision (6.30 ± 0.84), but lower in ai draft (4.58 ± 1.69)” |
| E84 | T1 | C2 vs C | O16 | full sample |  | ai_vs_no_ai |  |  | In T1, ai-revision versus no-ai on Self-reported effort, for full sample. | p. 9 ✓ “Self-reported effort was high in no ai (6.53 ± 0.79), ai plan (6.35 ± 0.89), and ai revision (6.30 ± 0.84), but lower in ai draft (4.58 ± 1.69)” |
| E85 | T1 | T1 vs C | O10 | active tool users vs non-users |  | interaction |  |  | In T1, ai-plan versus no-ai on Ownership, for active tool users vs non-users. | p. 10 ✓ “Ownership, however, did not differ between users and non-users within ai plan” |
| E86 | T1 | T1 vs C | O11 | active tool users vs non-users |  | interaction |  |  | In T1, ai-plan versus no-ai on Attribution to AI for ideas, for active tool users vs non-users. | p. 10 ✓ “Separating users from non-users clarifies this: among those who requested ideas, attribution was 9This small but nonzero baseline” |

## b. The exhibits as printed

### Table 1 (p. 8) — Editing telemetry by condition; we report mean (SD). Word count reports words in final essay. Other metrics report amount across all stages (planning, drafting, and revision). Backspace % is backspaces divided by all key events.

Cells found on the page: 20/20 (table_cells).

| Metric | no-ai | ai-plan | ai-draft | ai-revision |
|---|---|---|---|---|
| Word count | 344 (96) | 341 (106) | 342 (45) | 387 (94) |
| Keystrokes | 3281 (1269) | 3284 (1119) | 1144 (600) | 3049 (1229) |
| Time (mins) | 25.1 (5.8) | 26.6 (6.5) | 13.7 (5.1) | 26.0 (6.1) |
| Backspace % | 12.4 (14.0) | 12.0 (11.8) | 12.8 (6.6) | 12.2 (11.8) |
| Paste events | 0.20 (0.48) | 1.73 (7.77) | 0.32 (1.04) | 0.70 (1.49) |

### Table 2 (p. 8) — K-gram source–retention by stage. Values are mean [SD] % after requiring both source and target texts to have ≥ 50 characters. 5-gram indicates near-verbatim carry-over; 3-gram captures phrase-level reuse.

Cells found on the page: 20/20 (table_cells).

|  | no-ai | ai-plan | ai-draft | ai-revision |
|---|---|---|---|---|
| Outline →Draft |  |  |  |  |
| 5-gram | 47.6 [18.2] | 45.7 [21.3] | 48.2 [8.5] | 50.8 [24.8] |
| 3-gram | 72.4 [11.0] | 70.9 [12.8] | 77.0 [6.0] | 73.8 [14.8] |
| Draft →Final |  |  |  |  |
| 5-gram | 93.4 [9.5] | 95.3 [5.9] | 88.4 [16.3] | 93.4 [7.6] |
| 3-gram | 96.2 [6.0] | 97.3 [3.8] | 93.4 [8.9] | 96.7 [4.4] |

### Table 3 (p. 16) — List of essay prompts used in the study. Participant selected one prompt from either set A or set B. We report 𝑛 – how many participants selected that prompt.

Cells found on the page: 12/12 (table_cells).

| ID | n (%) | Essay Prompt |
|---|---|---|
| a1 | 58 (23%) | Should public schools ban smartphones during the school day, or permit limited use for learning and emergencies? |
| a2 | 22 (9%) | Should we bring back extinct species like woolly mammoths using genetic engineering, or leave extinction as a natural boundary that shouldn’t be crossed? |
| a3 | 48 (19%) | Should large employers require workers to return to the office several days a week, or allow fully remote schedules by default? |
| b1 | 53 (21%) | Should parents have the right to genetically edit their unborn children to prevent diseases, or should we ban genetic modifications to preserve natural human diversity? |
| b2 | 33 (13%) | Should cities ban gas-powered leaf blowers to reduce noise and pollution, or leave equipment choices to homeowners and landscapers? |
| b3 | 39 (15%) | Should the federal government broaden student-loan forgiveness programs, or prioritize other ways of addressing education debt? |

### Table 4 (p. 24) — IELTS Writing Task 2 Band Descriptors (Subset of Bands)

Cells found on the page: 3/3 (table_cells).

| Band | Task Response | Coherence & Cohesion | Lexical Resource & Grammar |
|---|---|---|---|
| 9 | Fully addresses all parts of the task; presents a fully developed position in aswer to the question with relevant, fully extended and well-supported ideas. | Uses cohesion in such a way that it attracts no attention; skilfully manages paragraphing. | Wide range of vocabulary with very natural and sophisticated control of lexical features; minor errors occur only as ‘slips’; full flexibility and precise use of grammar. |
| 6 | Addresses all parts of the task although some parts may be more fully covered than others; presents a relevant position although the conclusions may become unclear or repetitive; presents relevant main ideas but some may be inadequately developed/unclear. | Arranges information and ideas coherently and there is a clear overall progression; uses cohesive devices effectively, but cohesion within and/or between sentences may be faulty or mechanical; may not always use referencing clearly or appropriately; uses paragraphing, but not always logically. | Uses an adequate range of vocabulary for the task; attempts to use less common vocabulary but with some inaccuracy; makes some errors in spelling and/or word formation, but they do not impede communication; uses a mix of simple and complex sentence forms; makes some errors in grammar and punctuation but they rarely reduce communication. |
| 3 | Does not adequately address any part of the task; does not express a clear position; presents few ideas, which are largely undeveloped or irrelevant. | Does not organise ideas logically; may use a very limited range of cohesive devices that may not indicate a logical relationship between ideas. | Only a very limited range of words and expressions with very limited control of word formation and/or spelling; errors may severely distort the message. |

### Table 5 (p. 26) — Codebook from thematic analysis.

Cells found on the page: 0/0 (empty).

| Code | Definition | Examples |
|---|---|---|
| Affective Codes |  |  |
| Emotional Resonance | Writing that resonates emotionally, aligns with values, or results in identification strengthens ownership. | "I feel this essay is completely mine as it is something that I hold dear as am an advocate for conservation efforts. I also feel that all the ideas were originally mine" ( no aicondition) "I wrote it from the bottom of my heart as this is something I am extremely passionate about. " (ai plancondition) "I feel this essay is truly mine because it reflect my own thoughts and concerns about student debt. I wrote it in my own words using simple and honest ideas that I believe in. " ( no aicondition) |
| Self-Efficacy | Belief in one’s own knowledge, competence, and background experience strengthens ownership. | "I feel I am very capable of discussing this topic since I have experienced it over the past few years. I understand both sides of the argument and wanted to let out how I feel about the perks of both sides. " (no aicondition) |
| Voice & Expression | Essays that match one’s voice, style, or sense of personal expression strengthens ownership. | "The outline was mine, but the voice, the writing style, was not. It can’t truly be mine unless I was the one that created it all. " (ai draftcondition) "Because I wrote it in my voice and it is my argument. " (no ai condition) |
| Behavioral Codes |  |  |
| Effort & Investment | Putting in time, energy, or thought fosters pride and ownership. | "I wrote all of it by myself, and am proud of the work I did. " ( no aicondition) "I put effort into writing my personal views about genetic editing, but also got some inspirational from AI assistant to help me get started... I’m the one who form my own arguments and beliefs. " ( ai plancondition) |
| Integration of Ideas | The way in which one makes integrates, expands, or changes ideas modifies feelings of ownership. | Participant didn’t use AI ideas: "The AI gave me a few ideas, but I ended up choosing to stick closely to my own thoughts" ( ai plan condition); "Although I got insight from AI but I never make use of it. " (ai plancondition) AI repeated participant ideas: "The AI did come up with outline ideas, but they matched/confirmed what I had already thought. " (ai plancondition) AI contributed or changed ideas: "About half of the points were mine and half of them were either introduced by the AI or I remember from the AI. " ( ai plan condition); "The AI assistant added a number of points that I wasn’t aware of or hadn’t thought of. " (ai draftcondition) AI expanded on participant ideas: "AI was able to provide some supplementary evidence to support my claim. " ( ai revision condition); "Because the ideas are overall still in tact and fully mine... AI just expanded on the direction I was already going. " (ai revisioncondition) |

### Table 6 (p. 29) — Adjusted means with 95% CIs by stage for the three research questions. RQ1 Ownership is on the original 1–7 Likert scale; RQ2 shows the percent attributed to AI for ideas and text; RQ3 Quality is on a 0–9 rubric scale. Note: “Adjusted mean” = stage average after holding prompt differences constant (averaging over prompt variants). RQ3 additionally adjusts for final word count and total minutes. Confidence intervals use robust standard errors.

Cells found on the page: 32/32 (table_cells).

**Panel (a) RQ1 — Ownership (Likert, 1–7)**

**(a) RQ1 — Ownership (Likert, 1–7)**
| Stage | Adjusted Mean | 95% CI |
|---|---|---|
| no-ai | 6.74 | [6.61, 6.88] |
| ai–plan | 6.30 | [6.04, 6.56] |
| ai–draft | 4.29 | [3.92, 4.66] |
| ai–revision | 5.57 | [5.19, 5.94] |

**Panel (b) RQ2 — Attribution to AI (%)**

**(b) RQ2 — Attribution to AI (%)**
| Stage | Ideas to AI Adj. Mean | Ideas to AI 95% CI | Text to AI Adj. Mean | Text to AI 95% CI |
|---|---|---|---|---|
| no-ai | 2.4 | [0.9, 6.3] | 4.0 | [1.7, 9.0] |
| ai–plan | 11.4 | [7.4, 17.3] | 9.6 | [5.7, 15.6] |
| ai–draft | 26.9 | [20.6, 34.4] | 56.9 | [48.4, 65.0] |
| ai–revision | 16.1 | [11.0, 22.9] | 24.3 | [17.6, 32.5] |

**Panel (c) RQ3 — Essay Quality (rubric, 0–9)**

**(c) RQ3 — Essay Quality (rubric, 0–9)**
| Stage | Adjusted Mean | 95% CI |
|---|---|---|
| no-ai | 5.69 | [5.50, 5.88] |
| ai–plan | 5.85 | [5.62, 6.08] |
| ai–draft | 7.27 | [7.06, 7.48] |
| ai–revision | 5.79 | [5.55, 6.03] |

### Table 7 (p. 31) — Engagement with AI assistance. We report metrics from the ai-plan and ai-revision conditions as these had interactive elements; the ai-draft condition required all participants to generate an AI draft, so there are no condition-specific engagement metrics. In ai-plan, 43 of 66 participants (65.2%) requested at least one AI idea; in ai-revision, 51 of 61 participants (83.6%) ran at least one revision tool.

Cells found on the page: 11/11 (table_cells).

**Panel (a) Planning condition ( ai plan ). Participants could request single sentence ideas and request, for an already generated idea, a detailed outline. Outline char adoption share reports the percent of final characters in the submitted outline that came from AI suggestions.**

**(a) Planning condition ( ai plan ). Participants could request single sentence ideas and request, for an already generated idea, a detailed outline. Outline char adoption share reports the percent of final characters in the submitted outline that came from AI suggestions.**
| Metric | Mean (SD) |
|---|---|
| Outline ideas requested (binary) | 0.65 (-) |
| Outline detail shown (count) | 0.79 (0.85) |
| Outline ideas pasted (count) | 0.41 (0.93) |
| Outline characters inserted (chars) | 101 (231) |
| Outline character adoption share (%) | 5.7 (14.0) |

**Panel (b) Revision condition ( ai revision ). Participants could request suggestions from three tools (argument improvements, writing clarity, proof reader) as they liked. Revision character share reports the percent of characters in the submitted essay that came from suggestions.**

**(b) Revision condition ( ai revision ). Participants could request suggestions from three tools (argument improvements, writing clarity, proof reader) as they liked. Revision character share reports the percent of characters in the submitted essay that came from suggestions.**
| Metric | Mean (SD) |
|---|---|
| Revision tools run (binary) | 0.84 (-) |
| Revision suggestions shown (count) | 13.90 (11.80) |
| Revision suggestions applied (count) | 7.36 (6.74) |
| Revision acceptance (applied / shown) (%) | 52.7 (25.8) |
| Revision characters inserted (chars) | 658 (562) |
| Revision character share (%) | 26.5 (21.0) |

### Table 8 (p. 32) — Adjusted means restricted to active tool users. Compare to Table 6 (full sample).

Cells found on the page: 40/40 (table_cells).

|  | no-ai (n=60) | ai-plan (n=43) | ai-draft (n=66) | ai-revision (n=51) |
|---|---|---|---|---|
| RQ1: Ownership (1–7 scale) |  |  |  |  |
| Adjusted Mean | 6.73 | 6.16 | 4.28 | 5.40 |
| 95% CI | [6.59, 6.87] | [5.84, 6.47] | [3.92, 4.65] | [4.99, 5.81] |
| RQ2: Ideas attributed to AI (%) |  |  |  |  |
| Adjusted Mean | 2.4 | 16.2 | 26.9 | 17.1 |
| 95% CI | [0.0, 4.8] | [9.1, 23.4] | [19.8, 34.0] | [10.3, 23.9] |
| RQ2: Text attributed to AI (%) |  |  |  |  |
| Adjusted Mean | 4.0 | 12.3 | 57.0 | 23.7 |
| 95% CI | [0.8, 7.1] | [5.9, 18.6] | [49.0, 65.0] | [16.0, 31.4] |
| RQ3: Essay Quality (0–9 scale) |  |  |  |  |
| Adjusted Mean | 5.67 | 5.93 | 7.25 | 5.88 |
| 95% CI | [5.48, 5.87] | [5.63, 6.23] | [7.03, 7.46] | [5.60, 6.15] |

### Figure 1 (p. 4) — Study flow: all participants had to first outline, then draft, then spend time revising their essay. Participants were split into four conditions: no AI support, AI support for outlining (thesis and whole outline ideas), AI-generated draft based on their outline, or revision suggestions (there were three revision tools: argument improver, writing clarity, and proof-reader).

Study flow diagram showing the steps and conditions.

### Figure 2 (p. 5) — A screenshot from the planning condition. Participants wrote their outline in a textbox on the left. A panel on the right allowed participants to request ideas, formulated as single-sentence thesis statements, and then request full outlines based on each idea. The panel starts empty, with just the ‘Get Idea’ button; participants can request as many ideas as they like.

Screenshot of the planning condition interface.

### Figure 3 (p. 6) — Screenshot of the revision tool panel, showing some suggestions from the "argument improver" tool. There are three revision tools (the three blue buttons) that participants can call; each will generate 2-3 suggestions. Each suggestion includes a quote from the draft, a description of the issue, and a suggested fix. In addition, participants can ask the tool to implement the suggestion for them, which will update the draft in the textbox. All tools can be rerun on the current state of the draft. Finally, participants can see their original outline by clicking the "show outline" button.

Screenshot of the revision tool panel interface.

### Figure 4 (p. 9) — Results for RQ1. Any AI support decreases ownership compared to a No-AI baseline, with the AI-generated draft decreasing ownership the most, and AI support for revision decreasing ownership more than AI support for planning.

Bar charts and contrast plots of self-reported ownership by conditions.

### Figure 5 (p. 10) — Results for RQ2. Attribution of text and ideas to AI tracks with our ownership results, with highest ownership aligning with lowest attribution to AI. Attribution of ideas and text mostly track across conditions, with the biggest discrepancy in the AI-draft condition.

Bar charts and contrast plots of percent attribution of text and ideas to AI by conditions.

### Figure 6 (p. 11) — Results for RQ3; note that our model controls for prompt variant as well as final word count and total minutes on task. AI draft increases essay quality significantly over No AI and other AI support conditions.

Bar charts and contrast plots of essay quality by conditions.

### Figure 7 (p. 17) — Outline Stage: The AI suggests supporting ideas in bullet points, shown in the right panel. In conditions where AI support is not provided, the right panel is empty.

Screenshot of outline stage interface.

### Figure 8 (p. 17) — Draft Stage: The user manually drafts their essay based on the outline shown on the right from the previous step. In condition 3 (AI-generated draft) participants skip this stage, and the AI-generated draft automatically populates the textbox in the revision stage.

Screenshot of draft stage interface.

### Figure 9 (p. 18) — Revision Stage: User revises essay in main textbox. In the no-AI condition, their outline is provided in the right panel, as above. In the AI support condition, the right panel contains the revision tools. These are shown in the next figure.

Screenshot of revision stage interface.

### Figure 10 (p. 18) — Revision Stage (AI): Examples of each of the three revision tools.

Screenshots of the three AI revision tools.

### Figure 11 (p. 30) — Survey and essay results across conditions. (a) Likert scale distributions, (b) self-reported attribution of ideas vs text, and (c) average essay quality scores.

Distributions of Likert scale responses, self-reported attribution, and essay quality scores.

### Numbers stated in the text

- p. 2 ✓ “To investigate these questions, we run an online, between-subjects experiment (n=253) in which participants are asked to write a 300-word argumentative essay in three stages.” — Sample size and task.
- p. 2 ✓ “Notably, even though the AI-generated draft is based on participants’ own outline, and participants edited the AI draft more than in the other conditions, this still resulted in the highest amount of ideas attributed to the AI (27% for ai draft , compared to 16% for ai revision and 11% for ai plan ), contrary to our expectations that the AI draft would contribute much text but fewer ideas.” — Ideas attributed to AI across conditions.
- p. 3 ✓ “Responding to this, Reza et al. [48] investigate how ownership perceptions vary across over 100 different AI writing tool designs, finding that writers seek differing kinds of AI support depending on if they are focused on the content or form of their writing (similar to the findings in [24]).” — Number of tool designs investigated in a cited study.
- p. 3 ✓ “We ran an online, between-subjects experiment (n=253) in which participants were asked to write a short argumentative essay on a selected topic.” — Sample size.
- p. 4 ✓ “Participants were then instructed that they would be asked to write a 200-300 word argumentative essay on a provided topic.” — Requested essay length.
- p. 4 ✓ “After selecting a topic, participants were moved through three stages of writing: planning (max 10 minutes, min 60 words), drafting (max 15 minutes, min 300 words), and revision (max 10 minutes, min 250 words).” — Writing stage constraints.
- p. 5 ✓ “We labeled our study as a writing task and restricted access to desktop users and English-speaking adults aged 22–65 residing in the United States, United Kingdom, or Australia.” — Participant age criteria.
- p. 5 ✓ “To improve data quality we limited the sample to workers with a high approval history on Prolific (100%) and at least 100 prior Prolific submissions, and we excluded anyone who had participated in our pilot study.” — Prolific worker history requirements.
- p. 5 ✓ “We provided a base payment of $10 for an estimated 40-minute session (∼$15/hr).” — Base payment and estimated hourly rate.
- p. 5 ✓ “To encourage careful, good-faith writing effort (not just speed), we provided an additional $5 bonus for the top 5% of essays based on our independent quality scoring procedure.” — Bonus payment criteria.
- p. 5 ✓ “We ended up rejecting 18% of submissions before our statistical analysis.” — Exclusion rate.
- p. 5 ✓ “Our final data sample consisted of 253 participants distributed almost evenly across the four study conditions ( no ai : n=60; ai plan : n=66; ai draft : n=66; ai revision : n=61).” — Final sample size per condition.
- p. 6 ✓ “Participants (𝑁= 253) completed a presurvey covering demographics and prior AI use.” — Presurvey sample size.
- p. 6 ✓ “The sample’s mean age was 38 years (𝑆𝐷= 10); 99% identified as native English speakers (250/253).” — Demographic statistics of the sample.
- p. 6 ✓ “Prior AI-for-writing frequency was: Almost every day 22% (55/253), about once a week 39% (99/253), about once a month 10% (26/253), less than once a month 15% (39/253), and never 13% (34/253).” — Frequencies of prior AI usage.
- p. 6 ✓ “Groups were comparable at baseline: no reliable differences by age (Kruskal–Wallis, 𝑝=. 654), native-English status (Pearson’s 𝜒 2, 𝑝=. 263), or writing confidence (Kruskal–Wallis, 𝑝=. 350); prior AI-use frequency varied modestly across arms (𝜒 2,𝑝=.026).” — Baseline comparability tests.
- p. 6 ✓ “An expert English language teacher hand-graded a random 20% subset of essays (𝑛= 50) with this rubric.” — Number of essays hand-graded.
- p. 7 ✗ “This achieved near perfect agreement (Cohen’s kappa 𝜅= 0.85).” — Agreement between human and LLM grader.
- p. 8 ✓ “In ai plan , 65% of participants used the AI support, with an average of 101 characters inserted into the outline from the AI suggestions.” — AI support usage in planning condition.
- p. 8 ✓ “In ai revision , 84% of participants used the AI support, with an average of 658 characters inserted into the final essay from the AI suggestions.” — AI support usage in revision condition.
- p. 8 ✓ “On the 1–7 Likert scale, no ai was highest ( ˆ𝜇= 6.74).” — Mean ownership for no AI baseline.
- p. 9 ✓ “Ownership decreased with AI assistance and followed a clear gradient by stage: ai plan remained relatively high (6.30), ai revision was lower (5.57), and ai draft was lowest (4.29).” — Mean ownership scores for AI conditions.
- p. 9 ✓ “The contrast C1 (no-ai vs. the average of all AI stages) was +1.36 Likert points (𝑝<. 001), indicating no AI support had significantly higher ownership than when any AI assistance is introduced.” — Contrast C1 for ownership.
- p. 9 ✓ “C2 (ai–draft vs. the average of ai–plan and ai–revision) was −1.65 points (𝑝<. 001), showing that assistance during drafting lowers ownership substantially more than assistance during planning or revision.” — Contrast C2 for ownership.
- p. 9 ✓ “C3 (ai–plan vs. ai–revision) was +0.73 points ( 𝑝=. 0016), indicating planning preserves more ownership than revision.” — Contrast C3 for ownership.
- p. 9 ✓ “These two measures were moderately correlated (𝜌≈. 67; 𝛼≈. 68).” — Correlation and reliability of agency items.
- p. 9 ✓ “Also, agency correlated with ownership at a moderate level ( 𝜌≈. 47–.70), indicating related but non-redundant constructs.” — Correlation between agency and ownership.
- p. 9 ✓ “Self-reported effort (“I put a lot of effort into writing this essay”) correlated positively with ownership ( 𝜌≈. 57).” — Correlation between effort and ownership.
- p. 9 ✓ “Self-reported effort was high in no ai ( 6.53 ± 0.79), ai plan ( 6.35 ± 0.89), and ai revision ( 6.30 ± 0.84), but lower in ai draft ( 4.58 ± 1.69), mirroring editing activity.” — Mean self-reported effort by condition.
- p. 9 ✓ “Across the full sample, effort correlated positively with keystrokes (𝜌=. 25), consistent with keystrokes indexing motor activity while much of effort is cognitive.” — Correlation between effort and keystrokes.
- p. 9 ✓ “On ideas, participants in no ai attributed on average 2 .4% of ideas to AI.” — Ideas attributed to AI in no-AI baseline.
- p. 9 ✓ “This rose to 11 .4% for ai plan , 26 .9% for ai draft , and 16 .1% for ai revision .” — Ideas attributed to AI in AI conditions.
- p. 9 ✓ “On text, we found the same pattern but amplified: 4 .0% for no ai , 9 .6% for ai plan , 56.9% for ai draft , and 24 .3% for ai revision .” — Text attributed to AI across conditions.
- p. 10 ✓ “As can be seen from Figure 5b, relative to no ai , the average of the three AI stages increased the share attributed to AI by +15.8% for ideas (𝑝<. 001) and by +26.2% for text (𝑝<. 001).” — Contrast C1 for attribution of ideas and text.
- p. 10 ✓ “Drafting differed sharply from the other AI stages: ai draft exceeded the mean of ai plan and ai revision by +13.2% on ideas (𝑝<. 001) and by +39.9% on text (𝑝<. 001).” — Contrast C2 for attribution of ideas and text.
- p. 10 ✓ “Finally, planning and revision were similar on ideas but diverged on text (planning − revision: −14.7%; 𝑝=.001).” — Contrast C3 for attribution of text.
- p. 10 ✓ “Separating users from non-users clarifies this: among those who requested ideas, attribution was 9This small but nonzero baseline” — Ideas attribution among users vs. non-users.
- p. 10 ✓ “The draft to final step shows very high stability: 3-gram retention is ≥ 93% in every condition, and 5-gram retention is ∼93–95% in no ai , ai plan , and ai revision , dipping modestly to ∼88% in ai draft .” — N-gram retention across conditions.
- p. 11 ✓ “Essays were scored on a 0-9 scale; relative to no ai (5.69), quality was similar for ai plan (5.85) and ai revision (5.79), but markedly higher for ai draft(7.27).” — Mean essay quality by condition.
- p. 11 ✓ “First, comparing no-ai to the average of the three AI stages (C1) shows a +0.62-point advantage for AI support (𝑝<. 001).” — Contrast C1 for essay quality.
- p. 11 ✓ “Second, C2 isolates drafting from the other assisted stages: ai–draft scored +1.45 points higher than the average of ai–plan and ai–revision ( 𝑝<. 001).” — Contrast C2 for essay quality.
- p. 12 ✓ “In ai plan , 35% of participants never requested AI ideas, and their ownership and attribution scores were indistinguishable from no ai.” — Non-users in planning condition.
- p. 23 ✓ “Need for Cognition (short 4-item form, 1-5 scale): 𝑀=2.97, 𝑆𝐷=0.41, 𝛼=.87.” — Need for Cognition psychometric scores.
- p. 23 ✓ “Technology Acceptance (4 items, 1-7 scale): 𝑀=5.69, 𝑆𝐷=0.86, 𝛼=.85.” — Technology Acceptance psychometric scores.
- p. 23 ✓ “AI Writing Efficacy (2 items, 1-7 scale): 𝑀=5.38, 𝑆𝐷=1.30, 𝛼=.70.” — AI Writing Efficacy psychometric scores.
- p. 23 ✓ “Writing Self-Efficacy (8 items, 1-7 scale): 𝑀=5.63, 𝑆𝐷=0.92, 𝛼=.92.” — Writing Self-Efficacy psychometric scores.
- p. 23 ✓ “18% of submissions were excluded.” — Exclusion rate of submissions.
- p. 32 ✓ “This reduces ai plan from 𝑛= 66 to 𝑛= 43 (65%) and ai revision from 𝑛= 61 to 𝑛= 51 (84%).” — Active tool users per condition.
- p. 32 ✓ “For ownership specifically, C3 ( ai plan vs. ai revision ) is slightly larger among active users (+0.76, 𝑝=. 003) than in the full sample (+0.73,𝑝=.0016).” — Contrast C3 among active users.

## c. The estimates mapped to the estimands

### E1 — In T1, ai-plan versus no-ai on Word count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 1, col ai-plan, row Word count | Unadjusted sample means. |  | 344 | 96 |  | 341 | 106 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Word count \| 344 (96) \| 341 (106) \| 342 (45) \| 387 (94)” |  |

*Why E1_main is the main estimate:* Main descriptive results for editing telemetry.

### E2 — In T1, ai-draft versus no-ai on Word count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 1, col ai-draft, row Word count | Unadjusted sample means. |  | 344 | 96 |  | 342 | 45 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Word count \| 344 (96) \| 341 (106) \| 342 (45) \| 387 (94)” |  |

*Why E2_main is the main estimate:* Main descriptive results for editing telemetry.

### E3 — In T1, ai-revision versus no-ai on Word count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 1, col ai-revision, row Word count | Unadjusted sample means. |  | 344 | 96 |  | 387 | 94 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Word count \| 344 (96) \| 341 (106) \| 342 (45) \| 387 (94)” |  |

*Why E3_main is the main estimate:* Main descriptive results for editing telemetry.

### E4 — In T1, ai-plan versus no-ai on Keystrokes, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 1, col ai-plan, row Keystrokes | Unadjusted sample means. |  | 3281 | 1269 |  | 3284 | 1119 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Keystrokes \| 3281 (1269) \| 3284 (1119) \| 1144 (600) \| 3049 (1229)” |  |

*Why E4_main is the main estimate:* Main descriptive results for editing telemetry.

### E5 — In T1, ai-draft versus no-ai on Keystrokes, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 1, col ai-draft, row Keystrokes | Unadjusted sample means. |  | 3281 | 1269 |  | 1144 | 600 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Keystrokes \| 3281 (1269) \| 3284 (1119) \| 1144 (600) \| 3049 (1229)” |  |

*Why E5_main is the main estimate:* Main descriptive results for editing telemetry.

### E6 — In T1, ai-revision versus no-ai on Keystrokes, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 1, col ai-revision, row Keystrokes | Unadjusted sample means. |  | 3281 | 1269 |  | 3049 | 1229 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Keystrokes \| 3281 (1269) \| 3284 (1119) \| 1144 (600) \| 3049 (1229)” |  |

*Why E6_main is the main estimate:* Main descriptive results for editing telemetry.

### E7 — In T1, ai-plan versus no-ai on Time on task, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 1, col ai-plan, row Time (mins) | Unadjusted sample means. |  | 25.1 | 5.8 |  | 26.6 | 6.5 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Time (mins) \| 25.1 (5.8) \| 26.6 (6.5) \| 13.7 (5.1) \| 26.0 (6.1)” |  |

*Why E7_main is the main estimate:* Main descriptive results for editing telemetry.

### E8 — In T1, ai-draft versus no-ai on Time on task, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 1, col ai-draft, row Time (mins) | Unadjusted sample means. |  | 25.1 | 5.8 |  | 13.7 | 5.1 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Time (mins) \| 25.1 (5.8) \| 26.6 (6.5) \| 13.7 (5.1) \| 26.0 (6.1)” |  |

*Why E8_main is the main estimate:* Main descriptive results for editing telemetry.

### E9 — In T1, ai-revision versus no-ai on Time on task, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 1, col ai-revision, row Time (mins) | Unadjusted sample means. |  | 25.1 | 5.8 |  | 26.0 | 6.1 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Time (mins) \| 25.1 (5.8) \| 26.6 (6.5) \| 13.7 (5.1) \| 26.0 (6.1)” |  |

*Why E9_main is the main estimate:* Main descriptive results for editing telemetry.

### E10 — In T1, ai-plan versus no-ai on Backspace %, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 1, col ai-plan, row Backspace % | Unadjusted sample means. |  | 12.4 | 14.0 |  | 12.0 | 11.8 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Backspace % \| 12.4 (14.0) \| 12.0 (11.8) \| 12.8 (6.6) \| 12.2 (11.8)” |  |

*Why E10_main is the main estimate:* Main descriptive results for editing telemetry.

### E11 — In T1, ai-draft versus no-ai on Backspace %, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 1, col ai-draft, row Backspace % | Unadjusted sample means. |  | 12.4 | 14.0 |  | 12.8 | 6.6 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Backspace % \| 12.4 (14.0) \| 12.0 (11.8) \| 12.8 (6.6) \| 12.2 (11.8)” |  |

*Why E11_main is the main estimate:* Main descriptive results for editing telemetry.

### E12 — In T1, ai-revision versus no-ai on Backspace %, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 1, col ai-revision, row Backspace % | Unadjusted sample means. |  | 12.4 | 14.0 |  | 12.2 | 11.8 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Backspace % \| 12.4 (14.0) \| 12.0 (11.8) \| 12.8 (6.6) \| 12.2 (11.8)” |  |

*Why E12_main is the main estimate:* Main descriptive results for editing telemetry.

### E13 — In T1, ai-plan versus no-ai on Paste events, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 1, col ai-plan, row Paste events | Unadjusted sample means. |  | 0.2 | 0.48 |  | 1.73 | 7.77 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Paste events \| 0.20 (0.48) \| 1.73 (7.77) \| 0.32 (1.04) \| 0.70 (1.49)” |  |

*Why E13_main is the main estimate:* Main descriptive results for editing telemetry.

### E14 — In T1, ai-draft versus no-ai on Paste events, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table 1, col ai-draft, row Paste events | Unadjusted sample means. |  | 0.2 | 0.48 |  | 0.32 | 1.04 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Paste events \| 0.20 (0.48) \| 1.73 (7.77) \| 0.32 (1.04) \| 0.70 (1.49)” |  |

*Why E14_main is the main estimate:* Main descriptive results for editing telemetry.

### E15 — In T1, ai-revision versus no-ai on Paste events, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table 1, col ai-revision, row Paste events | Unadjusted sample means. |  | 0.2 | 0.48 |  | 0.7 | 1.49 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Paste events \| 0.20 (0.48) \| 1.73 (7.77) \| 0.32 (1.04) \| 0.70 (1.49)” |  |

*Why E15_main is the main estimate:* Main descriptive results for editing telemetry.

### E16 — In T1, ai-plan versus no-ai on Outline to Draft 5-gram retention, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table 2, panel Outline →Draft, col ai-plan, row 5-gram | Unadjusted sample means. |  | 47.6 | 18.2 |  | 45.7 | 21.3 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “5-gram \| 47.6 [18.2] \| 45.7 [21.3] \| 48.2 [8.5] \| 50.8 [24.8]” |  |

*Why E16_main is the main estimate:* Main descriptive results for text retention.

### E17 — In T1, ai-draft versus no-ai on Outline to Draft 5-gram retention, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table 2, panel Outline →Draft, col ai-draft, row 5-gram | Unadjusted sample means. |  | 47.6 | 18.2 |  | 48.2 | 8.5 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “5-gram \| 47.6 [18.2] \| 45.7 [21.3] \| 48.2 [8.5] \| 50.8 [24.8]” |  |

*Why E17_main is the main estimate:* Main descriptive results for text retention.

### E18 — In T1, ai-revision versus no-ai on Outline to Draft 5-gram retention, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table 2, panel Outline →Draft, col ai-revision, row 5-gram | Unadjusted sample means. |  | 47.6 | 18.2 |  | 50.8 | 24.8 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “5-gram \| 47.6 [18.2] \| 45.7 [21.3] \| 48.2 [8.5] \| 50.8 [24.8]” |  |

*Why E18_main is the main estimate:* Main descriptive results for text retention.

### E19 — In T1, ai-plan versus no-ai on Outline to Draft 3-gram retention, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table 2, panel Outline →Draft, col ai-plan, row 3-gram | Unadjusted sample means. |  | 72.4 | 11.0 |  | 70.9 | 12.8 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “3-gram \| 72.4 [11.0] \| 70.9 [12.8] \| 77.0 [6.0] \| 73.8 [14.8]” |  |

*Why E19_main is the main estimate:* Main descriptive results for text retention.

### E20 — In T1, ai-draft versus no-ai on Outline to Draft 3-gram retention, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table 2, panel Outline →Draft, col ai-draft, row 3-gram | Unadjusted sample means. |  | 72.4 | 11.0 |  | 77.0 | 6.0 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “3-gram \| 72.4 [11.0] \| 70.9 [12.8] \| 77.0 [6.0] \| 73.8 [14.8]” |  |

*Why E20_main is the main estimate:* Main descriptive results for text retention.

### E21 — In T1, ai-revision versus no-ai on Outline to Draft 3-gram retention, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table 2, panel Outline →Draft, col ai-revision, row 3-gram | Unadjusted sample means. |  | 72.4 | 11.0 |  | 73.8 | 14.8 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “3-gram \| 72.4 [11.0] \| 70.9 [12.8] \| 77.0 [6.0] \| 73.8 [14.8]” |  |

*Why E21_main is the main estimate:* Main descriptive results for text retention.

### E22 — In T1, ai-plan versus no-ai on Draft to Final 5-gram retention, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table 2, panel Draft →Final, col ai-plan, row 5-gram | Unadjusted sample means. |  | 93.4 | 9.5 |  | 95.3 | 5.9 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “5-gram \| 93.4 [9.5] \| 95.3 [5.9] \| 88.4 [16.3] \| 93.4 [7.6]” |  |

*Why E22_main is the main estimate:* Main descriptive results for text retention.

### E23 — In T1, ai-draft versus no-ai on Draft to Final 5-gram retention, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table 2, panel Draft →Final, col ai-draft, row 5-gram | Unadjusted sample means. |  | 93.4 | 9.5 |  | 88.4 | 16.3 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “5-gram \| 93.4 [9.5] \| 95.3 [5.9] \| 88.4 [16.3] \| 93.4 [7.6]” |  |

*Why E23_main is the main estimate:* Main descriptive results for text retention.

### E24 — In T1, ai-revision versus no-ai on Draft to Final 5-gram retention, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table 2, panel Draft →Final, col ai-revision, row 5-gram | Unadjusted sample means. |  | 93.4 | 9.5 |  | 93.4 | 7.6 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “5-gram \| 93.4 [9.5] \| 95.3 [5.9] \| 88.4 [16.3] \| 93.4 [7.6]” |  |

*Why E24_main is the main estimate:* Main descriptive results for text retention.

### E25 — In T1, ai-plan versus no-ai on Draft to Final 3-gram retention, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table 2, panel Draft →Final, col ai-plan, row 3-gram | Unadjusted sample means. |  | 96.2 | 6.0 |  | 97.3 | 3.8 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “3-gram \| 96.2 [6.0] \| 97.3 [3.8] \| 93.4 [8.9] \| 96.7 [4.4]” |  |

*Why E25_main is the main estimate:* Main descriptive results for text retention.

### E26 — In T1, ai-draft versus no-ai on Draft to Final 3-gram retention, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table 2, panel Draft →Final, col ai-draft, row 3-gram | Unadjusted sample means. |  | 96.2 | 6.0 |  | 93.4 | 8.9 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “3-gram \| 96.2 [6.0] \| 97.3 [3.8] \| 93.4 [8.9] \| 96.7 [4.4]” |  |

*Why E26_main is the main estimate:* Main descriptive results for text retention.

### E27 — In T1, ai-revision versus no-ai on Draft to Final 3-gram retention, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table 2, panel Draft →Final, col ai-revision, row 3-gram | Unadjusted sample means. |  | 96.2 | 6.0 |  | 96.7 | 4.4 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “3-gram \| 96.2 [6.0] \| 97.3 [3.8] \| 93.4 [8.9] \| 96.7 [4.4]” |  |

*Why E27_main is the main estimate:* Main descriptive results for text retention.

### E28 — In T1, ai-plan versus no-ai on Ownership, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table 6, panel (a) RQ1 — Ownership (Likert, 1–7), col Adjusted Mean, row ai–plan | Adjusted mean holding prompt differences constant. |  | 6.74 |  |  | 6.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “ai–plan \| 6.30 \| [6.04, 6.56]” |  |

*Why E28_main is the main estimate:* Main results for ownership.

### E29 — In T1, ai-draft versus no-ai on Ownership, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Table 6, panel (a) RQ1 — Ownership (Likert, 1–7), col Adjusted Mean, row ai–draft | Adjusted mean holding prompt differences constant. |  | 6.74 |  |  | 4.29 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “ai–draft \| 4.29 \| [3.92, 4.66]” |  |

*Why E29_main is the main estimate:* Main results for ownership.

### E30 — In T1, ai-revision versus no-ai on Ownership, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table 6, panel (a) RQ1 — Ownership (Likert, 1–7), col Adjusted Mean, row ai–revision | Adjusted mean holding prompt differences constant. |  | 6.74 |  |  | 5.57 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “ai–revision \| 5.57 \| [5.19, 5.94]” |  |

*Why E30_main is the main estimate:* Main results for ownership.

### E31 — In T1, AI average versus no-ai on Ownership, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | text | Contrast on prompt-adjusted means. |  | 6.74 |  |  |  |  |  | +1.36 | 1.36 | mean_difference | points |  |  | 0.001 | <. 001 |  |  | p. 9 ✓ “The contrast C1 (no-ai vs. the average of all AI stages) was +1.36 Likert points (𝑝<. 001)” |  |

*Why E31_main is the main estimate:* Contrast reported alongside main condition means in the text.

### E32 — In T1, ai-draft versus Interactive AI average on Ownership, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | text | Contrast on prompt-adjusted means. |  |  |  |  |  |  |  | -1.65 | -1.65 | mean_difference | points |  |  | 0.001 | <. 001 |  |  | p. 9 ✓ “C2 (ai–draft vs. the average of ai–plan and ai–revision) was −1.65 points (𝑝<. 001)” |  |

*Why E32_main is the main estimate:* Contrast reported alongside main condition means in the text.

### E33 — In T1, ai-plan versus ai-revision on Ownership, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | text | Contrast on prompt-adjusted means. |  | 5.57 |  |  |  |  |  | +0.73 | 0.73 | mean_difference | points |  |  | 0.0016 | . 0016 |  |  | p. 9 ✓ “C3 (ai–plan vs. ai–revision) was +0.73 points ( 𝑝=. 0016)” |  |

*Why E33_main is the main estimate:* Contrast reported alongside main condition means in the text.

### E34 — In T1, ai-plan versus no-ai on Attribution to AI for ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | Table 6, panel (b) RQ2 — Attribution to AI (%), col Ideas to AI Adj. Mean, row ai–plan | Adjusted mean holding prompt differences constant. |  | 2.4 |  |  | 11.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “ai–plan \| 11.4 \| [7.4, 17.3] \| 9.6 \| [5.7, 15.6]” |  |

*Why E34_main is the main estimate:* Main results for ideas attribution.

### E35 — In T1, ai-draft versus no-ai on Attribution to AI for ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | Table 6, panel (b) RQ2 — Attribution to AI (%), col Ideas to AI Adj. Mean, row ai–draft | Adjusted mean holding prompt differences constant. |  | 2.4 |  |  | 26.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “ai–draft \| 26.9 \| [20.6, 34.4] \| 56.9 \| [48.4, 65.0]” |  |

*Why E35_main is the main estimate:* Main results for ideas attribution.

### E36 — In T1, ai-revision versus no-ai on Attribution to AI for ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | Table 6, panel (b) RQ2 — Attribution to AI (%), col Ideas to AI Adj. Mean, row ai–revision | Adjusted mean holding prompt differences constant. |  | 2.4 |  |  | 16.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “ai–revision \| 16.1 \| [11.0, 22.9] \| 24.3 \| [17.6, 32.5]” |  |

*Why E36_main is the main estimate:* Main results for ideas attribution.

### E37 — In T1, AI average versus no-ai on Attribution to AI for ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_main | main | text | Contrast on prompt-adjusted means. |  | 2.4 |  |  |  |  |  | +15.8% | 15.8 | mean_difference | percentage points |  |  | 0.001 | <. 001 |  |  | p. 10 ✓ “relative to no ai , the average of the three AI stages increased the share attributed to AI by +15.8% for ideas (𝑝<. 001)” |  |

*Why E37_main is the main estimate:* Contrast reported alongside main condition means in the text.

### E38 — In T1, ai-draft versus Interactive AI average on Attribution to AI for ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_main | main | text | Contrast on prompt-adjusted means. |  |  |  |  |  |  |  | +13.2% | 13.2 | mean_difference | percentage points |  |  | 0.001 | <. 001 |  |  | p. 10 ✓ “ai draft exceeded the mean of ai plan and ai revision by +13.2% on ideas (𝑝<. 001)” |  |

*Why E38_main is the main estimate:* Contrast reported alongside main condition means in the text.

### E39 — In T1, ai-plan versus ai-revision on Attribution to AI for ideas, for full sample.

*No estimate mapped.*

### E40 — In T1, ai-plan versus no-ai on Attribution to AI for text, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_main | main | Table 6, panel (b) RQ2 — Attribution to AI (%), col Text to AI Adj. Mean, row ai–plan | Adjusted mean holding prompt differences constant. |  | 4.0 |  |  | 9.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “ai–plan \| 11.4 \| [7.4, 17.3] \| 9.6 \| [5.7, 15.6]” |  |

*Why E40_main is the main estimate:* Main results for text attribution.

### E41 — In T1, ai-draft versus no-ai on Attribution to AI for text, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_main | main | Table 6, panel (b) RQ2 — Attribution to AI (%), col Text to AI Adj. Mean, row ai–draft | Adjusted mean holding prompt differences constant. |  | 4.0 |  |  | 56.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “ai–draft \| 26.9 \| [20.6, 34.4] \| 56.9 \| [48.4, 65.0]” |  |

*Why E41_main is the main estimate:* Main results for text attribution.

### E42 — In T1, ai-revision versus no-ai on Attribution to AI for text, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_main | main | Table 6, panel (b) RQ2 — Attribution to AI (%), col Text to AI Adj. Mean, row ai–revision | Adjusted mean holding prompt differences constant. |  | 4.0 |  |  | 24.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “ai–revision \| 16.1 \| [11.0, 22.9] \| 24.3 \| [17.6, 32.5]” |  |

*Why E42_main is the main estimate:* Main results for text attribution.

### E43 — In T1, AI average versus no-ai on Attribution to AI for text, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_main | main | text | Contrast on prompt-adjusted means. |  | 4.0 |  |  |  |  |  | +26.2% | 26.2 | mean_difference | percentage points |  |  | 0.001 | <. 001 |  |  | p. 10 ✓ “and by +26.2% for text (𝑝<. 001)” |  |

*Why E43_main is the main estimate:* Contrast reported alongside main condition means in the text.

### E44 — In T1, ai-draft versus Interactive AI average on Attribution to AI for text, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_main | main | text | Contrast on prompt-adjusted means. |  |  |  |  |  |  |  | +39.9% | 39.9 | mean_difference | percentage points |  |  | 0.001 | <. 001 |  |  | p. 10 ✓ “and by +39.9% on text (𝑝<. 001)” |  |

*Why E44_main is the main estimate:* Contrast reported alongside main condition means in the text.

### E45 — In T1, ai-plan versus ai-revision on Attribution to AI for text, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_main | main | text | Contrast on prompt-adjusted means. |  | 24.3 |  |  |  |  |  | -14.7% | -14.7 | mean_difference | percentage points |  |  | 0.001 | .001 |  |  | p. 10 ✓ “(planning − revision: −14.7%; 𝑝=.001)” |  |

*Why E45_main is the main estimate:* Contrast reported alongside main condition means in the text.

### E46 — In T1, ai-plan versus no-ai on Essay Quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_main | main | Table 6, panel (c) RQ3 — Essay Quality (rubric, 0–9), col Adjusted Mean, row ai–plan | Adjusted mean holding prompt differences constant and adjusting for final word count and total minutes. |  | 5.69 |  |  | 5.85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “ai–plan \| 5.85 \| [5.62, 6.08]” |  |

*Why E46_main is the main estimate:* Main results for essay quality.

### E47 — In T1, ai-draft versus no-ai on Essay Quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_main | main | Table 6, panel (c) RQ3 — Essay Quality (rubric, 0–9), col Adjusted Mean, row ai–draft | Adjusted mean holding prompt differences constant and adjusting for final word count and total minutes. |  | 5.69 |  |  | 7.27 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “ai–draft \| 7.27 \| [7.06, 7.48]” |  |

*Why E47_main is the main estimate:* Main results for essay quality.

### E48 — In T1, ai-revision versus no-ai on Essay Quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_main | main | Table 6, panel (c) RQ3 — Essay Quality (rubric, 0–9), col Adjusted Mean, row ai–revision | Adjusted mean holding prompt differences constant and adjusting for final word count and total minutes. |  | 5.69 |  |  | 5.79 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “ai–revision \| 5.79 \| [5.55, 6.03]” |  |

*Why E48_main is the main estimate:* Main results for essay quality.

### E49 — In T1, AI average versus no-ai on Essay Quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_main | main | text | Contrast on prompt-adjusted means adjusting for final word count and total minutes. |  | 5.69 |  |  |  |  |  | +0.62 | 0.62 | mean_difference | points |  |  | 0.001 | <. 001 |  |  | p. 11 ✓ “comparing no-ai to the average of the three AI stages (C1) shows a +0.62-point advantage for AI support (𝑝<. 001)” |  |

*Why E49_main is the main estimate:* Contrast reported alongside main condition means in the text.

### E50 — In T1, ai-draft versus Interactive AI average on Essay Quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_main | main | text | Contrast on prompt-adjusted means adjusting for final word count and total minutes. |  |  |  |  |  |  |  | +1.45 | 1.45 | mean_difference | points |  |  | 0.001 | <. 001 |  |  | p. 11 ✓ “ai–draft scored +1.45 points higher than the average of ai–plan and ai–revision ( 𝑝<. 001)” |  |

*Why E50_main is the main estimate:* Contrast reported alongside main condition means in the text.

### E51 — In T1, ai-plan versus ai-revision on Essay Quality, for full sample.

*No estimate mapped.*

### E52 — In T1, ai-plan versus no-ai on Ownership, for active tool users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_main | main | Table 8, panel RQ1: Ownership (1–7 scale), col ai-plan (n=43), row Adjusted Mean | Adjusted means restricted to active tool users. | 60 | 6.73 |  | 43 | 6.16 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Adjusted Mean \| 6.73 \| 6.16 \| 4.28 \| 5.40” |  |

*Why E52_main is the main estimate:* Main estimate for the active tool users subgroup.

### E53 — In T1, ai-draft versus no-ai on Ownership, for active tool users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_main | main | Table 8, panel RQ1: Ownership (1–7 scale), col ai-draft (n=66), row Adjusted Mean | Adjusted means restricted to active tool users. | 60 | 6.73 |  | 66 | 4.28 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Adjusted Mean \| 6.73 \| 6.16 \| 4.28 \| 5.40” |  |

*Why E53_main is the main estimate:* Main estimate for the active tool users subgroup.

### E54 — In T1, ai-revision versus no-ai on Ownership, for active tool users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_main | main | Table 8, panel RQ1: Ownership (1–7 scale), col ai-revision (n=51), row Adjusted Mean | Adjusted means restricted to active tool users. | 60 | 6.73 |  | 51 | 5.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Adjusted Mean \| 6.73 \| 6.16 \| 4.28 \| 5.40” |  |

*Why E54_main is the main estimate:* Main estimate for the active tool users subgroup.

### E55 — In T1, AI average versus no-ai on Ownership, for active tool users.

*No estimate mapped.*

### E56 — In T1, ai-draft versus Interactive AI average on Ownership, for active tool users.

*No estimate mapped.*

### E57 — In T1, ai-plan versus ai-revision on Ownership, for active tool users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_main | main | text | Contrast on prompt-adjusted means restricted to active tool users. |  | 5.4 |  |  |  |  |  | +0.76 | 0.76 | mean_difference | points |  |  | 0.003 | . 003 |  |  | p. 32 ✓ “C3 ( ai plan vs. ai revision ) is slightly larger among active users (+0.76, 𝑝=. 003)” |  |

*Why E57_main is the main estimate:* Only estimate available for this contrast in the subgroup.

### E58 — In T1, ai-plan versus no-ai on Attribution to AI for ideas, for active tool users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_main | main | Table 8, panel RQ2: Ideas attributed to AI (%), col ai-plan (n=43), row Adjusted Mean | Adjusted means restricted to active tool users. | 60 | 2.4 |  | 43 | 16.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Adjusted Mean \| 2.4 \| 16.2 \| 26.9 \| 17.1” |  |

*Why E58_main is the main estimate:* Main estimate for the active tool users subgroup.

### E59 — In T1, ai-draft versus no-ai on Attribution to AI for ideas, for active tool users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_main | main | Table 8, panel RQ2: Ideas attributed to AI (%), col ai-draft (n=66), row Adjusted Mean | Adjusted means restricted to active tool users. | 60 | 2.4 |  | 66 | 26.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Adjusted Mean \| 2.4 \| 16.2 \| 26.9 \| 17.1” |  |

*Why E59_main is the main estimate:* Main estimate for the active tool users subgroup.

### E60 — In T1, ai-revision versus no-ai on Attribution to AI for ideas, for active tool users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_main | main | Table 8, panel RQ2: Ideas attributed to AI (%), col ai-revision (n=51), row Adjusted Mean | Adjusted means restricted to active tool users. | 60 | 2.4 |  | 51 | 17.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Adjusted Mean \| 2.4 \| 16.2 \| 26.9 \| 17.1” |  |

*Why E60_main is the main estimate:* Main estimate for the active tool users subgroup.

### E61 — In T1, AI average versus no-ai on Attribution to AI for ideas, for active tool users.

*No estimate mapped.*

### E62 — In T1, ai-draft versus Interactive AI average on Attribution to AI for ideas, for active tool users.

*No estimate mapped.*

### E63 — In T1, ai-plan versus ai-revision on Attribution to AI for ideas, for active tool users.

*No estimate mapped.*

### E64 — In T1, ai-plan versus no-ai on Attribution to AI for text, for active tool users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_main | main | Table 8, panel RQ2: Text attributed to AI (%), col ai-plan (n=43), row Adjusted Mean | Adjusted means restricted to active tool users. | 60 | 4.0 |  | 43 | 12.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Adjusted Mean \| 4.0 \| 12.3 \| 57.0 \| 23.7” |  |

*Why E64_main is the main estimate:* Main estimate for the active tool users subgroup.

### E65 — In T1, ai-draft versus no-ai on Attribution to AI for text, for active tool users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_main | main | Table 8, panel RQ2: Text attributed to AI (%), col ai-draft (n=66), row Adjusted Mean | Adjusted means restricted to active tool users. | 60 | 4.0 |  | 66 | 57.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Adjusted Mean \| 4.0 \| 12.3 \| 57.0 \| 23.7” |  |

*Why E65_main is the main estimate:* Main estimate for the active tool users subgroup.

### E66 — In T1, ai-revision versus no-ai on Attribution to AI for text, for active tool users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_main | main | Table 8, panel RQ2: Text attributed to AI (%), col ai-revision (n=51), row Adjusted Mean | Adjusted means restricted to active tool users. | 60 | 4.0 |  | 51 | 23.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Adjusted Mean \| 4.0 \| 12.3 \| 57.0 \| 23.7” |  |

*Why E66_main is the main estimate:* Main estimate for the active tool users subgroup.

### E67 — In T1, AI average versus no-ai on Attribution to AI for text, for active tool users.

*No estimate mapped.*

### E68 — In T1, ai-draft versus Interactive AI average on Attribution to AI for text, for active tool users.

*No estimate mapped.*

### E69 — In T1, ai-plan versus ai-revision on Attribution to AI for text, for active tool users.

*No estimate mapped.*

### E70 — In T1, ai-plan versus no-ai on Essay Quality, for active tool users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_main | main | Table 8, panel RQ3: Essay Quality (0–9 scale), col ai-plan (n=43), row Adjusted Mean | Adjusted means restricted to active tool users. | 60 | 5.67 |  | 43 | 5.93 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Adjusted Mean \| 5.67 \| 5.93 \| 7.25 \| 5.88” |  |

*Why E70_main is the main estimate:* Main estimate for the active tool users subgroup.

### E71 — In T1, ai-draft versus no-ai on Essay Quality, for active tool users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_main | main | Table 8, panel RQ3: Essay Quality (0–9 scale), col ai-draft (n=66), row Adjusted Mean | Adjusted means restricted to active tool users. | 60 | 5.67 |  | 66 | 7.25 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Adjusted Mean \| 5.67 \| 5.93 \| 7.25 \| 5.88” |  |

*Why E71_main is the main estimate:* Main estimate for the active tool users subgroup.

### E72 — In T1, ai-revision versus no-ai on Essay Quality, for active tool users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_main | main | Table 8, panel RQ3: Essay Quality (0–9 scale), col ai-revision (n=51), row Adjusted Mean | Adjusted means restricted to active tool users. | 60 | 5.67 |  | 51 | 5.88 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Adjusted Mean \| 5.67 \| 5.93 \| 7.25 \| 5.88” |  |

*Why E72_main is the main estimate:* Main estimate for the active tool users subgroup.

### E73 — In T1, AI average versus no-ai on Essay Quality, for active tool users.

*No estimate mapped.*

### E74 — In T1, ai-draft versus Interactive AI average on Essay Quality, for active tool users.

*No estimate mapped.*

### E75 — In T1, ai-plan versus ai-revision on Essay Quality, for active tool users.

*No estimate mapped.*

### E76 — In T1, ai-plan versus no-ai on Sense of control, for full sample.

*No estimate mapped.*

### E77 — In T1, ai-draft versus no-ai on Sense of control, for full sample.

*No estimate mapped.*

### E78 — In T1, ai-revision versus no-ai on Sense of control, for full sample.

*No estimate mapped.*

### E79 — In T1, ai-plan versus no-ai on Agency, for full sample.

*No estimate mapped.*

### E80 — In T1, ai-draft versus no-ai on Agency, for full sample.

*No estimate mapped.*

### E81 — In T1, ai-revision versus no-ai on Agency, for full sample.

*No estimate mapped.*

### E82 — In T1, ai-plan versus no-ai on Self-reported effort, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E82_main | main | text | Unadjusted sample means. |  | 6.53 | 0.79 |  | 6.35 | 0.89 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Self-reported effort was high in no ai ( 6.53 ± 0.79), ai plan ( 6.35 ± 0.89), and ai revision ( 6.30 ± 0.84), but lower in ai draft ( 4.58 ± 1.69)” |  |

*Why E82_main is the main estimate:* Main result for self-reported effort.

### E83 — In T1, ai-draft versus no-ai on Self-reported effort, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E83_main | main | text | Unadjusted sample means. |  | 6.53 | 0.79 |  | 4.58 | 1.69 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Self-reported effort was high in no ai ( 6.53 ± 0.79), ai plan ( 6.35 ± 0.89), and ai revision ( 6.30 ± 0.84), but lower in ai draft ( 4.58 ± 1.69)” |  |

*Why E83_main is the main estimate:* Main result for self-reported effort.

### E84 — In T1, ai-revision versus no-ai on Self-reported effort, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E84_main | main | text | Unadjusted sample means. |  | 6.53 | 0.79 |  | 6.3 | 0.84 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Self-reported effort was high in no ai ( 6.53 ± 0.79), ai plan ( 6.35 ± 0.89), and ai revision ( 6.30 ± 0.84), but lower in ai draft ( 4.58 ± 1.69)” |  |

*Why E84_main is the main estimate:* Main result for self-reported effort.

### E85 — In T1, ai-plan versus no-ai on Ownership, for active tool users vs non-users.

*No estimate mapped.*

### E86 — In T1, ai-plan versus no-ai on Attribution to AI for ideas, for active tool users vs non-users.

*No estimate mapped.*

### Estimands without a number

- E39: The text states 'planning and revision were similar on ideas' but provides no numeric estimate.
- E51: The text states they are 'statistically indistinguishable on quality' but prints no number.
- E55: The text states 'C1 and C2 retain their direction... mirroring the full-sample pattern' but does not print the numeric estimates for the active users subgroup.
- E56: The text states 'C1 and C2 retain their direction... mirroring the full-sample pattern' but does not print the numeric estimates for the active users subgroup.
- E61: The text states 'C1 and C2 retain their direction... mirroring the full-sample pattern' but does not print the numeric estimates for the active users subgroup.
- E62: The text states 'C1 and C2 retain their direction... mirroring the full-sample pattern' but does not print the numeric estimates for the active users subgroup.
- E63: The text states 'C1 and C2 retain their direction... mirroring the full-sample pattern' but does not print the numeric estimates for the active users subgroup.
- E67: The text states 'C1 and C2 retain their direction... mirroring the full-sample pattern' but does not print the numeric estimates for the active users subgroup.
- E68: The text states 'C1 and C2 retain their direction... mirroring the full-sample pattern' but does not print the numeric estimates for the active users subgroup.
- E69: The text states 'C1 and C2 retain their direction... mirroring the full-sample pattern' but does not print the numeric estimates for the active users subgroup.
- E73: The text states 'C1 and C2 retain their direction... mirroring the full-sample pattern' but does not print the numeric estimates for the active users subgroup.
- E74: The text states 'C1 and C2 retain their direction... mirroring the full-sample pattern' but does not print the numeric estimates for the active users subgroup.
- E75: The text states 'C1 and C2 retain their direction... mirroring the full-sample pattern' but does not print the numeric estimates for the active users subgroup.
- E76: The text describes the directional pattern mirroring ownership but prints no numeric estimates.
- E77: The text describes the directional pattern mirroring ownership but prints no numeric estimates.
- E78: The text describes the directional pattern mirroring ownership but prints no numeric estimates.
- E79: The text states the two-item agency composite produced the same stage ordering with comparable effect sizes but prints no numbers.
- E80: The text states the two-item agency composite produced the same stage ordering with comparable effect sizes but prints no numbers.
- E81: The text states the two-item agency composite produced the same stage ordering with comparable effect sizes but prints no numbers.
- E85: The text states ownership did not differ between users and non-users within ai-plan, but does not print an estimate for the interaction relative to the no-ai baseline.
- E86: The text reports the raw attribution means for users and non-users within the ai-plan condition, but does not estimate the interaction effect (difference-in-differences) relative to the no-ai baseline.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2025 (p. 3 ✓) |
| period_start_month | 8 |
| period_end_year | 2025 (p. 3 ✓) |
| period_end_month | 8 |
| sample_size | 253 (p. 5 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 5 ✓) |
| focus_topic | "other" [proposed: ownership] (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Experiment examines how writing assistance at different stages affects psychological ownership." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Argumentative Essay" |
| task_label | "writing_editing" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "A staged argumentative writing task modeled after TOEFL/IELTS tests." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "no-ai" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "English-speaking adults aged 22–65 residing in the United States, United Kingdom, or Australia" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 60 (p. 5 ✓) |
| arm_description | "No AI support was provided, completing all stages manually." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ai-plan" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "English-speaking adults aged 22–65 residing in the United States, United Kingdom, or Australia" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 66 (p. 5 ✓) |
| arm_description | "Participants could request thesis ideas and outlines from an AI during the planning stage." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s gpt-4.1-mini" (p. 5 ✓) |
| ai_role | "other" [proposed: on-demand ideation] (p. 4 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ai-draft" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "English-speaking adults aged 22–65 residing in the United States, United Kingdom, or Australia" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 66 (p. 5 ✓) |
| arm_description | "Participants received an AI-generated draft based on the outline they wrote in the planning stage." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s gpt-4.1-mini" (p. 5 ✓) |
| ai_role | "human_review" (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "ai-revision" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "English-speaking adults aged 22–65 residing in the United States, United Kingdom, or Australia" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 61 (p. 5 ✓) |
| arm_description | "Participants could request suggestions from three AI revision tools during the revision stage." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s gpt-4.1-mini" (p. 5 ✓) |
| ai_role | "ai_review" (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI average" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "English-speaking adults aged 22–65 residing in the United States, United Kingdom, or Australia" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 193 (p. 7 ✓) |
| arm_description | "Pooled over ai-plan, ai-draft, and ai-revision." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s gpt-4.1-mini" (p. 5 ✓) |
| ai_role | "other" [proposed: pooled] (p. 7 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Interactive AI average" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "English-speaking adults aged 22–65 residing in the United States, United Kingdom, or Australia" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 127 (p. 7 ✓) |
| arm_description | "Pooled over ai-plan and ai-revision." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s gpt-4.1-mini" (p. 5 ✓) |
| ai_role | "other" [proposed: pooled] (p. 7 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 90 result row(s) (25 reference-arm rows, 90 marked main). Quotes found: 249/249.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Word count | full sample |  | reference | ✓ |  | 344 | 96 |  |  |  | Table 1, col ai-plan, row Word count |
| T1 | T1 | C | Word count | full sample |  | main | ✓ |  | 341 | 106 |  |  |  | Table 1, col ai-plan, row Word count |
| T1 | T2 | C | Word count | full sample |  | main | ✓ |  | 342 | 45 |  |  |  | Table 1, col ai-draft, row Word count |
| T1 | C2 | C | Word count | full sample |  | main | ✓ |  | 387 | 94 |  |  |  | Table 1, col ai-revision, row Word count |
| T1 | C |  | Keystrokes | full sample |  | reference | ✓ |  | 3281 | 1269 |  |  |  | Table 1, col ai-plan, row Keystrokes |
| T1 | T1 | C | Keystrokes | full sample |  | main | ✓ |  | 3284 | 1119 |  |  |  | Table 1, col ai-plan, row Keystrokes |
| T1 | T2 | C | Keystrokes | full sample |  | main | ✓ |  | 1144 | 600 |  |  |  | Table 1, col ai-draft, row Keystrokes |
| T1 | C2 | C | Keystrokes | full sample |  | main | ✓ |  | 3049 | 1229 |  |  |  | Table 1, col ai-revision, row Keystrokes |
| T1 | C |  | Time on task | full sample |  | reference | ✓ |  | 25.1 | 5.8 |  |  |  | Table 1, col ai-plan, row Time (mins) |
| T1 | T1 | C | Time on task | full sample |  | main | ✓ |  | 26.6 | 6.5 |  |  |  | Table 1, col ai-plan, row Time (mins) |
| T1 | T2 | C | Time on task | full sample |  | main | ✓ |  | 13.7 | 5.1 |  |  |  | Table 1, col ai-draft, row Time (mins) |
| T1 | C2 | C | Time on task | full sample |  | main | ✓ |  | 26.0 | 6.1 |  |  |  | Table 1, col ai-revision, row Time (mins) |
| T1 | C |  | Backspace % | full sample |  | reference | ✓ |  | 12.4 | 14.0 |  |  |  | Table 1, col ai-plan, row Backspace % |
| T1 | T1 | C | Backspace % | full sample |  | main | ✓ |  | 12.0 | 11.8 |  |  |  | Table 1, col ai-plan, row Backspace % |
| T1 | T2 | C | Backspace % | full sample |  | main | ✓ |  | 12.8 | 6.6 |  |  |  | Table 1, col ai-draft, row Backspace % |
| T1 | C2 | C | Backspace % | full sample |  | main | ✓ |  | 12.2 | 11.8 |  |  |  | Table 1, col ai-revision, row Backspace % |
| T1 | C |  | Paste events | full sample |  | reference | ✓ |  | 0.2 | 0.48 |  |  |  | Table 1, col ai-plan, row Paste events |
| T1 | T1 | C | Paste events | full sample |  | main | ✓ |  | 1.73 | 7.77 |  |  |  | Table 1, col ai-plan, row Paste events |
| T1 | T2 | C | Paste events | full sample |  | main | ✓ |  | 0.32 | 1.04 |  |  |  | Table 1, col ai-draft, row Paste events |
| T1 | C2 | C | Paste events | full sample |  | main | ✓ |  | 0.7 | 1.49 |  |  |  | Table 1, col ai-revision, row Paste events |
| T1 | C |  | Outline to Draft 5-gram retention | full sample |  | reference | ✓ |  | 47.6 | 18.2 |  |  |  | Table 2, panel Outline →Draft, col ai-plan, row 5-gram |
| T1 | T1 | C | Outline to Draft 5-gram retention | full sample |  | main | ✓ |  | 45.7 | 21.3 |  |  |  | Table 2, panel Outline →Draft, col ai-plan, row 5-gram |
| T1 | T2 | C | Outline to Draft 5-gram retention | full sample |  | main | ✓ |  | 48.2 | 8.5 |  |  |  | Table 2, panel Outline →Draft, col ai-draft, row 5-gram |
| T1 | C2 | C | Outline to Draft 5-gram retention | full sample |  | main | ✓ |  | 50.8 | 24.8 |  |  |  | Table 2, panel Outline →Draft, col ai-revision, row 5-gram |
| T1 | C |  | Outline to Draft 3-gram retention | full sample |  | reference | ✓ |  | 72.4 | 11.0 |  |  |  | Table 2, panel Outline →Draft, col ai-plan, row 3-gram |
| T1 | T1 | C | Outline to Draft 3-gram retention | full sample |  | main | ✓ |  | 70.9 | 12.8 |  |  |  | Table 2, panel Outline →Draft, col ai-plan, row 3-gram |
| T1 | T2 | C | Outline to Draft 3-gram retention | full sample |  | main | ✓ |  | 77.0 | 6.0 |  |  |  | Table 2, panel Outline →Draft, col ai-draft, row 3-gram |
| T1 | C2 | C | Outline to Draft 3-gram retention | full sample |  | main | ✓ |  | 73.8 | 14.8 |  |  |  | Table 2, panel Outline →Draft, col ai-revision, row 3-gram |
| T1 | C |  | Draft to Final 5-gram retention | full sample |  | reference | ✓ |  | 93.4 | 9.5 |  |  |  | Table 2, panel Draft →Final, col ai-plan, row 5-gram |
| T1 | T1 | C | Draft to Final 5-gram retention | full sample |  | main | ✓ |  | 95.3 | 5.9 |  |  |  | Table 2, panel Draft →Final, col ai-plan, row 5-gram |
| T1 | T2 | C | Draft to Final 5-gram retention | full sample |  | main | ✓ |  | 88.4 | 16.3 |  |  |  | Table 2, panel Draft →Final, col ai-draft, row 5-gram |
| T1 | C2 | C | Draft to Final 5-gram retention | full sample |  | main | ✓ |  | 93.4 | 7.6 |  |  |  | Table 2, panel Draft →Final, col ai-revision, row 5-gram |
| T1 | C |  | Draft to Final 3-gram retention | full sample |  | reference | ✓ |  | 96.2 | 6.0 |  |  |  | Table 2, panel Draft →Final, col ai-plan, row 3-gram |
| T1 | T1 | C | Draft to Final 3-gram retention | full sample |  | main | ✓ |  | 97.3 | 3.8 |  |  |  | Table 2, panel Draft →Final, col ai-plan, row 3-gram |
| T1 | T2 | C | Draft to Final 3-gram retention | full sample |  | main | ✓ |  | 93.4 | 8.9 |  |  |  | Table 2, panel Draft →Final, col ai-draft, row 3-gram |
| T1 | C2 | C | Draft to Final 3-gram retention | full sample |  | main | ✓ |  | 96.7 | 4.4 |  |  |  | Table 2, panel Draft →Final, col ai-revision, row 3-gram |
| T1 | C |  | Ownership | full sample |  | reference | ✓ |  | 6.74 |  |  |  |  | Table 6, panel (a) RQ1 — Ownership (Likert, 1–7), col Adjusted Mean, row ai–plan |
| T1 | T1 | C | Ownership | full sample |  | main | ✓ |  | 6.3 |  |  |  |  | Table 6, panel (a) RQ1 — Ownership (Likert, 1–7), col Adjusted Mean, row ai–plan |
| T1 | T2 | C | Ownership | full sample |  | main | ✓ |  | 4.29 |  |  |  |  | Table 6, panel (a) RQ1 — Ownership (Likert, 1–7), col Adjusted Mean, row ai–draft |
| T1 | C2 | C | Ownership | full sample |  | main | ✓ |  | 5.57 |  |  |  |  | Table 6, panel (a) RQ1 — Ownership (Likert, 1–7), col Adjusted Mean, row ai–revision |
| T1 | T3 | C | Ownership | full sample |  | main | ✓ |  |  |  | +1.36 |  | <. 001 | text |
| T1 | C3 |  | Ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C3 | Ownership | full sample |  | main | ✓ |  |  |  | -1.65 |  | <. 001 | text |
| T1 | C2 |  | Ownership | full sample |  | reference | ✓ |  | 5.57 |  |  |  |  | text |
| T1 | T1 | C2 | Ownership | full sample |  | main | ✓ |  |  |  | +0.73 |  | 0.0016 | text |
| T1 | C |  | Attribution to AI for ideas | full sample |  | reference | ✓ |  | 2.4 |  |  |  |  | Table 6, panel (b) RQ2 — Attribution to AI (%), col Ideas to AI Adj. Mean, row ai–plan |
| T1 | T1 | C | Attribution to AI for ideas | full sample |  | main | ✓ |  | 11.4 |  |  |  |  | Table 6, panel (b) RQ2 — Attribution to AI (%), col Ideas to AI Adj. Mean, row ai–plan |
| T1 | T2 | C | Attribution to AI for ideas | full sample |  | main | ✓ |  | 26.9 |  |  |  |  | Table 6, panel (b) RQ2 — Attribution to AI (%), col Ideas to AI Adj. Mean, row ai–draft |
| T1 | C2 | C | Attribution to AI for ideas | full sample |  | main | ✓ |  | 16.1 |  |  |  |  | Table 6, panel (b) RQ2 — Attribution to AI (%), col Ideas to AI Adj. Mean, row ai–revision |
| T1 | T3 | C | Attribution to AI for ideas | full sample |  | main | ✓ |  |  |  | +15.8% |  | <. 001 | text |
| T1 | C3 |  | Attribution to AI for ideas | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C3 | Attribution to AI for ideas | full sample |  | main | ✓ |  |  |  | +13.2% |  | <. 001 | text |
| T1 | C |  | Attribution to AI for text | full sample |  | reference | ✓ |  | 4.0 |  |  |  |  | Table 6, panel (b) RQ2 — Attribution to AI (%), col Text to AI Adj. Mean, row ai–plan |
| T1 | T1 | C | Attribution to AI for text | full sample |  | main | ✓ |  | 9.6 |  |  |  |  | Table 6, panel (b) RQ2 — Attribution to AI (%), col Text to AI Adj. Mean, row ai–plan |
| T1 | T2 | C | Attribution to AI for text | full sample |  | main | ✓ |  | 56.9 |  |  |  |  | Table 6, panel (b) RQ2 — Attribution to AI (%), col Text to AI Adj. Mean, row ai–draft |
| T1 | C2 | C | Attribution to AI for text | full sample |  | main | ✓ |  | 24.3 |  |  |  |  | Table 6, panel (b) RQ2 — Attribution to AI (%), col Text to AI Adj. Mean, row ai–revision |
| T1 | T3 | C | Attribution to AI for text | full sample |  | main | ✓ |  |  |  | +26.2% |  | <. 001 | text |
| T1 | C3 |  | Attribution to AI for text | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C3 | Attribution to AI for text | full sample |  | main | ✓ |  |  |  | +39.9% |  | <. 001 | text |
| T1 | C2 |  | Attribution to AI for text | full sample |  | reference | ✓ |  | 24.3 |  |  |  |  | text |
| T1 | T1 | C2 | Attribution to AI for text | full sample |  | main | ✓ |  |  |  | -14.7% |  | 0.001 | text |
| T1 | C |  | Essay Quality | full sample |  | reference | ✓ |  | 5.69 |  |  |  |  | Table 6, panel (c) RQ3 — Essay Quality (rubric, 0–9), col Adjusted Mean, row ai–plan |
| T1 | T1 | C | Essay Quality | full sample |  | main | ✓ |  | 5.85 |  |  |  |  | Table 6, panel (c) RQ3 — Essay Quality (rubric, 0–9), col Adjusted Mean, row ai–plan |
| T1 | T2 | C | Essay Quality | full sample |  | main | ✓ |  | 7.27 |  |  |  |  | Table 6, panel (c) RQ3 — Essay Quality (rubric, 0–9), col Adjusted Mean, row ai–draft |
| T1 | C2 | C | Essay Quality | full sample |  | main | ✓ |  | 5.79 |  |  |  |  | Table 6, panel (c) RQ3 — Essay Quality (rubric, 0–9), col Adjusted Mean, row ai–revision |
| T1 | T3 | C | Essay Quality | full sample |  | main | ✓ |  |  |  | +0.62 |  | <. 001 | text |
| T1 | C3 |  | Essay Quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C3 | Essay Quality | full sample |  | main | ✓ |  |  |  | +1.45 |  | <. 001 | text |
| T1 | C |  | Ownership | active tool users |  | reference | ✓ | 60 | 6.73 |  |  |  |  | Table 8, panel RQ1: Ownership (1–7 scale), col ai-plan (n=43), row Adjusted Mean |
| T1 | T1 | C | Ownership | active tool users |  | main | ✓ | 43 | 6.16 |  |  |  |  | Table 8, panel RQ1: Ownership (1–7 scale), col ai-plan (n=43), row Adjusted Mean |
| T1 | T2 | C | Ownership | active tool users |  | main | ✓ | 66 | 4.28 |  |  |  |  | Table 8, panel RQ1: Ownership (1–7 scale), col ai-draft (n=66), row Adjusted Mean |
| T1 | C2 | C | Ownership | active tool users |  | main | ✓ | 51 | 5.4 |  |  |  |  | Table 8, panel RQ1: Ownership (1–7 scale), col ai-revision (n=51), row Adjusted Mean |
| T1 | C2 |  | Ownership | active tool users |  | reference | ✓ |  | 5.4 |  |  |  |  | text |
| T1 | T1 | C2 | Ownership | active tool users |  | main | ✓ |  |  |  | +0.76 |  | 0.003 | text |
| T1 | C |  | Attribution to AI for ideas | active tool users |  | reference | ✓ | 60 | 2.4 |  |  |  |  | Table 8, panel RQ2: Ideas attributed to AI (%), col ai-plan (n=43), row Adjusted Mean |
| T1 | T1 | C | Attribution to AI for ideas | active tool users |  | main | ✓ | 43 | 16.2 |  |  |  |  | Table 8, panel RQ2: Ideas attributed to AI (%), col ai-plan (n=43), row Adjusted Mean |
| T1 | T2 | C | Attribution to AI for ideas | active tool users |  | main | ✓ | 66 | 26.9 |  |  |  |  | Table 8, panel RQ2: Ideas attributed to AI (%), col ai-draft (n=66), row Adjusted Mean |
| T1 | C2 | C | Attribution to AI for ideas | active tool users |  | main | ✓ | 51 | 17.1 |  |  |  |  | Table 8, panel RQ2: Ideas attributed to AI (%), col ai-revision (n=51), row Adjusted Mean |
| T1 | C |  | Attribution to AI for text | active tool users |  | reference | ✓ | 60 | 4.0 |  |  |  |  | Table 8, panel RQ2: Text attributed to AI (%), col ai-plan (n=43), row Adjusted Mean |
| T1 | T1 | C | Attribution to AI for text | active tool users |  | main | ✓ | 43 | 12.3 |  |  |  |  | Table 8, panel RQ2: Text attributed to AI (%), col ai-plan (n=43), row Adjusted Mean |
| T1 | T2 | C | Attribution to AI for text | active tool users |  | main | ✓ | 66 | 57.0 |  |  |  |  | Table 8, panel RQ2: Text attributed to AI (%), col ai-draft (n=66), row Adjusted Mean |
| T1 | C2 | C | Attribution to AI for text | active tool users |  | main | ✓ | 51 | 23.7 |  |  |  |  | Table 8, panel RQ2: Text attributed to AI (%), col ai-revision (n=51), row Adjusted Mean |
| T1 | C |  | Essay Quality | active tool users |  | reference | ✓ | 60 | 5.67 |  |  |  |  | Table 8, panel RQ3: Essay Quality (0–9 scale), col ai-plan (n=43), row Adjusted Mean |
| T1 | T1 | C | Essay Quality | active tool users |  | main | ✓ | 43 | 5.93 |  |  |  |  | Table 8, panel RQ3: Essay Quality (0–9 scale), col ai-plan (n=43), row Adjusted Mean |
| T1 | T2 | C | Essay Quality | active tool users |  | main | ✓ | 66 | 7.25 |  |  |  |  | Table 8, panel RQ3: Essay Quality (0–9 scale), col ai-draft (n=66), row Adjusted Mean |
| T1 | C2 | C | Essay Quality | active tool users |  | main | ✓ | 51 | 5.88 |  |  |  |  | Table 8, panel RQ3: Essay Quality (0–9 scale), col ai-revision (n=51), row Adjusted Mean |
| T1 | C |  | Self-reported effort | full sample |  | reference | ✓ |  | 6.53 | 0.79 |  |  |  | text |
| T1 | T1 | C | Self-reported effort | full sample |  | main | ✓ |  | 6.35 | 0.89 |  |  |  | text |
| T1 | T2 | C | Self-reported effort | full sample |  | main | ✓ |  | 4.58 | 1.69 |  |  |  | text |
| T1 | C2 | C | Self-reported effort | full sample |  | main | ✓ |  | 6.3 | 0.84 |  |  |  | text |

### Checks: 14 failing, 189 warnings

- **fail** `tasks[0].arms[4].n_arm` number_not_in_quote: n_arm = 193 does not appear in its quote
- **fail** `tasks[0].arms[5].n_arm` number_not_in_quote: n_arm = 127 does not appear in its quote
- **fail** `tasks[0].results[44].effect:p_value` number_not_in_quote: p_value = 0.0016 does not appear in its quote
- **fail** `tasks[0].results[73].effect:p_value` number_not_in_quote: p_value = 0.003 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 573 exceeds sample_size 253
- **fail** `estimates[E16_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 1, column 2): E16_main, E22_main
- **fail** `estimates[E17_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 1, column 3): E17_main, E23_main
- **fail** `estimates[E18_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 1, column 4): E18_main, E24_main
- **fail** `estimates[E19_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 2, column 2): E19_main, E25_main
- **fail** `estimates[E20_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 2, column 3): E20_main, E26_main
- **fail** `estimates[E21_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 2, column 4): E21_main, E27_main
- **fail** `estimates[E52_main]` duplicate_source_cell: 4 estimates cite the same cell (Table 8, row 1, column 2): E52_main, E58_main, E64_main, E70_main
- **fail** `estimates[E53_main]` duplicate_source_cell: 4 estimates cite the same cell (Table 8, row 1, column 3): E53_main, E59_main, E65_main, E71_main
- **fail** `estimates[E54_main]` duplicate_source_cell: 4 estimates cite the same cell (Table 8, row 1, column 4): E54_main, E60_main, E66_main, E72_main
- **warn** `tasks[0].results[68].stats:n` number_on_page_not_in_quote: n = 60 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].stats:n` number_on_page_not_in_quote: n = 43 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].stats:n` number_on_page_not_in_quote: n = 66 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].stats:n` number_on_page_not_in_quote: n = 51 is on the cited page but not in the quote
- **warn** `tasks[0].results[74].stats:n` number_on_page_not_in_quote: n = 60 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].stats:n` number_on_page_not_in_quote: n = 43 is on the cited page but not in the quote
- **warn** `tasks[0].results[76].stats:n` number_on_page_not_in_quote: n = 66 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].stats:n` number_on_page_not_in_quote: n = 51 is on the cited page but not in the quote
- **warn** `tasks[0].results[78].stats:n` number_on_page_not_in_quote: n = 60 is on the cited page but not in the quote
- **warn** `tasks[0].results[79].stats:n` number_on_page_not_in_quote: n = 43 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].stats:n` number_on_page_not_in_quote: n = 66 is on the cited page but not in the quote
- **warn** `tasks[0].results[81].stats:n` number_on_page_not_in_quote: n = 51 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].stats:n` number_on_page_not_in_quote: n = 60 is on the cited page but not in the quote
- **warn** `tasks[0].results[83].stats:n` number_on_page_not_in_quote: n = 43 is on the cited page but not in the quote
- **warn** `tasks[0].results[84].stats:n` number_on_page_not_in_quote: n = 66 is on the cited page but not in the quote
- **warn** `tasks[0].results[85].stats:n` number_on_page_not_in_quote: n = 51 is on the cited page but not in the quote
- **warn** `estimates[E22_main]` number_not_in_source_row: mean_ref = 93.4 is not in the cited row “5-gram” nor its SE row
- **warn** `estimates[E22_main]` number_not_in_source_row: mean_treat = 95.3 is not in the cited row “5-gram” nor its SE row
- **warn** `estimates[E22_main]` number_not_in_source_row: sd_ref = 9.5 is not in the cited row “5-gram” nor its SE row
- **warn** `estimates[E22_main]` number_not_in_source_row: sd_treat = 5.9 is not in the cited row “5-gram” nor its SE row
- **warn** `estimates[E23_main]` number_not_in_source_row: mean_ref = 93.4 is not in the cited row “5-gram” nor its SE row
- **warn** `estimates[E23_main]` number_not_in_source_row: mean_treat = 88.4 is not in the cited row “5-gram” nor its SE row
- **warn** `estimates[E23_main]` number_not_in_source_row: sd_ref = 9.5 is not in the cited row “5-gram” nor its SE row
- **warn** `estimates[E23_main]` number_not_in_source_row: sd_treat = 16.3 is not in the cited row “5-gram” nor its SE row
- **warn** `estimates[E24_main]` number_not_in_source_row: mean_ref = 93.4 is not in the cited row “5-gram” nor its SE row
- **warn** `estimates[E24_main]` number_not_in_source_row: mean_treat = 93.4 is not in the cited row “5-gram” nor its SE row
- **warn** `estimates[E24_main]` number_not_in_source_row: sd_ref = 9.5 is not in the cited row “5-gram” nor its SE row
- **warn** `estimates[E24_main]` number_not_in_source_row: sd_treat = 7.6 is not in the cited row “5-gram” nor its SE row
- **warn** `estimates[E25_main]` number_not_in_source_row: mean_ref = 96.2 is not in the cited row “3-gram” nor its SE row
- **warn** `estimates[E25_main]` number_not_in_source_row: mean_treat = 97.3 is not in the cited row “3-gram” nor its SE row
- **warn** `estimates[E25_main]` number_not_in_source_row: sd_treat = 3.8 is not in the cited row “3-gram” nor its SE row
- **warn** `estimates[E26_main]` number_not_in_source_row: mean_ref = 96.2 is not in the cited row “3-gram” nor its SE row
- **warn** `estimates[E26_main]` number_not_in_source_row: mean_treat = 93.4 is not in the cited row “3-gram” nor its SE row
- **warn** `estimates[E26_main]` number_not_in_source_row: sd_treat = 8.9 is not in the cited row “3-gram” nor its SE row
- **warn** `estimates[E27_main]` number_not_in_source_row: mean_ref = 96.2 is not in the cited row “3-gram” nor its SE row
- **warn** `estimates[E27_main]` number_not_in_source_row: mean_treat = 96.7 is not in the cited row “3-gram” nor its SE row
- **warn** `estimates[E27_main]` number_not_in_source_row: sd_treat = 4.4 is not in the cited row “3-gram” nor its SE row
- **warn** `estimates[E28_main]` number_not_in_source_row: mean_ref = 6.74 is not in the cited row “ai–plan” nor its SE row
- **warn** `estimates[E29_main]` number_not_in_source_row: mean_ref = 6.74 is not in the cited row “ai–draft” nor its SE row
- **warn** `estimates[E30_main]` number_not_in_source_row: mean_ref = 6.74 is not in the cited row “ai–revision” nor its SE row
- **warn** `estimates[E34_main]` number_not_in_source_row: mean_ref = 2.4 is not in the cited row “ai–plan” nor its SE row
- **warn** `estimates[E35_main]` number_not_in_source_row: mean_ref = 2.4 is not in the cited row “ai–draft” nor its SE row
- **warn** `estimates[E36_main]` number_not_in_source_row: mean_ref = 2.4 is not in the cited row “ai–revision” nor its SE row
- **warn** `estimates[E40_main]` number_not_in_source_row: mean_ref = 4.0 is not in the cited row “ai–plan” nor its SE row
- **warn** `estimates[E41_main]` number_not_in_source_row: mean_ref = 4.0 is not in the cited row “ai–draft” nor its SE row
- **warn** `estimates[E42_main]` number_not_in_source_row: mean_ref = 4.0 is not in the cited row “ai–revision” nor its SE row
- **warn** `estimates[E46_main]` number_not_in_source_row: mean_ref = 5.69 is not in the cited row “ai–plan” nor its SE row
- **warn** `estimates[E47_main]` number_not_in_source_row: mean_ref = 5.69 is not in the cited row “ai–draft” nor its SE row
- **warn** `estimates[E48_main]` number_not_in_source_row: mean_ref = 5.69 is not in the cited row “ai–revision” nor its SE row
- **warn** `estimates[E58_main]` number_not_in_source_row: mean_ref = 2.4 is not in the cited row “Adjusted Mean” nor its SE row
- **warn** `estimates[E58_main]` number_not_in_source_row: mean_treat = 16.2 is not in the cited row “Adjusted Mean” nor its SE row
- **warn** `estimates[E59_main]` number_not_in_source_row: mean_ref = 2.4 is not in the cited row “Adjusted Mean” nor its SE row
- **warn** `estimates[E59_main]` number_not_in_source_row: mean_treat = 26.9 is not in the cited row “Adjusted Mean” nor its SE row
- **warn** `estimates[E60_main]` number_not_in_source_row: mean_ref = 2.4 is not in the cited row “Adjusted Mean” nor its SE row
- **warn** `estimates[E60_main]` number_not_in_source_row: mean_treat = 17.1 is not in the cited row “Adjusted Mean” nor its SE row
- **warn** `estimates[E64_main]` number_not_in_source_row: mean_ref = 4.0 is not in the cited row “Adjusted Mean” nor its SE row
- **warn** `estimates[E64_main]` number_not_in_source_row: mean_treat = 12.3 is not in the cited row “Adjusted Mean” nor its SE row
- **warn** `estimates[E65_main]` number_not_in_source_row: mean_ref = 4.0 is not in the cited row “Adjusted Mean” nor its SE row
- **warn** `estimates[E65_main]` number_not_in_source_row: mean_treat = 57.0 is not in the cited row “Adjusted Mean” nor its SE row
- **warn** `estimates[E66_main]` number_not_in_source_row: mean_ref = 4.0 is not in the cited row “Adjusted Mean” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 6 of 6; outcomes 16 of 16
- estimands: 86 in both runs, 0 only here, 0 only in r2
- estimates: 65 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 47/48
- design cells over 0 runs and the primary: 64 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].arms[1].ai_role`: 'other' by 2 of 3 readings; also ai_prepares_inputs (1)
