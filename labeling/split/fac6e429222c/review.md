# Split extraction, a trial — Writing with AI boosts trust-building efficiency (fac6e429222c)

Four passes run 2026-11-17 23:46 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 89,238 input and 88,637 output tokens, about $1.24. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Study 1 Trust Game | Player Bs wrote a message with or without AI, which was sent to Player As to elicit trust in an adapted trust game. | Player As (N = 602) and Player Bs (N = 94) | p. 4 ✓ “To assess the impact of AI-assisted writing on cognitive trust, we compared three treatments under which player A received a single message from player B” |
| T2 | Study 2 Trust Game | Player As read 8 messages varying by AI use and expected disclosure, evaluating trust and sending points. | Player As (N = 493) and Player Bs (N = 448) | p. 4 ✓ “In study 2, player As played a series of games reading multiple messages from different player Bs, some written with and some without AI assistance.” |
| T3 | Linguistic Analysis | Analysis of linguistic features in the messages written by Player Bs with or without AI assistance. | Messages pooled across studies 1 and 2 | p. 6 ✓ “To explore how linguistic differences between AI-assisted and write-alone may have affected trust, we analyzed message content using Linguistic Inquiry and Word Count (LIWC).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Write-alone + disclosed | Wrote message without AI assistance, and this was disclosed to recipient. | Player Bs writing without AI; Player As receiving disclosed messages |  |  | p. 4 ✓ “messages written without AI and disclosed as such (write-alone + disclosed group)” |
| C2 | T1 | yes | other | Non-disclosed | Messages composed with or without AI, not disclosed. | Player As receiving non-disclosed messages |  |  | p. 4 ✓ “messages written with or without AI, without disclosure (non-disclosed iScience” |
| T1 | T1 |  |  | AI-assisted + disclosed | Wrote message with an AI writing assistant, and this was disclosed to recipient. | Player Bs writing with AI; Player As receiving disclosed messages |  |  | p. 5 ✓ “messages written with AI and disclosed as such (AI-assisted + disclosed treatment)” |
| C3 | T1 | yes | no_ai_concurrent | Write-alone (non-disclosure) | Wrote message without AI assistance, without disclosure. | Player Bs writing without AI; Player As receiving non-disclosed messages |  |  | p. 5 ✓ “In the non-disclosure treatment, player Bs, who wrote with AI, garnered higher objective... and subjective trust” |
| T2 | T1 |  |  | AI-assisted (non-disclosure) | Wrote message with AI assistance, without disclosure. | Player Bs writing with AI; Player As receiving non-disclosed messages |  |  | p. 5 ✓ “In the non-disclosure treatment, player Bs, who wrote with AI, garnered higher objective... and subjective trust” |
| C4 | T1 | yes | other | Low AI use (Study 1) | Generated very little of their message using AI. | Player Bs generating low proportion of AI words |  |  | p. 5 ✓ “most participants generating either very little or nearly all of their message using AI.” |
| T3 | T1 |  |  | High AI use (Study 1) | Generated nearly all of their message using AI. | Player Bs generating high proportion of AI words |  |  | p. 5 ✓ “most participants generating either very little or nearly all of their message using AI.” |
| C5 | T2 | yes | no_ai_concurrent | Write-alone (Study 2) | Wrote message without AI assistance. | Player Bs writing without AI |  |  | p. 5 ✓ “messages written alone yielded only marginally more points from player A than those with AI assistance” |
| T4 | T2 |  |  | AI-assisted (Study 2) | Wrote message with AI assistance. | Player Bs writing with AI |  |  | p. 5 ✓ “Player Bs using AI assistance built more trust per minute of writing than those writing without AI” |
| C6 | T2 | yes | other | Low AI use (Study 2) | Generated very little of their message using AI. | Player Bs generating low proportion of AI words |  |  | p. 5 ✗ “as in study 1, the distribution of AI use was highly bimodal” |
| T5 | T2 |  |  | High AI use (Study 2) | Generated nearly all of their message using AI. | Player Bs generating high proportion of AI words |  |  | p. 5 ✗ “as in study 1, the distribution of AI use was highly bimodal” |
| C7 | T3 | yes | no_ai_concurrent | Write-alone messages | Messages composed without AI assistance. | Write-alone messages from Study 1 and 2 |  |  | p. 6 ✓ “we analyzed message content using Linguistic Inquiry and Word Count (LIWC)” |
| T6 | T3 |  |  | AI-assisted messages | Messages composed with AI assistance. | AI-assisted messages from Study 1 and 2 |  |  | p. 6 ✓ “AI-assisted messages had lower authenticity scores... and contained fewer number-related words than write-alone messages” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_ObjTrust | Objective trust | points | up | behaviour |  | other | recipient | points player A sent to player B | p. 4 ✓ “we measured objective, behavioral trust as the points player A sent to player B” |
| O_SubjTrust | Subjective trust | rating | up | subjective |  | secondary_outcome | recipient | self-reported ratings of how much they trust player B | p. 4 ✓ “subjective trust with player A’s self-reported ratings of how much they trust player B” |
| O_Competence | Competence | rating | up | subjective |  | secondary_outcome | recipient | perceptions of player B’s competence | p. 4 ✓ “examining player A’s perceptions of player B’s competence, benevolence, and integrity.” |
| O_Benevolence | Benevolence | rating | up | subjective |  | secondary_outcome | recipient | perceptions of player B’s benevolence | p. 4 ✓ “examining player A’s perceptions of player B’s competence, benevolence, and integrity.” |
| O_Integrity | Integrity | rating | up | subjective |  | secondary_outcome | recipient | perceptions of player B’s integrity | p. 4 ✓ “examining player A’s perceptions of player B’s competence, benevolence, and integrity.” |
| O_ROII_Obj | ROII objective | points per time spent | up | performance | throughput | productivity_time | worker | number of points sent relative to the time spent writing | p. 4 ✓ “we calculated two return on investment indices (ROIIs): one based on the number of points sent (ROIIobjective)” |
| O_ROII_Subj | ROII subjective | rating per time spent | up | performance | throughput | productivity_time | worker | subjective trust ratings relative to the time spent writing | p. 4 ✓ “and another on subjective trust ratings (ROIIsubjective), both relative to the time spent writing.” |
| O_Authenticity | Authenticity | score | neutral | performance |  | secondary_outcome | output | Linguistic Inquiry and Word Count (LIWC) | p. 6 ✓ “authenticity (honest, personal expression inversely linked to deception)” |
| O_Numbers | Number-related words | frequency | neutral | performance | other | other | output | Linguistic Inquiry and Word Count (LIWC) | p. 6 ✓ “We also include the frequency of numbers and personal pronouns” |
| O_ComplexWords | Complex words | proportion | neutral | performance | other | other | output | Linguistic Inquiry and Word Count (LIWC) | p. 6 ✓ “proportion of big words of more than six letters.” |
| O_Length | Message length | words | neutral | performance | output_count | productivity_time | output | Linguistic Inquiry and Word Count (LIWC) | p. 6 ✓ “along with three markers of effort and complexity: message length, words per sentence” |
| O_Clout | Clout | score | neutral | performance |  | secondary_outcome | output | Linguistic Inquiry and Word Count (LIWC) | p. 6 ✓ “clout (confident, high-status language conveying authority)” |
| O_Tone | Emotional tone | score | neutral | performance |  | secondary_outcome | output | Linguistic Inquiry and Word Count (LIWC) | p. 6 ✓ “emotional tone (overall affective valence related to warmth and interpersonal trust)” |
| O_WordsPerSentence | Words per sentence | words | neutral | performance | other | other | output | Linguistic Inquiry and Word Count (LIWC) | p. 6 ✓ “along with three markers of effort and complexity: message length, words per sentence” |
| O_Analytic | Analytic thinking | score | neutral | performance |  | secondary_outcome | output | Linguistic Inquiry and Word Count (LIWC) | p. 6 ✓ “analytical thinking (structured, logical expression associated with competence)” |
| O_Pronouns | Personal pronouns | frequency | neutral | performance | other | other | output | Linguistic Inquiry and Word Count (LIWC) | p. 6 ✓ “We also include the frequency of numbers and personal pronouns” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_ObjTrust | full sample |  | ai_vs_no_ai |  | Figure 4 | In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on Objective trust, for full sample. | p. 5 ✓ “As shown in Figure 4, there were no differences between treatments for objective (F(2, 294) = 2.72, p = 0.068, η2 = 0.02) or subjective trust” |
| E2 | T1 | T1 vs C2 | O_ObjTrust | full sample |  | ai_vs_no_ai |  | Figure 4 | In Study 1 Trust Game, AI-assisted + disclosed versus Non-disclosed on Objective trust, for full sample. | p. 5 ✓ “As shown in Figure 4, there were no differences between treatments for objective (F(2, 294) = 2.72, p = 0.068, η2 = 0.02) or subjective trust” |
| E3 | T1 | T1 vs C | O_SubjTrust | full sample |  | ai_vs_no_ai |  | Figure 4 | In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on Subjective trust, for full sample. | p. 5 ✓ “As shown in Figure 4, there were no differences between treatments for objective (F(2, 294) = 2.72, p = 0.068, η2 = 0.02) or subjective trust” |
| E4 | T1 | T1 vs C2 | O_SubjTrust | full sample |  | ai_vs_no_ai |  | Figure 4 | In Study 1 Trust Game, AI-assisted + disclosed versus Non-disclosed on Subjective trust, for full sample. | p. 5 ✓ “As shown in Figure 4, there were no differences between treatments for objective (F(2, 294) = 2.72, p = 0.068, η2 = 0.02) or subjective trust” |
| E5 | T1 | T1 vs C | O_Competence | full sample |  | ai_vs_no_ai |  |  | In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on Competence, for full sample. | p. 5 ✓ “Similarly, we observe no differences between any of the three treatments for any of the individual trust components: competency, benevolence, or integrity” |
| E6 | T1 | T1 vs C2 | O_Competence | full sample |  | ai_vs_no_ai |  |  | In Study 1 Trust Game, AI-assisted + disclosed versus Non-disclosed on Competence, for full sample. | p. 5 ✓ “Similarly, we observe no differences between any of the three treatments for any of the individual trust components: competency, benevolence, or integrity” |
| E7 | T1 | T1 vs C | O_Benevolence | full sample |  | ai_vs_no_ai |  |  | In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on Benevolence, for full sample. | p. 5 ✓ “Similarly, we observe no differences between any of the three treatments for any of the individual trust components: competency, benevolence, or integrity” |
| E8 | T1 | T1 vs C2 | O_Benevolence | full sample |  | ai_vs_no_ai |  |  | In Study 1 Trust Game, AI-assisted + disclosed versus Non-disclosed on Benevolence, for full sample. | p. 5 ✓ “Similarly, we observe no differences between any of the three treatments for any of the individual trust components: competency, benevolence, or integrity” |
| E9 | T1 | T1 vs C | O_Integrity | full sample |  | ai_vs_no_ai |  |  | In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on Integrity, for full sample. | p. 5 ✓ “Similarly, we observe no differences between any of the three treatments for any of the individual trust components: competency, benevolence, or integrity” |
| E10 | T1 | T1 vs C2 | O_Integrity | full sample |  | ai_vs_no_ai |  |  | In Study 1 Trust Game, AI-assisted + disclosed versus Non-disclosed on Integrity, for full sample. | p. 5 ✓ “Similarly, we observe no differences between any of the three treatments for any of the individual trust components: competency, benevolence, or integrity” |
| E11 | T1 | T3 vs C4 | O_ObjTrust | full sample |  | dose |  | Figure 5 | In Study 1 Trust Game, High AI use (Study 1) versus Low AI use (Study 1) on Objective trust, for full sample. | p. 5 ✓ “AI-assisted messages elicited greater objective trust when a lower proportion of the message was generated by AI... but no such effect was observed for subjective trust” |
| E12 | T1 | T3 vs C4 | O_SubjTrust | full sample |  | dose |  | Figure 5 | In Study 1 Trust Game, High AI use (Study 1) versus Low AI use (Study 1) on Subjective trust, for full sample. | p. 5 ✓ “AI-assisted messages elicited greater objective trust when a lower proportion of the message was generated by AI... but no such effect was observed for subjective trust” |
| E13 | T1 | T2 vs C3 | O_ROII_Obj | non-disclosure treatment |  | ai_vs_no_ai |  |  | In Study 1 Trust Game, AI-assisted (non-disclosure) versus Write-alone (non-disclosure) on ROII objective, for non-disclosure treatment. | p. 5 ✓ “In the non-disclosure treatment, player Bs, who wrote with AI, garnered higher objective (F(1, 76) = 4.77, p = 0.032, η2 = 0.06) and subjective trust... per time spent composing messages.” |
| E14 | T1 | T2 vs C3 | O_ROII_Subj | non-disclosure treatment |  | ai_vs_no_ai |  |  | In Study 1 Trust Game, AI-assisted (non-disclosure) versus Write-alone (non-disclosure) on ROII subjective, for non-disclosure treatment. | p. 5 ✓ “In the non-disclosure treatment, player Bs, who wrote with AI, garnered higher objective (F(1, 76) = 4.77, p = 0.032, η2 = 0.06) and subjective trust... per time spent composing messages.” |
| E15 | T1 | T1 vs C | O_ROII_Obj | disclosed treatments |  | ai_vs_no_ai |  |  | In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on ROII objective, for disclosed treatments. | p. 5 ✓ “However, in the disclosed treatments, AI use did not affect the return on either objective (F(1, 82) = 1.06, p = 0.310, η2 = 0.01) or subjective trust” |
| E16 | T1 | T1 vs C | O_ROII_Subj | disclosed treatments |  | ai_vs_no_ai |  |  | In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on ROII subjective, for disclosed treatments. | p. 5 ✓ “However, in the disclosed treatments, AI use did not affect the return on either objective (F(1, 82) = 1.06, p = 0.310, η2 = 0.01) or subjective trust” |
| E17 | T2 | T4 vs C5 | O_ObjTrust | full sample |  | ai_vs_no_ai |  | Figure 6 | In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on Objective trust, for full sample. | p. 5 ✓ “even with the increased sample... we observed only a small effect of AI use on objective trust... Regarding subjective trust, AI use had no effect” |
| E18 | T2 | T4 vs C5 | O_SubjTrust | full sample |  | ai_vs_no_ai |  | Figure 6 | In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on Subjective trust, for full sample. | p. 5 ✓ “even with the increased sample... we observed only a small effect of AI use on objective trust... Regarding subjective trust, AI use had no effect” |
| E19 | T2 | T4 vs C5 | O_Competence | full sample |  | ai_vs_no_ai |  |  | In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on Competence, for full sample. | p. 5 ✓ “Relatedly, neither AI use, expected disclosure, nor actual disclosure had meaningful effects on any of the three components of individual trust: competence, benevolence, or integrity” |
| E20 | T2 | T4 vs C5 | O_Benevolence | full sample |  | ai_vs_no_ai |  |  | In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on Benevolence, for full sample. | p. 5 ✓ “Relatedly, neither AI use, expected disclosure, nor actual disclosure had meaningful effects on any of the three components of individual trust: competence, benevolence, or integrity” |
| E21 | T2 | T4 vs C5 | O_Integrity | full sample |  | ai_vs_no_ai |  |  | In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on Integrity, for full sample. | p. 5 ✓ “Relatedly, neither AI use, expected disclosure, nor actual disclosure had meaningful effects on any of the three components of individual trust: competence, benevolence, or integrity” |
| E22 | T2 | T4 vs C5 | O_ROII_Obj | full sample |  | ai_vs_no_ai |  | Figure 6 | In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on ROII objective, for full sample. | p. 5 ✓ “These efficiency increases were observed for both objective (F(1, 427.06) = 41.66, p < 0.001, η2 = 0.09) and subjective trust (F(1, 423.98) = 52.94, p < 0.001, η2 = 0.11).” |
| E23 | T2 | T4 vs C5 | O_ROII_Subj | full sample |  | ai_vs_no_ai |  | Figure 6 | In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on ROII subjective, for full sample. | p. 5 ✓ “These efficiency increases were observed for both objective (F(1, 427.06) = 41.66, p < 0.001, η2 = 0.09) and subjective trust (F(1, 423.98) = 52.94, p < 0.001, η2 = 0.11).” |
| E24 | T2 | T5 vs C6 | O_ObjTrust | full sample |  | dose |  | Figure 7 | In Study 2 Trust Game, High AI use (Study 2) versus Low AI use (Study 2) on Objective trust, for full sample. | p. 5 ✓ “As in study 1, exploratory analyses in study 2 showed that AI-assisted messages elicited greater objective trust when a smaller proportion of the message was generated by AI... but this pattern did not hold for subjective trust” |
| E25 | T2 | T5 vs C6 | O_SubjTrust | full sample |  | dose |  | Figure 7 | In Study 2 Trust Game, High AI use (Study 2) versus Low AI use (Study 2) on Subjective trust, for full sample. | p. 5 ✓ “As in study 1, exploratory analyses in study 2 showed that AI-assisted messages elicited greater objective trust when a smaller proportion of the message was generated by AI... but this pattern did not hold for subjective trust” |
| E26 | T3 | T6 vs C7 | O_Authenticity | full sample |  | ai_vs_no_ai |  | Figure 8 | In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Authenticity, for full sample. | p. 6 ✓ “AI-assisted messages had lower authenticity scores, t(540) = -2.52, p = 0.012, and contained fewer number-related words than write-alone messages, t(540) = -5.40, p < 0.001.” |
| E27 | T3 | T6 vs C7 | O_Numbers | full sample |  | ai_vs_no_ai |  |  | In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Number-related words, for full sample. | p. 6 ✓ “AI-assisted messages had lower authenticity scores, t(540) = -2.52, p = 0.012, and contained fewer number-related words than write-alone messages, t(540) = -5.40, p < 0.001.” |
| E28 | T3 | T6 vs C7 | O_ComplexWords | full sample |  | ai_vs_no_ai |  | Figure 8 | In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Complex words, for full sample. | p. 6 ✓ “Additionally, AI-assisted messages contained more complex words, t(540) = 11.27, p < 0.001, and more words in total, t(540) = 3.91, p < 0.001.” |
| E29 | T3 | T6 vs C7 | O_Length | full sample |  | ai_vs_no_ai |  | Figure 8 | In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Message length, for full sample. | p. 6 ✓ “Additionally, AI-assisted messages contained more complex words, t(540) = 11.27, p < 0.001, and more words in total, t(540) = 3.91, p < 0.001.” |
| E30 | T3 | T6 vs C7 | O_Clout | full sample |  | ai_vs_no_ai |  |  | In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Clout, for full sample. | p. 6 ✓ “Similarly, clout, t(540) = 2.78, p = 0.006, and tone scores were significantly higher for AI-assisted messages, t(539) = 4.83, p < 0.001.” |
| E31 | T3 | T6 vs C7 | O_Tone | full sample |  | ai_vs_no_ai |  | Figure 8 | In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Emotional tone, for full sample. | p. 6 ✓ “Similarly, clout, t(540) = 2.78, p = 0.006, and tone scores were significantly higher for AI-assisted messages, t(539) = 4.83, p < 0.001.” |
| E32 | T3 | T6 vs C7 | O_WordsPerSentence | full sample |  | ai_vs_no_ai |  |  | In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Words per sentence, for full sample. | p. 6 ✓ “There was a marginal trend toward fewer words per sentence in AI-assisted messages compared to the write-alone messages, t(540) = -1.92, p = 0.056.” |
| E33 | T3 | T6 vs C7 | O_Analytic | full sample |  | ai_vs_no_ai |  |  | In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Analytic thinking, for full sample. | p. 6 ✓ “However, there was no difference between the write-alone and AI-assisted messages on analytic thinking scores, t(540) = -0.57, p = 0.570, or personal pronouns” |
| E34 | T3 | T6 vs C7 | O_Pronouns | full sample |  | ai_vs_no_ai |  |  | In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Personal pronouns, for full sample. | p. 6 ✓ “However, there was no difference between the write-alone and AI-assisted messages on analytic thinking scores, t(540) = -0.57, p = 0.570, or personal pronouns” |

## b. The exhibits as printed

### Figure 1 (p. 3) — Figure 1. Adapted trust game setup In the adapted version of the trust game, player Bs write a message to player A to build trust and persuade them to send more points. PA, number of points held by player A. PB, number of points held by player B.

Diagram showing the setup of the trust game.

### Figure 2 (p. 4) — Figure 2. Experimental conditions in studies 1 and 2 In studies 1 and 2, player Bs wrote with or without AI. We also varied the actual and expected disclosure across studies.

Flowchart showing experimental conditions.

### Figure 3 (p. 5) — Figure 3. An example of the message instructions and predictive continuations for player B in the AI-assisted writing condition

Screenshot of the experimental interface.

### Figure 4 (p. 6) — Figure 4. Study 1 results show the estimated means for objective (left) and subjective (right) trust by treatment Error bars reflect 95% confidence intervals.

Bar charts depicting estimated means.

### Figure 5 (p. 6) — Figure 5. In study 1, for AI-assisted messages, a slight negative relationship was observed between the proportion of AI-generated words sent and the amount of objective trust garnered No relationship was observed between the proportion of AI-generated words and subjective trust. Shading reflects 95% confidence bands.

Scatter plots with regression lines.

### Figure 6 (p. 8) — Figure 6. Study 2 results show the estimated means for objective and subjective trust (top) and objective and subjective ROIIs (bottom) Error bars reflect 95% confidence intervals.

Bar charts depicting estimated means.

### Figure 7 (p. 9) — Figure 7. Similar to study 1, AI-assisted messages had a slight negative relationship between the proportion of AI-generated words sent and the amount of objective trust garnered No relationship was observed between the proportion of AI-generated words and subjective trust. Shading reflects 95% confidence bands.

Scatter plots with regression lines.

### Figure 8 (p. 9) — Figure 8. Across studies, messages written with AI assistance were more emotionally warm but less authentic, while being longer and including more complex words

Bar charts depicting linguistic analysis results.

### Numbers stated in the text

- p. 3 ✓ “At the end of the game, each player earned 10 cents per point.” — Bonus conversion rate for trust game points.
- p. 4 ✓ “In study 2, as shown in Figure 2 , player Bs’ expectations about disclosure were set, and each player A played eight games.” — Number of games played by player A in study 2.
- p. 4 ✗ “Hence, each player A saw four messages from player Bs who expected disclosure—two written with AI and two written without AI—and four messages from player Bs who did not expect disclosure—again, two written with AI and two written without AI.” — Number of messages per experimental condition seen by player A in study 2.
- p. 5 ✓ “As shown in Figure 4 , there were no differences between treatments for objective ( F (2, 294) = 2.72, p = 0.068, η2 = 0.02) or subjective trust ( F (2, 273) = 0.44, p = 0.681, η2 <0 .01).” — Effect of treatments on objective and subjective trust in study 1.
- p. 5 ✓ “These null effects were confirmed with Bayesian analyses: our objective trust data were 4 × more likely under a model without treatment, and our subjective trust data were 37 × more likely (for further details, see supplemental information 1.1).” — Bayesian analysis results confirming null treatment effects on trust.
- p. 5 ✓ “Exploratory analyses revealed that AI-assisted messages elicited greater objective trust when a lower proportion of the message was generated by AI ( F (1, 48.9) = 3.25, p = 0.075, η2 = 0.06), but no such effect was observed for subjective trust ( F (1, 46.5) = 0.20, p = 0.650, η2 < 0.01), as shown in Figure 5 .” — Effect of AI-generated word proportion on objective and subjective trust.
- p. 5 ✓ “In the non-disclosure treatment, player Bs, who wrote with AI, garnered higher objective ( F (1, 76) = 4.77, p = 0.032, η2 = 0.06) and subjective trust ( F (1, 78) = 6.70, p = 0.011, η2 = 0.06) per time spent composing messages.” — Effect of AI use on return on investment indices in non-disclosure treatment.
- p. 5 ✓ “However, in the disclosed treatments, AI use did not affect the return on either objective ( F (1, 82) = 1.06, p = 0.310, η 2 = 0.01) or subjective trust ( F (1, 80) = 1.98, p = 0.068, η 2 = 0.02; see supplemental information 1.3 for Figure 3. An example” — Effect of AI use on return on investment indices in disclosed treatments.
- p. 5 ✓ “To unpack these findings a bit more, even with the increased sample and an immediate, heightened contrast between AI-assisted and write-alone messages through the experimental treatments, we observed only a small effect of AI use on objective trust ( F (1, 394.68) = 5.21, p = 0.023, η2 = 0.01).” — Effect of AI use on objective trust in study 2.
- p. 5 ✓ “Regarding subjective trust, AI use had no effect ( F (1, 365.72) = 0.09, p = 0.761, η2 <0 .01), nor did any other factors or interactions in the model.” — Effect of AI use on subjective trust in study 2.
- p. 5 ✓ “These efficiency increases were observed for both objective ( F (1, 427.06) = 41.66, p <0 .001, η2 = 0.09) and subjective trust ( F (1, 423.98) = 52.94, p <0 .001, η2 = 0.11).” — Effect of AI use on efficiency of trust building in study 2.
- p. 5 ✓ “As in study 1, exploratory analyses in study 2 showed that AI-assisted messages elicited greater objective trust when a smaller proportion of the message was generated by AI ( F (1, 207.1) = 4.98, p = 0.027, η2 = 0.02), but this pattern did not hold for subjective trust ( F (1, 183.5) = 0.31, p = 0.570, η2 < 0.01), as shown in Figure 7 .” — Effect of AI-generated word proportion on objective and subjective trust in study 2.
- p. 6 ✓ “As described in Figure 8 , AI-assisted messages had lower authenticity scores, t (540) =   2.52, p = 0.012, and contained fewer number-related words than write-alone messages, t (540) =   5.40, p < 0.001.” — Differences in authenticity scores and number-related words between AI-assisted and write-alone messages.
- p. 6 ✓ “Additionally, AI-assisted messages contained more complex words, t (540) = 11.27, p < 0.001, and more words in total, t (540) = 3.91, p < 0.001.” — Differences in word complexity and total word count between message types.
- p. 6 ✓ “Similarly, clout, t (540) = 2.78, p = 0.006, and tone scores were significantly higher for AI-assisted messages, t (539) = 4.83, p < 0.001.” — Differences in clout and emotional tone scores between message types.
- p. 6 ✓ “There was a marginal trend toward fewer words per sentence in AI-assisted messages compared to the write-alone messages, t (540) =   1.92, p = 0.056.” — Difference in words per sentence between message types.
- p. 6 ✓ “However, there was no difference between the write-alone and AI-assisted messages on analytic thinking scores, t (540) =   0.57, p = 0.570, or personal pronouns, t (540) =   0.86, p = 0.390.” — Lack of difference in analytic thinking scores and personal pronouns between message types.
- p. 12 ✓ “Study 1 included 602 Player As (representative of U.S. demographics) and 94 Player Bs (non-representative), with an overall age range of 18–94 years ( M = 44.58, SD = 15.77) and 52% women.” — Sample size and demographics for study 1.
- p. 12 ✓ “Study 2 had 493 Player As and 448 Player Bs (both representative of U.S. demographics), with an overall sample of 971 participants aged 18 to 83 years ( M = 46.01, SD = 15.70) and 50% women.” — Sample size and demographics for study 2.
- p. 12 ✓ “Player Bs ( N = 94, non-representative sample) received a base payment of $2, and Player As ( N = 602, representative of U.S. age, ethnicity, and gender demographics) received a base payment of $1.” — Base payments for players in study 1.
- p. 12 ✓ “All games were incentivized, with each point earned converting to a 10-cent bonus.” — Incentive structure for study 1 games.
- p. 12 ✓ “Each Player B composed a message for Player A and indicated how many points they would return for each possible amount Player B might receive (ranging from 0 to 30).” — Range of possible points Player B might receive in study 1.
- p. 12 ✓ “After reading the message, Player As chose how many points to transfer (0–10) and rated their subjective trust in Player B (0 = Do not trust at all, 100 = Completely trust).” — Range of points to transfer and subjective trust scale in study 1.
- p. 13 ✓ “The sample included an online U.S. cohort ( N = 971) aged 18 to 83 ( M = 46.01, SD = 15.70), with 50% women.” — Overall sample size and demographics for study 2.
- p. 13 ✓ “Both Player Bs ( N = 448, representative) and Player As ( N = 493, representative) received a base payment of $2.” — Base payments for players in study 2.
- p. 12 ✓ “At least one game per participant was incentivized, with each point earned translating to a 10-cent bonus.” — Incentive structure for study 2 games.
- p. 13 ✓ “In phase 2, Player As participated in a mixed-design setup, playing a series of eight trust games.” — Number of trust games played by Player As in phase 2 of study 2.

## c. The estimates mapped to the estimands

### E1 — In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on Objective trust, for full sample.

*No estimate mapped.*

### E2 — In Study 1 Trust Game, AI-assisted + disclosed versus Non-disclosed on Objective trust, for full sample.

*No estimate mapped.*

### E3 — In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on Subjective trust, for full sample.

*No estimate mapped.*

### E4 — In Study 1 Trust Game, AI-assisted + disclosed versus Non-disclosed on Subjective trust, for full sample.

*No estimate mapped.*

### E5 — In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on Competence, for full sample.

*No estimate mapped.*

### E6 — In Study 1 Trust Game, AI-assisted + disclosed versus Non-disclosed on Competence, for full sample.

*No estimate mapped.*

### E7 — In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on Benevolence, for full sample.

*No estimate mapped.*

### E8 — In Study 1 Trust Game, AI-assisted + disclosed versus Non-disclosed on Benevolence, for full sample.

*No estimate mapped.*

### E9 — In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on Integrity, for full sample.

*No estimate mapped.*

### E10 — In Study 1 Trust Game, AI-assisted + disclosed versus Non-disclosed on Integrity, for full sample.

*No estimate mapped.*

### E11 — In Study 1 Trust Game, High AI use (Study 1) versus Low AI use (Study 1) on Objective trust, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_text | main | text | Exploratory analysis |  |  |  |  |  |  |  | 0.06 | 0.06 | other |  |  |  | 0.075 |  | F (1, 48.9) = 3.25 |  | p. 5 ✓ “Exploratory analyses revealed that AI-assisted messages elicited greater objective trust when a lower proportion of the message was generated by AI ( F (1, 48.9) = 3.25, p = 0.075, η2 = 0.06)” |  |

*Why E11_text is the main estimate:* This is the only estimate reported for this estimand.

### E12 — In Study 1 Trust Game, High AI use (Study 1) versus Low AI use (Study 1) on Subjective trust, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_text | main | text | Exploratory analysis |  |  |  |  |  |  |  | < 0.01 |  | other |  |  |  | 0.65 |  | F (1, 46.5) = 0.20 |  | p. 5 ✓ “but no such effect was observed for subjective trust ( F (1, 46.5) = 0.20, p = 0.650, η2 < 0.01), as shown in Figure 5 .” |  |

*Why E12_text is the main estimate:* This is the only estimate reported for this estimand.

### E13 — In Study 1 Trust Game, AI-assisted (non-disclosure) versus Write-alone (non-disclosure) on ROII objective, for non-disclosure treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_text | main | text | Exploratory analysis |  |  |  |  |  |  |  | 0.06 | 0.06 | other |  |  |  | 0.032 |  | F (1, 76) = 4.77 |  | p. 5 ✓ “In the non-disclosure treatment, player Bs, who wrote with AI, garnered higher objective ( F (1, 76) = 4.77, p = 0.032, η2 = 0.06)” |  |

*Why E13_text is the main estimate:* This is the only estimate reported for this estimand.

### E14 — In Study 1 Trust Game, AI-assisted (non-disclosure) versus Write-alone (non-disclosure) on ROII subjective, for non-disclosure treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_text | main | text | Exploratory analysis |  |  |  |  |  |  |  | 0.06 | 0.06 | other |  |  |  | 0.011 |  | F (1, 78) = 6.70 |  | p. 5 ✓ “and subjective trust ( F (1, 78) = 6.70, p = 0.011, η2 = 0.06) per time spent composing messages.” |  |

*Why E14_text is the main estimate:* This is the only estimate reported for this estimand.

### E15 — In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on ROII objective, for disclosed treatments.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_text | main | text | Exploratory analysis |  |  |  |  |  |  |  | 0.01 | 0.01 | other |  |  |  | 0.31 |  | F (1, 82) = 1.06 |  | p. 5 ✓ “However, in the disclosed treatments, AI use did not affect the return on either objective ( F (1, 82) = 1.06, p = 0.310, η 2 = 0.01)” |  |

*Why E15_text is the main estimate:* This is the only estimate reported for this estimand.

### E16 — In Study 1 Trust Game, AI-assisted + disclosed versus Write-alone + disclosed on ROII subjective, for disclosed treatments.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_text | main | text | Exploratory analysis |  |  |  |  |  |  |  | 0.02 | 0.02 | other |  |  |  | 0.068 |  | F (1, 80) = 1.98 |  | p. 5 ✓ “or subjective trust ( F (1, 80) = 1.98, p = 0.068, η 2 = 0.02;” |  |

*Why E16_text is the main estimate:* This is the only estimate reported for this estimand.

### E17 — In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on Objective trust, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_text | main | text | Linear mixed model |  |  |  |  |  |  |  | 0.01 | 0.01 | other |  |  |  | 0.023 |  | F (1, 394.68) = 5.21 |  | p. 5 ✓ “To unpack these findings a bit more, even with the increased sample and an immediate, heightened contrast between AI-assisted and write-alone messages through the experimental treatments, we observed only a small effect of AI use on objective trust ( F (1, 394.68) = 5.21, p = 0.023, η2 = 0.01).” |  |

*Why E17_text is the main estimate:* This is the only estimate reported for this estimand.

### E18 — In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on Subjective trust, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_text | main | text | Linear mixed model |  |  |  |  |  |  |  | <0 .01 |  | other |  |  |  | 0.761 |  | F (1, 365.72) = 0.09 |  | p. 5 ✓ “Regarding subjective trust, AI use had no effect ( F (1, 365.72) = 0.09, p = 0.761, η2 <0 .01), nor did any other factors or interactions in the model.” |  |

*Why E18_text is the main estimate:* This is the only estimate reported for this estimand.

### E19 — In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on Competence, for full sample.

*No estimate mapped.*

### E20 — In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on Benevolence, for full sample.

*No estimate mapped.*

### E21 — In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on Integrity, for full sample.

*No estimate mapped.*

### E22 — In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on ROII objective, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_text | main | text | Linear mixed model |  |  |  |  |  |  |  | 0.09 | 0.09 | other |  |  |  |  | <0 .001 | F (1, 427.06) = 41.66 |  | p. 5 ✓ “These efficiency increases were observed for both objective ( F (1, 427.06) = 41.66, p <0 .001, η2 = 0.09)” |  |

*Why E22_text is the main estimate:* This is the only estimate reported for this estimand.

### E23 — In Study 2 Trust Game, AI-assisted (Study 2) versus Write-alone (Study 2) on ROII subjective, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_text | main | text | Linear mixed model |  |  |  |  |  |  |  | 0.11 | 0.11 | other |  |  |  |  | <0 .001 | F (1, 423.98) = 52.94 |  | p. 5 ✓ “and subjective trust ( F (1, 423.98) = 52.94, p <0 .001, η2 = 0.11).” |  |

*Why E23_text is the main estimate:* This is the only estimate reported for this estimand.

### E24 — In Study 2 Trust Game, High AI use (Study 2) versus Low AI use (Study 2) on Objective trust, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_text | main | text | Exploratory analysis |  |  |  |  |  |  |  | 0.02 | 0.02 | other |  |  |  | 0.027 |  | F (1, 207.1) = 4.98 |  | p. 5 ✓ “As in study 1, exploratory analyses in study 2 showed that AI-assisted messages elicited greater objective trust when a smaller proportion of the message was generated by AI ( F (1, 207.1) = 4.98, p = 0.027, η2 = 0.02)” |  |

*Why E24_text is the main estimate:* This is the only estimate reported for this estimand.

### E25 — In Study 2 Trust Game, High AI use (Study 2) versus Low AI use (Study 2) on Subjective trust, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_text | main | text | Exploratory analysis |  |  |  |  |  |  |  | < 0.01 |  | other |  |  |  | 0.57 |  | F (1, 183.5) = 0.31 |  | p. 5 ✓ “but this pattern did not hold for subjective trust ( F (1, 183.5) = 0.31, p = 0.570, η2 < 0.01)” |  |

*Why E25_text is the main estimate:* This is the only estimate reported for this estimand.

### E26 — In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Authenticity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_text | main | text | Linguistic analysis |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.012 |  | t (540) =   2.52 |  | p. 6 ✓ “As described in Figure 8 , AI-assisted messages had lower authenticity scores, t (540) =   2.52, p = 0.012, and contained fewer number-related words than write-alone messages, t (540) =   5.40, p < 0.001.” |  |

*Why E26_text is the main estimate:* This is the only estimate reported for this estimand.

### E27 — In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Number-related words, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_text | main | text | Linguistic analysis |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.001 | t (540) =   5.40 |  | p. 6 ✓ “As described in Figure 8 , AI-assisted messages had lower authenticity scores, t (540) =   2.52, p = 0.012, and contained fewer number-related words than write-alone messages, t (540) =   5.40, p < 0.001.” |  |

*Why E27_text is the main estimate:* This is the only estimate reported for this estimand.

### E28 — In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Complex words, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_text | main | text | Linguistic analysis |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.001 | t (540) = 11.27 |  | p. 6 ✓ “Additionally, AI-assisted messages contained more complex words, t (540) = 11.27, p < 0.001, and more words in total, t (540) = 3.91, p < 0.001.” |  |

*Why E28_text is the main estimate:* This is the only estimate reported for this estimand.

### E29 — In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Message length, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_text | main | text | Linguistic analysis |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.001 | t (540) = 3.91 |  | p. 6 ✓ “Additionally, AI-assisted messages contained more complex words, t (540) = 11.27, p < 0.001, and more words in total, t (540) = 3.91, p < 0.001.” |  |

*Why E29_text is the main estimate:* This is the only estimate reported for this estimand.

### E30 — In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Clout, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_text | main | text | Linguistic analysis |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.006 |  | t (540) = 2.78 |  | p. 6 ✓ “Similarly, clout, t (540) = 2.78, p = 0.006, and tone scores were significantly higher for AI-assisted messages, t (539) = 4.83, p < 0.001.” |  |

*Why E30_text is the main estimate:* This is the only estimate reported for this estimand.

### E31 — In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Emotional tone, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_text | main | text | Linguistic analysis |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.001 | t (539) = 4.83 |  | p. 6 ✓ “Similarly, clout, t (540) = 2.78, p = 0.006, and tone scores were significantly higher for AI-assisted messages, t (539) = 4.83, p < 0.001.” |  |

*Why E31_text is the main estimate:* This is the only estimate reported for this estimand.

### E32 — In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Words per sentence, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_text | main | text | Linguistic analysis |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.056 |  | t (540) =   1.92 |  | p. 6 ✓ “There was a marginal trend toward fewer words per sentence in AI-assisted messages compared to the write-alone messages, t (540) =   1.92, p = 0.056.” |  |

*Why E32_text is the main estimate:* This is the only estimate reported for this estimand.

### E33 — In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Analytic thinking, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_text | main | text | Linguistic analysis |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.57 |  | t (540) =   0.57 |  | p. 6 ✓ “However, there was no difference between the write-alone and AI-assisted messages on analytic thinking scores, t (540) =   0.57, p = 0.570, or personal pronouns, t (540) =   0.86, p = 0.390.” |  |

*Why E33_text is the main estimate:* This is the only estimate reported for this estimand.

### E34 — In Linguistic Analysis, AI-assisted messages versus Write-alone messages on Personal pronouns, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_text | main | text | Linguistic analysis |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.39 |  | t (540) =   0.86 |  | p. 6 ✓ “However, there was no difference between the write-alone and AI-assisted messages on analytic thinking scores, t (540) =   0.57, p = 0.570, or personal pronouns, t (540) =   0.86, p = 0.390.” |  |

*Why E34_text is the main estimate:* This is the only estimate reported for this estimand.

### Estimands without a number

- E1: Figure 4 shows no numbers and text reports only an omnibus ANOVA F-test across all three groups.
- E2: Figure 4 shows no numbers and text reports only an omnibus ANOVA F-test across all three groups.
- E3: Figure 4 shows no numbers and text reports only an omnibus ANOVA F-test across all three groups.
- E4: Figure 4 shows no numbers and text reports only an omnibus ANOVA F-test across all three groups.
- E5: The text directs to supplemental information 1.2 for these components.
- E6: The text directs to supplemental information 1.2 for these components.
- E7: The text directs to supplemental information 1.2 for these components.
- E8: The text directs to supplemental information 1.2 for these components.
- E9: The text directs to supplemental information 1.2 for these components.
- E10: The text directs to supplemental information 1.2 for these components.
- E19: The text directs to supplemental information 2.2 for these components.
- E20: The text directs to supplemental information 2.2 for these components.
- E21: The text directs to supplemental information 2.2 for these components.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 12 ✓) |
| identification_strategy | "random_assignment" (p. 12 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 971 (p. 12 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "yes" (p. 12 ✓) |
| focus_topic | "other" [proposed: trust and communication efficiency] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The overall sample size reported for Study 2 comprises 971 participants." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Study 1 Trust Game" |
| task_label | "persuasion_negotiation" (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Player B writes a message to Player A to elicit trust in an adapted trust game." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Write-alone + disclosed" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "online U.S. sample" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 12 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Wrote message without AI assistance, and this was disclosed to recipient." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Non-disclosed" |
| is_baseline | true |
| control_type | "other" (p. 4 ✓) |
| sample_population | "online U.S. sample" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 12 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Messages composed with or without AI, not disclosed." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "adapted GPT-3.5 model" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-assisted + disclosed" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "online U.S. sample" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Wrote message with an AI writing assistant, and this was disclosed to recipient." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "adapted GPT-3.5 model" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Write-alone (non-disclosure)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "online U.S. sample" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Wrote message without AI assistance, without disclosure." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-assisted (non-disclosure)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "online U.S. sample" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Wrote message with AI assistance, without disclosure." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "adapted GPT-3.5 model" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Low AI use (Study 1)" |
| is_baseline | true |
| control_type | "other" (p. 5 ✓) |
| sample_population | "online U.S. sample" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Generated very little of their message using AI." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "adapted GPT-3.5 model" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "High AI use (Study 1)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "online U.S. sample" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Generated nearly all of their message using AI." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "adapted GPT-3.5 model" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Study 2 Trust Game" |
| task_label | "persuasion_negotiation" (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Player B writes a message to Player A, and Player A plays 8 games." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Write-alone (Study 2)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "online U.S. cohort" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Wrote message without AI assistance." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "AI-assisted (Study 2)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "online U.S. cohort" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 12 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Wrote message with AI assistance." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "adapted GPT-3.5 model" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Low AI use (Study 2)" |
| is_baseline | true |
| control_type | "other" (p. 5 ✗) |
| sample_population | "online U.S. cohort" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 12 ✓) |
| n_arm | null (p. 5 ✗) |
| arm_description | "Generated very little of their message using AI." (p. 5 ✗) |
| arm_notes | null |
| ai_model | "adapted GPT-3.5 model" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "High AI use (Study 2)" |
| is_baseline | false |
| control_type | null (p. 5 ✗) |
| sample_population | "online U.S. cohort" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 12 ✓) |
| n_arm | null (p. 5 ✗) |
| arm_description | "Generated nearly all of their message using AI." (p. 5 ✗) |
| arm_notes | null |
| ai_model | "adapted GPT-3.5 model" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Linguistic Analysis" |
| task_label | "persuasion_negotiation" (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Analysis of linguistic features in the messages written by Player Bs with or without AI assistance." |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Write-alone messages" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "online U.S. cohort" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 12 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Messages composed without AI assistance." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "AI-assisted messages" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "online U.S. cohort" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 12 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Messages composed with AI assistance." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "adapted GPT-3.5 model" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

## The assembled record and its checks

3 task(s), 13 arm(s), 42 result row(s) (21 reference-arm rows, 42 marked main). Quotes found: 234/242.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C4 |  | Objective trust | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C4 | Objective trust | full sample |  | main | ✓ |  |  |  | 0.06 |  | 0.075 | text |
| T1 | C4 |  | Subjective trust | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C4 | Subjective trust | full sample |  | main | ✓ |  |  |  | < 0.01 |  | 0.65 | text |
| T1 | C3 |  | ROII objective | non-disclosure treatment |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C3 | ROII objective | non-disclosure treatment |  | main | ✓ |  |  |  | 0.06 |  | 0.032 | text |
| T1 | C3 |  | ROII subjective | non-disclosure treatment |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C3 | ROII subjective | non-disclosure treatment |  | main | ✓ |  |  |  | 0.06 |  | 0.011 | text |
| T1 | C |  | ROII objective | disclosed treatments |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | ROII objective | disclosed treatments |  | main | ✓ |  |  |  | 0.01 |  | 0.31 | text |
| T1 | C |  | ROII subjective | disclosed treatments |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | ROII subjective | disclosed treatments |  | main | ✓ |  |  |  | 0.02 |  | 0.068 | text |
| T2 | C5 |  | Objective trust | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T4 | C5 | Objective trust | full sample |  | main | ✓ |  |  |  | 0.01 |  | 0.023 | text |
| T2 | C5 |  | Subjective trust | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T4 | C5 | Subjective trust | full sample |  | main | ✓ |  |  |  | <0 .01 |  | 0.761 | text |
| T2 | C5 |  | ROII objective | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T4 | C5 | ROII objective | full sample |  | main | ✓ |  |  |  | 0.09 |  | <0 .001 | text |
| T2 | C5 |  | ROII subjective | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T4 | C5 | ROII subjective | full sample |  | main | ✓ |  |  |  | 0.11 |  | <0 .001 | text |
| T2 | C6 |  | Objective trust | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T5 | C6 | Objective trust | full sample |  | main | ✓ |  |  |  | 0.02 |  | 0.027 | text |
| T2 | C6 |  | Subjective trust | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T5 | C6 | Subjective trust | full sample |  | main | ✓ |  |  |  | < 0.01 |  | 0.57 | text |
| T3 | C7 |  | Authenticity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C7 | Authenticity | full sample |  | main | ✓ |  |  |  |  |  | 0.012 | text |
| T3 | C7 |  | Number-related words | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C7 | Number-related words | full sample |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T3 | C7 |  | Complex words | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C7 | Complex words | full sample |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T3 | C7 |  | Message length | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C7 | Message length | full sample |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T3 | C7 |  | Clout | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C7 | Clout | full sample |  | main | ✓ |  |  |  |  |  | 0.006 | text |
| T3 | C7 |  | Emotional tone | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C7 | Emotional tone | full sample |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T3 | C7 |  | Words per sentence | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C7 | Words per sentence | full sample |  | main | ✓ |  |  |  |  |  | 0.056 | text |
| T3 | C7 |  | Analytic thinking | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C7 | Analytic thinking | full sample |  | main | ✓ |  |  |  |  |  | 0.57 | text |
| T3 | C7 |  | Personal pronouns | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C7 | Personal pronouns | full sample |  | main | ✓ |  |  |  |  |  | 0.39 | text |

### Checks: 8 failing, 90 warnings

- **fail** `tasks[1].arms[2].control_type` quote_not_found: quote not found in the PDF text (p. 5): "as in study 1, the distribution of AI use was highly bimodal"
- **fail** `tasks[1].arms[2].n_arm` quote_not_found: quote not found in the PDF text (p. 5): "as in study 1, the distribution of AI use was highly bimodal"
- **fail** `tasks[1].arms[2].arm_description` quote_not_found: quote not found in the PDF text (p. 5): "as in study 1, the distribution of AI use was highly bimodal"
- **fail** `tasks[1].arms[3].control_type` quote_not_found: quote not found in the PDF text (p. 5): "as in study 1, the distribution of AI use was highly bimodal"
- **fail** `tasks[1].arms[3].n_arm` quote_not_found: quote not found in the PDF text (p. 5): "as in study 1, the distribution of AI use was highly bimodal"
- **fail** `tasks[1].arms[3].arm_description` quote_not_found: quote not found in the PDF text (p. 5): "as in study 1, the distribution of AI use was highly bimodal"
- **fail** `tasks[1].results[8].stats` quote_not_found: quote not found in the PDF text (p. 5): "as in study 1, the distribution of AI use was highly bimodal"
- **fail** `tasks[1].results[10].stats` quote_not_found: quote not found in the PDF text (p. 5): "as in study 1, the distribution of AI use was highly bimodal"
- **warn** `tasks[0].arms[1].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[0].arms[5].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[1].arms[2].control_type` other_without_term: control_type is other without a proposed term
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_ROII_Subj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_ROII_Obj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Competence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_ROII_Subj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_SubjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Integrity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_ObjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_ROII_Obj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Benevolence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Competence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_ROII_Subj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_SubjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Integrity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_ObjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_ROII_Obj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Benevolence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_Competence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_ROII_Subj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_SubjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_Integrity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_ObjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_ROII_Obj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_Benevolence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_Competence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_ROII_Subj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_SubjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_Integrity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_ObjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_ROII_Obj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_Benevolence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_Competence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_SubjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_Integrity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_ObjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O_Benevolence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_Competence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_ROII_Subj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_SubjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_Integrity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_ObjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_ROII_Obj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O_Benevolence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_Competence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_ROII_Subj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_SubjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_Integrity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_ObjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_ROII_Obj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_Benevolence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O_Competence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O_ROII_Subj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O_SubjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O_Integrity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O_ObjTrust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O_ROII_Obj
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O_Benevolence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C3 on O_Competence
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 13 of 13; outcomes 16 of 16
- estimands: 34 in both runs, 0 only here, 0 only in r2
- estimates: 21 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 9/12, arms 88/104
- design cells over 0 runs and the primary: 118 agree, 11 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].task_label`: 'persuasion_negotiation' by 2 of 3 readings; also writing (1)
- `tasks[0].arms[1].ai_role`: 'none' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[1].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[0].arms[1].ai_measure`: None by 2 of 3 readings; also experimental_access (1)
- `tasks[0].arms[5].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[0].arms[6].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[1].task_label`: 'persuasion_negotiation' by 2 of 3 readings; also writing (1)
- `tasks[1].arms[2].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[1].arms[3].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[2].task_label`: 'writing' by 2 of 3 readings; also persuasion_negotiation (1)
