# Split extraction, a trial — Identifying a Level-up Pathway for AI-assisted Counterspeech through Elaboration (2d56c30f82ea)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 163,492 input and 125,280 output tokens, about $1.83. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Counterspeech writing task | Participants composed counterspeech messages in response to two vaccine-skeptical posts: one grounded in statistical evidence and one grounded in narrative evidence. | 519 adults recruited from Prolific | p. 5 ✓ “Each participant was asked to compose counterspeech messages in response to two vaccine-skeptical posts: one grounded in statistical evidence and one grounded in narrative evidence.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-only (control) | Participants completed the task independently, without AI assistance. | Adults recruited from Prolific | 135 | p. 21 ✓ “135 in the human-only condition.” | p. 20 ✓ “Participants in the control condition completed the task independently, without AI assistance.” |
| C2 | T1 | yes | no_ai_prior | Rewrite draft (AI rewriting) | Initial draft composed independently by participants before receiving AI assistance. | Adults in the AI rewriting condition | 141 | p. 21 ✓ “5 in the AI rewriting condition. We therefore excluded these participants... 146 in the AI rewriting condition.” | p. 12 ✓ “initial drafts from the AI rewriting condition” |
| C3 | T1 | yes | other | Guided AI co-writing (no elaboration-oriented functions) | Chat sessions in the guided AI co-writing condition that did not use the elaboration-oriented functions. | Participants in the guided AI co-writing condition | 30 | p. 15 ✓ “We then compared the four message elaborateness features between chat sessions that used elaboration-oriented functions (n=190) and those that did not (n=30)” | p. 15 ✓ “those that did not (n=30)” |
| T1 | T1 |  |  | Guided AI co-writing | Participants had access to four predefined AI functions during drafting which provided structured writing assistance. | Adults recruited from Prolific | 119 | p. 21 ✓ “15 in the guided AI co-writing condition... 134 in the guided AI co-writing condition.” | p. 20 ✓ “In the guided AI co-writing condition, participants had access to four predefined AI functions during drafting” |
| T2 | T1 |  |  | Guided AI co-writing (used elaboration-oriented functions) | Chat sessions in the guided AI co-writing condition that used elaboration-oriented functions. | Participants in the guided AI co-writing condition | 190 | p. 15 ✓ “We then compared the four message elaborateness features between chat sessions that used elaboration-oriented functions (n=190) and those that did not (n=30)” | p. 15 ✓ “chat sessions that used elaboration-oriented functions (n=190)” |
| T3 | T1 |  |  | Unguided AI co-writing | Participants interacted with the assistant through open-ended prompts to receive assistance during drafting. | Adults recruited from Prolific | 123 | p. 21 ✓ “12 in the unguided AI co-writing condition... 135 in the unguided AI co-writing condition.” | p. 20 ✓ “In the unguided AI co-writing condition, participants interacted with the assistant through open-ended prompts” |
| T4 | T1 |  |  | AI rewriting | Assistance became available only after participants had composed an initial draft on their own, allowing them to refine and polish it. | Adults recruited from Prolific | 141 | p. 21 ✓ “5 in the AI rewriting condition. We therefore excluded these participants... 146 in the AI rewriting condition.” | p. 20 ✓ “In the AI rewriting condition, assistance became available only after participants had composed an initial draft on their own” |
| T5 | T1 |  |  | AI co-writing (pooled) | Pooled condition combining guided and unguided AI co-writing. | Adults recruited from Prolific |  |  | p. 35 ✓ “we collapsed the two co-writing conditions (guided AI co-writing and unguided AI co-writing) into a single AI co-writing condition” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Perceived message effectiveness | 7-point scale | up | subjective |  | secondary_outcome | worker | Eight 7-point semantic differential items used to measure perceived effectiveness in persuasive messages. | p. 22 ✓ “The perceived effectiveness of counterspeech messages was measured using eight 7-point semantic differential items used to measure perceived effectiveness in persuasive messages” |
| O2 | Perceived authentic tone | 7-point scale | up | subjective |  | secondary_outcome | worker | A single item capturing the extent to which the message conveyed their authentic tone. | p. 22 ✓ “the other the extent to which it conveyed their authentic tone” |
| O3 | Perceived authentic thoughts | 7-point scale | up | subjective |  | secondary_outcome | worker | A single item capturing the extent to which the message reflected their authentic thoughts. | p. 22 ✓ “one capturing the extent to which the message reflected their authentic thoughts” |
| O4 | Counterspeech posting intention | 7-point scale | up | subjective |  | secondary_outcome | worker | A single item was used to assess participants’ willingness to post their counterspeech messages in a public venue. | p. 22 ✓ “A single item was used to assess participants’ willingness to post their counterspeech messages in a public venue on a 7-point scale” |
| O5 | Text complexity | Flesch-Kincaid grade-level score | up | performance | other | other | output | Measured with the Flesch-Kincaid grade-level score. | p. 22 ✓ “Text complexity was measured with the Flesch-Kincaid grade-level score, with higher values indicating greater complexity.” |
| O6 | Message length | word count | up | performance | other | productivity_quality | output | Message length (word count) was measured with LIWC-22. | p. 22 ✓ “Message length (word count) and analytical thinking were measured with LIWC-22” |
| O7 | Analytical thinking | score from 0 to 100 | up | performance | rating | productivity_quality | output | Measured with LIWC-22; the analytical thinking score ranges from 0 to 100. | p. 22 ✓ “the analytical thinking score ranges from 0 to 100, with higher values indicating more formal, logical, and hierarchical reasoning.” |
| O8 | Information density | number of factual claims | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | Operationalized as the number of factual claims contained in each message. | p. 22 ✓ “Information density was operationalized as the number of factual claims contained in each message” |
| O9 | Cognitive writing burden | 7-point scale | down | subjective |  | secondary_outcome | worker | Two items assessing mental activity and hard work required, rated on a 7-point scale. | p. 50 ✓ “How much mental activity was required to write the response? How hard did you have to work to accomplish your level of performance in writing the response?” |
| O10 | Emotional writing burden | 7-point scale | down | subjective |  | secondary_outcome | worker | One item assessing feelings of insecurity, discouragement, irritation, stress, and annoyance. | p. 50 ✓ “How insecure, discouraged, irritated, stressed, and annoyed versus secure, gratified, content, relaxed, and complacent did you feel in writing the response?” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived message effectiveness. | p. 7 ✓ “Values in the upper rows are means with standard deviations in parentheses... Δ represents the difference between each AI-assisted condition and the human-only control” |
| E2 | T1 | T3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived message effectiveness. | p. 7 ✓ “Values in the upper rows are means with standard deviations in parentheses... Δ represents the difference between each AI-assisted condition and the human-only control” |
| E3 | T1 | T4 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived message effectiveness. | p. 7 ✓ “Values in the upper rows are means with standard deviations in parentheses... Δ represents the difference between each AI-assisted condition and the human-only control” |
| E4 | T1 | T1 vs T3 | O1 | full sample |  | ai_vs_ai |  | Table 1 | In Counterspeech writing task, Guided AI co-writing versus Unguided AI co-writing on Perceived message effectiveness. | p. 7 ✓ “Within each column, means that do not share a subscript differ significantly at P < .05 based on Tukey-adjusted pairwise comparisons.” |
| E5 | T1 | T1 vs T4 | O1 | full sample |  | ai_vs_ai |  | Table 1 | In Counterspeech writing task, Guided AI co-writing versus AI rewriting on Perceived message effectiveness. | p. 7 ✓ “Within each column, means that do not share a subscript differ significantly at P < .05 based on Tukey-adjusted pairwise comparisons.” |
| E6 | T1 | T3 vs T4 | O1 | full sample |  | ai_vs_ai |  | Table 1 | In Counterspeech writing task, Unguided AI co-writing versus AI rewriting on Perceived message effectiveness. | p. 7 ✓ “Within each column, means that do not share a subscript differ significantly at P < .05 based on Tukey-adjusted pairwise comparisons.” |
| E7 | T1 | T1 vs C | O1 | statistical post |  | ai_vs_no_ai |  | Figure S1 | In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived message effectiveness, for statistical post. | p. 30 ✓ “Fig.S1 \| Perceived message effectiveness and authenticity across four AI-assisted writing conditions by evidence type (statistical vs. narrative post)” |
| E8 | T1 | T3 vs C | O1 | statistical post |  | ai_vs_no_ai |  | Figure S1 | In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived message effectiveness, for statistical post. | p. 30 ✓ “Fig.S1 \| Perceived message effectiveness and authenticity across four AI-assisted writing conditions by evidence type (statistical vs. narrative post)” |
| E9 | T1 | T4 vs C | O1 | statistical post |  | ai_vs_no_ai |  | Figure S1 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived message effectiveness, for statistical post. | p. 30 ✓ “Fig.S1 \| Perceived message effectiveness and authenticity across four AI-assisted writing conditions by evidence type (statistical vs. narrative post)” |
| E10 | T1 | T1 vs C | O1 | narrative post |  | ai_vs_no_ai |  | Figure S1 | In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived message effectiveness, for narrative post. | p. 30 ✓ “Fig.S1 \| Perceived message effectiveness and authenticity across four AI-assisted writing conditions by evidence type (statistical vs. narrative post)” |
| E11 | T1 | T3 vs C | O1 | narrative post |  | ai_vs_no_ai |  | Figure S1 | In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived message effectiveness, for narrative post. | p. 30 ✓ “Fig.S1 \| Perceived message effectiveness and authenticity across four AI-assisted writing conditions by evidence type (statistical vs. narrative post)” |
| E12 | T1 | T4 vs C | O1 | narrative post |  | ai_vs_no_ai |  | Figure S1 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived message effectiveness, for narrative post. | p. 30 ✓ “Fig.S1 \| Perceived message effectiveness and authenticity across four AI-assisted writing conditions by evidence type (statistical vs. narrative post)” |
| E13 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived authentic tone. | p. 7 ✓ “Values in the upper rows are means with standard deviations in parentheses... Δ represents the difference between each AI-assisted condition and the human-only control” |
| E14 | T1 | T3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived authentic tone. | p. 7 ✓ “Values in the upper rows are means with standard deviations in parentheses... Δ represents the difference between each AI-assisted condition and the human-only control” |
| E15 | T1 | T4 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived authentic tone. | p. 7 ✓ “Values in the upper rows are means with standard deviations in parentheses... Δ represents the difference between each AI-assisted condition and the human-only control” |
| E16 | T1 | T1 vs T3 | O2 | full sample |  | ai_vs_ai |  | Table 1 | In Counterspeech writing task, Guided AI co-writing versus Unguided AI co-writing on Perceived authentic tone. | p. 7 ✓ “Within each column, means that do not share a subscript differ significantly at P < .05 based on Tukey-adjusted pairwise comparisons.” |
| E17 | T1 | T1 vs T4 | O2 | full sample |  | ai_vs_ai |  | Table 1 | In Counterspeech writing task, Guided AI co-writing versus AI rewriting on Perceived authentic tone. | p. 7 ✓ “Within each column, means that do not share a subscript differ significantly at P < .05 based on Tukey-adjusted pairwise comparisons.” |
| E18 | T1 | T3 vs T4 | O2 | full sample |  | ai_vs_ai |  | Table 1 | In Counterspeech writing task, Unguided AI co-writing versus AI rewriting on Perceived authentic tone. | p. 7 ✓ “Within each column, means that do not share a subscript differ significantly at P < .05 based on Tukey-adjusted pairwise comparisons.” |
| E19 | T1 | T1 vs C | O2 | statistical post |  | ai_vs_no_ai |  | Table S1, Figure S1 | In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived authentic tone, for statistical post. | p. 29 ✓ “Simple-effects contrasts of perceived authenticity in AI-assisted conditions against the human-only control, by evidence type” |
| E20 | T1 | T3 vs C | O2 | statistical post |  | ai_vs_no_ai |  | Table S1, Figure S1 | In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived authentic tone, for statistical post. | p. 29 ✓ “Simple-effects contrasts of perceived authenticity in AI-assisted conditions against the human-only control, by evidence type” |
| E21 | T1 | T4 vs C | O2 | statistical post |  | ai_vs_no_ai |  | Table S1, Figure S1 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived authentic tone, for statistical post. | p. 29 ✓ “Simple-effects contrasts of perceived authenticity in AI-assisted conditions against the human-only control, by evidence type” |
| E22 | T1 | T1 vs C | O2 | narrative post |  | ai_vs_no_ai |  | Table S1, Figure S1 | In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived authentic tone, for narrative post. | p. 29 ✓ “Simple-effects contrasts of perceived authenticity in AI-assisted conditions against the human-only control, by evidence type” |
| E23 | T1 | T3 vs C | O2 | narrative post |  | ai_vs_no_ai |  | Table S1, Figure S1 | In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived authentic tone, for narrative post. | p. 29 ✓ “Simple-effects contrasts of perceived authenticity in AI-assisted conditions against the human-only control, by evidence type” |
| E24 | T1 | T4 vs C | O2 | narrative post |  | ai_vs_no_ai |  | Table S1, Figure S1 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived authentic tone, for narrative post. | p. 29 ✓ “Simple-effects contrasts of perceived authenticity in AI-assisted conditions against the human-only control, by evidence type” |
| E25 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived authentic thoughts. | p. 7 ✓ “Values in the upper rows are means with standard deviations in parentheses... Δ represents the difference between each AI-assisted condition and the human-only control” |
| E26 | T1 | T3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived authentic thoughts. | p. 7 ✓ “Values in the upper rows are means with standard deviations in parentheses... Δ represents the difference between each AI-assisted condition and the human-only control” |
| E27 | T1 | T4 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived authentic thoughts. | p. 7 ✓ “Values in the upper rows are means with standard deviations in parentheses... Δ represents the difference between each AI-assisted condition and the human-only control” |
| E28 | T1 | T1 vs T3 | O3 | full sample |  | ai_vs_ai |  | Table 1 | In Counterspeech writing task, Guided AI co-writing versus Unguided AI co-writing on Perceived authentic thoughts. | p. 7 ✓ “Within each column, means that do not share a subscript differ significantly at P < .05 based on Tukey-adjusted pairwise comparisons.” |
| E29 | T1 | T1 vs T4 | O3 | full sample |  | ai_vs_ai |  | Table 1 | In Counterspeech writing task, Guided AI co-writing versus AI rewriting on Perceived authentic thoughts. | p. 7 ✓ “Within each column, means that do not share a subscript differ significantly at P < .05 based on Tukey-adjusted pairwise comparisons.” |
| E30 | T1 | T3 vs T4 | O3 | full sample |  | ai_vs_ai |  | Table 1 | In Counterspeech writing task, Unguided AI co-writing versus AI rewriting on Perceived authentic thoughts. | p. 7 ✓ “Within each column, means that do not share a subscript differ significantly at P < .05 based on Tukey-adjusted pairwise comparisons.” |
| E31 | T1 | T1 vs C | O3 | statistical post |  | ai_vs_no_ai |  | Table S1, Figure S1 | In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived authentic thoughts, for statistical post. | p. 29 ✓ “Simple-effects contrasts of perceived authenticity in AI-assisted conditions against the human-only control, by evidence type” |
| E32 | T1 | T3 vs C | O3 | statistical post |  | ai_vs_no_ai |  | Table S1, Figure S1 | In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived authentic thoughts, for statistical post. | p. 29 ✓ “Simple-effects contrasts of perceived authenticity in AI-assisted conditions against the human-only control, by evidence type” |
| E33 | T1 | T4 vs C | O3 | statistical post |  | ai_vs_no_ai |  | Table S1, Figure S1 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived authentic thoughts, for statistical post. | p. 29 ✓ “Simple-effects contrasts of perceived authenticity in AI-assisted conditions against the human-only control, by evidence type” |
| E34 | T1 | T1 vs C | O3 | narrative post |  | ai_vs_no_ai |  | Table S1, Figure S1 | In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived authentic thoughts, for narrative post. | p. 29 ✓ “Simple-effects contrasts of perceived authenticity in AI-assisted conditions against the human-only control, by evidence type” |
| E35 | T1 | T3 vs C | O3 | narrative post |  | ai_vs_no_ai |  | Table S1, Figure S1 | In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived authentic thoughts, for narrative post. | p. 29 ✓ “Simple-effects contrasts of perceived authenticity in AI-assisted conditions against the human-only control, by evidence type” |
| E36 | T1 | T4 vs C | O3 | narrative post |  | ai_vs_no_ai |  | Table S1, Figure S1 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived authentic thoughts, for narrative post. | p. 29 ✓ “Simple-effects contrasts of perceived authenticity in AI-assisted conditions against the human-only control, by evidence type” |
| E37 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Counterspeech posting intention. | p. 8 ✓ “Neither the main effect of the AI-assisted writing condition, F(3, 511.83)= 0.86, p =0.462, nor the condition X evidence type interaction... reached significance.” |
| E38 | T1 | T3 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Counterspeech posting intention. | p. 8 ✓ “Neither the main effect of the AI-assisted writing condition, F(3, 511.83)= 0.86, p =0.462, nor the condition X evidence type interaction... reached significance.” |
| E39 | T1 | T4 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In Counterspeech writing task, AI rewriting versus Human-only (control) on Counterspeech posting intention. | p. 8 ✓ “Neither the main effect of the AI-assisted writing condition, F(3, 511.83)= 0.86, p =0.462, nor the condition X evidence type interaction... reached significance.” |
| E40 | T1 | T4 vs C2 | O5 | full sample |  | pre_vs_post |  | Table S2, Figure 4 | In Counterspeech writing task, AI rewriting versus Rewrite draft (AI rewriting) on Text complexity. | p. 31 ✓ “Δ (Rewrite submission - Rewrite draft)” |
| E41 | T1 | T4 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table S2, Figure 4 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Text complexity. | p. 31 ✓ “Δ (Rewrite submission - Human written)” |
| E42 | T1 | C2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table S2, Figure 4 | In Counterspeech writing task, Rewrite draft (AI rewriting) versus Human-only (control) on Text complexity. | p. 31 ✓ “Δ (Rewrite draft - Human written)” |
| E43 | T1 | T2 vs C3 | O5 | full sample |  | association |  | Figure 5 | In Counterspeech writing task, Guided AI co-writing (used elaboration-oriented functions) versus Guided AI co-writing (no elaboration-oriented functions) on Text complexity. | p. 16 ✓ “Mean differences in four message elaborateness features between messages using versus not using elaboration-oriented AI functions” |
| E44 | T1 | T4 vs C2 | O6 | full sample |  | pre_vs_post |  | Table S2, Figure 4 | In Counterspeech writing task, AI rewriting versus Rewrite draft (AI rewriting) on Message length. | p. 31 ✓ “Δ (Rewrite submission - Rewrite draft)” |
| E45 | T1 | T4 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table S2, Figure 4 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Message length. | p. 31 ✓ “Δ (Rewrite submission - Human written)” |
| E46 | T1 | C2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table S2, Figure 4 | In Counterspeech writing task, Rewrite draft (AI rewriting) versus Human-only (control) on Message length. | p. 31 ✓ “Δ (Rewrite draft - Human written)” |
| E47 | T1 | T2 vs C3 | O6 | full sample |  | association |  | Figure 5 | In Counterspeech writing task, Guided AI co-writing (used elaboration-oriented functions) versus Guided AI co-writing (no elaboration-oriented functions) on Message length. | p. 16 ✓ “Mean differences in four message elaborateness features between messages using versus not using elaboration-oriented AI functions” |
| E48 | T1 | T4 vs C2 | O7 | full sample |  | pre_vs_post |  | Table S2, Figure 4 | In Counterspeech writing task, AI rewriting versus Rewrite draft (AI rewriting) on Analytical thinking. | p. 31 ✓ “Δ (Rewrite submission - Rewrite draft)” |
| E49 | T1 | T4 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table S2, Figure 4 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Analytical thinking. | p. 31 ✓ “Δ (Rewrite submission - Human written)” |
| E50 | T1 | C2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table S2, Figure 4 | In Counterspeech writing task, Rewrite draft (AI rewriting) versus Human-only (control) on Analytical thinking. | p. 31 ✓ “Δ (Rewrite draft - Human written)” |
| E51 | T1 | T2 vs C3 | O7 | full sample |  | association |  | Figure 5 | In Counterspeech writing task, Guided AI co-writing (used elaboration-oriented functions) versus Guided AI co-writing (no elaboration-oriented functions) on Analytical thinking. | p. 16 ✓ “Mean differences in four message elaborateness features between messages using versus not using elaboration-oriented AI functions” |
| E52 | T1 | T4 vs C2 | O8 | full sample |  | pre_vs_post |  | Table S2, Figure 4 | In Counterspeech writing task, AI rewriting versus Rewrite draft (AI rewriting) on Information density. | p. 31 ✓ “Δ (Rewrite submission - Rewrite draft)” |
| E53 | T1 | T4 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table S2, Figure 4 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Information density. | p. 31 ✓ “Δ (Rewrite submission - Human written)” |
| E54 | T1 | C2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table S2, Figure 4 | In Counterspeech writing task, Rewrite draft (AI rewriting) versus Human-only (control) on Information density. | p. 31 ✓ “Δ (Rewrite draft - Human written)” |
| E55 | T1 | T2 vs C3 | O8 | full sample |  | association |  | Figure 5 | In Counterspeech writing task, Guided AI co-writing (used elaboration-oriented functions) versus Guided AI co-writing (no elaboration-oriented functions) on Information density. | p. 16 ✓ “Mean differences in four message elaborateness features between messages using versus not using elaboration-oriented AI functions” |
| E56 | T1 | T5 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure S3 | In Counterspeech writing task, AI co-writing (pooled) versus Human-only (control) on Cognitive writing burden. | p. 35 ✓ “AI co-writing significantly reduced both cognitive burden... and emotional burden... relative to the human-only condition.” |
| E57 | T1 | T4 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure S3 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Cognitive writing burden. | p. 35 ✓ “AI rewriting, however, did not significantly differ from human-only writing in either cognitive or emotional burden” |
| E58 | T1 | T5 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure S3 | In Counterspeech writing task, AI co-writing (pooled) versus Human-only (control) on Emotional writing burden. | p. 35 ✓ “AI co-writing significantly reduced both cognitive burden... and emotional burden... relative to the human-only condition.” |
| E59 | T1 | T4 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure S3 | In Counterspeech writing task, AI rewriting versus Human-only (control) on Emotional writing burden. | p. 35 ✓ “AI rewriting, however, did not significantly differ from human-only writing in either cognitive or emotional burden” |

## b. The exhibits as printed

### Table 1 (p. 6) — Effects of AI-assisted writing condition on perceived message effectiveness and authenticity

Cells found on the page: 24/24 (table_cells).

|  | Perceived effectiveness | Perceived authentic tone | Perceived authentic thoughts |
|---|---|---|---|
| Guided AI co-writing | 6.07 (0.77)a | 5.77 (1.34)a | 6.24 (1.03)ab |
| Unguided AI co-writing | 5.98 (0.80)a | 5.83 (1.34)a | 5.91 (1.40)b |
| AI rewriting | 6.16 (0.76)a | 5.74 (1.36)a | 6.18 (1.22)ab |
| Human-only (control) | 5.69 (1.03)b | 6.28 (1.00)b | 6.35 (1.06)a |
| Omnibus ANOVA | F(3, 510.97) = 9.99, p < 0.001, marginal R2 =0.045 | F(3, 513.19) = 7.33, p < 0.001, marginal R2 =0.03 | F(3, 511.11) = 4.20, p < 0.01, marginal R2 =0.02 |
| Δ (Guided AI co-writing - Human-only) | Δ = 0.39, t(515.08) = 4.09, p < 0.001, d = 0.46 | Δ = -0.51, t(515) = -3.73, p < 0.001, d = -0.400 | Δ = -0.12, t(515.10) = -0.90, p =0.68, d = -0.10 |
| Δ (Unguided AI co-writing - Human-only) | Δ = 0.29, t(515.09) = 3.06, p < 0.001, d = 0.34 | Δ = -0.46, t(515.02) = -3.39, p < 0.001, d = -0.36 | Δ = -0.45, t(515.11) = -3.44, p <0.01, d = -0.38 |
| Δ (AI rewriting - Human-only) | Δ = 0.48, t(515.17) = 5.17, p < 0.001, d = 0.56 | Δ = -0.54, t(515.12) = -4.16, p <0.001, d = -0.43 | Δ = -0.17, t(515.20) = -1.35, p = 0.39, d = -0.14 |

*Notes:* Note: All three outcomes were measured on 7-point Likert scales. Values in the upper rows are means with standard deviations in parentheses. Within each column, means that do not share a subscript differ significantly at P < .05 based on Tukey-adjusted pairwise comparisons. Contrasts were estimated from mixed-effects models with participant-level random intercepts, in which each participant contributed two data points. Omnibus F-tests use Satterthwaite-approximated degrees of freedom, and effect sizes are reported as marginal R2. Δ represents the difference between each AI-assisted condition and the human-only control, computed by subtracting the control mean from the AI-assisted condition mean; positive values indicate higher ratings in the AI-assisted conditions against the control, with Dunnett-adjusted, two-sided P values. n of observations =1,022.

### Table 2 (p. 8) — Regression analysis of counterspeech posting intention on message-level and individual-level characteristics.

Cells found on the page: 60/60 (table_cells).

| Predictor | Statistical Post Estimate | Statistical Post 95% CI | Narrative Post Estimate | Narrative Post 95% CI |
|---|---|---|---|---|
| Intercept | 0.03 (0.11) | -0.19, 0.25 | 0.14 | -0.08, 0.37 |
| Perceived message characteristics |  |  |  |  |
| Perceived effectiveness | 0.36 (0.04)*** | 0.29, 0.43 | 0.28 (0.05)*** | 0.19, 0.37 |
| Perceived authentic thoughts | 0.10 (0.05)* | 0.01, 0.19 | 0.11 (0.05)* | 0.01, 0.21 |
| Perceived authentic tone | 0.04 (0.04) | -0.04, 0.13 | 0.06 (0.05) | -0.05, 0.16 |
| Individual counterspeech characteristics |  |  |  |  |
| Prior counterspeech experience | 0.26 (0.04)*** | 0.18, 0.33 | 0.27 (0.04)*** | 0.20, 0.35 |
| Verbal argumentativeness | 0.14 (0.04)*** | 0.06, 0.22 | 0.18 (0.04)*** | 0.09, 0.26 |
| Individual demographic characteristics |  |  |  |  |
| Age | 0.03 (0.04) | -0.04, 0.11 | 0.01 (0.04) | -0.06, 0.09 |
| Gender [Male] | 0.02 (0.08) | -0.12, 0.17 | -0.05 (0.08) | -0.20, 0.11 |
| Gender [Third] | 0.09 (0.25) | -0.40, 0.57 | 0.42 (0.26) | -0.09, 0.93 |
| Race [Black] | -0.01 (0.11) | -0.23, 0.21 | 0.07 (0.12) | -0.16, 0.30 |
| Race [Asian] | 0.02 (0.15) | -0.28, 0.32 | 0.07 (0.16) | -0.25, 0.40 |
| Race [Other] | -0.19 (0.14) | -0.47, 0.09 | -0.24 (0.15) | -0.54, 0.05 |
| Income [$60k–$99k] | 0.00 (0.09) | -0.18, 0.18 | 0.02 (0.10) | -0.17, 0.21 |
| Income [≥$100k] | 0.03 (0.09) | -0.14, 0.20 | 0.01 (0.09) | -0.17, 0.19 |
| Education [Some college] | -0.00 (0.13) | -0.25, 0.25 | -0.05 (0.13) | -0.31, 0.22 |
| Education [College or higher] | -0.08 (0.11) | -0.30, 0.14 | -0.16 (0.12) | -0.38, 0.07 |
| Political Orientation | 0.01 (0.04) | -0.06, 0.08 | 0.03 (0.04) | -0.04, 0.11 |
| R2 | 0.404 |  | 0.311 |  |
| Adj-R2 | 0.384 |  | 0.288 |  |

*Notes:* Note: Coefficients are standardized beta (β), with SE reported in the parentheses. All continuous predictors and the outcome were z-standardized on the full sample prior to model fitting; categorical predictors are dummy-coded, with coefficients representing differences from the reference group. Reference groups are women (gender), White (race), below $60,000 (income), and high school or less (education). Separate models were fitted for statistical and narrative posts. Tests are two-sided. *P<0.05; ***P<0.001. n = 509 for statistical-based posts; n = 513 for narrative-based posts.

### Table S1 (p. 29) — Simple-effects contrasts of perceived authenticity in AI-assisted conditions against the human-only control, by evidence type

Cells found on the page: 24/24 (table_cells).

| Evidence type | Contrast (vs. Human-only) | Perceived authentic tone Δ [95% CI] | Perceived authentic tone P | Perceived authentic thoughts Δ [95% CI] | Perceived authentic thoughts P |
|---|---|---|---|---|---|
| Statistical | Guided AI co-writing | -0.60 [-0.97, -0.22] | <0.001 | -0.26 [-0.62, 0.09] | 0.188 |
|  | Unguided AI co-writing | -0.79 [-1.16, -0.42] | <0.001 | -0.67 [-1.01, -0.32] | <0.001 |
|  | AI rewriting | -0.73[-1.08, -0.37] | <0.001 | -0.27 [-0.61, 0.06] | 0.141 |
| Narrative | Guided AI co-writing | -0.42 [-0.79, -0.04] | 0.024 | 0.02 [-0.33, 0.38] | 0.990 |
|  | Unguided AI co-writing | -0.13 [-0.50, 0.24] | 0.725 | -0.23 [-0.58, 0.12] | 0.272 |
|  | AI rewriting | -0.36 [-0.72, -0.00] | 0.047 | -0.07 [-0.41, 0.27] | 0.900 |

*Notes:* Note: Both outcome variables were measured on 7-point Likert scales. Values are estimated mean differences from the human-only control condition within each evidence type, with 95% confidence intervals in brackets. Negative Δ values indicate lower perceived authenticity than the human-only control. Contrasts were estimated from mixed-effects models including AI-assisted writing condition, evidence type, and their interaction, with participant-level random intercepts. P values are adjusted for multiple comparisons using Dunnett contrasts against the human-only control. n = 509 for statistical-based posts; n = 513 for narrative-based posts.

### Table S2 (p. 31) — Group effect on four message elaborateness features

Cells found on the page: 28/28 (table_cells).

|  | Text complexity | Message length | Analytical thinking | Information density |
|---|---|---|---|---|
| Rewrite draft (AI rewriting) | 9.92 (4.05)a | 54.6 (38.4)a | 42.5 (28.8)a | 2.50 (1.89)a |
| Rewrite submission (AI rewriting) | 11.7 (2.66)b | 90.7 (32.0)b | 63.0 (25.7)b | 4.01 (1.88)b |
| Human written (Control) | 10.0 (5.38)a | 56.1 (36.4)a | 40.0 (28.9)a | 2.62 (1.92)a |
| Omnibus ANOVA | F(2, 849) = 17.03, p < 0.001, η² =0.04 | F(2, 849) = 94.57, p < 0.001, η² =0.18 | F(2, 849) = 58.77, p < 0.001, η² =0.12 | F(2, 836) = 55.04, p < 0.001, η² =0.12 |
| Δ (Rewrite submission - Rewrite draft) | Δ = 1.79, t(849) = 5.20, p < 0.001 , d = 0.43 | Δ = 36.14, t(849) = 12.22, p < 0.001 , d = 1.01 | Δ = 20.49, t(849) = 8.88, p < 0.001 , d = 0.74 | Δ = 1.51, t(836) = 9.51, p < 0.001 , d = 0.80 |
| Δ (Rewrite submission - Human written) | Δ = 1.70, t(849) = 4.86, p < 0.001, d = 0.41 | Δ = 34.62, t(849) = 11.49, p < 0.001, d = 0.97 | Δ = 23.00, t(849) = 9.78, p <0.001, d = 0.83 | Δ = 1.39, t(836) = 8.59, p < 0.001 , d = 0.73 |
| Δ (Rewrite draft - Human written) | Δ = -0.08, t(849) = -0.24, p =0.969, d = -0.02 | Δ = -1.52, t(849) = -0.50, p = 0.869, d = -0.04 | Δ = 2.51, t(849) = 1.07, p = 0.534, d = 0.09 | Δ = -0.12, t(836) = -0.73, p = 0.745 , d = -0.06 |

*Notes:* Note: Text complexity ranged between 0.23 and 42.89; Message length ranged between 15 and 347; Analytical thinking ranged between 1 and 99; Information density ranged between 0 and 12. Values in the upper rows are means with standard deviations in parentheses. Within each column, means that do not share a subscript differ significantly at p < .05 based on Tukey-adjusted pairwise comparisons. Δ represents the mean difference between the two groups in each pairwise comparison, computed by subtracting the mean of the second-listed group from the mean of the first-listed group. Positive values indicate higher ratings in the first-listed condition. Pairwise comparisons were conducted using estimated marginal means, with two-sided P values adjusted for multiple comparisons using the Tukey method.

### Table S3 (p. 32) — Mediation effects of message elaborateness features on willingness to post through perceived effectiveness

Cells found on the page: 34/34 (table_cells).

| Evidence type | Message elaborateness feature (IV) | Effect of IV on MV (a) | Effect of MV on DV (b) | Direct effect (c’) | Indirect effect (ab) | Total effect (c’ + ab) |
|---|---|---|---|---|---|---|
| Narrative | Text complexity | 0.09 (0.04)* | 0.42 (0.05)*** | 0.11 (0.05)* | 0.04 (0.02)* | 0.15 (0.05)** |
|  | Information density | 0.11 (0.05)* | 0.02 (0.06) | 0.05 (0.02)* | 0.07 (0.06) |  |
|  | Analytical thinking | 0.10 (0.05)* | -0.11 (0.05)* | 0.04 (0.02)* | -0.07 (0.05) |  |
|  | Message length | 0.09 (0.05)† | 0.01 (0.05) | 0.04 (0.02)† | 0.04 (0.06) |  |
| Statistical | Text complexity | 0.11 (0.05)* | 0.47 (0.04)*** | 0.09 (0.03)* | 0.05 (0.02)* | 0.14 (0.04)** |
|  | Information density | 0.16 (0.05)** | 0.06 (0.06) | 0.08 (0.03)** | 0.14 (0.07)* |  |
|  | Analytical thinking | 0.06 (0.06) | -0.06 (0.05) | 0.03 (0.03) | -0.03 (0.05) |  |
|  | Message length | 0.12 (0.06)† | -0.02 (0.06) | 0.06 (0.03)† | 0.03 (0.07) |  |

*Notes:* Note: IV = message elaborateness feature; MV = perceived message effectiveness; DV = posting intention. Values are regression coefficients, with standard errors in parentheses. Path a represents the effect of each message elaborateness feature on perceived message effectiveness; path b represents the effect of perceived message effectiveness on posting intention; c’ represents the direct effect of each message elaborateness feature on posting intention after accounting for perceived message effectiveness; ab represents the indirect effect through perceived message effectiveness; and c’ + ab represents the total effect. Models were estimated separately for narrative and statistical evidence types. † p < .10, * p < .05, ** p < .01, *** p < .001.

### Table S4 (p. 36) — Stimuli and Debunking Materials

Cells found on the page: 11/11 (table_cells).

| Post | Evidence type | Vaccine-skeptical post | Debunking message |
|---|---|---|---|
| S1 | Statistical evidence | The risk of COVID-19 also varied by the number of COVID-19 vaccine doses previously received. The higher the number of vaccines previously received, the higher the risk of contracting COVID-19. | You read a post claiming that the risk of contracting COVID-19 increases with the number of vaccine doses received. This claim is misleading. It often stems from a misinterpretation of observational data without accounting for “confounding factors”. For example, individuals who received more doses (such as healthcare workers or the elderly) often had higher exposure risks or were tested more frequently than the general population. Public health data consistently shows that updated vaccines provide significant protection against severe illness, hospitalization, and death. |
| S2 | Statistical evidence | Lancet Paper reveals that COVID jab efficacy is far lower than reported when Absolute Risk Reduction (ARR) is considered (that is, the difference between attack rates with and without a vaccine, considering the whole population): 1.3% for AZ, 1.2% for the Moderna, 1.2% for J&J, 0.84% for Pfizer. | You read a post claiming that COVID-19 vaccines are “far less effective than reported” based on their Absolute Risk Reduction (ARR) values. This claim is misleading. While Absolute Risk Reduction is a valid statistical concept, presenting ARR alone – without context – can create a distorted impression of vaccine effectiveness. ARR depends heavily on background infection rates at a specific time and place; when overall infection risk is low, ARR values will appear numerically small even for highly effective vaccines. In contrast, Relative Risk Reduction (RRR) captures how much vaccination reduces the risk of illness compared to being unvaccinated under the same conditions, and it is the standard metric used to evaluate vaccine efficacy in clinical trials. For COVID-19 vaccines, RRR has consistently shown strong protection, particularly against severe disease, hospitalization, and death. |
| S3 | Narrative evidence | Are vaccines just a scam?! Been vaccinated 3 times, still got covid and have not seen a test turn so positive so quickly!! | You read a post claiming vaccines are a "scam" because a triple vaccinated person still tested positive. This argument is factually incorrect. COVID-19 vaccines are primarily designed to prevent severe illness, hospitalization, and death, rather than preventing 100% of all infections (sterilizing immunity). A “breakthrough infection” does not mean the vaccine failed; vaccinated individuals typically experience much milder symptoms and recover faster than those who are unvaccinated. |
| S4 | Narrative evidence | My friend from work got vaccinated last week. Today sick af!! He's the only one to get the jab and the only one who is really really sick.. First hand experience. | You read a post suggesting that COVID-19 vaccination caused severe illness based on a single personal anecdote. This claim is misleading. Individual experiences, while emotionally compelling, do not establish cause-and-effect relationships. Short-term symptoms such as fever, fatigue, or body aches are common after vaccination and are expected signs that the immune system is responding. These reactions are typically temporary and resolve within a few days. Importantly, people can also become sick around the time of vaccination for unrelated reasons, including exposure to viruses before immunity has developed or coincidental non-COVID illnesses. Without systematic comparison to unvaccinated individuals, it is not possible to determine whether vaccination caused the illness described. |

### Table S5 (p. 41) — One-way ANOVA for baseline comparisons of continuous variables across four writing conditions

Cells found on the page: 25/25 (table_cells).

| Variable | Guided AI co-writing | Unguided AI co-writing | AI rewriting | Human only | One-way ANOVA results |
|---|---|---|---|---|---|
| Age | 39.9 (12.9) | 40.1(13.6) | 38.5 (14.0) | 40.7 (14.3) | F (3, 514) = 0.67, p =0.569 |
| Political orientation | 5.95 (3.04) | 6.15 (3.12) | 6.48 (3.08) | 6.46 (2.87) | F (3, 514) = 0.90, p = 0.443 |
| Self-efficacy in counterspeech writing | 5.42 (1.23) | 5.38 (1.15) | 5.48 (1.39) | 5.42 (1.38) | F (3, 514) = 0.12, p =0.951 |
| Vaccine knowledge | 4.24 (1.29) | 4.14 (1.18) | 4.26 (1.52) | 4.20 (1.23) | F (3, 514) = 0.18, p =0.911 |
| Prior counterspeech experience | 2.98 (1.41) | 3.11 (1.42) | 3.00 (1.47) | 3.16 (1.34) | F (3, 514) = 0.45, p =0.716 |

*Notes:* Note: Values are means, with standard deviation in parentheses. One-way ANOVAs were conducted to compare continuous variables across the four writing conditions. All tests were two-sided.

### Table S6 (p. 42) — Chi-square analyses for baseline comparisons of categorical variables across four writing conditions

Cells found on the page: 59/59 (table_cells).

| Variable | Category | Guided AI co-writing | Unguided AI co-writing | AI rewriting | Human only | Chi-square results |
|---|---|---|---|---|---|---|
| Gender | Female | 64 (53.3%) | 48 (39%) | 63 (44.7%) | 63 (46.7%) | Χ² (6, n = 518) = 6.29, p = 0.391 |
|  | Male | 53 (44.5%) | 71 (57.7%) | 76 (53.9%) | 69 (51.1%) |  |
|  | Third | 2 (1.7%) | 4 (3.3%) | 2 (1.4%) | 3 (2.2%) |  |
| Race | White | 82 (68.9%) | 95 (77.2%) | 105 (74.5%) | 110 (81.5%) | Χ² (9, n = 518) = 8.23, p = 0.511 |
|  | Black | 20 (16.8%) | 13 (10.6%) | 18 (12.8%) | 10 (7.4%) |  |
|  | Asian | 6 (5.0%) | 7 (5.7%) | 9 (6.4%) | 8 (5.9%) |  |
|  | Other | 11 (9.2%) | 8 (6.5%) | 9 (6.4%) | 7 (5.2%) |  |
| Education | High school or less | 11 (9.2%) | 19 (15.4%) | 20 (14.2%) | 21 (15.6%) | Χ² (6, n = 518) = 9.82, p = 0.132 |
|  | Some college | 23 (19.3%) | 32 (26.0%) | 26 (18.4%) | 18 (13.3%) |  |
|  | College or higher | 85 (71.4%) | 72 (58.5%) | 95 (67.4%) | 96 (71.1%) |  |
| Income | Below $60,000 | 50 (42.0%) | 51 (41.5%) | 58 (41.1%) | 62 (45.9%) | Χ² (6, n = 518) = 5.13, p = 0.527 |
|  | $60,000-$99,999 | 32 (26.9%) | 35 (28.5%) | 31 (22.0%) | 25 (18.5%) |  |
|  | >= $100,000 | 37 (31.1%) | 37 (30.1%) | 52 (36.9%) | 48 (35.6%) |  |

*Notes:* Note: Values are counts, with percentages within each writing condition in parentheses. Percentages may not sum to 100% because of rounding. Pearson’s chi-square tests were used to compare categorical variables. All chi-square tests were two-sided.

### Figure 1 (p. 5) — Figure 1. Visual illustrations of (a) experimental procedure and (b) four experimental conditions

A flowchart detailing the procedure.

### Figure 2 (p. 8) — Figure 2. Perceived message effectiveness and authenticity across four writing conditions. (a) perceived message effectiveness; (b) perceived authentic tone; (c) perceived authentic thoughts

Bar charts depicting perceived effectiveness and authenticity.

### Figure 3 (p. 11) — Figure 3. Relative importance of factors predicting counterspeech posting intention, by evidence type

Bar charts depicting the relative importance of predictive factors.

### Figure 4 (p. 13) — Fig.4. Group comparisons of four message elaborateness features between human-only final submission, rewrite draft, and rewrite final submission

Box plots or bar charts comparing text elaborateness features.

### Figure 5 (p. 16) — Fig.5. Mean differences in four message elaborateness features between messages using versus not using elaboration-oriented AI functions (guided AI co-writing condition)

Bar charts depicting differences between message types.

### Figure S1 (p. 30) — Fig.S1 | Perceived message effectiveness and authenticity across four AI-assisted writing conditions by evidence type (statistical vs. narrative post): (a) perceived message effectiveness; (b) perceived authentic tone; (c) perceived authentic thoughts.

Bar charts of effectiveness and authenticity by post type.

### Figure S2 (p. 34) — Fig.S2 | Associations between message elaborateness features and perceived AI usefulness, ease to use, and contribution to message persuasiveness, by evidence type. Values are regression coefficients, with standard errors in parentheses.

Plots of regression coefficients.

### Figure S3 (p. 35) — Fig.S3 | Perceived writing burden during counterspeech writing across three conditions: a) cognitive writing burden; b) emotional writing burden

Bar charts comparing writing burden between conditions.

### Numbers stated in the text

- p. 2 ✓ “In a sweeping study, researchers found that vaccine-skeptical content – content that raises questions about vaccines without being factually inaccurate – had 46 times greater impact in fostering vaccine skepticism than flagged misinformation1.” — Effect of skeptical content vs misinformation
- p. 2 ✓ “Prior research suggests that exposure to Community Notes can reduce the subsequent spread of misleading posts by 61% and increase the odds that users delete their misleading posts by 94%15.” — Effect of community notes on misleading posts
- p. 5 ✓ “To evaluate our AI-assisted writing systems, we conducted a randomized controlled trial with 550 participants recruited from Prolific.” — Total participant sample size
- p. 8 ✓ “Evidence type showed a significant main effect, F(1, 500.83) = 19.08, p<0.001: participants were more willing to post counterspeech written in response to narrative than statistical posts, Δ = 0.25, 95% CI [0.14, 0.36], p <0.001.” — Main effect of evidence type on posting willingness
- p. 8 ✓ “Neither the main effect of the AI-assisted writing condition, F(3, 511.83)= 0.86, p =0.462, nor the condition X evidence type interaction, F(3, 500.84) = 0.18, p =0.907, reached significance.” — Interaction effects of AI writing condition
- p. 8 ✓ “Across both post types (Table 2), perceived message effectiveness was the strongest predictor of posting intention (statistical posts: β=0.36, 95% CI = [0.29, 0.43], p <0.001; narrative posts: β=0.28, 95% CI = [0.19, 0.37], p <0.001).” — Effectiveness as predictor of posting intention
- p. 8 ✓ “Perceived authentic thoughts also positively predicted posting intention (statistical posts: β=0.10, 95% CI = [0.01, 0.19], p = 0.027; narrative posts: β=0.11, 95% CI = [0.01, 0.21], p =0.025), whereas perceived authentic tone did not (statistical posts: β=0.04, 95% CI = [-0.04, 0.13], p =0.322; narrative posts: β=0.06, 95% CI = [-0.05, 0.16], p =0.277).” — Authentic thoughts and tone predicting posting intention
- p. 8 ✓ “At the individual level, participants higher in verbal argumentativeness (statistical posts: β= 0.14, 95% CI = [0.06, 0.22], p <0.001; narrative posts: β=0.18, 95% CI = [0.09, 0.26], p <0.001) and with greater prior counterspeech experiences (statistical posts: β=0.26, 95% CI = [0.18, 0.33], p <0.001; narrative posts: β=0.27, 95% CI= [0.20, 0.35], p <0.001) reported stronger posting intentions.” — Individual argumentativeness predicting posting intention
- p. 10 ✓ “For statistical posts (Fig.3), the five predictors jointly explained 39.9% of the variance in posting intention, with perceived effectiveness accounting for the largest share of the explained variance (44.6%), followed by prior counterspeech experience (20.8%), verbal argumentativeness (14.4%), perceived authentic thoughts (11.3%) and perceived authentic tone (8.9%).” — Variance explained for statistical posts
- p. 10 ✓ “For narrative posts, the predictors explained less variance overall (29.6%), with prior counterspeech experience contributing the largest share of the explained variance (32.6%), followed by perceived effectiveness (29.9%), verbal argumentativeness (20.0%), perceived authentic thoughts (10.0%) and perceived authentic tone (7.6%).” — Variance explained for narrative posts
- p. 11 ✓ “In total, 582 messages (291 draft-submission pairs) from 146 participants were manually coded for their evidentiary forms.” — Sample size for manual coding of evidentiary forms
- p. 11 ✓ “Our results showed that across message pairs, the overwhelming majority of counterspeech messages (85% to 94.5%) relied on logical argumentation or statistical evidence, regardless of the evidentiary form of the original post.” — Proportion relying on logical argumentation
- p. 12 ✓ “The results were consistent: nearly 90% of messages in human-only condition likewise relied on logical argumentation or statistical evidence, regardless of the evidence used in the original post.” — Proportion in human-only relying on logic
- p. 13 ✓ “Consistent with the behavioral inference above, we find that across both post types, message length (statistical posts: β=0.14, 95% CI = [0.01, 0.27], p =0.03; narrative posts: β=0.12, 95% CI = [0.02, 0.21], p =0.015), text complexity (statistical posts: β=0.11, 95% CI = [0.02, 0.21], p =0.016; narrative posts: β=0.10, 95% CI = [0.02, 0.19], p =0.013), and information density (statistical posts: β=0.15, 95% CI = [0.04, 0.27], p =0.011; narrative posts: β=0.11, 95% CI = [0.00, 0.21], p =0.04) were positively associated with perceived effectiveness.” — Association between elaborateness features and effectiveness
- p. 14 ✓ “Analytical thinking was significantly associated with perceived effectiveness only for counterspeech responding to narrative posts, β=0.13, 95% CI = [0.05, 0.21], p =0.002, but not statistical posts, β=0.10, 95% CI = [-0.00, 0.20], p =0.061.” — Association of analytical thinking with effectiveness
- p. 14 ✓ “For narrative posts, text complexity, β=0.04, SE=0.02, 95% CI= [0.00, 0.08], p =0.037, information density, β=0.05, SE=0.02, 95% CI= [0.01, 0.09], p =0.03, and analytical thinking, β=0.04, SE=0.02, 95% CI= [0.00, 0.08], p =0.033, all had a significant positive indirect effect on willingness to post through perceived effectiveness.” — Indirect effect of elaboration features for narrative posts
- p. 14 ✓ “The indirect effect of message length was also positive but marginally significant, β=0.04, SE=0.02, 95% CI = [0.00, 0.08], p =0.07.” — Indirect effect of message length for narrative posts
- p. 14 ✓ “For statistical posts, the indirect effects through perceived effectiveness remained significant for text complexity, β=0.05, SE=0.02, 95% CI = [0.01, 0.10], p =0.013, and information density, β=0.08, SE=0.03, 95% CI= [0.03, 0.13], p=0.004.” — Indirect effects of text complexity and information density
- p. 14 ✓ “The indirect effect of message length was marginally significant, β=0.06, SE=0.03, 95% CI =[-0.00, 0.11], p =0.064, whereas the indirect effect of analytical thinking was not significant, β=0.03, SE=0.03, 95% CI= [-0.03, 0.08], p =0.28.” — Indirect effect of message length and analytical thinking
- p. 15 ✓ “This procedure yielded 926 message versions across 220 chat sessions.” — Number of message versions from guided AI chat
- p. 15 ✓ “Slightly over half of the writing sessions began with the hint chat (113/220, 51%); hint-first sessions were more common for statistical posts (59%) than for narrative posts (41%).” — Use rate of hint-first features
- p. 15 ✓ “Furthermore, although the remaining sessions (107/220, 49%) began with participants drafting on their own, 72% of these (77/107) then used the elaboration-oriented functions – “make it substantial” or “Give me a hint” – before submitting their counterspeech.” — Rate of elaborative functions use
- p. 15 ✓ “In total, 86% (190/220) of writing sessions involved at least one use of an elaboration-oriented function, suggesting that elaborate writing constitutes a major need for ordinary users crafting counterspeech with guided AI support.” — Total writing sessions utilizing elaboration features
- p. 16 ✓ “Messages from sessions that used any elaboration-oriented functions were longer (M=78.38, SD=34.83) than those from sessions that did not (M=63.59, SD=23.32; t(49.5)=2.95, p <0.01, Cohen’s d=0.50, 95% CI [0.18, 0.83]), higher in text complexity (M=11.87, SD=4.09 vs. M=9.55, SD=2.29; t(59.75)=4.46, p <0.001, Cohen’s d=0.70, 95% CI [0.34, 0.98]), and higher in information density (M=3.33, SD=2.00 vs. M=2.52, SD=1.62; t(42.26)=2.44, p =0.03, Cohen’s d=0.45, 95% CI [0.09, 0.79]).” — Improvements via elaboration-oriented functions
- p. 16 ✓ “The two groups did not differ in analytical thinking (M=62.21, SD=25.08; vs. M=60.08, SD=28.19; t(35.1)=0.38, p =0.70, Cohen’s d=0.08, 95% CI [-0.32, 0.50]).” — Analytical thinking difference between usage groups
- p. 21 ✓ “Based on a priori power analysis assuming a small effect size (f = 0.15), a significance level of α =0.05, and 80% power for detecting main and interaction effects in a four-condition between-subjects ANOVA; conducted in G*Power version 3.1, a minimum sample of 492 participants was required.” — Power analysis requirements
- p. 21 ✓ “Our final sample included 550 participants who completed all study procedures: 134 in the guided AI co-writing condition, 135 in the unguided AI co-writing condition, 146 in the AI rewriting condition, and 135 in the human-only condition.” — Sample breakdown across intervention groups
- p. 21 ✓ “Of the 550 participants, 286 were men (52%), 252 women (45.8%), 12 identified as non-binary or preferred not to disclose (2.2%).” — Gender distribution of the sample
- p. 21 ✓ “Most participants self-identified as White (n = 413, 75.1%), followed by Black or African American (n = 67, 12.2%), Asian (n = 33, 6%), two or more races (n = 25, 4.5%), and other (n = 12, 2.2%).” — Racial demographics of the sample
- p. 21 ✓ “A majority of participants (n = 372, 67.6%) held a bachelor’s degree or higher.” — Education demographics
- p. 21 ✓ “Regarding household income, 236 participants (42.9%) reported income below $60,000, followed by those reporting more than $100,000 (n = 184, 33.5%) and between $60,000 and $99,999 (n = 130, 23.6%).” — Household income distribution
- p. 21 ✓ “The mean age was 39.79 years (SD = 13.82).” — Sample average age
- p. 21 ✓ “On average, participants leaned moderately liberal (M = 6, SD = 3.06) on a 0-10 political orientation scale, with 10 indicating very liberal.” — Sample political orientation mean
- p. 21 ✓ “Although participants in the three AI-assisted conditions were given access to AI writing support, 31 participants did not use any AI assistance in either writing tasks: 15 in the guided AI co-writing condition, 12 in the unguided AI co-writing condition, and 5 in the AI rewriting condition.” — Non-usage rate of the AI tools
- p. 21 ✓ “Screened-out participants received $0.14 in compensation.” — Screened-out participant compensation amount
- p. 21 ✓ “All participants were recruited from Prolific and were compensated $4.00 for completing the study.” — Participant compensation amount
- p. 22 ✓ “Items were averaged to form a composite score (α = 0.91, M = 6, SD = 0.87).” — Composite score statistics for perceived effectiveness
- p. 22 ✓ “Drawing on prior study43, the perceived authenticity of counterspeech messages was measured on a 7-point scale with two items: one capturing the extent to which the message reflected their authentic thoughts (M = 6.18, SD = 1.2) and the other the extent to which it conveyed their authentic tone (M = 5.95, SD = 1.27).” — Scores for message authenticity constructs
- p. 22 ✓ “A single item was used to assess participants’ willingness to post their counterspeech messages in a public venue on a 7-point scale: “I would like to post the reply I just wrote on a public platform to respond to vaccine-skeptical content like the post I just read” (M = 5.02, SD = 1.94).” — Willingness to post scores
- p. 23 ✓ “The scale showed good reliability (α = 0.84; M = 3.19, SD = 0.73).” — Argumentativeness scale reliability
- p. 23 ✓ “In addition, a single item adapted from prior work16, assessed participants’ prior experience with counterspeech writing: “How frequently, if ever, have you responded to others’ online expressions in a way that tried to counter their speech? (e.g., debunking, denouncing, or disagreeing in written language)?” (M = 3.08, SD = 1.42).” — Prior counterspeech experience score
- p. 29 ✓ “The model did reveal an overall main effect of evidence type (F(1, 502.15) = 21.69, p <0.001): counterspeech responding to narrative posts was rated as more effective than counterspeech responding to statistical posts, independent of condition.” — Main effect of evidence type on message effectiveness
- p. 29 ✓ “However, for perceived message effectiveness, the AI-assisted writing condition X evidence type interaction was non-significant, F(3, 502.16) = 1.86, p = 0.14, providing no evidence that the effectiveness gain of AI-assisted writing differed between statistical and narrative posts.” — Interaction effect for message effectiveness
- p. 29 ✓ “For both dimensions of authenticity (tone, thoughts), evidence type moderated the effects of AI-assisted writing (tone: condition X evidence type, F(3, 507.01)=6.04, p <0.001; thoughts: F(3, 503.42)=3.43, p =0.02), but including this variable did not change the main findings about authenticity detailed above.” — Evidence type moderation effect on authenticity
- p. 35 ✓ “AI co-writing significantly reduced both cognitive burden (Δ = -0.319 ± 0.143, 95% CI = [-0.637, -0.001], t = -2.23, p =0.049, d = -0.24) and emotional burden (Δ = -0.475 ± 0.183, 95% CI = [-0.883, -0.067], t = -2.59, p = 0.019, d = -0.28) relative to the human-only condition.” — AI co-writing effect on cognitive and emotional burden

## c. The estimates mapped to the estimands

### E1 — In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived message effectiveness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 1, col Perceived effectiveness, row Δ (Guided AI co-writing - Human-only) | Difference in means from a mixed-effects model |  | 5.69 | 1.03 |  | 6.07 | 0.77 | 1022 | 0.39 | 0.39 | mean_difference | outcome_units |  |  |  | < 0.001 | t(515.08) = 4.09 | participant | p. 6 ✓ “Δ = 0.39, t(515.08) = 4.09, p < 0.001, d = 0.46” |  |
| E1_std | supporting | Table 1, col Perceived effectiveness, row Δ (Guided AI co-writing - Human-only) | Standardized difference from a mixed-effects model |  | 5.69 | 1.03 |  | 6.07 | 0.77 | 1022 | 0.46 | 0.46 | standardized_difference | SDs |  |  |  |  |  | participant | p. 6 ✓ “Δ = 0.39, t(515.08) = 4.09, p < 0.001, d = 0.46” |  |

*Why E1_main is the main estimate:* Primary effect estimate in the main text table.

### E2 — In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived message effectiveness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 1, col Perceived effectiveness, row Δ (Unguided AI co-writing - Human-only) | Difference in means from a mixed-effects model |  | 5.69 | 1.03 |  | 5.98 | 0.8 | 1022 | 0.29 | 0.29 | mean_difference | outcome_units |  |  |  | < 0.001 | t(515.09) = 3.06 | participant | p. 6 ✓ “Δ = 0.29, t(515.09) = 3.06, p < 0.001, d = 0.34” |  |
| E2_std | supporting | Table 1, col Perceived effectiveness, row Δ (Unguided AI co-writing - Human-only) | Standardized difference from a mixed-effects model |  | 5.69 | 1.03 |  | 5.98 | 0.8 | 1022 | 0.34 | 0.34 | standardized_difference | SDs |  |  |  |  |  | participant | p. 6 ✓ “Δ = 0.29, t(515.09) = 3.06, p < 0.001, d = 0.34” |  |

*Why E2_main is the main estimate:* Primary effect estimate in the main text table.

### E3 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived message effectiveness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 1, col Perceived effectiveness, row Δ (AI rewriting - Human-only) | Difference in means from a mixed-effects model |  | 5.69 | 1.03 |  | 6.16 | 0.76 | 1022 | 0.48 | 0.48 | mean_difference | outcome_units |  |  |  | < 0.001 | t(515.17) = 5.17 | participant | p. 6 ✓ “Δ = 0.48, t(515.17) = 5.17, p < 0.001, d = 0.56” |  |
| E3_std | supporting | Table 1, col Perceived effectiveness, row Δ (AI rewriting - Human-only) | Standardized difference from a mixed-effects model |  | 5.69 | 1.03 |  | 6.16 | 0.76 | 1022 | 0.56 | 0.56 | standardized_difference | SDs |  |  |  |  |  | participant | p. 6 ✓ “Δ = 0.48, t(515.17) = 5.17, p < 0.001, d = 0.56” |  |

*Why E3_main is the main estimate:* Primary effect estimate in the main text table.

### E4 — In Counterspeech writing task, Guided AI co-writing versus Unguided AI co-writing on Perceived message effectiveness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 1, col Perceived effectiveness, row Guided AI co-writing | Per-arm means |  | 5.98 | 0.8 |  | 6.07 | 0.77 | 1022 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Guided AI co-writing \| 6.07 (0.77)a \| 5.77 (1.34)a \| 6.24 (1.03)ab” |  |

*Why E4_main is the main estimate:* Per-arm means reported in the primary results table.

### E5 — In Counterspeech writing task, Guided AI co-writing versus AI rewriting on Perceived message effectiveness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 1, col Perceived effectiveness, row Guided AI co-writing | Per-arm means |  | 6.16 | 0.76 |  | 6.07 | 0.77 | 1022 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Guided AI co-writing \| 6.07 (0.77)a \| 5.77 (1.34)a \| 6.24 (1.03)ab” |  |

*Why E5_main is the main estimate:* Per-arm means reported in the primary results table.

### E6 — In Counterspeech writing task, Unguided AI co-writing versus AI rewriting on Perceived message effectiveness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 1, col Perceived effectiveness, row Unguided AI co-writing | Per-arm means |  | 6.16 | 0.76 |  | 5.98 | 0.8 | 1022 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Unguided AI co-writing \| 5.98 (0.80)a \| 5.83 (1.34)a \| 5.91 (1.40)b” |  |

*Why E6_main is the main estimate:* Per-arm means reported in the primary results table.

### E7 — In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived message effectiveness, for statistical post.

*No estimate mapped.*

### E8 — In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived message effectiveness, for statistical post.

*No estimate mapped.*

### E9 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived message effectiveness, for statistical post.

*No estimate mapped.*

### E10 — In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived message effectiveness, for narrative post.

*No estimate mapped.*

### E11 — In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived message effectiveness, for narrative post.

*No estimate mapped.*

### E12 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived message effectiveness, for narrative post.

*No estimate mapped.*

### E13 — In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived authentic tone.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 1, col Perceived authentic tone, row Δ (Guided AI co-writing - Human-only) | Difference in means from a mixed-effects model |  | 6.28 | 1.0 |  | 5.77 | 1.34 | 1022 | -0.51 | -0.51 | mean_difference | outcome_units |  |  |  | < 0.001 | t(515) = -3.73 | participant | p. 6 ✓ “Δ = -0.51, t(515) = -3.73, p < 0.001, d = -0.400” |  |
| E13_std | supporting | Table 1, col Perceived authentic tone, row Δ (Guided AI co-writing - Human-only) | Standardized difference from a mixed-effects model |  | 6.28 | 1.0 |  | 5.77 | 1.34 | 1022 | -0.400 | -0.4 | standardized_difference | SDs |  |  |  |  |  | participant | p. 6 ✓ “Δ = -0.51, t(515) = -3.73, p < 0.001, d = -0.400” |  |

*Why E13_main is the main estimate:* Primary effect estimate in the main text table.

### E14 — In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived authentic tone.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table 1, col Perceived authentic tone, row Δ (Unguided AI co-writing - Human-only) | Difference in means from a mixed-effects model |  | 6.28 | 1.0 |  | 5.83 | 1.34 | 1022 | -0.46 | -0.46 | mean_difference | outcome_units |  |  |  | < 0.001 | t(515.02) = -3.39 | participant | p. 6 ✓ “Δ = -0.46, t(515.02) = -3.39, p < 0.001, d = -0.36” |  |
| E14_std | supporting | Table 1, col Perceived authentic tone, row Δ (Unguided AI co-writing - Human-only) | Standardized difference from a mixed-effects model |  | 6.28 | 1.0 |  | 5.83 | 1.34 | 1022 | -0.36 | -0.36 | standardized_difference | SDs |  |  |  |  |  | participant | p. 6 ✓ “Δ = -0.46, t(515.02) = -3.39, p < 0.001, d = -0.36” |  |

*Why E14_main is the main estimate:* Primary effect estimate in the main text table.

### E15 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived authentic tone.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table 1, col Perceived authentic tone, row Δ (AI rewriting - Human-only) | Difference in means from a mixed-effects model |  | 6.28 | 1.0 |  | 5.74 | 1.36 | 1022 | -0.54 | -0.54 | mean_difference | outcome_units |  |  |  | <0.001 | t(515.12) = -4.16 | participant | p. 6 ✓ “Δ = -0.54, t(515.12) = -4.16, p <0.001, d = -0.43” |  |
| E15_std | supporting | Table 1, col Perceived authentic tone, row Δ (AI rewriting - Human-only) | Standardized difference from a mixed-effects model |  | 6.28 | 1.0 |  | 5.74 | 1.36 | 1022 | -0.43 | -0.43 | standardized_difference | SDs |  |  |  |  |  | participant | p. 6 ✓ “Δ = -0.54, t(515.12) = -4.16, p <0.001, d = -0.43” |  |

*Why E15_main is the main estimate:* Primary effect estimate in the main text table.

### E16 — In Counterspeech writing task, Guided AI co-writing versus Unguided AI co-writing on Perceived authentic tone.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table 1, col Perceived authentic tone, row Guided AI co-writing | Per-arm means |  | 5.83 | 1.34 |  | 5.77 | 1.34 | 1022 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Guided AI co-writing \| 6.07 (0.77)a \| 5.77 (1.34)a \| 6.24 (1.03)ab” |  |

*Why E16_main is the main estimate:* Per-arm means reported in the primary results table.

### E17 — In Counterspeech writing task, Guided AI co-writing versus AI rewriting on Perceived authentic tone.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table 1, col Perceived authentic tone, row Guided AI co-writing | Per-arm means |  | 5.74 | 1.36 |  | 5.77 | 1.34 | 1022 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Guided AI co-writing \| 6.07 (0.77)a \| 5.77 (1.34)a \| 6.24 (1.03)ab” |  |

*Why E17_main is the main estimate:* Per-arm means reported in the primary results table.

### E18 — In Counterspeech writing task, Unguided AI co-writing versus AI rewriting on Perceived authentic tone.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table 1, col Perceived authentic tone, row Unguided AI co-writing | Per-arm means |  | 5.74 | 1.36 |  | 5.83 | 1.34 | 1022 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Unguided AI co-writing \| 5.98 (0.80)a \| 5.83 (1.34)a \| 5.91 (1.40)b” |  |

*Why E18_main is the main estimate:* Per-arm means reported in the primary results table.

### E19 — In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived authentic tone, for statistical post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table S1, col Perceived authentic tone Δ [95% CI], row Guided AI co-writing | Simple-effects contrasts from mixed-effects models |  |  |  |  |  |  | 509 | -0.60 | -0.6 | mean_difference | outcome_units |  | [-0.97, -0.22] |  | <0.001 |  | participant | p. 29 ✓ “-0.60 [-0.97, -0.22]” |  |

*Why E19_main is the main estimate:* Main subgroup effect estimate in the appendix table.

### E20 — In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived authentic tone, for statistical post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table S1, col Perceived authentic tone Δ [95% CI], row Unguided AI co-writing | Simple-effects contrasts from mixed-effects models |  |  |  |  |  |  | 509 | -0.79 | -0.79 | mean_difference | outcome_units |  | [-1.16, -0.42] |  | <0.001 |  | participant | p. 29 ✓ “-0.79 [-1.16, -0.42]” |  |

*Why E20_main is the main estimate:* Main subgroup effect estimate in the appendix table.

### E21 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived authentic tone, for statistical post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table S1, col Perceived authentic tone Δ [95% CI], row AI rewriting | Simple-effects contrasts from mixed-effects models |  |  |  |  |  |  | 509 | -0.73 | -0.73 | mean_difference | outcome_units |  | [-1.08, -0.37] |  | <0.001 |  | participant | p. 29 ✓ “-0.73[-1.08, -0.37]” |  |

*Why E21_main is the main estimate:* Main subgroup effect estimate in the appendix table.

### E22 — In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived authentic tone, for narrative post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table S1, col Perceived authentic tone Δ [95% CI], row Guided AI co-writing | Simple-effects contrasts from mixed-effects models |  |  |  |  |  |  | 513 | -0.42 | -0.42 | mean_difference | outcome_units |  | [-0.79, -0.04] | 0.024 |  |  | participant | p. 29 ✓ “-0.42 [-0.79, -0.04]” |  |

*Why E22_main is the main estimate:* Main subgroup effect estimate in the appendix table.

### E23 — In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived authentic tone, for narrative post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table S1, col Perceived authentic tone Δ [95% CI], row Unguided AI co-writing | Simple-effects contrasts from mixed-effects models |  |  |  |  |  |  | 513 | -0.13 | -0.13 | mean_difference | outcome_units |  | [-0.5, 0.24] | 0.725 |  |  | participant | p. 29 ✓ “-0.13 [-0.50, 0.24]” |  |

*Why E23_main is the main estimate:* Main subgroup effect estimate in the appendix table.

### E24 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived authentic tone, for narrative post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table S1, col Perceived authentic tone Δ [95% CI], row AI rewriting | Simple-effects contrasts from mixed-effects models |  |  |  |  |  |  | 513 | -0.36 | -0.36 | mean_difference | outcome_units |  | [-0.72, 0.0] | 0.047 |  |  | participant | p. 29 ✓ “-0.36 [-0.72, -0.00]” |  |

*Why E24_main is the main estimate:* Main subgroup effect estimate in the appendix table.

### E25 — In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived authentic thoughts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table 1, col Perceived authentic thoughts, row Δ (Guided AI co-writing - Human-only) | Difference in means from a mixed-effects model |  | 6.35 | 1.06 |  | 6.24 | 1.03 | 1022 | -0.12 | -0.12 | mean_difference | outcome_units |  |  | 0.68 |  | t(515.10) = -0.90 | participant | p. 6 ✓ “Δ = -0.12, t(515.10) = -0.90, p =0.68, d = -0.10” |  |
| E25_std | supporting | Table 1, col Perceived authentic thoughts, row Δ (Guided AI co-writing - Human-only) | Standardized difference from a mixed-effects model |  | 6.35 | 1.06 |  | 6.24 | 1.03 | 1022 | -0.10 | -0.1 | standardized_difference | SDs |  |  |  |  |  | participant | p. 6 ✓ “Δ = -0.12, t(515.10) = -0.90, p =0.68, d = -0.10” |  |

*Why E25_main is the main estimate:* Primary effect estimate in the main text table.

### E26 — In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived authentic thoughts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table 1, col Perceived authentic thoughts, row Δ (Unguided AI co-writing - Human-only) | Difference in means from a mixed-effects model |  | 6.35 | 1.06 |  | 5.91 | 1.4 | 1022 | -0.45 | -0.45 | mean_difference | outcome_units |  |  |  | <0.01 | t(515.11) = -3.44 | participant | p. 6 ✓ “Δ = -0.45, t(515.11) = -3.44, p <0.01, d = -0.38” |  |
| E26_std | supporting | Table 1, col Perceived authentic thoughts, row Δ (Unguided AI co-writing - Human-only) | Standardized difference from a mixed-effects model |  | 6.35 | 1.06 |  | 5.91 | 1.4 | 1022 | -0.38 | -0.38 | standardized_difference | SDs |  |  |  |  |  | participant | p. 6 ✓ “Δ = -0.45, t(515.11) = -3.44, p <0.01, d = -0.38” |  |

*Why E26_main is the main estimate:* Primary effect estimate in the main text table.

### E27 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived authentic thoughts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table 1, col Perceived authentic thoughts, row Δ (AI rewriting - Human-only) | Difference in means from a mixed-effects model |  | 6.35 | 1.06 |  | 6.18 | 1.22 | 1022 | -0.17 | -0.17 | mean_difference | outcome_units |  |  | 0.39 |  | t(515.20) = -1.35 | participant | p. 6 ✓ “Δ = -0.17, t(515.20) = -1.35, p = 0.39, d = -0.14” |  |
| E27_std | supporting | Table 1, col Perceived authentic thoughts, row Δ (AI rewriting - Human-only) | Standardized difference from a mixed-effects model |  | 6.35 | 1.06 |  | 6.18 | 1.22 | 1022 | -0.14 | -0.14 | standardized_difference | SDs |  |  |  |  |  | participant | p. 6 ✓ “Δ = -0.17, t(515.20) = -1.35, p = 0.39, d = -0.14” |  |

*Why E27_main is the main estimate:* Primary effect estimate in the main text table.

### E28 — In Counterspeech writing task, Guided AI co-writing versus Unguided AI co-writing on Perceived authentic thoughts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table 1, col Perceived authentic thoughts, row Guided AI co-writing | Per-arm means |  | 5.91 | 1.4 |  | 6.24 | 1.03 | 1022 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Guided AI co-writing \| 6.07 (0.77)a \| 5.77 (1.34)a \| 6.24 (1.03)ab” |  |

*Why E28_main is the main estimate:* Per-arm means reported in the primary results table.

### E29 — In Counterspeech writing task, Guided AI co-writing versus AI rewriting on Perceived authentic thoughts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Table 1, col Perceived authentic thoughts, row Guided AI co-writing | Per-arm means |  | 6.18 | 1.22 |  | 6.24 | 1.03 | 1022 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Guided AI co-writing \| 6.07 (0.77)a \| 5.77 (1.34)a \| 6.24 (1.03)ab” |  |

*Why E29_main is the main estimate:* Per-arm means reported in the primary results table.

### E30 — In Counterspeech writing task, Unguided AI co-writing versus AI rewriting on Perceived authentic thoughts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30 | main | Table 1, col Perceived authentic thoughts, row Unguided AI co-writing | Per-arm means |  | 6.18 | 1.22 |  | 5.91 | 1.4 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “5.91 (1.40)b ... 6.18 (1.22)ab” |  |

*Why E30 is the main estimate:* The only estimate for this contrast, presented as per-arm means in the main text table.

### E31 — In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived authentic thoughts, for statistical post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31 | main | Table S1, panel Statistical, col Perceived authentic thoughts Δ [95% CI], row Guided AI co-writing | Linear mixed-effects model |  |  |  |  |  |  |  | -0.26 | -0.26 | mean_difference | points |  | [-0.62, 0.09] | 0.188 |  |  |  | p. 29 ✓ “-0.26 [-0.62, 0.09]” |  |

*Why E31 is the main estimate:* Main estimate for the statistical post subgroup, reported in the supplementary table.

### E32 — In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived authentic thoughts, for statistical post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32 | main | Table S1, panel Statistical, col Perceived authentic thoughts Δ [95% CI], row Unguided AI co-writing | Linear mixed-effects model |  |  |  |  |  |  |  | -0.67 | -0.67 | mean_difference | points |  | [-1.01, -0.32] |  | <0.001 |  |  | p. 29 ✓ “-0.67 [-1.01, -0.32]” |  |

*Why E32 is the main estimate:* Main estimate for the statistical post subgroup, reported in the supplementary table.

### E33 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived authentic thoughts, for statistical post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33 | main | Table S1, panel Statistical, col Perceived authentic thoughts Δ [95% CI], row AI rewriting | Linear mixed-effects model |  |  |  |  |  |  |  | -0.27 | -0.27 | mean_difference | points |  | [-0.61, 0.06] | 0.141 |  |  |  | p. 29 ✓ “-0.27 [-0.61, 0.06]” |  |

*Why E33 is the main estimate:* Main estimate for the statistical post subgroup, reported in the supplementary table.

### E34 — In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Perceived authentic thoughts, for narrative post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34 | main | Table S1, panel Narrative, col Perceived authentic thoughts Δ [95% CI], row Guided AI co-writing | Linear mixed-effects model |  |  |  |  |  |  |  | 0.02 | 0.02 | mean_difference | points |  | [-0.33, 0.38] | 0.99 |  |  |  | p. 29 ✓ “0.02 [-0.33, 0.38]” |  |

*Why E34 is the main estimate:* Main estimate for the narrative post subgroup, reported in the supplementary table.

### E35 — In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Perceived authentic thoughts, for narrative post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35 | main | Table S1, panel Narrative, col Perceived authentic thoughts Δ [95% CI], row Unguided AI co-writing | Linear mixed-effects model |  |  |  |  |  |  |  | -0.23 | -0.23 | mean_difference | points |  | [-0.58, 0.12] | 0.272 |  |  |  | p. 29 ✓ “-0.23 [-0.58, 0.12]” |  |

*Why E35 is the main estimate:* Main estimate for the narrative post subgroup, reported in the supplementary table.

### E36 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Perceived authentic thoughts, for narrative post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36 | main | Table S1, panel Narrative, col Perceived authentic thoughts Δ [95% CI], row AI rewriting | Linear mixed-effects model |  |  |  |  |  |  |  | -0.07 | -0.07 | mean_difference | points |  | [-0.41, 0.27] | 0.9 |  |  |  | p. 29 ✓ “-0.07 [-0.41, 0.27]” |  |

*Why E36 is the main estimate:* Main estimate for the narrative post subgroup, reported in the supplementary table.

### E37 — In Counterspeech writing task, Guided AI co-writing versus Human-only (control) on Counterspeech posting intention.

*No estimate mapped.*

### E38 — In Counterspeech writing task, Unguided AI co-writing versus Human-only (control) on Counterspeech posting intention.

*No estimate mapped.*

### E39 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Counterspeech posting intention.

*No estimate mapped.*

### E40 — In Counterspeech writing task, AI rewriting versus Rewrite draft (AI rewriting) on Text complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_raw | main | Table S2, col Text complexity, row Δ (Rewrite submission - Rewrite draft) | Raw mean difference |  | 9.92 | 4.05 |  | 11.7 | 2.66 |  | 1.79 | 1.79 | mean_difference | points |  |  |  | < 0.001 | t(849) = 5.20 |  | p. 31 ✓ “Δ = 1.79, t(849) = 5.20, p < 0.001 , d = 0.43” |  |
| E40_d | supporting | Table S2, col Text complexity, row Δ (Rewrite submission - Rewrite draft) | Cohen's d |  | 9.92 | 4.05 |  | 11.7 | 2.66 |  | 0.43 | 0.43 | standardized_difference | SDs |  |  |  | < 0.001 | t(849) = 5.20 |  | p. 31 ✓ “Δ = 1.79, t(849) = 5.20, p < 0.001 , d = 0.43” |  |

*Why E40_raw is the main estimate:* Main raw difference estimate reported in the supplementary table.

### E41 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Text complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_raw | main | Table S2, col Text complexity, row Δ (Rewrite submission - Human written) | Raw mean difference |  | 10.0 | 5.38 |  | 11.7 | 2.66 |  | 1.70 | 1.7 | mean_difference | points |  |  |  | < 0.001 | t(849) = 4.86 |  | p. 31 ✓ “Δ = 1.70, t(849) = 4.86, p < 0.001, d = 0.41” |  |
| E41_d | supporting | Table S2, col Text complexity, row Δ (Rewrite submission - Human written) | Cohen's d |  | 10.0 | 5.38 |  | 11.7 | 2.66 |  | 0.41 | 0.41 | standardized_difference | SDs |  |  |  | < 0.001 | t(849) = 4.86 |  | p. 31 ✓ “Δ = 1.70, t(849) = 4.86, p < 0.001, d = 0.41” |  |

*Why E41_raw is the main estimate:* Main raw difference estimate reported in the supplementary table.

### E42 — In Counterspeech writing task, Rewrite draft (AI rewriting) versus Human-only (control) on Text complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_raw | main | Table S2, col Text complexity, row Δ (Rewrite draft - Human written) | Raw mean difference |  | 10.0 | 5.38 |  | 9.92 | 4.05 |  | -0.08 | -0.08 | mean_difference | points |  |  | 0.969 |  | t(849) = -0.24 |  | p. 31 ✓ “Δ = -0.08, t(849) = -0.24, p =0.969, d = -0.02” |  |
| E42_d | supporting | Table S2, col Text complexity, row Δ (Rewrite draft - Human written) | Cohen's d |  | 10.0 | 5.38 |  | 9.92 | 4.05 |  | -0.02 | -0.02 | standardized_difference | SDs |  |  | 0.969 |  | t(849) = -0.24 |  | p. 31 ✓ “Δ = -0.08, t(849) = -0.24, p =0.969, d = -0.02” |  |

*Why E42_raw is the main estimate:* Main raw difference estimate reported in the supplementary table.

### E43 — In Counterspeech writing task, Guided AI co-writing (used elaboration-oriented functions) versus Guided AI co-writing (no elaboration-oriented functions) on Text complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_d | main | text | Cohen's d comparing actual use of elaboration features | 30 | 9.55 | 2.29 | 190 | 11.87 | 4.09 |  | 0.70 | 0.7 | standardized_difference | SDs |  | [0.34, 0.98] |  | <0.001 | t(59.75)=4.46 |  | p. 16 ✓ “higher in text complexity (M=11.87, SD=4.09 vs. M=9.55, SD=2.29; t(59.75)=4.46, p <0.001, Cohen’s d=0.70, 95% CI [0.34, 0.98])” |  |

*Why E43_d is the main estimate:* Main estimate reported in the text.

### E44 — In Counterspeech writing task, AI rewriting versus Rewrite draft (AI rewriting) on Message length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_raw | main | Table S2, col Message length, row Δ (Rewrite submission - Rewrite draft) | Raw mean difference |  | 54.6 | 38.4 |  | 90.7 | 32.0 |  | 36.14 | 36.14 | mean_difference | words |  |  |  | < 0.001 | t(849) = 12.22 |  | p. 31 ✓ “Δ = 36.14, t(849) = 12.22, p < 0.001 , d = 1.01” |  |
| E44_d | supporting | Table S2, col Message length, row Δ (Rewrite submission - Rewrite draft) | Cohen's d |  | 54.6 | 38.4 |  | 90.7 | 32.0 |  | 1.01 | 1.01 | standardized_difference | SDs |  |  |  | < 0.001 | t(849) = 12.22 |  | p. 31 ✓ “Δ = 36.14, t(849) = 12.22, p < 0.001 , d = 1.01” |  |

*Why E44_raw is the main estimate:* Main raw difference estimate reported in the supplementary table.

### E45 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Message length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_raw | main | Table S2, col Message length, row Δ (Rewrite submission - Human written) | Raw mean difference |  | 56.1 | 36.4 |  | 90.7 | 32.0 |  | 34.62 | 34.62 | mean_difference | words |  |  |  | < 0.001 | t(849) = 11.49 |  | p. 31 ✓ “Δ = 34.62, t(849) = 11.49, p < 0.001, d = 0.97” |  |
| E45_d | supporting | Table S2, col Message length, row Δ (Rewrite submission - Human written) | Cohen's d |  | 56.1 | 36.4 |  | 90.7 | 32.0 |  | 0.97 | 0.97 | standardized_difference | SDs |  |  |  | < 0.001 | t(849) = 11.49 |  | p. 31 ✓ “Δ = 34.62, t(849) = 11.49, p < 0.001, d = 0.97” |  |

*Why E45_raw is the main estimate:* Main raw difference estimate reported in the supplementary table.

### E46 — In Counterspeech writing task, Rewrite draft (AI rewriting) versus Human-only (control) on Message length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_raw | main | Table S2, col Message length, row Δ (Rewrite draft - Human written) | Raw mean difference |  | 56.1 | 36.4 |  | 54.6 | 38.4 |  | -1.52 | -1.52 | mean_difference | words |  |  | 0.869 |  | t(849) = -0.50 |  | p. 31 ✓ “Δ = -1.52, t(849) = -0.50, p = 0.869, d = -0.04” |  |
| E46_d | supporting | Table S2, col Message length, row Δ (Rewrite draft - Human written) | Cohen's d |  | 56.1 | 36.4 |  | 54.6 | 38.4 |  | -0.04 | -0.04 | standardized_difference | SDs |  |  | 0.869 |  | t(849) = -0.50 |  | p. 31 ✓ “Δ = -1.52, t(849) = -0.50, p = 0.869, d = -0.04” |  |

*Why E46_raw is the main estimate:* Main raw difference estimate reported in the supplementary table.

### E47 — In Counterspeech writing task, Guided AI co-writing (used elaboration-oriented functions) versus Guided AI co-writing (no elaboration-oriented functions) on Message length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_d | main | text | Cohen's d comparing actual use of elaboration features | 30 | 63.59 | 23.32 | 190 | 78.38 | 34.83 |  | 0.50 | 0.5 | standardized_difference | SDs |  | [0.18, 0.83] |  | <0.01 | t(49.5)=2.95 |  | p. 16 ✓ “Messages from sessions that used any elaboration-oriented functions were longer (M=78.38, SD=34.83) than those from sessions that did not (M=63.59, SD=23.32; t(49.5)=2.95, p <0.01, Cohen’s d=0.50, 95% CI [0.18, 0.83])” |  |

*Why E47_d is the main estimate:* Main estimate reported in the text.

### E48 — In Counterspeech writing task, AI rewriting versus Rewrite draft (AI rewriting) on Analytical thinking.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_raw | main | Table S2, col Analytical thinking, row Δ (Rewrite submission - Rewrite draft) | Raw mean difference |  | 42.5 | 28.8 |  | 63.0 | 25.7 |  | 20.49 | 20.49 | mean_difference | points |  |  |  | < 0.001 | t(849) = 8.88 |  | p. 31 ✓ “Δ = 20.49, t(849) = 8.88, p < 0.001 , d = 0.74” |  |
| E48_d | supporting | Table S2, col Analytical thinking, row Δ (Rewrite submission - Rewrite draft) | Cohen's d |  | 42.5 | 28.8 |  | 63.0 | 25.7 |  | 0.74 | 0.74 | standardized_difference | SDs |  |  |  | < 0.001 | t(849) = 8.88 |  | p. 31 ✓ “Δ = 20.49, t(849) = 8.88, p < 0.001 , d = 0.74” |  |

*Why E48_raw is the main estimate:* Main raw difference estimate reported in the supplementary table.

### E49 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Analytical thinking.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_raw | main | Table S2, col Analytical thinking, row Δ (Rewrite submission - Human written) | Raw mean difference |  | 40.0 | 28.9 |  | 63.0 | 25.7 |  | 23.00 | 23.0 | mean_difference | points |  |  |  | <0.001 | t(849) = 9.78 |  | p. 31 ✓ “Δ = 23.00, t(849) = 9.78, p <0.001, d = 0.83” |  |
| E49_d | supporting | Table S2, col Analytical thinking, row Δ (Rewrite submission - Human written) | Cohen's d |  | 40.0 | 28.9 |  | 63.0 | 25.7 |  | 0.83 | 0.83 | standardized_difference | SDs |  |  |  | <0.001 | t(849) = 9.78 |  | p. 31 ✓ “Δ = 23.00, t(849) = 9.78, p <0.001, d = 0.83” |  |

*Why E49_raw is the main estimate:* Main raw difference estimate reported in the supplementary table.

### E50 — In Counterspeech writing task, Rewrite draft (AI rewriting) versus Human-only (control) on Analytical thinking.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_raw | main | Table S2, col Analytical thinking, row Δ (Rewrite draft - Human written) | Raw mean difference |  | 40.0 | 28.9 |  | 42.5 | 28.8 |  | 2.51 | 2.51 | mean_difference | points |  |  | 0.534 |  | t(849) = 1.07 |  | p. 31 ✓ “Δ = 2.51, t(849) = 1.07, p = 0.534, d = 0.09” |  |
| E50_d | supporting | Table S2, col Analytical thinking, row Δ (Rewrite draft - Human written) | Cohen's d |  | 40.0 | 28.9 |  | 42.5 | 28.8 |  | 0.09 | 0.09 | standardized_difference | SDs |  |  | 0.534 |  | t(849) = 1.07 |  | p. 31 ✓ “Δ = 2.51, t(849) = 1.07, p = 0.534, d = 0.09” |  |

*Why E50_raw is the main estimate:* Main raw difference estimate reported in the supplementary table.

### E51 — In Counterspeech writing task, Guided AI co-writing (used elaboration-oriented functions) versus Guided AI co-writing (no elaboration-oriented functions) on Analytical thinking.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_d | main | text | Cohen's d comparing actual use of elaboration features | 30 | 60.08 | 28.19 | 190 | 62.21 | 25.08 |  | 0.08 | 0.08 | standardized_difference | SDs |  | [-0.32, 0.5] | 0.7 |  | t(35.1)=0.38 |  | p. 16 ✓ “The two groups did not differ in analytical thinking (M=62.21, SD=25.08; vs. M=60.08, SD=28.19; t(35.1)=0.38, p =0.70, Cohen’s d=0.08, 95% CI [-0.32, 0.50]).” |  |

*Why E51_d is the main estimate:* Main estimate reported in the text.

### E52 — In Counterspeech writing task, AI rewriting versus Rewrite draft (AI rewriting) on Information density.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_raw | main | Table S2, col Information density, row Δ (Rewrite submission - Rewrite draft) | Raw mean difference |  | 2.5 | 1.89 |  | 4.01 | 1.88 |  | 1.51 | 1.51 | mean_difference | claims |  |  |  | < 0.001 | t(836) = 9.51 |  | p. 31 ✓ “Δ = 1.51, t(836) = 9.51, p < 0.001 , d = 0.80” |  |
| E52_d | supporting | Table S2, col Information density, row Δ (Rewrite submission - Rewrite draft) | Cohen's d |  | 2.5 | 1.89 |  | 4.01 | 1.88 |  | 0.80 | 0.8 | standardized_difference | SDs |  |  |  | < 0.001 | t(836) = 9.51 |  | p. 31 ✓ “Δ = 1.51, t(836) = 9.51, p < 0.001 , d = 0.80” |  |

*Why E52_raw is the main estimate:* Main raw difference estimate reported in the supplementary table.

### E53 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Information density.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_raw | main | Table S2, col Information density, row Δ (Rewrite submission - Human written) | Raw mean difference |  | 2.62 | 1.92 |  | 4.01 | 1.88 |  | 1.39 | 1.39 | mean_difference | claims |  |  |  | < 0.001 | t(836) = 8.59 |  | p. 31 ✓ “Δ = 1.39, t(836) = 8.59, p < 0.001 , d = 0.73” |  |
| E53_d | supporting | Table S2, col Information density, row Δ (Rewrite submission - Human written) | Cohen's d |  | 2.62 | 1.92 |  | 4.01 | 1.88 |  | 0.73 | 0.73 | standardized_difference | SDs |  |  |  | < 0.001 | t(836) = 8.59 |  | p. 31 ✓ “Δ = 1.39, t(836) = 8.59, p < 0.001 , d = 0.73” |  |

*Why E53_raw is the main estimate:* Main raw difference estimate reported in the supplementary table.

### E54 — In Counterspeech writing task, Rewrite draft (AI rewriting) versus Human-only (control) on Information density.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_raw | main | Table S2, col Information density, row Δ (Rewrite draft - Human written) | Raw mean difference |  | 2.62 | 1.92 |  | 2.5 | 1.89 |  | -0.12 | -0.12 | mean_difference | claims |  |  | 0.745 |  | t(836) = -0.73 |  | p. 31 ✓ “Δ = -0.12, t(836) = -0.73, p = 0.745 , d = -0.06” |  |
| E54_d | supporting | Table S2, col Information density, row Δ (Rewrite draft - Human written) | Cohen's d |  | 2.62 | 1.92 |  | 2.5 | 1.89 |  | -0.06 | -0.06 | standardized_difference | SDs |  |  | 0.745 |  | t(836) = -0.73 |  | p. 31 ✓ “Δ = -0.12, t(836) = -0.73, p = 0.745 , d = -0.06” |  |

*Why E54_raw is the main estimate:* Main raw difference estimate reported in the supplementary table.

### E55 — In Counterspeech writing task, Guided AI co-writing (used elaboration-oriented functions) versus Guided AI co-writing (no elaboration-oriented functions) on Information density.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_d | main | text | Cohen's d comparing actual use of elaboration features | 30 | 2.52 | 1.62 | 190 | 3.33 | 2.0 |  | 0.45 | 0.45 | standardized_difference | SDs |  | [0.09, 0.79] | 0.03 |  | t(42.26)=2.44 |  | p. 16 ✓ “and higher in information density (M=3.33, SD=2.00 vs. M=2.52, SD=1.62; t(42.26)=2.44, p =0.03, Cohen’s d=0.45, 95% CI [0.09, 0.79]).” |  |

*Why E55_d is the main estimate:* Main estimate reported in the text.

### E56 — In Counterspeech writing task, AI co-writing (pooled) versus Human-only (control) on Cognitive writing burden.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_raw | main | text | Raw mean difference |  |  |  |  |  |  |  | -0.319 | -0.319 | mean_difference | points | 0.143 | [-0.637, -0.001] | 0.049 |  | t = -2.23 |  | p. 35 ✓ “AI co-writing significantly reduced both cognitive burden (Δ = -0.319 ± 0.143, 95% CI = [-0.637, -0.001], t = -2.23, p =0.049, d = -0.24)” |  |
| E56_d | supporting | text | Cohen's d |  |  |  |  |  |  |  | -0.24 | -0.24 | standardized_difference | SDs |  |  |  |  |  |  | p. 35 ✓ “AI co-writing significantly reduced both cognitive burden (Δ = -0.319 ± 0.143, 95% CI = [-0.637, -0.001], t = -2.23, p =0.049, d = -0.24)” |  |

*Why E56_raw is the main estimate:* Main raw difference estimate reported in the text.

### E57 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Cognitive writing burden.

*No estimate mapped.*

### E58 — In Counterspeech writing task, AI co-writing (pooled) versus Human-only (control) on Emotional writing burden.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_raw | main | text | Raw mean difference |  |  |  |  |  |  |  | -0.475 | -0.475 | mean_difference | points | 0.183 | [-0.883, -0.067] | 0.019 |  | t = -2.59 |  | p. 35 ✓ “and emotional burden (Δ = -0.475 ± 0.183, 95% CI = [-0.883, -0.067], t = -2.59, p = 0.019, d = -0.28) relative to the human-only condition.” |  |
| E58_d | supporting | text | Cohen's d |  |  |  |  |  |  |  | -0.28 | -0.28 | standardized_difference | SDs |  |  |  |  |  |  | p. 35 ✓ “and emotional burden (Δ = -0.475 ± 0.183, 95% CI = [-0.883, -0.067], t = -2.59, p = 0.019, d = -0.28) relative to the human-only condition.” |  |

*Why E58_raw is the main estimate:* Main raw difference estimate reported in the text.

### E59 — In Counterspeech writing task, AI rewriting versus Human-only (control) on Emotional writing burden.

*No estimate mapped.*

### Estimands without a number

- E7: Figure S1 displays bar charts without printed numerical labels for the estimates.
- E8: Figure S1 displays bar charts without printed numerical labels for the estimates.
- E9: Figure S1 displays bar charts without printed numerical labels for the estimates.
- E10: Figure S1 displays bar charts without printed numerical labels for the estimates.
- E11: Figure S1 displays bar charts without printed numerical labels for the estimates.
- E12: Figure S1 displays bar charts without printed numerical labels for the estimates.
- E37: The text states the main effect of AI-assisted writing condition was non-significant (p=0.462) for posting intention, but prints no pairwise contrast numbers between AI groups and the human-only control.
- E38: The text states the main effect of AI-assisted writing condition was non-significant (p=0.462) for posting intention, but prints no pairwise contrast numbers between AI groups and the human-only control.
- E39: The text states the main effect of AI-assisted writing condition was non-significant (p=0.462) for posting intention, but prints no pairwise contrast numbers between AI groups and the human-only control.
- E57: The text states AI rewriting did not significantly differ from human-only writing in cognitive burden (p>0.05) but prints no contrast numbers, and Figure S3 contains no printed numbers.
- E59: The text states AI rewriting did not significantly differ from human-only writing in emotional burden (p>0.05) but prints no contrast numbers, and Figure S3 contains no printed numbers.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, row Perceived effectiveness, column Statistical Post Estimate: association between perceived effectiveness and posting intention for statistical posts
- Table S3, row Text complexity, column Indirect effect (ab): indirect effect of text complexity on posting intention through perceived effectiveness
- Figure 3, Bar charts: relative importance of predictors for posting intention
- Table 1, row Omnibus ANOVA, column Perceived effectiveness: overall effect of writing condition on perceived effectiveness
- text, page 8: main effect of evidence type on posting willingness

*Pass c was asked in 2 request(s) of 29, 30 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 519 (p. 21 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 19 ✓) |
| focus_topic | "other" [proposed: counterspeech effectiveness] (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The paper excluded 31 participants who were assigned to AI conditions but did not use the AI, leaving an analytic sample of 519." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "writing counterspeech messages" |
| task_label | "writing_editing" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants wrote counterspeech to two posts: one statistical-based, one narrative-based." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-only (control)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 20 ✓) |
| sample_population | "participants recruited from Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 135 (p. 21 ✓) |
| arm_description | "Participants completed the task independently, without AI assistance." (p. 20 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 20 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Rewrite draft (AI rewriting)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 12 ✓) |
| sample_population | "participants in the AI rewriting condition" (p. 21 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 141 (p. 21 ✓) |
| arm_description | "Initial draft composed independently by participants before receiving AI assistance." (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 20 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Guided AI co-writing (no elaboration-oriented functions)" |
| is_baseline | true |
| control_type | "other" (p. 15 ✓) |
| sample_population | "chat sessions that did not use elaboration-oriented functions" (p. 15 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 30 (p. 15 ✓) |
| arm_description | "Chat sessions in the guided AI co-writing condition that did not use the elaboration-oriented functions." (p. 15 ✓) |
| arm_notes | "Unit of n is chat sessions, not participants, for this specific within-condition split." |
| ai_model | "Google’s Gemini language model (gemini-3-flash-preview)" (p. 20 ✓) |
| ai_role | "other" [proposed: guided AI functions] (p. 20 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 20 ✓) |
| ai_measure | "experimental_access" (p. 20 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Guided AI co-writing" |
| is_baseline | false |
| control_type | null (p. 20 ✓) |
| sample_population | "participants in the guided AI co-writing condition" (p. 21 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 119 (p. 21 ✓) |
| arm_description | "Participants had access to four predefined AI functions during drafting which provided structured writing assistance." (p. 20 ✓) |
| arm_notes | null |
| ai_model | "Google’s Gemini language model (gemini-3-flash-preview)" (p. 20 ✓) |
| ai_role | "other" [proposed: guided AI functions] (p. 20 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 20 ✓) |
| ai_measure | "experimental_access" (p. 20 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Guided AI co-writing (used elaboration-oriented functions)" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "chat sessions that used elaboration-oriented functions" (p. 15 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 190 (p. 15 ✓) |
| arm_description | "Chat sessions in the guided AI co-writing condition that used elaboration-oriented functions." (p. 15 ✓) |
| arm_notes | "Unit of n is chat sessions." |
| ai_model | "Google’s Gemini language model (gemini-3-flash-preview)" (p. 20 ✓) |
| ai_role | "other" [proposed: guided AI functions] (p. 20 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 20 ✓) |
| ai_measure | "experimental_access" (p. 20 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Unguided AI co-writing" |
| is_baseline | false |
| control_type | null (p. 20 ✓) |
| sample_population | "participants in the unguided AI co-writing condition" (p. 21 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 123 (p. 21 ✓) |
| arm_description | "Participants interacted with the assistant through open-ended prompts to receive assistance during drafting." (p. 20 ✓) |
| arm_notes | null |
| ai_model | "Google’s Gemini language model (gemini-3-flash-preview)" (p. 20 ✓) |
| ai_role | "open_ended_assistance" (p. 20 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 20 ✓) |
| ai_measure | "experimental_access" (p. 20 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "AI rewriting" |
| is_baseline | false |
| control_type | null (p. 20 ✓) |
| sample_population | "participants in the AI rewriting condition" (p. 21 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 141 (p. 21 ✓) |
| arm_description | "Assistance became available only after participants had composed an initial draft on their own, allowing them to refine and polish it." (p. 20 ✓) |
| arm_notes | null |
| ai_model | "Google’s Gemini language model (gemini-3-flash-preview)" (p. 20 ✓) |
| ai_role | "ai_review" (p. 20 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 20 ✓) |
| ai_measure | "experimental_access" (p. 20 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "AI co-writing (pooled)" |
| is_baseline | false |
| control_type | null (p. 35 ✓) |
| sample_population | "participants in the AI co-writing conditions" (p. 35 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 35 ✓) |
| arm_description | "Pooled condition combining guided and unguided AI co-writing." (p. 35 ✓) |
| arm_notes | null |
| ai_model | "Google’s Gemini language model (gemini-3-flash-preview)" (p. 20 ✓) |
| ai_role | "other" [proposed: pooled assistance types] (p. 35 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 35 ✓) |
| ai_measure | "experimental_access" (p. 20 ✓) |

## The assembled record and its checks

1 task(s), 8 arm(s), 98 result row(s) (27 reference-arm rows, 75 marked main). Quotes found: 283/283.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Perceived message effectiveness | full sample |  | reference | ✓ |  | 5.69 | 1.03 |  |  |  | Table 1, col Perceived effectiveness, row Δ (Guided AI co-writing - Human-only) |
| T1 | T1 | C | Perceived message effectiveness | full sample |  | main | ✓ |  | 6.07 | 0.77 | 0.39 |  | < 0.001 | Table 1, col Perceived effectiveness, row Δ (Guided AI co-writing - Human-only) |
| T1 | T1 | C | Perceived message effectiveness | full sample |  | supporting |  |  | 6.07 | 0.77 | 0.46 |  |  | Table 1, col Perceived effectiveness, row Δ (Guided AI co-writing - Human-only) |
| T1 | T3 | C | Perceived message effectiveness | full sample |  | main | ✓ |  | 5.98 | 0.8 | 0.29 |  | < 0.001 | Table 1, col Perceived effectiveness, row Δ (Unguided AI co-writing - Human-only) |
| T1 | T3 | C | Perceived message effectiveness | full sample |  | supporting |  |  | 5.98 | 0.8 | 0.34 |  |  | Table 1, col Perceived effectiveness, row Δ (Unguided AI co-writing - Human-only) |
| T1 | T4 | C | Perceived message effectiveness | full sample |  | main | ✓ |  | 6.16 | 0.76 | 0.48 |  | < 0.001 | Table 1, col Perceived effectiveness, row Δ (AI rewriting - Human-only) |
| T1 | T4 | C | Perceived message effectiveness | full sample |  | supporting |  |  | 6.16 | 0.76 | 0.56 |  |  | Table 1, col Perceived effectiveness, row Δ (AI rewriting - Human-only) |
| T1 | T3 |  | Perceived message effectiveness | full sample |  | reference | ✓ |  | 5.98 | 0.8 |  |  |  | Table 1, col Perceived effectiveness, row Guided AI co-writing |
| T1 | T1 | T3 | Perceived message effectiveness | full sample |  | main | ✓ |  | 6.07 | 0.77 |  |  |  | Table 1, col Perceived effectiveness, row Guided AI co-writing |
| T1 | T4 |  | Perceived message effectiveness | full sample |  | reference | ✓ |  | 6.16 | 0.76 |  |  |  | Table 1, col Perceived effectiveness, row Guided AI co-writing |
| T1 | T1 | T4 | Perceived message effectiveness | full sample |  | main | ✓ |  | 6.07 | 0.77 |  |  |  | Table 1, col Perceived effectiveness, row Guided AI co-writing |
| T1 | T3 | T4 | Perceived message effectiveness | full sample |  | main | ✓ |  | 5.98 | 0.8 |  |  |  | Table 1, col Perceived effectiveness, row Unguided AI co-writing |
| T1 | C |  | Perceived authentic tone | full sample |  | reference | ✓ |  | 6.28 | 1.0 |  |  |  | Table 1, col Perceived authentic tone, row Δ (Guided AI co-writing - Human-only) |
| T1 | T1 | C | Perceived authentic tone | full sample |  | main | ✓ |  | 5.77 | 1.34 | -0.51 |  | < 0.001 | Table 1, col Perceived authentic tone, row Δ (Guided AI co-writing - Human-only) |
| T1 | T1 | C | Perceived authentic tone | full sample |  | supporting |  |  | 5.77 | 1.34 | -0.400 |  |  | Table 1, col Perceived authentic tone, row Δ (Guided AI co-writing - Human-only) |
| T1 | T3 | C | Perceived authentic tone | full sample |  | main | ✓ |  | 5.83 | 1.34 | -0.46 |  | < 0.001 | Table 1, col Perceived authentic tone, row Δ (Unguided AI co-writing - Human-only) |
| T1 | T3 | C | Perceived authentic tone | full sample |  | supporting |  |  | 5.83 | 1.34 | -0.36 |  |  | Table 1, col Perceived authentic tone, row Δ (Unguided AI co-writing - Human-only) |
| T1 | T4 | C | Perceived authentic tone | full sample |  | main | ✓ |  | 5.74 | 1.36 | -0.54 |  | <0.001 | Table 1, col Perceived authentic tone, row Δ (AI rewriting - Human-only) |
| T1 | T4 | C | Perceived authentic tone | full sample |  | supporting |  |  | 5.74 | 1.36 | -0.43 |  |  | Table 1, col Perceived authentic tone, row Δ (AI rewriting - Human-only) |
| T1 | T3 |  | Perceived authentic tone | full sample |  | reference | ✓ |  | 5.83 | 1.34 |  |  |  | Table 1, col Perceived authentic tone, row Guided AI co-writing |
| T1 | T1 | T3 | Perceived authentic tone | full sample |  | main | ✓ |  | 5.77 | 1.34 |  |  |  | Table 1, col Perceived authentic tone, row Guided AI co-writing |
| T1 | T4 |  | Perceived authentic tone | full sample |  | reference | ✓ |  | 5.74 | 1.36 |  |  |  | Table 1, col Perceived authentic tone, row Guided AI co-writing |
| T1 | T1 | T4 | Perceived authentic tone | full sample |  | main | ✓ |  | 5.77 | 1.34 |  |  |  | Table 1, col Perceived authentic tone, row Guided AI co-writing |
| T1 | T3 | T4 | Perceived authentic tone | full sample |  | main | ✓ |  | 5.83 | 1.34 |  |  |  | Table 1, col Perceived authentic tone, row Unguided AI co-writing |
| T1 | C |  | Perceived authentic tone | statistical post |  | reference | ✓ |  |  |  |  |  |  | Table S1, col Perceived authentic tone Δ [95% CI], row Guided AI co-writing |
| T1 | T1 | C | Perceived authentic tone | statistical post |  | main | ✓ |  |  |  | -0.60 |  | <0.001 | Table S1, col Perceived authentic tone Δ [95% CI], row Guided AI co-writing |
| T1 | T3 | C | Perceived authentic tone | statistical post |  | main | ✓ |  |  |  | -0.79 |  | <0.001 | Table S1, col Perceived authentic tone Δ [95% CI], row Unguided AI co-writing |
| T1 | T4 | C | Perceived authentic tone | statistical post |  | main | ✓ |  |  |  | -0.73 |  | <0.001 | Table S1, col Perceived authentic tone Δ [95% CI], row AI rewriting |
| T1 | C |  | Perceived authentic tone | narrative post |  | reference | ✓ |  |  |  |  |  |  | Table S1, col Perceived authentic tone Δ [95% CI], row Guided AI co-writing |
| T1 | T1 | C | Perceived authentic tone | narrative post |  | main | ✓ |  |  |  | -0.42 |  | 0.024 | Table S1, col Perceived authentic tone Δ [95% CI], row Guided AI co-writing |
| T1 | T3 | C | Perceived authentic tone | narrative post |  | main | ✓ |  |  |  | -0.13 |  | 0.725 | Table S1, col Perceived authentic tone Δ [95% CI], row Unguided AI co-writing |
| T1 | T4 | C | Perceived authentic tone | narrative post |  | main | ✓ |  |  |  | -0.36 |  | 0.047 | Table S1, col Perceived authentic tone Δ [95% CI], row AI rewriting |
| T1 | C |  | Perceived authentic thoughts | full sample |  | reference | ✓ |  | 6.35 | 1.06 |  |  |  | Table 1, col Perceived authentic thoughts, row Δ (Guided AI co-writing - Human-only) |
| T1 | T1 | C | Perceived authentic thoughts | full sample |  | main | ✓ |  | 6.24 | 1.03 | -0.12 |  | 0.68 | Table 1, col Perceived authentic thoughts, row Δ (Guided AI co-writing - Human-only) |
| T1 | T1 | C | Perceived authentic thoughts | full sample |  | supporting |  |  | 6.24 | 1.03 | -0.10 |  |  | Table 1, col Perceived authentic thoughts, row Δ (Guided AI co-writing - Human-only) |
| T1 | T3 | C | Perceived authentic thoughts | full sample |  | main | ✓ |  | 5.91 | 1.4 | -0.45 |  | <0.01 | Table 1, col Perceived authentic thoughts, row Δ (Unguided AI co-writing - Human-only) |
| T1 | T3 | C | Perceived authentic thoughts | full sample |  | supporting |  |  | 5.91 | 1.4 | -0.38 |  |  | Table 1, col Perceived authentic thoughts, row Δ (Unguided AI co-writing - Human-only) |
| T1 | T4 | C | Perceived authentic thoughts | full sample |  | main | ✓ |  | 6.18 | 1.22 | -0.17 |  | 0.39 | Table 1, col Perceived authentic thoughts, row Δ (AI rewriting - Human-only) |
| T1 | T4 | C | Perceived authentic thoughts | full sample |  | supporting |  |  | 6.18 | 1.22 | -0.14 |  |  | Table 1, col Perceived authentic thoughts, row Δ (AI rewriting - Human-only) |
| T1 | T3 |  | Perceived authentic thoughts | full sample |  | reference | ✓ |  | 5.91 | 1.4 |  |  |  | Table 1, col Perceived authentic thoughts, row Guided AI co-writing |
| T1 | T1 | T3 | Perceived authentic thoughts | full sample |  | main | ✓ |  | 6.24 | 1.03 |  |  |  | Table 1, col Perceived authentic thoughts, row Guided AI co-writing |
| T1 | T4 |  | Perceived authentic thoughts | full sample |  | reference | ✓ |  | 6.18 | 1.22 |  |  |  | Table 1, col Perceived authentic thoughts, row Guided AI co-writing |
| T1 | T1 | T4 | Perceived authentic thoughts | full sample |  | main | ✓ |  | 6.24 | 1.03 |  |  |  | Table 1, col Perceived authentic thoughts, row Guided AI co-writing |
| T1 | T3 | T4 | Perceived authentic thoughts | full sample |  | main | ✓ |  | 5.91 | 1.4 |  |  |  | Table 1, col Perceived authentic thoughts, row Unguided AI co-writing |
| T1 | C |  | Perceived authentic thoughts | statistical post |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Statistical, col Perceived authentic thoughts Δ [95% CI], row Guided AI co-writing |
| T1 | T1 | C | Perceived authentic thoughts | statistical post |  | main | ✓ |  |  |  | -0.26 |  | 0.188 | Table S1, panel Statistical, col Perceived authentic thoughts Δ [95% CI], row Guided AI co-writing |
| T1 | T3 | C | Perceived authentic thoughts | statistical post |  | main | ✓ |  |  |  | -0.67 |  | <0.001 | Table S1, panel Statistical, col Perceived authentic thoughts Δ [95% CI], row Unguided AI co-writing |
| T1 | T4 | C | Perceived authentic thoughts | statistical post |  | main | ✓ |  |  |  | -0.27 |  | 0.141 | Table S1, panel Statistical, col Perceived authentic thoughts Δ [95% CI], row AI rewriting |
| T1 | C |  | Perceived authentic thoughts | narrative post |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Narrative, col Perceived authentic thoughts Δ [95% CI], row Guided AI co-writing |
| T1 | T1 | C | Perceived authentic thoughts | narrative post |  | main | ✓ |  |  |  | 0.02 |  | 0.99 | Table S1, panel Narrative, col Perceived authentic thoughts Δ [95% CI], row Guided AI co-writing |
| T1 | T3 | C | Perceived authentic thoughts | narrative post |  | main | ✓ |  |  |  | -0.23 |  | 0.272 | Table S1, panel Narrative, col Perceived authentic thoughts Δ [95% CI], row Unguided AI co-writing |
| T1 | T4 | C | Perceived authentic thoughts | narrative post |  | main | ✓ |  |  |  | -0.07 |  | 0.9 | Table S1, panel Narrative, col Perceived authentic thoughts Δ [95% CI], row AI rewriting |
| T1 | C2 |  | Text complexity | full sample |  | reference | ✓ |  | 9.92 | 4.05 |  |  |  | Table S2, col Text complexity, row Δ (Rewrite submission - Rewrite draft) |
| T1 | T4 | C2 | Text complexity | full sample |  | main | ✓ |  | 11.7 | 2.66 | 1.79 |  | < 0.001 | Table S2, col Text complexity, row Δ (Rewrite submission - Rewrite draft) |
| T1 | T4 | C2 | Text complexity | full sample |  | supporting |  |  | 11.7 | 2.66 | 0.43 |  | < 0.001 | Table S2, col Text complexity, row Δ (Rewrite submission - Rewrite draft) |
| T1 | C |  | Text complexity | full sample |  | reference | ✓ |  | 10.0 | 5.38 |  |  |  | Table S2, col Text complexity, row Δ (Rewrite submission - Human written) |
| T1 | T4 | C | Text complexity | full sample |  | main | ✓ |  | 11.7 | 2.66 | 1.70 |  | < 0.001 | Table S2, col Text complexity, row Δ (Rewrite submission - Human written) |
| T1 | T4 | C | Text complexity | full sample |  | supporting |  |  | 11.7 | 2.66 | 0.41 |  | < 0.001 | Table S2, col Text complexity, row Δ (Rewrite submission - Human written) |
| T1 | C2 | C | Text complexity | full sample |  | main | ✓ |  | 9.92 | 4.05 | -0.08 |  | 0.969 | Table S2, col Text complexity, row Δ (Rewrite draft - Human written) |
| T1 | C2 | C | Text complexity | full sample |  | supporting |  |  | 9.92 | 4.05 | -0.02 |  | 0.969 | Table S2, col Text complexity, row Δ (Rewrite draft - Human written) |
| T1 | C3 |  | Text complexity | full sample |  | reference | ✓ | 30 | 9.55 | 2.29 |  |  |  | text |
| T1 | T2 | C3 | Text complexity | full sample |  | main | ✓ | 190 | 11.87 | 4.09 | 0.70 |  | <0.001 | text |
| T1 | C2 |  | Message length | full sample |  | reference | ✓ |  | 54.6 | 38.4 |  |  |  | Table S2, col Message length, row Δ (Rewrite submission - Rewrite draft) |
| T1 | T4 | C2 | Message length | full sample |  | main | ✓ |  | 90.7 | 32.0 | 36.14 |  | < 0.001 | Table S2, col Message length, row Δ (Rewrite submission - Rewrite draft) |
| T1 | T4 | C2 | Message length | full sample |  | supporting |  |  | 90.7 | 32.0 | 1.01 |  | < 0.001 | Table S2, col Message length, row Δ (Rewrite submission - Rewrite draft) |
| T1 | C |  | Message length | full sample |  | reference | ✓ |  | 56.1 | 36.4 |  |  |  | Table S2, col Message length, row Δ (Rewrite submission - Human written) |
| T1 | T4 | C | Message length | full sample |  | main | ✓ |  | 90.7 | 32.0 | 34.62 |  | < 0.001 | Table S2, col Message length, row Δ (Rewrite submission - Human written) |
| T1 | T4 | C | Message length | full sample |  | supporting |  |  | 90.7 | 32.0 | 0.97 |  | < 0.001 | Table S2, col Message length, row Δ (Rewrite submission - Human written) |
| T1 | C2 | C | Message length | full sample |  | main | ✓ |  | 54.6 | 38.4 | -1.52 |  | 0.869 | Table S2, col Message length, row Δ (Rewrite draft - Human written) |
| T1 | C2 | C | Message length | full sample |  | supporting |  |  | 54.6 | 38.4 | -0.04 |  | 0.869 | Table S2, col Message length, row Δ (Rewrite draft - Human written) |
| T1 | C3 |  | Message length | full sample |  | reference | ✓ | 30 | 63.59 | 23.32 |  |  |  | text |
| T1 | T2 | C3 | Message length | full sample |  | main | ✓ | 190 | 78.38 | 34.83 | 0.50 |  | <0.01 | text |
| T1 | C2 |  | Analytical thinking | full sample |  | reference | ✓ |  | 42.5 | 28.8 |  |  |  | Table S2, col Analytical thinking, row Δ (Rewrite submission - Rewrite draft) |
| T1 | T4 | C2 | Analytical thinking | full sample |  | main | ✓ |  | 63.0 | 25.7 | 20.49 |  | < 0.001 | Table S2, col Analytical thinking, row Δ (Rewrite submission - Rewrite draft) |
| T1 | T4 | C2 | Analytical thinking | full sample |  | supporting |  |  | 63.0 | 25.7 | 0.74 |  | < 0.001 | Table S2, col Analytical thinking, row Δ (Rewrite submission - Rewrite draft) |
| T1 | C |  | Analytical thinking | full sample |  | reference | ✓ |  | 40.0 | 28.9 |  |  |  | Table S2, col Analytical thinking, row Δ (Rewrite submission - Human written) |
| T1 | T4 | C | Analytical thinking | full sample |  | main | ✓ |  | 63.0 | 25.7 | 23.00 |  | <0.001 | Table S2, col Analytical thinking, row Δ (Rewrite submission - Human written) |
| T1 | T4 | C | Analytical thinking | full sample |  | supporting |  |  | 63.0 | 25.7 | 0.83 |  | <0.001 | Table S2, col Analytical thinking, row Δ (Rewrite submission - Human written) |
| T1 | C2 | C | Analytical thinking | full sample |  | main | ✓ |  | 42.5 | 28.8 | 2.51 |  | 0.534 | Table S2, col Analytical thinking, row Δ (Rewrite draft - Human written) |
| T1 | C2 | C | Analytical thinking | full sample |  | supporting |  |  | 42.5 | 28.8 | 0.09 |  | 0.534 | Table S2, col Analytical thinking, row Δ (Rewrite draft - Human written) |
| T1 | C3 |  | Analytical thinking | full sample |  | reference | ✓ | 30 | 60.08 | 28.19 |  |  |  | text |
| T1 | T2 | C3 | Analytical thinking | full sample |  | main | ✓ | 190 | 62.21 | 25.08 | 0.08 |  | 0.7 | text |
| T1 | C2 |  | Information density | full sample |  | reference | ✓ |  | 2.5 | 1.89 |  |  |  | Table S2, col Information density, row Δ (Rewrite submission - Rewrite draft) |
| T1 | T4 | C2 | Information density | full sample |  | main | ✓ |  | 4.01 | 1.88 | 1.51 |  | < 0.001 | Table S2, col Information density, row Δ (Rewrite submission - Rewrite draft) |
| T1 | T4 | C2 | Information density | full sample |  | supporting |  |  | 4.01 | 1.88 | 0.80 |  | < 0.001 | Table S2, col Information density, row Δ (Rewrite submission - Rewrite draft) |
| T1 | C |  | Information density | full sample |  | reference | ✓ |  | 2.62 | 1.92 |  |  |  | Table S2, col Information density, row Δ (Rewrite submission - Human written) |
| T1 | T4 | C | Information density | full sample |  | main | ✓ |  | 4.01 | 1.88 | 1.39 |  | < 0.001 | Table S2, col Information density, row Δ (Rewrite submission - Human written) |
| T1 | T4 | C | Information density | full sample |  | supporting |  |  | 4.01 | 1.88 | 0.73 |  | < 0.001 | Table S2, col Information density, row Δ (Rewrite submission - Human written) |
| T1 | C2 | C | Information density | full sample |  | main | ✓ |  | 2.5 | 1.89 | -0.12 |  | 0.745 | Table S2, col Information density, row Δ (Rewrite draft - Human written) |
| T1 | C2 | C | Information density | full sample |  | supporting |  |  | 2.5 | 1.89 | -0.06 |  | 0.745 | Table S2, col Information density, row Δ (Rewrite draft - Human written) |
| T1 | C3 |  | Information density | full sample |  | reference | ✓ | 30 | 2.52 | 1.62 |  |  |  | text |
| T1 | T2 | C3 | Information density | full sample |  | main | ✓ | 190 | 3.33 | 2.0 | 0.45 |  | 0.03 | text |
| T1 | C |  | Cognitive writing burden | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T5 | C | Cognitive writing burden | full sample |  | main | ✓ |  |  |  | -0.319 | 0.143 | 0.049 | text |
| T1 | T5 | C | Cognitive writing burden | full sample |  | supporting |  |  |  |  | -0.24 |  |  | text |
| T1 | C |  | Emotional writing burden | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T5 | C | Emotional writing burden | full sample |  | main | ✓ |  |  |  | -0.475 | 0.183 | 0.019 | text |
| T1 | T5 | C | Emotional writing burden | full sample |  | supporting |  |  |  |  | -0.28 |  |  | text |

### Checks: 108 failing, 434 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 519 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 141 does not appear in its quote
- **fail** `tasks[0].arms[3].n_arm` number_not_in_quote: n_arm = 119 does not appear in its quote
- **fail** `tasks[0].arms[5].n_arm` number_not_in_quote: n_arm = 123 does not appear in its quote
- **fail** `tasks[0].arms[6].n_arm` number_not_in_quote: n_arm = 141 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 6.07 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 0.77 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 6.07 does not appear in its quote
- **fail** `tasks[0].results[2].stats:sd` number_not_in_quote: sd = 0.77 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 5.98 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 0.8 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 5.98 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 0.8 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 6.16 does not appear in its quote
- **fail** `tasks[0].results[5].stats:sd` number_not_in_quote: sd = 0.76 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 6.16 does not appear in its quote
- **fail** `tasks[0].results[6].stats:sd` number_not_in_quote: sd = 0.76 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 5.77 does not appear in its quote
- **fail** `tasks[0].results[13].stats:sd` number_not_in_quote: sd = 1.34 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 5.77 does not appear in its quote
- **fail** `tasks[0].results[14].stats:sd` number_not_in_quote: sd = 1.34 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 5.83 does not appear in its quote
- **fail** `tasks[0].results[15].stats:sd` number_not_in_quote: sd = 1.34 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 5.83 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 1.34 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 5.74 does not appear in its quote
- **fail** `tasks[0].results[17].stats:sd` number_not_in_quote: sd = 1.36 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 5.74 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 1.36 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = 6.24 does not appear in its quote
- **fail** `tasks[0].results[33].stats:sd` number_not_in_quote: sd = 1.03 does not appear in its quote
- **fail** `tasks[0].results[34].stats:mean` number_not_in_quote: mean = 6.24 does not appear in its quote
- **fail** `tasks[0].results[34].stats:sd` number_not_in_quote: sd = 1.03 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 5.91 does not appear in its quote
- **fail** `tasks[0].results[35].stats:sd` number_not_in_quote: sd = 1.4 does not appear in its quote
- **fail** `tasks[0].results[36].stats:mean` number_not_in_quote: mean = 5.91 does not appear in its quote
- **fail** `tasks[0].results[36].stats:sd` number_not_in_quote: sd = 1.4 does not appear in its quote
- **fail** `tasks[0].results[37].stats:mean` number_not_in_quote: mean = 6.18 does not appear in its quote
- **fail** `tasks[0].results[37].stats:sd` number_not_in_quote: sd = 1.22 does not appear in its quote
- **fail** `tasks[0].results[38].stats:mean` number_not_in_quote: mean = 6.18 does not appear in its quote
- **fail** `tasks[0].results[38].stats:sd` number_not_in_quote: sd = 1.22 does not appear in its quote
- **fail** `tasks[0].results[52].stats:mean` number_not_in_quote: mean = 9.92 does not appear in its quote
- **fail** `tasks[0].results[52].stats:sd` number_not_in_quote: sd = 4.05 does not appear in its quote
- **fail** `tasks[0].results[53].stats:mean` number_not_in_quote: mean = 11.7 does not appear in its quote
- **fail** `tasks[0].results[53].stats:sd` number_not_in_quote: sd = 2.66 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 11.7 does not appear in its quote
- **fail** `tasks[0].results[54].stats:sd` number_not_in_quote: sd = 2.66 does not appear in its quote
- **fail** `tasks[0].results[55].stats:mean` number_not_in_quote: mean = 10.0 does not appear in its quote
- **fail** `tasks[0].results[55].stats:sd` number_not_in_quote: sd = 5.38 does not appear in its quote
- **fail** `tasks[0].results[56].stats:mean` number_not_in_quote: mean = 11.7 does not appear in its quote
- **fail** `tasks[0].results[56].stats:sd` number_not_in_quote: sd = 2.66 does not appear in its quote
- **fail** `tasks[0].results[57].stats:mean` number_not_in_quote: mean = 11.7 does not appear in its quote
- **fail** `tasks[0].results[57].stats:sd` number_not_in_quote: sd = 2.66 does not appear in its quote
- **fail** `tasks[0].results[58].stats:mean` number_not_in_quote: mean = 9.92 does not appear in its quote
- **fail** `tasks[0].results[58].stats:sd` number_not_in_quote: sd = 4.05 does not appear in its quote
- **fail** `tasks[0].results[59].stats:mean` number_not_in_quote: mean = 9.92 does not appear in its quote
- **fail** `tasks[0].results[59].stats:sd` number_not_in_quote: sd = 4.05 does not appear in its quote
- **fail** `tasks[0].results[62].stats:mean` number_not_in_quote: mean = 54.6 does not appear in its quote
- **fail** `tasks[0].results[62].stats:sd` number_not_in_quote: sd = 38.4 does not appear in its quote
- **fail** `tasks[0].results[63].stats:mean` number_not_in_quote: mean = 90.7 does not appear in its quote
- **fail** `tasks[0].results[63].stats:sd` number_not_in_quote: sd = 32.0 does not appear in its quote
- **fail** `tasks[0].results[64].stats:mean` number_not_in_quote: mean = 90.7 does not appear in its quote
- **fail** `tasks[0].results[64].stats:sd` number_not_in_quote: sd = 32.0 does not appear in its quote
- **fail** `tasks[0].results[65].stats:mean` number_not_in_quote: mean = 56.1 does not appear in its quote
- **fail** `tasks[0].results[65].stats:sd` number_not_in_quote: sd = 36.4 does not appear in its quote
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = 90.7 does not appear in its quote
- **fail** `tasks[0].results[66].stats:sd` number_not_in_quote: sd = 32.0 does not appear in its quote
- **fail** `tasks[0].results[67].stats:mean` number_not_in_quote: mean = 90.7 does not appear in its quote
- **fail** `tasks[0].results[67].stats:sd` number_not_in_quote: sd = 32.0 does not appear in its quote
- **fail** `tasks[0].results[68].stats:mean` number_not_in_quote: mean = 54.6 does not appear in its quote
- **fail** `tasks[0].results[68].stats:sd` number_not_in_quote: sd = 38.4 does not appear in its quote
- **fail** `tasks[0].results[69].stats:mean` number_not_in_quote: mean = 54.6 does not appear in its quote
- **fail** `tasks[0].results[69].stats:sd` number_not_in_quote: sd = 38.4 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 42.5 does not appear in its quote
- **fail** `tasks[0].results[72].stats:sd` number_not_in_quote: sd = 28.8 does not appear in its quote
- **fail** `tasks[0].results[73].stats:mean` number_not_in_quote: mean = 63.0 does not appear in its quote
- **fail** `tasks[0].results[73].stats:sd` number_not_in_quote: sd = 25.7 does not appear in its quote
- **fail** `tasks[0].results[74].stats:mean` number_not_in_quote: mean = 63.0 does not appear in its quote
- **fail** `tasks[0].results[74].stats:sd` number_not_in_quote: sd = 25.7 does not appear in its quote
- **fail** `tasks[0].results[75].stats:mean` number_not_in_quote: mean = 40.0 does not appear in its quote
- **fail** `tasks[0].results[75].stats:sd` number_not_in_quote: sd = 28.9 does not appear in its quote
- **fail** `tasks[0].results[76].stats:mean` number_not_in_quote: mean = 63.0 does not appear in its quote
- **fail** `tasks[0].results[76].stats:sd` number_not_in_quote: sd = 25.7 does not appear in its quote
- **fail** `tasks[0].results[77].stats:mean` number_not_in_quote: mean = 63.0 does not appear in its quote
- **fail** `tasks[0].results[77].stats:sd` number_not_in_quote: sd = 25.7 does not appear in its quote
- **fail** `tasks[0].results[78].stats:mean` number_not_in_quote: mean = 42.5 does not appear in its quote
- **fail** `tasks[0].results[78].stats:sd` number_not_in_quote: sd = 28.8 does not appear in its quote
- **fail** `tasks[0].results[79].stats:mean` number_not_in_quote: mean = 42.5 does not appear in its quote
- **fail** `tasks[0].results[79].stats:sd` number_not_in_quote: sd = 28.8 does not appear in its quote
- **fail** `tasks[0].results[82].stats:mean` number_not_in_quote: mean = 2.5 does not appear in its quote
- **fail** `tasks[0].results[82].stats:sd` number_not_in_quote: sd = 1.89 does not appear in its quote
- **fail** `tasks[0].results[83].stats:mean` number_not_in_quote: mean = 4.01 does not appear in its quote
- **fail** `tasks[0].results[83].stats:sd` number_not_in_quote: sd = 1.88 does not appear in its quote
- **fail** `tasks[0].results[84].stats:mean` number_not_in_quote: mean = 4.01 does not appear in its quote
- **fail** `tasks[0].results[84].stats:sd` number_not_in_quote: sd = 1.88 does not appear in its quote
- **fail** `tasks[0].results[85].stats:mean` number_not_in_quote: mean = 2.62 does not appear in its quote
- **fail** `tasks[0].results[85].stats:sd` number_not_in_quote: sd = 1.92 does not appear in its quote
- **fail** `tasks[0].results[86].stats:mean` number_not_in_quote: mean = 4.01 does not appear in its quote
- **fail** `tasks[0].results[86].stats:sd` number_not_in_quote: sd = 1.88 does not appear in its quote
- **fail** `tasks[0].results[87].stats:mean` number_not_in_quote: mean = 4.01 does not appear in its quote
- **fail** `tasks[0].results[87].stats:sd` number_not_in_quote: sd = 1.88 does not appear in its quote
- **fail** `tasks[0].results[88].stats:mean` number_not_in_quote: mean = 2.5 does not appear in its quote
- **fail** `tasks[0].results[88].stats:sd` number_not_in_quote: sd = 1.89 does not appear in its quote
- **fail** `tasks[0].results[89].stats:mean` number_not_in_quote: mean = 2.5 does not appear in its quote
- **fail** `tasks[0].results[89].stats:sd` number_not_in_quote: sd = 1.89 does not appear in its quote
- **fail** `estimates[E4_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 0, column 1): E4_main, E5_main
- **fail** `estimates[E16_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 0, column 2): E16_main, E17_main
- **fail** `estimates[E28_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 0, column 3): E28_main, E29_main
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 509 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 509 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 509 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 513 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:p_value` number_on_page_not_in_quote: p_value = 0.024 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 513 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:p_value` number_on_page_not_in_quote: p_value = 0.725 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 513 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:p_value` number_on_page_not_in_quote: p_value = 0.047 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 1022 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:p_value` number_on_page_not_in_quote: p_value = 0.188 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:p_value` number_on_page_not_in_quote: p_value = 0.141 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:p_value` number_on_page_not_in_quote: p_value = 0.99 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:p_value` number_on_page_not_in_quote: p_value = 0.272 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:p_value` number_on_page_not_in_quote: p_value = 0.9 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].stats:n` number_on_page_not_in_quote: n = 190 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].stats:n` number_on_page_not_in_quote: n = 190 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[81].stats:n` number_on_page_not_in_quote: n = 190 is on the cited page but not in the quote
- **warn** `tasks[0].results[90].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[91].stats:n` number_on_page_not_in_quote: n = 190 is on the cited page but not in the quote
- **warn** `tasks[0].arms` several_baselines: 3 reference arms and rows compared with a non-reference arm: ['T3', 'T4']
- **warn** `tasks[0].results[90].mean` grim_inconsistent: a mean of 2.52 over 30 integer counts cannot round to 2 decimals (GRIM)
- **warn** `tasks[0].arms[2].control_type` other_without_term: control_type is other without a proposed term
- **warn** `estimates[E1_main]` number_not_in_source_row: mean_ref = 5.69 is not in the cited row “Δ (Guided AI co-writing - Human-only)” nor its SE row
- **warn** `estimates[E1_main]` number_not_in_source_row: mean_treat = 6.07 is not in the cited row “Δ (Guided AI co-writing - Human-only)” nor its SE row
- **warn** `estimates[E1_main]` number_not_in_source_row: sd_ref = 1.03 is not in the cited row “Δ (Guided AI co-writing - Human-only)” nor its SE row
- **warn** `estimates[E1_main]` number_not_in_source_row: sd_treat = 0.77 is not in the cited row “Δ (Guided AI co-writing - Human-only)” nor its SE row
- **warn** `estimates[E1_std]` number_not_in_source_row: mean_ref = 5.69 is not in the cited row “Δ (Guided AI co-writing - Human-only)” nor its SE row
- **warn** `estimates[E1_std]` number_not_in_source_row: mean_treat = 6.07 is not in the cited row “Δ (Guided AI co-writing - Human-only)” nor its SE row
- **warn** `estimates[E1_std]` number_not_in_source_row: sd_ref = 1.03 is not in the cited row “Δ (Guided AI co-writing - Human-only)” nor its SE row
- **warn** `estimates[E1_std]` number_not_in_source_row: sd_treat = 0.77 is not in the cited row “Δ (Guided AI co-writing - Human-only)” nor its SE row
- **warn** `estimates[E2_main]` number_not_in_source_row: mean_ref = 5.69 is not in the cited row “Δ (Unguided AI co-writing - Human-only)” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 8 of 8; outcomes 10 of 10
- estimands: 59 in both runs, 0 only here, 0 only in r2
- estimates: 71 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 53/64
- design cells over 0 runs and the primary: 70 agree, 5 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[0].arms[2].ai_role`: 'other' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[3].ai_role`: 'other' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[4].ai_role`: 'other' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[6].ai_role`: 3 readings, no majority: ai_review (1), human_review (1), other (1)
- `tasks[0].arms[7].ai_role`: 'other' by 2 of 3 readings; also open_ended_assistance (1)
