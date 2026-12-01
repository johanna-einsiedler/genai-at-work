# Split extraction, a trial — How Generative AI Impacts Content Engagement: Evidence from an Online Learning Platform (dcc8d850190c)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 226,964 input and 163,021 output tokens, about $2.41. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Field Experiment (Study 1) | Learners creating weekly discussion forum posts under different AI encouragement conditions, with outcomes measured on the posts and peer engagement. | 452 learners enrolled in an online course | p. 4 ✓ “Our sample consists of 1,441 posts made by 452 learners enrolled in an eight-week online course... Participants are randomly encouraged... to write posts using AI... or using only human inputs.” |
| T2 | Online Experiment Post Generation (Study 2) | Participants generated forum posts under different AI conditions on a custom platform. | 178 participants on Prolific | p. 19 ✓ “we recruit 180 participants in the U.S. using the Prolific platform... to complete a “post generation” exercise in which they craft a post under their assigned condition of AI use.” |
| T3 | Online Experiment Post Evaluation (Study 2) | A new set of participants evaluated the posts generated in Study 2, with or without AI disclosure labels. | 599 respondents on Prolific | p. 17 ✓ “we recruit a different set of participants to complete a “post evaluation” task, in which they read and evaluate these posts” |
| T4 | Online Experiment Post Generation (Study 3) | Participants generated forum posts with forced prompt usage or a choice condition. | 250 participants on Prolific | p. 27 ✓ “we recruited 311 participants to generate posts. Of these, 250 provided a valid post... The generators were reasonably evenly distributed across the four groups: AI-only, AI-assisted, Human, and Choice” |
| T5 | Online Experiment Post Evaluation (Study 3) | A new set of respondents evaluated the posts generated in Study 3. | 790 respondents on Prolific | p. 28 ✓ “for the post evaluation step, we recruited 826 participants on Prolific... The final sample comprised N = 790 evaluators” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human condition | encouraged to write posts themselves (i.e., using human inputs only) | learners in online course |  |  | p. 4 ✓ “The Human condition serves as a control and encourages participants to write posts themselves (i.e., using human inputs only).” |
| T1 | T1 |  |  | AI-only condition | encouraged to use GenAI tools to craft their posts without specific guidance | learners in online course |  |  | p. 4 ✓ “In the AI-only condition, participants were encouraged to use GenAI tools to craft their posts without specific guidance on AI use.” |
| T2 | T1 |  |  | AI-assisted condition | encouraged to interact more actively with the AI by refining prompts and editing AI-generated outputs | learners in online course |  |  | p. 4 ✓ “In the AI-assisted condition, participants were additionally encouraged to interact more actively with the AI by refining prompts and editing AI-generated outputs before posting.” |
| C2 | T2 | yes | no_ai_concurrent | Human condition | access the same text box but no interface to use AI | participants on Prolific |  |  | p. 19 ✓ “In the Human condition, participants access the same text box but no interface to use AI” |
| T3 | T2 |  |  | AI-only condition | could revise the post once by sending an additional prompt | participants on Prolific |  |  | p. 19 ✓ “In the AI-only condition, they could revise the post once by sending an additional prompt.” |
| T4 | T2 |  |  | AI-assisted condition | could send additional prompts up to ten times | participants on Prolific |  |  | p. 19 ✓ “In the AI-assisted condition, they could send additional prompts up to ten times.” |
| C3 | T3 | yes | no_ai_concurrent | Evaluating Human posts | evaluate human-generated posts | respondents on Prolific |  |  | p. 20 ✓ “evaluating all three conditions would require substantially more raters per post... We carry forward only one AI condition (i.e., the AI-assisted condition) into the post evaluation” |
| T5 | T3 |  |  | Evaluating AI-assisted posts | evaluate AI-assisted posts | respondents on Prolific |  |  | p. 20 ✓ “The AI-assisted condition allows participants to iterate on the AI-generated output before posting, serving as a closer analog to how consumers use generative AI” |
| C4 | T4 | yes | no_ai_concurrent | Human condition | shown the same text box but no option to use or prompt AI | participants on Prolific | 64 | p. 28 ✓ “Human (n = 64)” | p. 27 ✓ “In the Human condition, participants were shown the same text box but no option to use or prompt AI.” |
| T6 | T4 |  |  | AI-only condition | must use all prompts available to them (i.e., one prompt in AI-only) | participants on Prolific | 65 | p. 28 ✓ “AI-only (n = 65)” | p. 27 ✓ “we enforced that they must use all prompts available to them (i.e., one prompt in AI-only” |
| T7 | T4 |  |  | AI-assisted condition | must use all prompts available to them ... three prompts in the AI-assisted condition | participants on Prolific | 63 | p. 28 ✓ “AI-assisted (n = 63)” | p. 27 ✓ “and three prompts in the AI-assisted condition).” |
| T8 | T4 |  |  | Choice condition | choose between writing the post on their own and using the AI assistant | participants on Prolific | 58 | p. 28 ✓ “Choice (n = 58)” | p. 27 ✓ “We introduced a Choice condition in which participants were asked to choose between writing the post on their own and using the AI assistant.” |
| C5 | T4 | yes | no_ai_concurrent | Choice-Human condition | chose to write manually in the Choice condition | participants on Prolific | 23 | p. 28 ✓ “and 23 (39.7%) chose to write manually” | p. 28 ✗ “Within the Choice condition, posts were further classified as Choice-AI or Choice-Human based on the creator’s decision.” |
| T9 | T4 |  |  | Choice-AI condition | chose to use AI in the Choice condition | participants on Prolific | 35 | p. 28 ✓ “In the Choice condition, 35 participants (60.3%) chose AI” | p. 28 ✓ “In the Choice condition, 35 participants (60.3%) chose AI” |
| C6 | T5 | yes | no_ai_concurrent | Evaluating Human posts | evaluate human-generated posts | respondents on Prolific |  |  | p. 28 ✓ “Each evaluator rated one post from each condition (AI-only, AI-assisted, Choice, Human) in randomized order.” |
| T10 | T5 |  |  | Evaluating AI-only posts | evaluate AI-only posts | respondents on Prolific |  |  | p. 30 ✓ “against a human baseline of 4.82, AI-only posts score 1.43 points higher” |
| T11 | T5 |  |  | Evaluating AI-assisted posts | evaluate AI-assisted posts | respondents on Prolific |  |  | p. 30 ✓ “AI-assisted posts score 1.07 points higher” |
| T12 | T5 |  |  | Evaluating Choice posts | evaluate posts from the Choice condition | respondents on Prolific |  |  | p. 30 ✓ “and Choice posts (collapsing Choice-AI and Choice-Human) score 0.87 points higher” |
| C7 | T5 | yes | no_ai_concurrent | Evaluating Choice-Human posts | evaluate posts written manually in the Choice condition | respondents on Prolific |  |  | p. 30 ✓ “Choice-Humanposts have an estimated mean of 4.98, comparable to the 18In Study 3, theX” |
| T13 | T5 |  |  | Evaluating Choice-AI posts | evaluate posts generated with AI in the Choice condition | respondents on Prolific |  |  | p. 31 ✓ “Choice-AI posts are rated 1.18 points higher than Choice-Human posts” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1_T1 | Likelihood of receiving a comment | probability | up | behaviour |  | other | recipient | whether a post received a comment | p. 13 ✓ “Columns (a) and (b) report the effects on active engagement (i.e., commenting) and passive engagement (i.e., reacting), respectively.” |
| O2_T1 | Likelihood of receiving a reaction | probability | up | behaviour |  | other | recipient | whether a post received a reaction (e.g., likes) | p. 14 ✓ “(b) Passive (i.e., Reacting” |
| O3_T1 | Number of comments | count | up | behaviour |  | other | recipient | count of comments received | p. 15 ✓ “we report the results for the total number of comments and reactions in Web Appendix Table W4” |
| O4_T1 | Number of reactions | count | up | behaviour |  | other | recipient | count of reactions received | p. 56 ✓ “Table W4 (p. 56): Study 1: Effect of Encouraging AI-only and AI-assisted on the Number of Comments and Number of Reactions” |
| O5_T1 | Shannon entropy | index | neutral | performance | other | productivity_quality | output | text analysis of the posts | p. 15 ✓ “Informativeness is measured using Shannon entropy (Lin 1991), which captures the diversity and distribution of words within a document” |
| O6_T1 | Flesch Reading Ease score | score | neutral | performance | other | productivity_quality | output | text analysis of the posts | p. 16 ✓ “Complexity is measured using the Flesch Reading Ease score (Farr, Jenkins, and Paterson 1951), where lower scores indicate more complex and harder-to-read text.” |
| O1_T2 | Shannon entropy | index | neutral | performance | other | productivity_quality | output | text analysis | p. 20 ✓ “Shannon entropy measures informativeness (higher = more diverse vocabulary).” |
| O2_T2 | Flesch Reading Ease score | score | neutral | performance | other | productivity_quality | output | text analysis | p. 20 ✓ “Readability is measured using Flesch Reading Ease (higher = easier to read).” |
| O1_T3 | Perceived engagement | 1-9 scale | up | subjective |  | secondary_outcome | recipient | survey scale items | p. 21 ✓ “we directly assess participants’ perceived engagement with the content through survey questions asking them to rate how engaging the post is” |
| O2_T3 | Likelihood of commenting | probability | up | behaviour |  | other | recipient | whether a comment was written | p. 21 ✓ “we measure active engagement as whether participants wrote a comment below the post (1= yes, 0 = no).” |
| O3_T3 | Likelihood of reacting | probability | up | behaviour |  | other | recipient | clicking reaction buttons | p. 21 ✓ “we measure passive engagement as whether participants clicked a ‘Like?’ or ‘Interesting?’ button” |
| O4_T3 | Perceived informativeness | 1-9 scale | neutral | subjective |  | secondary_outcome | recipient | survey scale | p. 21 ✓ “we asked participants to rate each post on the two dimensions of interest using 1-9 Likert-type scales: informativeness” |
| O5_T3 | Perceived complexity | 1-9 scale | neutral | subjective |  | secondary_outcome | recipient | survey scale | p. 21 ✓ “and complexity (long, wordy, complex; Wasdahl 2024; α = .908).” |
| O1_T4 | Shannon entropy | index | neutral | performance | other | productivity_quality | output | text analysis | p. 29 ✓ “Shannon entropy measures informativeness (higher = more diverse vocabulary).” |
| O2_T4 | Flesch Reading Ease score | score | neutral | performance | other | productivity_quality | output | text analysis | p. 29 ✓ “Readability is measured using Flesch Reading Ease (higher = easier to read).” |
| O1_T5 | Perceived engagement | 1-9 scale | up | subjective |  | secondary_outcome | recipient | survey scale items | p. 30 ✓ “perceived engagement (α = .94) on multi-item scales (see Web Appendix Table W7).” |
| O2_T5 | Likelihood of reacting | probability | up | behaviour |  | other | recipient | clicking reaction buttons | p. 30 ✓ “participants also had the option to like or express interest in a post through reaction buttons, a proxy for passive engagement.” |
| O3_T5 | Perceived informativeness | 1-9 scale | neutral | subjective |  | secondary_outcome | recipient | survey scale | p. 30 ✓ “participants rated informativeness (α = .96)” |
| O4_T5 | Perceived complexity | 1-9 scale | neutral | subjective |  | secondary_outcome | recipient | survey scale | p. 30 ✓ “complexity (α = .94)” |
| O5_T5 | Perceived diagnosticity | 1-9 scale | neutral | subjective |  | secondary_outcome | recipient | survey scale | p. 33 ✓ “operationalization of informativeness based on the diagnosticity or usefulness of content” |
| O6_T5 | Perceived AI involvement | 1-9 scale | neutral | subjective |  | secondary_outcome | recipient | survey scale | p. 35 ✓ “We measure AI detection in Study 3 by asking them, “Please indicate to what extent you believe the content was written by a human, an AI” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1_T1 | full sample |  | ai_vs_no_ai |  | Table 3, Table W5 | In Field Experiment (Study 1), AI-only condition versus Human condition on Likelihood of receiving a comment | p. 13 ✓ “Columns (a) and (b) report the effects on active engagement (i.e., commenting) and passive engagement (i.e., reacting), respectively.” |
| E2 | T1 | T1 vs C | O2_T1 | full sample |  | ai_vs_no_ai |  | Table 3, Table W5 | In Field Experiment (Study 1), AI-only condition versus Human condition on Likelihood of receiving a reaction | p. 13 ✓ “Columns (a) and (b) report the effects on active engagement (i.e., commenting) and passive engagement (i.e., reacting), respectively.” |
| E3 | T1 | T2 vs C | O1_T1 | full sample |  | ai_vs_no_ai |  | Table 3, Table W5 | In Field Experiment (Study 1), AI-assisted condition versus Human condition on Likelihood of receiving a comment | p. 13 ✓ “Columns (a) and (b) report the effects on active engagement (i.e., commenting) and passive engagement (i.e., reacting), respectively.” |
| E4 | T1 | T2 vs C | O2_T1 | full sample |  | ai_vs_no_ai |  | Table 3, Table W5 | In Field Experiment (Study 1), AI-assisted condition versus Human condition on Likelihood of receiving a reaction | p. 13 ✓ “Columns (a) and (b) report the effects on active engagement (i.e., commenting) and passive engagement (i.e., reacting), respectively.” |
| E5 | T1 | T1 vs C | O3_T1 | full sample |  | ai_vs_no_ai |  | Table W4, Table W5 | In Field Experiment (Study 1), AI-only condition versus Human condition on Number of comments | p. 15 ✓ “we report the results for the total number of comments and reactions in Web Appendix Table W4” |
| E6 | T1 | T1 vs C | O4_T1 | full sample |  | ai_vs_no_ai |  | Table W4, Table W5 | In Field Experiment (Study 1), AI-only condition versus Human condition on Number of reactions | p. 15 ✓ “we report the results for the total number of comments and reactions in Web Appendix Table W4” |
| E7 | T1 | T2 vs C | O3_T1 | full sample |  | ai_vs_no_ai |  | Table W4, Table W5 | In Field Experiment (Study 1), AI-assisted condition versus Human condition on Number of comments | p. 15 ✓ “we report the results for the total number of comments and reactions in Web Appendix Table W4” |
| E8 | T1 | T2 vs C | O4_T1 | full sample |  | ai_vs_no_ai |  | Table W4, Table W5 | In Field Experiment (Study 1), AI-assisted condition versus Human condition on Number of reactions | p. 15 ✓ “we report the results for the total number of comments and reactions in Web Appendix Table W4” |
| E9 | T1 | T1 vs C | O5_T1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Field Experiment (Study 1), AI-only condition versus Human condition on Shannon entropy | p. 16 ✓ “The results of this analysis appear in Table 4. Relative to the Human condition, posts in the AI encouragement conditions are more informative and more complex.” |
| E10 | T1 | T1 vs C | O6_T1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Field Experiment (Study 1), AI-only condition versus Human condition on Flesch Reading Ease score | p. 16 ✓ “The results of this analysis appear in Table 4. Relative to the Human condition, posts in the AI encouragement conditions are more informative and more complex.” |
| E11 | T1 | T2 vs C | O5_T1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Field Experiment (Study 1), AI-assisted condition versus Human condition on Shannon entropy | p. 16 ✓ “The results of this analysis appear in Table 4. Relative to the Human condition, posts in the AI encouragement conditions are more informative and more complex.” |
| E12 | T1 | T2 vs C | O6_T1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Field Experiment (Study 1), AI-assisted condition versus Human condition on Flesch Reading Ease score | p. 16 ✓ “The results of this analysis appear in Table 4. Relative to the Human condition, posts in the AI encouragement conditions are more informative and more complex.” |
| E13 | T1 | T1 vs C | O1_T1 | excluding Human learners mentioning AI |  | ai_vs_no_ai |  | Table W3 | In Field Experiment (Study 1), AI-only condition versus Human condition on Likelihood of receiving a comment, for excluding Human learners mentioning AI | p. 15 ✓ “Web Appendix Table W3 reports the results, which are consistent.” |
| E14 | T1 | T1 vs C | O2_T1 | excluding Human learners mentioning AI |  | ai_vs_no_ai |  | Table W3 | In Field Experiment (Study 1), AI-only condition versus Human condition on Likelihood of receiving a reaction, for excluding Human learners mentioning AI | p. 15 ✓ “Web Appendix Table W3 reports the results, which are consistent.” |
| E15 | T1 | T2 vs C | O1_T1 | excluding Human learners mentioning AI |  | ai_vs_no_ai |  | Table W3 | In Field Experiment (Study 1), AI-assisted condition versus Human condition on Likelihood of receiving a comment, for excluding Human learners mentioning AI | p. 15 ✓ “Web Appendix Table W3 reports the results, which are consistent.” |
| E16 | T1 | T2 vs C | O2_T1 | excluding Human learners mentioning AI |  | ai_vs_no_ai |  | Table W3 | In Field Experiment (Study 1), AI-assisted condition versus Human condition on Likelihood of receiving a reaction, for excluding Human learners mentioning AI | p. 15 ✓ “Web Appendix Table W3 reports the results, which are consistent.” |
| E17 | T1 | T1 vs C | O3_T1 | excluding Human learners mentioning AI |  | ai_vs_no_ai |  | Table W3 | In Field Experiment (Study 1), AI-only condition versus Human condition on Number of comments, for excluding Human learners mentioning AI | p. 15 ✓ “Web Appendix Table W3 reports the results, which are consistent.” |
| E18 | T1 | T1 vs C | O4_T1 | excluding Human learners mentioning AI |  | ai_vs_no_ai |  | Table W3 | In Field Experiment (Study 1), AI-only condition versus Human condition on Number of reactions, for excluding Human learners mentioning AI | p. 15 ✓ “Web Appendix Table W3 reports the results, which are consistent.” |
| E19 | T1 | T2 vs C | O3_T1 | excluding Human learners mentioning AI |  | ai_vs_no_ai |  | Table W3 | In Field Experiment (Study 1), AI-assisted condition versus Human condition on Number of comments, for excluding Human learners mentioning AI | p. 15 ✓ “Web Appendix Table W3 reports the results, which are consistent.” |
| E20 | T1 | T2 vs C | O4_T1 | excluding Human learners mentioning AI |  | ai_vs_no_ai |  | Table W3 | In Field Experiment (Study 1), AI-assisted condition versus Human condition on Number of reactions, for excluding Human learners mentioning AI | p. 15 ✓ “Web Appendix Table W3 reports the results, which are consistent.” |
| E21 | T2 | T3 vs C2 | O1_T2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Online Experiment Post Generation (Study 2), AI-only condition versus Human condition on Shannon entropy | p. 20 ✓ “As in the field experiment, we find that the content of posts in the AI-only and AI-assisted conditions is more informative and more complex than the content posted in the Human condition.” |
| E22 | T2 | T3 vs C2 | O2_T2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Online Experiment Post Generation (Study 2), AI-only condition versus Human condition on Flesch Reading Ease score | p. 20 ✓ “As in the field experiment, we find that the content of posts in the AI-only and AI-assisted conditions is more informative and more complex than the content posted in the Human condition.” |
| E23 | T2 | T4 vs C2 | O1_T2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Online Experiment Post Generation (Study 2), AI-assisted condition versus Human condition on Shannon entropy | p. 20 ✓ “As in the field experiment, we find that the content of posts in the AI-only and AI-assisted conditions is more informative and more complex than the content posted in the Human condition.” |
| E24 | T2 | T4 vs C2 | O2_T2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Online Experiment Post Generation (Study 2), AI-assisted condition versus Human condition on Flesch Reading Ease score | p. 20 ✓ “As in the field experiment, we find that the content of posts in the AI-only and AI-assisted conditions is more informative and more complex than the content posted in the Human condition.” |
| E25 | T2 | T3 vs T4 | O1_T2 | full sample |  | ai_vs_ai |  | Table 5 | In Online Experiment Post Generation (Study 2), AI-only condition versus AI-assisted condition on Shannon entropy | p. 20 ✓ “However, we did not detect significant differences in the content between the AI-only vs. the AI-assisted conditions.” |
| E26 | T2 | T3 vs T4 | O2_T2 | full sample |  | ai_vs_ai |  | Table 5 | In Online Experiment Post Generation (Study 2), AI-only condition versus AI-assisted condition on Flesch Reading Ease score | p. 20 ✓ “However, we did not detect significant differences in the content between the AI-only vs. the AI-assisted conditions.” |
| E27 | T3 | T5 vs C3 | O1_T3 | full sample |  | ai_vs_no_ai |  | Table 6, Table W8 | In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived engagement | p. 24 ✓ “For the main effect models we examine the effects of post type (AI-assisted vs. Human) on three engagement metrics: perceived engagement, active engagement (i.e., commenting), and passive engagement (i.e., reacting).” |
| E28 | T3 | T5 vs C3 | O2_T3 | full sample |  | ai_vs_no_ai |  | Table 6, Table W8 | In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Likelihood of commenting | p. 24 ✓ “For the main effect models we examine the effects of post type (AI-assisted vs. Human) on three engagement metrics: perceived engagement, active engagement (i.e., commenting), and passive engagement (i.e., reacting).” |
| E29 | T3 | T5 vs C3 | O3_T3 | full sample |  | ai_vs_no_ai |  | Table 6, Table W8 | In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Likelihood of reacting | p. 24 ✓ “For the main effect models we examine the effects of post type (AI-assisted vs. Human) on three engagement metrics: perceived engagement, active engagement (i.e., commenting), and passive engagement (i.e., reacting).” |
| E30 | T3 | T5 vs C3 | O4_T3 | full sample |  | ai_vs_no_ai |  | Table 7 | In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived informativeness | p. 25 ✓ “The results show consistent patterns across all three engagement measures. The total effect is positive for all three models suggesting that AI-generated posts have positive indirect effects overall.” |
| E31 | T3 | T5 vs C3 | O5_T3 | full sample |  | ai_vs_no_ai |  | Table 7 | In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived complexity | p. 25 ✓ “The results show consistent patterns across all three engagement measures. The total effect is positive for all three models suggesting that AI-generated posts have positive indirect effects overall.” |
| E32 | T3 | T5 vs C3 | O1_T3 | Disclosed vs Not Disclosed |  | interaction |  | Table 6 | In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived engagement, for Disclosed vs Not Disclosed | p. 24 ✓ “Table 6: Study 2: Effect of AI on Perceived, Active, and Passive Engagement ... AI×Disclosure” |
| E33 | T3 | T5 vs C3 | O2_T3 | Disclosed vs Not Disclosed |  | interaction |  | Table 6 | In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Likelihood of commenting, for Disclosed vs Not Disclosed | p. 24 ✓ “Table 6: Study 2: Effect of AI on Perceived, Active, and Passive Engagement ... AI×Disclosure” |
| E34 | T3 | T5 vs C3 | O3_T3 | Disclosed vs Not Disclosed |  | interaction |  | Table 6 | In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Likelihood of reacting, for Disclosed vs Not Disclosed | p. 24 ✓ “Table 6: Study 2: Effect of AI on Perceived, Active, and Passive Engagement ... AI×Disclosure” |
| E35 | T4 | T6 vs C4 | O1_T4 | full sample |  | ai_vs_no_ai |  | Table 8 | In Online Experiment Post Generation (Study 3), AI-only condition versus Human condition on Shannon entropy | p. 28 ✓ “Consistent with earlier findings, Panel A shows that both AI-only and AI-assisted posts exhibit higher entropy and are less readable than Human posts” |
| E36 | T4 | T6 vs C4 | O2_T4 | full sample |  | ai_vs_no_ai |  | Table 8 | In Online Experiment Post Generation (Study 3), AI-only condition versus Human condition on Flesch Reading Ease score | p. 28 ✓ “Consistent with earlier findings, Panel A shows that both AI-only and AI-assisted posts exhibit higher entropy and are less readable than Human posts” |
| E37 | T4 | T7 vs C4 | O1_T4 | full sample |  | ai_vs_no_ai |  | Table 8 | In Online Experiment Post Generation (Study 3), AI-assisted condition versus Human condition on Shannon entropy | p. 28 ✓ “Consistent with earlier findings, Panel A shows that both AI-only and AI-assisted posts exhibit higher entropy and are less readable than Human posts” |
| E38 | T4 | T7 vs C4 | O2_T4 | full sample |  | ai_vs_no_ai |  | Table 8 | In Online Experiment Post Generation (Study 3), AI-assisted condition versus Human condition on Flesch Reading Ease score | p. 28 ✓ “Consistent with earlier findings, Panel A shows that both AI-only and AI-assisted posts exhibit higher entropy and are less readable than Human posts” |
| E39 | T4 | T6 vs T7 | O1_T4 | full sample |  | ai_vs_ai |  | Table 8 | In Online Experiment Post Generation (Study 3), AI-only condition versus AI-assisted condition on Shannon entropy | p. 28 ✓ “with minimal differences between the two AI conditions.” |
| E40 | T4 | T6 vs T7 | O2_T4 | full sample |  | ai_vs_ai |  | Table 8 | In Online Experiment Post Generation (Study 3), AI-only condition versus AI-assisted condition on Flesch Reading Ease score | p. 28 ✓ “with minimal differences between the two AI conditions.” |
| E41 | T4 | T9 vs C5 | O1_T4 | full sample |  | association |  | Table 8 | In Online Experiment Post Generation (Study 3), Choice-AI condition versus Choice-Human condition on Shannon entropy | p. 28 ✓ “In the Choice setting (Panel B), AI-generated posts remain significantly less readable than Human posts, but the difference in informativeness is not statistically significant.” |
| E42 | T4 | T9 vs C5 | O2_T4 | full sample |  | association |  | Table 8 | In Online Experiment Post Generation (Study 3), Choice-AI condition versus Choice-Human condition on Flesch Reading Ease score | p. 28 ✓ “In the Choice setting (Panel B), AI-generated posts remain significantly less readable than Human posts, but the difference in informativeness is not statistically significant.” |
| E43 | T5 | T10 vs C6 | O1_T5 | full sample |  | ai_vs_no_ai |  | Table 9 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Perceived engagement | p. 30 ✓ “In Panel A, our results show that AI posts are rated as significantly higher in perceived engagement than human-written posts.” |
| E44 | T5 | T10 vs C6 | O2_T5 | full sample |  | ai_vs_no_ai |  | Table 9 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Likelihood of reacting | p. 30 ✓ “The passive engagement results are consistent with the perceived engagement ratings.” |
| E45 | T5 | T11 vs C6 | O1_T5 | full sample |  | ai_vs_no_ai |  | Table 9 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived engagement | p. 30 ✓ “In Panel A, our results show that AI posts are rated as significantly higher in perceived engagement than human-written posts.” |
| E46 | T5 | T11 vs C6 | O2_T5 | full sample |  | ai_vs_no_ai |  | Table 9 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Likelihood of reacting | p. 30 ✓ “The passive engagement results are consistent with the perceived engagement ratings.” |
| E47 | T5 | T12 vs C6 | O1_T5 | full sample |  | ai_vs_no_ai |  | Table 9 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice posts versus Evaluating Human posts on Perceived engagement | p. 30 ✓ “In Panel A, our results show that AI posts are rated as significantly higher in perceived engagement than human-written posts.” |
| E48 | T5 | T12 vs C6 | O2_T5 | full sample |  | ai_vs_no_ai |  | Table 9 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice posts versus Evaluating Human posts on Likelihood of reacting | p. 30 ✓ “The passive engagement results are consistent with the perceived engagement ratings.” |
| E49 | T5 | T13 vs C7 | O1_T5 | full sample |  | association |  | Table 9 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Perceived engagement | p. 31 ✓ “Choice-AI posts are rated 1.18 points higher than Choice-Human posts” |
| E50 | T5 | T13 vs C7 | O2_T5 | full sample |  | association |  | Table 9 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Likelihood of reacting | p. 31 ✓ “within the Choice condition, Choice-AI posts are 15.6 percentage points more likely to receive a reaction than Choice-Human posts” |
| E51 | T5 | T10 vs C6 | O3_T5 | full sample |  | ai_vs_no_ai |  | Table 10 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Perceived informativeness | p. 33 ✓ “The indirect effect of AI-only (vs. Human) through informativeness is positive and significant” |
| E52 | T5 | T10 vs C6 | O4_T5 | full sample |  | ai_vs_no_ai |  | Table 10 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Perceived complexity | p. 33 ✓ “The indirect effect of AI-only (vs. Human) through informativeness is positive and significant” |
| E53 | T5 | T11 vs C6 | O3_T5 | full sample |  | ai_vs_no_ai |  | Table 10 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived informativeness | p. 33 ✓ “Similar patterns emerge for AI-assisted” |
| E54 | T5 | T11 vs C6 | O4_T5 | full sample |  | ai_vs_no_ai |  | Table 10 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived complexity | p. 33 ✓ “Similar patterns emerge for AI-assisted” |
| E55 | T5 | T13 vs C6 | O3_T5 | full sample |  | association |  | Table 10 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Human posts on Perceived informativeness | p. 32 ✓ “Table 10: Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content ... a13: Ch-AI→Inform.” |
| E56 | T5 | T13 vs C6 | O4_T5 | full sample |  | association |  | Table 10 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Human posts on Perceived complexity | p. 32 ✓ “Table 10: Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content ... a23: Ch-AI→Complexity” |
| E57 | T5 | C7 vs C6 | O3_T5 | full sample |  | ai_vs_no_ai |  | Table 10 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-Human posts versus Evaluating Human posts on Perceived informativeness | p. 32 ✓ “Table 10: Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content ... a14: Ch-Hum→Inform.” |
| E58 | T5 | C7 vs C6 | O4_T5 | full sample |  | ai_vs_no_ai |  | Table 10 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-Human posts versus Evaluating Human posts on Perceived complexity | p. 32 ✓ “Table 10: Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content ... a24: Ch-Hum→Complexity” |
| E59 | T5 | T13 vs C7 | O3_T5 | full sample |  | association |  | Table 10 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Perceived informativeness | p. 33 ✓ “The total indirect effect contrast between Choice-AI and Choice-Human is large and significant for both perceived engagement ... driven mostly by the informativeness pathway.” |
| E60 | T5 | T13 vs C7 | O4_T5 | full sample |  | association |  | Table 10 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Perceived complexity | p. 33 ✓ “The total indirect effect contrast between Choice-AI and Choice-Human is large and significant for both perceived engagement ... driven mostly by the informativeness pathway.” |
| E61 | T5 | T10 vs C6 | O5_T5 | full sample |  | ai_vs_no_ai |  | Table W9 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Perceived diagnosticity | p. 63 ✓ “Table W9 replaces informativeness with diagnosticity as the first mediator.” |
| E62 | T5 | T11 vs C6 | O5_T5 | full sample |  | ai_vs_no_ai |  | Table W9 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived diagnosticity | p. 63 ✓ “Table W9 replaces informativeness with diagnosticity as the first mediator.” |
| E63 | T5 | T13 vs C6 | O5_T5 | full sample |  | association |  | Table W9 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Human posts on Perceived diagnosticity | p. 63 ✓ “Table W9 replaces informativeness with diagnosticity as the first mediator.” |
| E64 | T5 | C7 vs C6 | O5_T5 | full sample |  | ai_vs_no_ai |  | Table W9 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-Human posts versus Evaluating Human posts on Perceived diagnosticity | p. 63 ✓ “Table W9 replaces informativeness with diagnosticity as the first mediator.” |
| E65 | T5 | T13 vs C7 | O5_T5 | full sample |  | association |  | Table W9 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Perceived diagnosticity | p. 64 ✓ “Table W9: Appendix: Mediation of AI Effects on Engagement via Diagnosticity and Complexity ... ∆ (Ch-AI−Ch-Hum)” |
| E66 | T5 | T10 vs C6 | O6_T5 | full sample |  | ai_vs_no_ai |  |  | In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Perceived AI involvement | p. 35 ✓ “Posts in AI-only condition (7.38) and those in the AI-assisted condition (7.17) are rated significantly higher on perceived AI involvement than those in the Human condition (3.92; both p < .001).” |
| E67 | T5 | T11 vs C6 | O6_T5 | full sample |  | ai_vs_no_ai |  |  | In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived AI involvement | p. 35 ✓ “Posts in AI-only condition (7.38) and those in the AI-assisted condition (7.17) are rated significantly higher on perceived AI involvement than those in the Human condition (3.92; both p < .001).” |
| E68 | T5 | C7 vs C6 | O6_T5 | full sample |  | ai_vs_no_ai |  |  | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-Human posts versus Evaluating Human posts on Perceived AI involvement | p. 35 ✓ “Posts in the Choice-Human condition (4.02) are indistinguishable from the Human baseline (p = .69)” |
| E69 | T5 | T13 vs C6 | O6_T5 | full sample |  | association |  |  | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Human posts on Perceived AI involvement | p. 35 ✓ “while those in the Choice-AI condition (6.71) are rated as more AI-generated than Human posts (p < .0001)” |
| E70 | T5 | T10 vs T13 | O6_T5 | full sample |  | association |  |  | In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Choice-AI posts on Perceived AI involvement | p. 35 ✓ “though somewhat less so than assigned AI posts (AI-only 35 Electronic copy available” |
| E71 | T5 | T10 vs C6 | O1_T5 | high AI detection vs low AI detection |  | interaction |  | Table W11 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Perceived engagement, for high AI detection vs low AI detection | p. 66 ✗ “Interaction of AI conditions with Perceived AI Detection Score. ... Lim-AI×Moderator” |
| E72 | T5 | T10 vs C6 | O2_T5 | high AI detection vs low AI detection |  | interaction |  | Table W11 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Likelihood of reacting, for high AI detection vs low AI detection | p. 66 ✗ “Interaction of AI conditions with Perceived AI Detection Score. ... Lim-AI×Moderator” |
| E73 | T5 | T11 vs C6 | O1_T5 | high AI detection vs low AI detection |  | interaction |  | Table W11 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived engagement, for high AI detection vs low AI detection | p. 66 ✗ “Interaction of AI conditions with Perceived AI Detection Score. ... Iter-AI×Moderator” |
| E74 | T5 | T11 vs C6 | O2_T5 | high AI detection vs low AI detection |  | interaction |  | Table W11 | In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Likelihood of reacting, for high AI detection vs low AI detection | p. 66 ✗ “Interaction of AI conditions with Perceived AI Detection Score. ... Iter-AI×Moderator” |
| E75 | T5 | T12 vs C6 | O1_T5 | high AI detection vs low AI detection |  | interaction |  | Table W11 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice posts versus Evaluating Human posts on Perceived engagement, for high AI detection vs low AI detection | p. 66 ✗ “Interaction of AI conditions with Perceived AI Detection Score. ... Choice×Moderator” |
| E76 | T5 | T12 vs C6 | O2_T5 | high AI detection vs low AI detection |  | interaction |  | Table W11 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice posts versus Evaluating Human posts on Likelihood of reacting, for high AI detection vs low AI detection | p. 66 ✗ “Interaction of AI conditions with Perceived AI Detection Score. ... Choice×Moderator” |
| E77 | T5 | T13 vs C7 | O1_T5 | high AI detection vs low AI detection |  | interaction |  | Table W11 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Perceived engagement, for high AI detection vs low AI detection | p. 66 ✗ “Interaction of AI conditions with Perceived AI Detection Score. ... Choice-AI×Moderator” |
| E78 | T5 | T13 vs C7 | O2_T5 | high AI detection vs low AI detection |  | interaction |  | Table W11 | In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Likelihood of reacting, for high AI detection vs low AI detection | p. 66 ✗ “Interaction of AI conditions with Perceived AI Detection Score. ... Choice-AI×Moderator” |

## b. The exhibits as printed

### Table 1 (p. 9) — Overview of Studies: Goals, Design, and Results that Motivate Subsequent Study

Cells found on the page: 6/6 (table_cells).

| Study Goal | Study Design | Operationalization of Treatment | Key Findings |
|---|---|---|---|
| Study 1: How does encouraging AI use affect active and passive engagement in online learning platforms? | Field experiment on Yellowdig, randomly assigning learners to three conditions (i.e., AI-only, AI-assisted, Human) for creating weekly discussion forum posts using AI, using AI with modifications, or using human inputs. | • AI-only: Learners instructed to simply use AI without further guidance • AI-assisted: Learners instructed to use AI with additional improvements and iterations | Encouraging AI use increases passive engagement but does not increase active engagement. Informativeness and complexity of content are potential mechanisms. |
| Study 2: How does AI use affect active and passive engagement? What are the mechanisms for the effects? Does AI use disclosure explain the results? | Controlled experiment mirroring Study 1, assigning users in an online experiment to three conditions (i.e., AI-only, AI-assisted, Human) to create posts; separate set of users evaluate these posts with and without source disclosure labels. | • AI-only: Participants allowed only one additional prompt • AI-assisted: Participants allowed upto 10 prompts | Posts in the AI-assisted condition receive higher passive engagement, driven by informativeness and complexity of content. No significant effect on active engagement. No evidence of AI disclosure effects. Users don’t use all available prompts in the AI-assisted condition; we enforce prompt use in Study 3. |
| Study 3: How does AI use affect passive engagement? What are the mechanisms for the effects? Does the choice to use AI explain the results? | Controlled experiment with forced prompt usage plus a choice condition (i.e., AI-only, AI-assisted, Choice, Human). | • AI-only: Participants have to use one additional prompt • AI-assisted: Participants have to use three prompts • Choice: Participants asked to choose between AI (i.e., use three prompts) and no AI use | The effects of AI on engagement (i.e., higher passive engagement through informativeness and complexity mechanisms) replicate above and beyond self-selection effects. |

*Notes:* Notes: In Studies 1 and 2, we measure active and passive engagement as the likelihood of a post receiving a comment or a reaction respectively. In Studies 2 and 3, we also measure perceived engagement through scale items. All three studies included a baseline control (i.e., Human condition) that asks learners to craft the posts themselves.

### Table 2 (p. 13) — Study 1: Descriptive Characteristics of Participants in the AI-only, AI-assisted, and Human Conditions

Cells found on the page: 48/48 (table_cells).

|  | Mean (AI-only) | Mean (AI-assisted) | Mean (Human) | p (1-3) | p (2-3) | p (1-2) |
|---|---|---|---|---|---|---|
| Age | 37.90 | 37.78 | 36.65 | .12 | .17 | .88 |
| Gender (Male) | .61 | .61 | .61 | .99 | .91 | .90 |
| International student | .23 | .18 | .26 | .52 | .07 | .25 |
| Past course experience | .24 | .26 | .20 | .41 | .17 | .59 |
| Current degree program (MBA) | .96 | .98 | .98 | .45 | .99 | .45 |
| Pre-period Activity on “Introduction” Posts |  |  |  |  |  |  |
| Posted or not | .71 | .71 | .72 | .98 | .80 | .79 |
| Reaction or not | .18 | .18 | .10 | .10 | .09 | .99 |
| Comment or not | .88 | .89 | .81 | .15 | .11 | .90 |

*Notes:* Notes: AI = Artificial Intelligence. Prior course experience refers to completing an introductory analytics course before joining the focal course. Current degree program refers to enrollment in the online Master of Business Administration (MBA) program; other online programs are Master of Science in Management or in Accountancy. N = 452 learners. Pre-period activity is activity before the intervention started and is computed at the user level for whether a user made a post and at the user-post level for whether the user’s post received a reaction or comment. “Introduction posts” refer to posts by learners introducing themselves in the first week.

### Table 3 (p. 14) — Study 1: Effect of Encouraging Generative AI Use on Active and Passive Engagement

Cells found on the page: 19/19 (table_cells).

|  | (a) Active (i.e., Commenting) | (b) Passive (i.e., Reacting) |
|---|---|---|
| AI-only | -.063 | -.018 |
| AI-only (SE) | (.037) | (.028) |
| AI-only (p) | p = .085 | p = .525 |
| AI-assisted | -.055 | 0.074 |
| AI-assisted (SE) | (.036) | (.032) |
| AI-assisted (p) | p = .125 | p = .023 |
| Intercept | .742 | .223 |
| Intercept (SE) | (.026) | (.021) |
| Intercept (p) | p < .001 | p < .001 |
| AI-only % effect | - | - |
| AI-assisted % effect | - | 33% |

*Notes:* Notes: Robust standard errors clustered at the user level are in parentheses. N = 1,441 posts. Reference group = Human. Reaction refers to likes on posts.

### Table 4 (p. 16) — Study 1: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions

Cells found on the page: 12/12 (table_cells).

|  | Mean (AI-only) | Mean (AI-assisted) | Mean (Human) | p (1-3) | p (2-3) | p (1-2) |
|---|---|---|---|---|---|---|
| Informativeness |  |  |  |  |  |  |
| Shannon entropy | 4.25 | 4.33 | 4.06 | .000 | .000 | .010 |
| Complexity |  |  |  |  |  |  |
| Readability score | 32.86 | 35.46 | 43.08 | .000 | .000 | .050 |

*Notes:* Notes: Shannon entropy measures informativeness (higher = more diverse vocabulary). Readability is measured using Flesch Reading Ease (higher = easier to read). N = 1,441 posts.

### Table 5 (p. 20) — Study 2: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions

Cells found on the page: 12/12 (table_cells).

|  | Mean (AI-only) | Mean (AI-assisted) | Mean (Human) | p (1−3) | p (2−3) | p (1−2) |
|---|---|---|---|---|---|---|
| Informativeness |  |  |  |  |  |  |
| Shannon entropy | 4.41 | 4.39 | 4.25 | <0.001 | <0.001 | 0.65 |
| Complexity |  |  |  |  |  |  |
| Readability score | 24.59 | 24.92 | 43.34 | <0.001 | <0.001 | 0.86 |

*Notes:* Notes: Values represent group means. Shannon entropy measures informativeness (higher = more diverse vocabulary). Readability is measured using Flesch Reading Ease (higher = easier to read). N = 178 posts.

### Table 6 (p. 24) — Study 2: Effect of AI on Perceived, Active, and Passive Engagement

Cells found on the page: 43/43 (table_cells).

| Parameter | Perceived Est. | Perceived SE | Perceived p | Active Est. | Active ∆P | Active SE | Active p | Passive Est. | Passive ∆P | Passive SE | Passive p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Intercept (Human) | 5.783 | .102 | <.001 | -.504 | -.201 | .113 | <.001 | .126 | — | .088 | .153 |
| AI-assisted (vs. Human) | .319 | .123 | .010 | -.153 | -.061 | .104 | .142 | .152 | .061 | .089 | .089 |
| Disclosure | -.037 | .090 | .684 | -.092 | -.037 | .104 | .377 | -.024 | -.010 | .089 | .786 |
| AI×Disclosure | -.097 | .128 | .448 | .072 | .029 | .147 | .628 | -.004 | -.002 | .126 | .974 |

*Notes:* Notes: Perceived Engagement analyzed via linear mixed model; binary DVs analyzed via mixed-effects probit. ∆P is a first-order approximation of the change in predicted probability, evaluated at the mean linear predictor; values can be interpreted as percentage-point changes. Model-implied baseline probabilities in the reference (Human, no disclosure) condition are P(Active = 1) ≈ .414 and P(Passive = 1) ≈ .528 on the marginal (population-averaged) scale. Variance components: σ2 participant: Engagement = 1.674, Commented = 4.306, React = 2.199; σ2 post: Engagement = .170, Commented < .001, React < .001.

### Table 7 (p. 25) — Study 2: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content

Cells found on the page: 60/60 (table_cells).

| Effect | Perceived Est. | Perceived SD | Perceived p | Active Est. | Active ∆P | Active SD | Active p | Passive Est. | Passive ∆P | Passive SD | Passive p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Indirect Effects |  |  |  |  |  |  |  |  |  |  |  |
| Informativeness | .457 | .072 | <.001 | .110 | .038 | .031 | <.001 | .133 | .035 | .032 | <.001 |
| Complexity | -.043 | .014 | <.001 | -.034 | -.012 | .020 | .028 | -.010 | -.003 | .014 | .400 |
| Total Indirect | .412 | .074 | <.001 | .075 | .026 | .037 | .034 | .123 | .032 | .035 | <.001 |
| c′ (Source→DV) | -.147 | .082 | .074 | -.210 | -.072 | .098 | .028 | .005 | .001 | .075 | .954 |
| Path Estimates |  |  |  |  |  |  |  |  |  |  |  |
| a1 (Source→Info) | .591 | .092 | <.001 | .601 | — | .120 | <.001 | .599 | — | .118 | <.001 |
| b1 (Info→DV) | .773 | .019 | <.001 | .186 | .064 | .034 | <.001 | .226 | .059 | .029 | <.001 |
| a2 (Source→Complexity) | .526 | .129 | <.001 | .525 | — | .131 | <.001 | .525 | — | .131 | <.001 |
| b2 (Complexity→DV) | -.085 | .018 | <.001 | -.069 | -.024 | .032 | .028 | -.020 | -.005 | .024 | .400 |

*Notes:* Notes: Unstandardized estimates with posterior SD. p-values are two-sided posterior predictive p-values computed from the MCMC posterior distribution. These are analogous to frequentist p-values but derived entirely from the posterior and do not assume repeated sampling. ∆P is a first-order approximation of the change in predicted probability, obtained by evaluating the probit marginal effect at the model-implied base rate; values can be interpreted as percentage-point changes in the probability of the outcome per unit change in the predictor.

### Table 8 (p. 29) — Study 3: Descriptive Characteristics of the Textual Posts

Cells found on the page: 18/18 (table_cells).

**Panel Panel A: AI-only , AI-assisted, and Human Conditions**

**Panel A: AI-only , AI-assisted, and Human Conditions**
| Metric | (1) AI-only | (2) AI-assisted | (3) Human | p-value (1) vs. (3) | p-value (2) vs. (3) | p-value (1) vs. (2) |
|---|---|---|---|---|---|---|
| Informativeness |  |  |  |  |  |  |
| Shannon entropy | 4.40 | 4.41 | 4.16 | <.001 | <.001 | .786 |
| Complexity |  |  |  |  |  |  |
| Readability score | 17.55 | 20.18 | 50.02 | <.001 | <.001 | .155 |

**Panel Panel B: Choice Conditions**

**Panel B: Choice Conditions**
| Metric | (1) Choice-AI | (2) Choice-Human | p-value (1) vs. (2) |
|---|---|---|---|
| Informativeness |  |  |  |
| Shannon entropy | 4.33 | 4.27 | .450 |
| Complexity |  |  |  |
| Readability score | 23.71 | 46.47 | <.001 |

*Notes:* Notes: This table reports descriptive text characteristics for posts generated in Study 3 across conditions. Panel A compares posts from the AI-only, AI-assisted, and Human conditions. Panel B compares posts from participants who chose to use AI (Choice-AI) vs. those who chose to write manually (Choice-Human) in the Choice condition. Shannon entropy measures informativeness (higher = more diverse vocabulary). Readability is measured using Flesch Reading Ease (higher = easier to read). All p-values are from two-sample Welch’s t-tests.

### Table 9 (p. 31) — Study 3: Effect of Generative AI on Perceived and Passive Engagement

Cells found on the page: 40/40 (table_cells).

**Panel Panel A: AI-only, AI-assisted, & Choice vs. Human**

**Panel A: AI-only, AI-assisted, & Choice vs. Human**
| Parameter | Perceived Est. | Perceived SE | Perceived p | Passive Est. | Passive ∆P | Passive SE | Passive p |
|---|---|---|---|---|---|---|---|
| Intercept (Human) | 4.820 | 0.101 | <.001 | -0.565 | — | 0.075 | <.001 |
| AI-only (vs. Human) | 1.428 | 0.127 | <.001 | 0.562 | 0.213 | 0.078 | <.001 |
| AI-assisted (vs. Human) | 1.074 | 0.128 | <.001 | 0.468 | 0.175 | 0.078 | <.001 |
| Choice (vs. Human) | 0.867 | 0.130 | <.001 | 0.386 | 0.143 | 0.078 | <.001 |

**Panel Panel B: Choice-AI vs. Choice-Human**

**Panel B: Choice-AI vs. Choice-Human**
| Parameter | Perceived Est. | Perceived SE | Perceived p | Passive Est. | Passive ∆P | Passive SE | Passive p |
|---|---|---|---|---|---|---|---|
| Intercept (Choice-Human) | 4.978 | 0.165 | <.001 | -0.358 | — | 0.078 | <.001 |
| Choice-AI (vs. Choice-Human) | 1.176 | 0.213 | <.001 | 0.398 | 0.156 | 0.100 | <.001 |

*Notes:* Notes: Perceived Engagement analyzed via linear mixed model; Passive Engagement analyzed via mixed-effects probit. ∆P is a first-order approximation of the change in predicted probability, evaluated at the mean linear predictor; values can be interpreted as percentage-point changes. Model-implied cluster-specific baseline probabilities of reacting in the reference condition are P(React = 1) ≈ .286 for Panel A (Human) and P(React = 1) ≈ .360 for Panel B (Choice-Human). Panel A uses a 4-level condition factor with Human as baseline; the Choice level collapses Choice-AI and Choice-Human. Panel B includes a random intercept for post only; the respondent intercept was dropped because each evaluator rated exactly one Choice-condition post. The probit residual variance is fixed at 1 for identification. Variance components: Panel A: σ2 respondent = 1.685 (Engagement), 1.967 (React); σ2 post = 0.335 (Engagement), 0.002 (React); σ2 residual = 2.304 (Engagement). Panel B: σ2 post = 0.344 (Engagement), 0.019 (React); σ2 residual = 3.861 (Engagement).

### Table 10 (p. 32) — Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content

Cells found on the page: 60/60 (table_cells).

|  | Perceived Est. | Perceived SD | Perceived p | Passive Est. | Passive ∆P | Passive SD | Passive p |
|---|---|---|---|---|---|---|---|
| Specific Indirect Effects (vs. Human) |  |  |  |  |  |  |  |
| via Inform. (AI-only) | 1.306 | 0.081 | <.001 | 1.054 | 0.417 | 0.105 | <.001 |
| via Inform. (AI-assisted) | 0.956 | 0.079 | <.001 | 0.769 | 0.304 | 0.092 | <.001 |
| via Inform. (Ch-AI) | 1.223 | 0.093 | <.001 | 0.995 | 0.393 | 0.113 | <.001 |
| via Inform. (Ch-Hum) | 0.167 | 0.104 | 0.055 | 0.118 | 0.047 | 0.106 | 0.126 |
| via Complexity (AI-only) | -0.020 | 0.025 | 0.208 | -0.021 | -0.008 | 0.028 | 0.213 |
| via Complexity (AI-assisted) | -0.079 | 0.025 | <.001 | -0.086 | -0.034 | 0.032 | 0.001 |
| via Complexity (Ch-AI) | -0.004 | 0.029 | 0.439 | -0.003 | -0.001 | 0.033 | 0.461 |
| via Complexity (Ch-Hum) | -0.003 | 0.034 | 0.461 | -0.003 | -0.001 | 0.039 | 0.463 |
| Total Indirect Effects (vs. Human) |  |  |  |  |  |  |  |
| Total (AI-only) | 1.285 | 0.085 | <.001 | 1.032 | 0.408 | 0.109 | <.001 |
| Total (AI-assisted) | 0.876 | 0.084 | <.001 | 0.682 | 0.270 | 0.099 | <.001 |
| Total (Ch-AI) | 1.219 | 0.097 | <.001 | 0.993 | 0.393 | 0.118 | <.001 |
| Total (Ch-Hum) | 0.164 | 0.109 | 0.066 | 0.116 | 0.046 | 0.112 | 0.147 |
| Ch-AI vs. Ch-Hum Contrast |  |  |  |  |  |  |  |
| ∆ (Ch-AI−Ch-Hum) | 1.054 | 0.123 | <.001 | 0.875 | 0.346 | 0.141 | <.001 |
| Path Estimates |  |  |  |  |  |  |  |
| a11: AI-only→Inform. | 1.815 | 0.106 | <.001 | 1.813 | — | 0.131 | <.001 |
| a12: AI-assisted→Inform. | 1.328 | 0.107 | <.001 | 1.323 | — | 0.131 | <.001 |
| a13: Ch-AI→Inform. | 1.699 | 0.124 | <.001 | 1.712 | — | 0.155 | <.001 |
| a14: Ch-Hum→Inform. | 0.231 | 0.144 | 0.055 | 0.204 | — | 0.181 | 0.126 |
| b1: Inform.→DV | 0.720 | 0.014 | <.001 | 0.583 | 0.231 | 0.040 | <.001 |
| a21: AI-only→Complexity | 0.104 | 0.127 | 0.208 | 0.101 | — | 0.127 | 0.213 |
| a22: AI-assisted→Complexity | 0.408 | 0.124 | <.001 | 0.404 | — | 0.129 | 0.001 |
| a23: Ch-AI→Complexity | 0.023 | 0.150 | 0.439 | 0.014 | — | 0.151 | 0.461 |
| a24: Ch-Hum→Complexity | 0.017 | 0.173 | 0.461 | 0.016 | — | 0.175 | 0.463 |
| b2: Complexity→DV | -0.195 | 0.016 | <.001 | -0.218 | -0.086 | 0.036 | <.001 |

*Notes:* Notes: Estimates are posterior means from Bayesian cross-classified mediation models. SD = posterior standard deviation. p-values are two-tailed Bayesian pseudo-p-values. ∆P is a first-order approximation of the change in predicted probability, obtained by evaluating the probit marginal effect at the model-implied base rate; values can be interpreted as percentage-point changes in the probability of the outcome per unit change in the predictor. AI-only = Limited AI (single prompt); AI-assisted = Iterative AI (triple prompt); Ch-AI = Choice condition, chose AI; Ch-Hum = Choice condition, chose human; Inform. = Informativeness.

### Table W1 (p. 50) — Study 1: Text of Weekly Discussion Questions

Cells found on the page: 9/9 (table_cells).

| Prompt | Module Title | Discussion Question |
|---|---|---|
| 1 | Consumer-brand Relationship | How do the ways consumers interact with brands differ across various digital platforms (e.g., Google Search versus TikTok, Pinterest versus Facebook)? |
| 2 | Science of Analytics (Part 1) | What are some ways marketers can measure digital marketing effectiveness? |
| 3 | Science of Analytics (Part 2) | Why is data visualization important for managers and stakeholders in marketing? |
| 4 | Art of Analytics | Why is the art element of analytics important and how can it introduce bias? |
| 5 | Storytelling with Data | What are some examples of storytelling with data in the real world? |
| 6 | Case study | What are some of the most significant marketing challenges faced by a high-tech company that produces health-focused smart devices for women? |
| 7 | The Future of Analytics | What are some of the biggest challenges for the future of digital marketing analytics? |

*Notes:* Notes: The same discussion questions were shown to learners in the AI-only, AI-assisted, and Human conditions. The only difference was that the AI-only group was told: “To help come up with a response to this prompt, we encourage you to use ChatGPT or other AI tools”; the AI-assisted group was told “To help come up with a response to these questions, we encourage you to use ChatGPT or other AI tools and prompt engineer the content by writing the prompt in your own words or modifying the AI’s output”; the Human group was told “To help come up with a response to these questions, we encourage you to reflect on your own or discuss with friends, family, and colleagues.”

### Table W2 (p. 52) — Study 1: Survey Questions about Responding to Discussions

Cells found on the page: 4/4 (table_cells).

| Questions |
|---|
| 1. How easy or difficult was it to come up with an answer to the discussion question? · Extremely difficult · Somewhat difficult · Neither easy nor difficult · Somewhat easy · Extremely easy |
| 2. How satisfied were you with the quality of responses shared by your classmates in terms of their richness and insights? · Extremely dissatisfied · Somewhat dissatisfied · Neither satisfied nor dissatisfied · Somewhat satisfied · Extremely satisfied |
| 3. What is your perceived level of effort put in by your classmates to write responses to this week’s discussion question? · Far too little · Slightly too little · Neither too much nor too little · Slightly too much · Far too much |
| 4. What resource, material, or tool did you mainly use to come up with your response? |

### Table W3 (p. 55) — Study 1: Effect of AI-only and AI-assisted Prompts (vs. Human) Prompts on Engagement Excluding Learners in the Human Condition that Mentioned AI

Cells found on the page: 36/36 (table_cells).

|  | (a) Comment | (b) No. of Comments | (c) Reaction | (d) No. of Reactions |
|---|---|---|---|---|
| AI-only | -.06 | -3.34 | -.01 | .05 |
| AI-only (SE) | (.03) | (1.02) | (.03) | (.06) |
| AI-only (p) | p=.04 | p=.00 | p=.69 | p=.35 |
| AI-assisted | -.06 | -3.42 | .08 | .17 |
| AI-assisted (SE) | (.03) | (1.02) | (.03) | (.06) |
| AI-assisted (p) | p=.07 | p=.00 | p=.01 | p=.00 |
| Intercept | .74 | 10.77 | .22 | .31 |
| Intercept (SE) | (.02) | (.78) | (.02) | (.04) |
| Intercept (p) | p < .001 | p < .001 | p < .001 | p < .001 |

*Notes:* Notes: Robust standard errors are in parentheses. Significance levels: ∗∗∗ p < 0.01, ∗∗ p < 0.05, ∗ p < 0.1. AI = Artificial Intelligence. N = 1,434, excluding posts by two learners in the Human condition that mentioned ChatGPT. The posts mentioned ChatGPT in the context of search platforms’ discussion, e.g., “another search engine, is gaining popularity with recent addition of Bing Chat based on ChatGPT, which offers an improved search experience by responding to prompts in a conversational way and organizes results.”

### Table W4 (p. 56) — Study 1: Effect of Encouraging AI-only and AI-assisted on the Number of Comments and Number of Reactions

Cells found on the page: 18/18 (table_cells).

|  | (b) No. of Comments | (d) No. of Reactions |
|---|---|---|
| AI-only | -3.39 | .04 |
| AI-only (SE) | (1.02) | (.06) |
| AI-only (p) | p=.00 | p=.45 |
| AI-assisted | -3.47 | .16 |
| AI-assisted (SE) | (1.02) | (.06) |
| AI-assisted (p) | p=.00 | p=.01 |
| Intercept | 10.82 | .32 |
| Intercept (SE) | (.77) | (.04) |
| Intercept (p) | p < .001 | p < .001 |

*Notes:* Notes: ∗∗∗ p < 0.01; ∗∗ p < 0.05. Robust standard errors clustered at the user level are in parentheses. N = 1,441 posts. Reference group = Human.

### Table W5 (p. 56) — Study 1: Alternative Models for the Effect of Encouraging AI-only and AI-assisted Prompts on Binary and Count Outcomes

Cells found on the page: 36/36 (table_cells).

|  | (a) Comment | (b) No. of Comments | (c) Reaction | (d) No. of Reactions |
|---|---|---|---|---|
| AI-only | -.31 | -.39 | -.11 | .13 |
| AI-only (SE) | (.18) | (.15) | (.17) | (.16) |
| AI-only (p) | p=.09 | p=.01 | p=.52 | p=.42 |
| AI-assisted | -.27 | -.39 | .38 | .41 |
| AI-assisted (SE) | (.18) | (.15) | (.17) | (.16) |
| AI-assisted (p) | p=.13 | p=.01 | p=.02 | p=.01 |
| Intercept | 1.05 | 2.38 | -1.25 | -1.15 |
| Intercept (SE) | (.13) | (.11) | (.12) | (.11) |
| Intercept (p) | p < .001 | p < .001 | p < .001 | p < .001 |

*Notes:* Notes: Robust standard errors in parentheses. Significance levels: ∗∗∗ p < 0.01, ∗∗ p < 0.05, ∗ p < 0.1. AI = Artificial Intelligence. N = 1,441.

### Table W6 (p. 60) — Study 2: Example of Prompting Sequences from Participants in the AI-assisted Condition

Cells found on the page: 6/6 (table_cells).

| Prompt 1 | Response 1 | Additional Sample Prompts | Final Response | Total Prompts |
|---|---|---|---|---|
| Write me a paragraph about how we can use data to tell a story and show emotions through the data to our audience | Data storytelling is a powerful method that combines data analysis with narrative techniques to convey insights in a relatable manner. By transforming raw numbers into compelling visualizations, we can illustrate. . . | • [P2] Be more specific and show me how we can use different ways of showing data to connect emotionally with the audience and tell a story using the data | To connect emotionally with an audience through data storytelling, we can employ various visualization techniques tailored to the narrative. For instance, using a line chart to display a historical decline in bee populations can evoke concern about environmental impact. Adding annotations with personal stories from beekeepers or farmers can humanize the data, illustrating realworld consequences. . . | 2 |
| How can you establish an emotional connection with your audience through data storytelling? | To establish an emotional connection with your audience through data storytelling, start by humanizing the data. Use narratives that include real-life examples. . . | • [P2] How can I strengthen an emotional connection with my audience through data storytelling • [P3] Refine the above response into paragraph form rather than bullet points • [P4] Refine the above response to a maximum of 150 words | To strengthen an emotional connection with your audience through data storytelling, personalize the data by sharing stories of individuals affected by the statistics, using case studies or testimonials to highlight the human side. Employ relatable analogies to bridge the gap between complex data points and everyday experiences. . . | 4 |
| I’m composing a message on our school forum. Our course is about data visualization. The subject for this week is connecting with audience via data storytelling. | Connecting with your audience through data storytelling is essential for effective data visualization. Start by understanding your audience’s interests and knowledge level. . . | • [P2] Remember this connection should be more emotional and, as mentioned before, via data storytelling. • [P3] Now I want you to help me write that essay in an innovative way. It should be at an academic level but not too official and can be in casual language. • [P4] Remove the data storytelling overview and replace it with a story that has the same context I described above. | It was a typical afternoon in my college classroom, filled with both anticipation and concern as graduation approached. Our dean had shared troubling statistics about declining graduation rates, which weighed heavily on us. However, I felt a glimmer of hope thanks to our dedicated professor, Dr. Reynolds, who had a unique ability to connect with her students. One day, Dr. Reynolds invited us to participate in a data visualization project to understand the challenges behind these numbers. “Your stories matter,” she emphasized, urging us to articulate our individual experiences. . . | 8 |

### Table W7 (p. 61) — Summary of Main Scale Items Used for the Online Studies

Cells found on the page: 0/0 (empty).

| Construct | Study 2 Item Measures | Study 3 Item Measures |
|---|---|---|
| Informativeness | This post is well-written. This post is educational. This post is informative. This post supplies relevant information. This post tells me what I need to know. Overall, this post is informative. |  |
| Complexity | This post is long. This post is wordy. This post is complex. | The post is easy to process. The post is easy to understand. The post is quick to read. |
| Engagement | This post is creative. This post is interesting. This post is thought-provoking. | This post is creative. This post is interesting. This post is thought-provoking. Overall, the quality of content is high. |

*Notes:* Notes: Processing ease/fluency is a well established driver of judgments across marketing and psychology (Alter and Oppenheimer 2008; Reber, Schwarz, and Winkielman 2004). In Study 3, items measuring processing ease were reverse-coded to represent complexity. All scale items in Study 3 were measured on a 1–9 scale. Perceived engagement uses quality indicators as proxy.

### Table W8 (p. 61) — Study 2: Effect of AI (vs. Human) on Engagement

Cells found on the page: 22/22 (table_cells).

| Parameter | Perceived Est. | Perceived SE | Perceived p | Active Est. | Active ∆P | Active SE | Active p | Passive Est. | Passive ∆P | Passive SE | Passive p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Intercept (Human) | 5.765 | .091 | <.001 | -.550 | -.219 | .101 | <.001 | .114 | .045 | .076 | .134 |
| AI post (vs. Human) | .271 | .105 | .012 | -.117 | -.047 | .074 | .112 | .150 | .060 | .063 | .018 |

*Notes:* Notes: Perceived Engagement analyzed via linear mixed model; binary DVs analyzed via mixed-effects probit. ∆P is a first-order approximation of the change in predicted probability, evaluated at the mean linear predictor; values can be interpreted as percentage-point changes. Models include only Source (AI vs. Human) as a fixed predictor (Disclosure omitted). Variance components: σ2 respondent: Engagement = 1.674, Commented = 4.300, React = 2.199; σ2 post: Engagement = .170, Commented < .001, React < .001.

### Table W9 (p. 64) — Appendix: Mediation of AI Effects on Engagement via Diagnosticity and Complexity

Cells found on the page: 60/60 (table_cells).

|  | Perceived Est. | Perceived SD | Perceived p | Passive Est. | Passive ∆P | Passive SD | Passive p |
|---|---|---|---|---|---|---|---|
| Specific Indirect Effects (vs. Human) |  |  |  |  |  |  |  |
| via Diagnost. (AI-only) | 1.193 | 0.082 | <.001 | 0.920 | 0.364 | 0.098 | <.001 |
| via Diagnost. (AI-assisted) | 0.847 | 0.080 | <.001 | 0.652 | 0.258 | 0.086 | <.001 |
| via Diagnost. (Ch-AI) | 1.168 | 0.094 | <.001 | 0.914 | 0.361 | 0.108 | <.001 |
| via Diagnost. (Ch-Hum) | 0.103 | 0.106 | 0.164 | 0.060 | 0.024 | 0.102 | 0.276 |
| via Complexity (AI-only) | -0.014 | 0.018 | 0.216 | -0.017 | -0.007 | 0.023 | 0.215 |
| via Complexity (AI-assisted) | -0.054 | 0.018 | 0.001 | -0.068 | -0.027 | 0.027 | 0.001 |
| via Complexity (Ch-AI) | -0.003 | 0.021 | 0.441 | -0.002 | <.001 | 0.027 | 0.460 |
| via Complexity (Ch-Hum) | -0.002 | 0.024 | 0.461 | -0.003 | -0.001 | 0.031 | 0.464 |
| Total Indirect Effects (vs. Human) |  |  |  |  |  |  |  |
| Total (AI-only) | 1.179 | 0.084 | <.001 | 0.903 | 0.357 | 0.101 | <.001 |
| Total (AI-assisted) | 0.793 | 0.083 | <.001 | 0.583 | 0.231 | 0.093 | <.001 |
| Total (Ch-AI) | 1.165 | 0.097 | <.001 | 0.911 | 0.360 | 0.111 | <.001 |
| Total (Ch-Hum) | 0.101 | 0.108 | 0.176 | 0.057 | 0.023 | 0.106 | 0.293 |
| Ch-AI vs. Ch-Hum Contrast |  |  |  |  |  |  |  |
| ∆ (Ch-AI−Ch-Hum) | 1.063 | 0.122 | <.001 | 0.851 | 0.336 | 0.134 | <.001 |
| Path Estimates |  |  |  |  |  |  |  |
| a11: AI-only→Diagnost. | 1.700 | 0.112 | <.001 | 1.699 | — | 0.135 | <.001 |
| a12: AI-assisted→Diagnost. | 1.207 | 0.112 | <.001 | 1.202 | — | 0.136 | <.001 |
| a13: Ch-AI→Diagnost. | 1.665 | 0.130 | <.001 | 1.684 | — | 0.160 | <.001 |
| a14: Ch-Hum→Diagnost. | 0.147 | 0.151 | 0.164 | 0.110 | — | 0.187 | 0.276 |
| b1: Diagnost.→DV | 0.702 | 0.014 | <.001 | 0.544 | 0.215 | 0.038 | <.001 |
| a21: AI-only→Complexity | 0.103 | 0.131 | 0.216 | 0.101 | — | 0.128 | 0.215 |
| a22: AI-assisted→Complexity | 0.408 | 0.128 | 0.001 | 0.404 | — | 0.129 | 0.001 |
| a23: Ch-AI→Complexity | 0.023 | 0.155 | 0.441 | 0.015 | — | 0.152 | 0.460 |
| a24: Ch-Hum→Complexity | 0.017 | 0.179 | 0.461 | 0.016 | — | 0.177 | 0.464 |
| b2: Complexity→DV | -0.133 | 0.017 | <.001 | -0.173 | -0.068 | 0.037 | <.001 |

*Notes:* Estimates are posterior means from Bayesian cross-classified mediation models. SD = posterior standard deviation. p-values are two-tailed Bayesian pseudo-p-values. For binary DVs, ∆P is the approximated average marginal effect. AI-only condition allows a single prompt; AI-assisted condition allows three prompts; Ch-AI = Choice condition, chose AI; Ch-Hum = Choice condition, chose human; Diagnost. = Diagnosticity. ∗∗∗ p < .01; ∗∗ p < .05; ∗ p < .10.

### Table W10 (p. 65) — Study 3: Example of Prompting Sequences from Participants in the AI-assisted Condition

Cells found on the page: 7/7 (table_cells).

| Prompt 1 | Response 1 | Additional Sample Prompts | Final Response | Total Prompts |
|---|---|---|---|---|
| “Write a first draft of a forum post (80– 150 words) on the topic: How do the ways consumers interact with brands differ across various digital platforms (e.g., Google Search vs. Ti. . . ” | Consumers engage with brands very differently depending on the platform. Google Search is intent-driven: people look for answers or purchases (“best running shoes near me”), so brands optimize for clarity and immediate utility. TikTok is entertainment-first, w. . . | • [P2] Take the draft from Prompt 1 and improve it. Make the post clearer, more engaging, and easy to read. Add transitions between ideas, make the examples more specific, and ensure it f. . . • [P3] Using the refined draft from Prompt 2, polish the post for grammar, style, and readability. Make sure it sounds like a real student writing a thoughtful reflection, keeps within 80. . . | Consumers interact with brands very differently across digital platforms, so brands need to match content to user intent and expectations. On Google Search interactions are intent-driven—people type “best running shoes near me” expecting quick answers, compari. . . | 3 |
| People like to personally review products on tiktok. | TikTok thrives on personal, shortform product reviews that prioritize authenticity, personality, and virality. Consumers expect demonstrations, pros/cons, and a creator’s lived experience; the platform’s algorithm amplifies relatable content and encourages sp. . . | • [P2] Make it shorter and more to the point. • [P3] Include amazon reviews and sites like that if you could? | Different digital platforms shape how consumers interact with brands through format, intent, and trust signals. TikTok favors short, personal demos and authentic storytelling that drive discovery and impulses. In contrast, Amazon and similar review sites prior. . . | 3 |
| Create a post about how consumers interact differently with products across various online platforms. | Consumers interact with products differently because each platform shapes attention, intent, and social cues. Search platforms prioritize information and purchase intent; social platforms emphasize discovery, identity, and peer influence. On Google Search, use. . . | • [P2] Can you go more into specific differences of consumer interaction between google, tiktok, instagram, etc • [P3] Reduce this into 80 words or less | Consumers engage with brands differently across platforms due to format, intent, and social context. Google Search is intent-driven and transactional; users research, compare, and convert. TikTok fuels discovery through short, entertaining demos and creator-dr. . . | 3 |

### Table W11 (p. 66) — Study 3: Moderation of AI Effects on Engagement

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human**

**Panel A: Lim-AI, Iter-AI, & Choice vs. Human**
| Parameter | Perceived Eng. b | Perceived Eng. SE | Perceived Eng. p | Passive Eng. (React) b | Passive Eng. (React) ∆P | Passive Eng. (React) SE | Passive Eng. (React) p |
|---|---|---|---|---|---|---|---|
| Intercept (Human) | 5.122 | 0.108 | <.001 | -0.349 | — | 0.090 | <.001 |
| Lim-AI | 1.214 | 0.135 | <.001 | 0.369 | 0.146 | 0.099 | <.001 |
| Iter-AI | 0.878 | 0.133 | <.001 | 0.328 | 0.130 | 0.097 | <.001 |
| Choice | 0.589 | 0.132 | <.001 | 0.205 | 0.081 | 0.092 | 0.026 |
| Moderator | 0.144 | 0.022 | <.001 | 0.103 | 0.041 | 0.022 | <.001 |
| Lim-AI×Moderator | -0.208 | 0.037 | <.001 | -0.123 | -0.049 | 0.036 | <.001 |
| Iter-AI×Moderator | -0.236 | 0.035 | <.001 | -0.169 | -0.067 | 0.035 | <.001 |
| Choice×Moderator | -0.082 | 0.031 | 0.008 | -0.015 | -0.006 | 0.030 | 0.604 |
| Interaction (joint) | χ2 3 = 57.131 |  | p < .001 | χ2 3 = 31.233 |  |  | p < .001 |

**Panel Panel B: Choice-AI vs. Choice-Human**

**Panel B: Choice-AI vs. Choice-Human**
| Parameter | Perceived Eng. b | Perceived Eng. SE | Perceived Eng. p | Passive Eng. (React) b | Passive Eng. (React) ∆P | Passive Eng. (React) SE | Passive Eng. (React) p |
|---|---|---|---|---|---|---|---|
| Intercept (Choice-Human) | 5.136 | 0.183 | <.001 | -0.308 | — | 0.092 | <.001 |
| Choice-AI | 1.083 | 0.228 | <.001 | 0.335 | 0.132 | 0.112 | 0.003 |
| Moderator | 0.080 | 0.042 | 0.054 | 0.025 | 0.010 | 0.026 | 0.333 |
| Choice-AI×Moderator | -0.178 | 0.056 | 0.002 | -0.006 | -0.002 | 0.035 | 0.872 |
| Interaction (joint) | χ2 1 = 10.061 |  | p = .002 | χ2 1 = 0.026 |  |  | p = .872 |

*Notes:* Perceived Engagement analyzed via linear mixed model; Passive Engagement (React) analyzed via mixed-effects probit. All results correspond to the Perceived AI Score moderator (evaluator-level, grand-mean centered). Interaction (joint) reports the Type III Wald χ2 test. Panel A includes crossed random intercepts for respondent and post. Panel B includes a random intercept for post only; the respondent intercept was dropped because each evaluator rated exactly one Choice-condition post. The probit residual variance is fixed at 1 for identification. For binary DVs, ∆P = ϕ(Φ−1(¯p)) · ˆβ, evaluating the probit marginal effect at the empirical base rate ¯p; this approximation applies identically to main-effect coefficients, moderator main effects, and interaction terms (all on the same probit-latent scale). Variance components. Panel A: σ2 respondent = 1.703 (Engagement), 2.138 (React); σ2 post = 0.288 (Engagement), 0.000 (React); σ2 residual = 2.263 (Engagement). Panel B: σ2 respondent not applicable (Engagement), 0.000 (React); σ2 post = 0.336 (Engagement), 0.016 (React); σ2 residual = 3.822 (Engagement).

### Figure 1 (p. 10) — Screenshots of the Yellowdig Discussion Forum Interface for a Demo Course

Two screenshots showing sample posts and UI in Yellowdig.

### Figure 2 (p. 12) — Number of Posts and Prompt Deadlines

Line plot showing number of posts over weeks with vertical dotted lines for prompt deadlines.

### Figure W1 (p. 46) — De-identified Screenshot 1 from AEA’s RCT Registry

Screenshot of a registry page.

### Figure W2 (p. 47) — De-identified Screenshot 2 from AEA’s RCT Registry

Screenshot of a registry page.

### Figure W3 (p. 48) — De-identified Screenshot 3 from AEA’s RCT Registry

Screenshot of a registry page.

### Figure W4 (p. 49) — De-identified Screenshot 4 from AEA’s RCT Registry

Screenshot of a registry page.

### Figure W5 (p. 53) — Study 1 Validity Check: Top Differentiating Words in AI-only and AI-assisted (vs. Human) Content

Bar charts displaying the keyness score for words differentiating AI and human conditions.

### Figure W6 (p. 54) — Study 1 Text Analysis: Top Words in AI-only, AI-assisted, and Human Conditions

Word clouds showing frequent terms across conditions.

### Figure W7 (p. 58) — Study 2: Screenshots of Post Generation Step in Our Custom AI Platform in Each Condition

Screenshots for AI-only, AI-assisted, and Human interfaces.

### Figure W8 (p. 59) — Comparison of Different Conditions Post Evaluators are Exposed To

Screenshots showing forum layouts for no disclosure, GenAI disclosure, and Human disclosure.

### Figure W9 (p. 62) — Study 3: Screenshots of Post Generation Step in Our Custom AI Platform in Each Condition

Screenshots for Choice, AI, and Human interfaces.

### Numbers stated in the text

- p. 2 ✓ “Online communities reach over 76% Internet users worldwide (Beer 2020) and depend heavily on user participation, particularly behaviors such as posting, commenting, and reacting to content (Huang, Kaul, and Narayanan 2026; Manchanda, Packard, and Pattabhiramaiah 2015; Zhao and Berman 2024).” — Share of Internet users worldwide reached by online communities.
- p. 4 ✓ “Posts in the AI-assisted condition are 7.4 percentage points or 33% more likely to receive reactions relative to posts in the Human condition.” — Percentage point and relative increase in the likelihood of receiving reactions for AI-assisted posts compared to Human posts.
- p. 11 ✓ “The grading policy assigns 84% weight to the grade for assessments (e.g., project reports) and 16% weight to the participation grade for posting or commenting in Yellowdig.” — Weight assigned to assessments and participation for the course grade.
- p. 11 ✓ “On average, 69% posts receive a comment and 24% receive a reaction from other users.” — Average proportion of posts receiving a comment or a reaction from other users.
- p. 12 ✓ “Overall, our analysis utilizes data from 452 learners and their 1,441 posts, 11,935 comments (i.e., replies), and 564 reactions (i.e., likes) over the eight-week period.” — Total count of learners, posts, comments, and reactions analyzed in Study 1.
- p. 14 ✓ “Relative to the Human condition, posts in the AI-only condition are less likely to receive comments (β=−.063, p=.085), though the effect is not statistically significant at conventional levels.” — Effect of the AI-only condition on the likelihood of posts receiving comments.
- p. 14 ✓ “Similarly, posts in the AI-assisted condition show a negative but statistically insignificant effect on commenting (β=−.055, p=.125).” — Effect of the AI-assisted condition on the likelihood of posts receiving comments.
- p. 14 ✓ “Posts in the AI-assisted condition are significantly more likely to receive reactions (β=.074, p=.023).” — Effect of the AI-assisted condition on the likelihood of posts receiving reactions.
- p. 14 ✓ “Relative to a baseline of .223, it represents a 33% increase (i.e., .074/.223).” — Relative increase in the likelihood of receiving reactions for AI-assisted posts compared to the baseline.
- p. 14 ✓ “The AI-only condition shows no significant effect on reactions (β=−.018, p=.525).” — Effect of the AI-only condition on the likelihood of posts receiving reactions.
- p. 16 ✓ “Informativeness is captured using Shannon entropy, where higher values (e.g., 4.25 vs. 4.06) indicate greater lexical diversity and information content.” — Shannon entropy values capturing informativeness of posts.
- p. 16 ✓ “Posts in the AI conditions are also longer, averaging 162 and 174 words in the AI-only and AI-assisted condition compared to about 102 words in the Human condition.” — Average word count of posts in the AI-only, AI-assisted, and Human conditions.
- p. 19 ✓ “We recruit 180 participants in the U.S. using the Prolific platform.” — Number of participants recruited for Study 2.
- p. 19 ✓ “Two participants did not finish the study, which gave us 178 units of analysis.” — Number of participants excluded and final sample size for analysis.
- p. 19 ✓ “The average participant was 36 years old, 57% were female, 42% male, and 1% identified with another gender.” — Demographic statistics of participants in Study 2.
- p. 19 ✓ “There were no differences across the conditions with regards to age (F2,175 = 2.33, p=.100) or gender (χ2 2 = 4.30, p=.366).” — Statistical test results indicating balance in age and gender across experimental conditions.
- p. 19 ✓ “Participants correctly identified this in roughly 88% of the cases across all three conditions (i.e., ‘yes’ in the AI-only and AI-assisted conditions and ‘no’ in the Human condition), with no differences across conditions in the proportion of correctly identified manipulations (χ2 2 =.04, p=.981).” — Percentage of manipulation check questions correctly identified across conditions.
- p. 20 ✓ “We screened all posts from the post generation step of this study and removed seven that failed to stay on topic, resulting in 103 posts for evaluation (52 Human and 51 AI-assisted).” — Number of posts removed and total evaluated in Study 2 across Human and AI-assisted conditions.
- p. 20 ✓ “Following our preregistration (https://aspredicted.org/dkgg-5w3z.pdf), our sample comprised 599 respondents, after excluding 51 who did not complete the survey and two who failed an embedded attention check.” — Final sample size of respondents evaluating posts and count of exclusions.
- p. 21 ✓ “Each participant evaluated four posts (one from each condition in random order, i.e., AI-assisted/Human × Disclosure/No disclosure), yielding 2,396 within-subject observations.” — Number of posts evaluated per participant and total within-subject observations.
- p. 21 ✓ “Participants averaged 40 years of age, with 41% identifying as women, 57% as men, and 1% as other.” — Demographic characteristics of the post evaluation participants in Study 2.
- p. 24 ✓ “We find a significant positive main effect of AI-generated posts on perceived engagement (b=.319, p=.01; see Table 6).” — Effect of AI-generated posts on perceived engagement in Study 2.
- p. 24 ✓ “We also detect a marginally significant effect on passive engagement (b=.152, p=.09).” — Effect of AI-generated posts on passive engagement in Study 2.
- p. 24 ✓ “In contrast, active engagement does not change significantly (p=.14) although it is directionally negative similar to the field study.” — Statistical significance for the effect on active engagement in Study 2.
- p. 24 ✓ “In terms of effect size, the results translate to a 6.1 percentage point higher likelihood for AI posts to receive a reaction (∆P=.061).” — Percentage point increase in the likelihood of AI posts receiving a reaction.
- p. 25 ✓ “Specifically, the indirect effects through informativeness are positive for each engagement measure (perceived: .46 points on a 9-point scale; active: .11; passive: .13).” — Indirect effect estimates for engagement measures mediated through informativeness.
- p. 25 ✓ “In contrast, the indirect effects through increased perceived complexity are negative for perceived and active engagement (perceived: -.04; active: -.03) and small and statistically insignificant for passive engagement (-.01).” — Indirect effect estimates for engagement measures mediated through perceived complexity.
- p. 26 ✓ “On average, participants used 2.5 prompts of the ten available to them.” — Average number of prompts utilized by participants in the AI-assisted condition out of total allowed.
- p. 27 ✓ “In line with our pre-registration (https://aspredicted.org/gs7842.pdf), we recruited 311 participants to generate posts.” — Number of participants recruited to generate posts for Study 3.
- p. 27 ✓ “Of these, 250 provided a valid post after our automated pasting checks and technical issues were accounted for after following the pre-registered exclusion criteria (i.e., non-missing post sequence).” — Final number of valid post generators in Study 3 after exclusions.
- p. 28 ✓ “distributed across the four groups:AI-only(n= 65),AI-assisted(n= 63),Human(n= 64), andChoice(n= 58” — Distribution of participants across the four experimental conditions in Study 3.
- p. 28 ✓ “The mean age was 45.49 years (SD= 13.49; range: 22–77; 4 missing); the sample was 61.4% female, 37.8% male, and 0.8% other.” — Demographic profile of the post generators in Study 3.
- p. 28 ✓ “Neither age (F3,242 = 0.39, p=.763) nor gender (χ2 6 = 3.39, p=.759) differed across conditions, confirming successful randomization.” — Statistical verification of demographic balance across assigned conditions.
- p. 28 ✓ “As a manipulation check, generators in the AI conditions reported high AI usage (M= 7.20, SD= 2.44 on a 1–10 scale), with directionally higher scores in the AI-assisted condition (M= 7.75, SD= 1.90) than in the AI-only condition (M= 6.68, SD= 2.78).” — Reported AI usage scores across AI conditions for the manipulation check.
- p. 28 ✓ “In the Choice condition, 35 participants (60.3%) chose AI and 23 (39.7%) chose to write manually.” — Number and percentage of participants selecting AI versus manual writing in the Choice condition.
- p. 28 ✓ “The final sample comprised N = 790 evaluators (an exclusion rate of 4.4%).” — Total number of evaluators remaining after applying exclusion criteria.
- p. 28 ✓ “The mean age was 42.35 years (SD = 14.40; range: 18–87); the sample was 52.8% male, 45.8% female, and 1.4% other.” — Demographic statistics for the evaluator sample in Study 3.
- p. 28 ✓ “Because each evaluator rated four posts (one per condition), this yielded 3,160 observations at the post-rater level.” — Total number of observations generated by evaluators rating posts.
- p. 30 ✓ “Against a human baseline of 4.82, AI-only posts score 1.43 points higher (b= 1.428, p < .001), AI-assisted posts score 1.07 points higher (b= 1.074, p < .001), and Choice posts (collapsing Choice-AI and Choice-Human) score 0.87 points higher (b= 0.867, p < .001).” — Estimates and significance of increases in perceived engagement scores compared to the human baseline.
- p. 30 ✓ “Relative to the Human baseline, AI-only posts increase the likelihood of receiving a reaction by 21.3 percentage points (b= 0.562, p < .001), AI-assisted posts by 17.5 percentage points (b= 0.468, p < .001), and Choice posts by 14.3 percentage points (b= 0.386, p < .001).” — Estimated percentage point increases in likelihood of reacting relative to the human baseline.
- p. 30 ✓ “Choice-Humanposts have an estimated mean of 4.98, comparable to the 18In Study 3, theX” — Estimated mean of perceived engagement for posts written manually in the Choice condition.
- p. 31 ✓ “Choice-AI posts are rated 1.18 points higher than Choice-Human posts (b= 1.176, p < .001) on perceived engagement.” — Difference in perceived engagement ratings between AI-chosen and human-chosen posts.
- p. 31 ✓ “In terms of passive engagement, within the Choice condition, Choice-AI posts are 15.6 percentage points more likely to receive a reaction than Choice-Human posts (b= 0.398, p < .001).” — Difference in probability of receiving a reaction between AI-chosen and human-chosen posts.
- p. 33 ✓ “The indirect effect of AI-only (vs. Human) through informativeness is positive and significant for both perceived engagement (b= 1.306, p < .001) and passive engagement (b= 1.054, ∆P= 0.417, p < .001).” — Indirect effect estimates for AI-only posts on engagement mediated by informativeness.
- p. 33 ✓ “Similar patterns emerge for AI-assisted (perceived engagement: b= 0.956, p < .001; passive engagement: b= 0.769, ∆P= 0.304, p < .001) and Choice-AI (perceived engagement: b= 1.223, p < .001; passive engagement: b= 0.995, ∆P= 0.393, p < .001).” — Indirect effect estimates for AI-assisted and Choice-AI posts on engagement mediated by informativeness.
- p. 33 ✓ “In contrast, the indirect effect for Choice-Human through informativeness is not significant (perceived engagement: b= 0.167, p=.055; passive engagement: b= 0.118, ∆P= 0.047, p=.126), confirming that the informativeness advantage is attributable to AI assistance above and beyond self-selection.” — Indirect effect estimates for Choice-Human posts mediated by informativeness.
- p. 33 ✓ “Iterative prompting increases complexity (a= 0.408, p < .001), producing a negative indirect effect on perceived engagement (b=−0.079, p < .001) and passive engagement (b=−0.086, ∆P=−0.034, p= 0.001).” — Indirect effect of iterative prompting on engagement mediated by complexity.
- p. 33 ✓ “The total indirect effect contrast betweenChoice-AIandChoice-Humanis large and significant for both perceived engagement (b= 1.054,p < .001) and passive engagement (b= 0.875, ∆P= 0.346,p < .001), 19In Web Appendix Table W9, we report the results for an” — Comparison of total indirect effects between the choice-AI and choice-Human conditions.
- p. 35 ✓ “Posts in AI-only condition (7.38) and those in the AI-assisted condition (7.17) are rated significantly higher on perceived AI involvement than those in the Human condition (3.92; both p < .001).” — Mean ratings of perceived AI involvement for the different post conditions.
- p. 35 ✓ “Posts in theChoice-Humancondition (4.02) are indistinguishable from theHumanbaseline (p=.69), while those in theChoice-AIcondition (6.71) are rated as more AI-generated thanHumanposts (p < .0001), though somewhat less so than assigned AI posts (AI-only 35 Electronic copy available” — Mean ratings and comparisons of perceived AI involvement within the Choice conditions.
- p. 50 ✓ “Nearly half the learners in the AI-only (40 out of 86) and the AI-assisted (36 out of 78) conditions reported using AI tools, whereas only one learner in the Human condition mentioned such tools...” — Survey results on self-reported compliance with AI use instructions across experimental conditions.
- p. 51 ✓ “The similarity between ChatGPT responses and posts in the AI-only condition (MAI = .51, MHuman = .42, p= 0.00) and AI-assisted condition (MAI−assisted = .49, MHuman = .42, p= 0.00) is higher than the similarity between ChatGPT responses and posts in the Human condition.” — Cosine similarity results validating that AI was likely used to generate text in the assigned conditions.
- p. 51 ✓ “Indeed, 45 learners in the AI-only condition and 36 learners in the AI-assisted condition mentioned ChatGPT in at least one post relative to only two learners in the Human condition.” — Number of learners mentioning ChatGPT in their posts showing compliance with the assigned conditions.

## c. The estimates mapped to the estimands

### E1 — In Field Experiment (Study 1), AI-only condition versus Human condition on Likelihood of receiving a comment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 3, col (a) Active (i.e., Commenting), row AI-only | Linear regression |  | 0.742 |  |  |  |  | 1441 | -.063 | -0.063 | regression_coefficient | outcome_units | 0.037 |  | 0.085 | p = .085 |  | user level | p. 14 ✓ “Relative to the Human condition, posts in the AI-only condition are less likely to receive comments (β=−.063, p=.085), though the effect is not statistically significant at conventional levels.” | p. 14 ✓ “Relative to the Human condition, posts in the AI-only condition are less likely to receive comments (β=−.063, p=.085), though the effect is not statistically significant at conventional levels.” |
| E1_robust | robustness | Table W5, col (a) Comment, row AI-only | Logistic regression |  | 1.05 |  |  |  |  | 1441 | -.31 | -0.31 | regression_coefficient | logit_or_probit | 0.18 |  | 0.09 | p=.09 |  |  | p. 56 ✓ “AI-only \| -.31 \| -.39 \| -.11 \| .13 \|” |  |

*Why E1_main is the main estimate:* This is the primary specification in the main text table.

### E2 — In Field Experiment (Study 1), AI-only condition versus Human condition on Likelihood of receiving a reaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 3, col (b) Passive (i.e., Reacting), row AI-only | Linear regression |  | 0.223 |  |  |  |  | 1441 | -.018 | -0.018 | regression_coefficient | outcome_units | 0.028 |  | 0.525 | p = .525 |  | user level | p. 14 ✓ “The AI-only condition shows no significant effect on reactions (β=−.018, p=.525).” | p. 14 ✓ “The AI-only condition shows no significant effect on reactions (β=−.018, p=.525).” |
| E2_robust | robustness | Table W5, col (c) Reaction, row AI-only | Logistic regression |  | -1.25 |  |  |  |  | 1441 | -.11 | -0.11 | regression_coefficient | logit_or_probit | 0.17 |  | 0.52 | p=.52 |  |  | p. 56 ✓ “AI-only \| -.31 \| -.39 \| -.11 \| .13 \|” |  |

*Why E2_main is the main estimate:* Primary linear specification in the main text table.

### E3 — In Field Experiment (Study 1), AI-assisted condition versus Human condition on Likelihood of receiving a comment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 3, col (a) Active (i.e., Commenting), row AI-assisted | Linear regression |  | 0.742 |  |  |  |  | 1441 | -.055 | -0.055 | regression_coefficient | outcome_units | 0.036 |  | 0.125 | p = .125 |  | user level | p. 14 ✓ “Similarly, posts in the AI-assisted condition show a negative but statistically insignificant effect on commenting (β=−.055, p=.125).” | p. 14 ✓ “Similarly, posts in the AI-assisted condition show a negative but statistically insignificant effect on commenting (β=−.055, p=.125).” |
| E3_robust | robustness | Table W5, col (a) Comment, row AI-assisted | Logistic regression |  | 1.05 |  |  |  |  | 1441 | -.27 | -0.27 | regression_coefficient | logit_or_probit | 0.18 |  | 0.13 | p=.13 |  |  | p. 56 ✓ “AI-assisted \| -.27 \| -.39 \| .38 \| .41 \|” |  |

*Why E3_main is the main estimate:* Primary linear specification in the main text table.

### E4 — In Field Experiment (Study 1), AI-assisted condition versus Human condition on Likelihood of receiving a reaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 3, col (b) Passive (i.e., Reacting), row AI-assisted | Linear regression |  | 0.223 |  |  |  |  | 1441 | 0.074 | 0.074 | regression_coefficient | outcome_units | 0.032 |  | 0.023 | p = .023 |  | user level | p. 14 ✓ “Posts in the AI-assisted condition are significantly more likely to receive reactions (β=.074, p=.023).” | p. 14 ✓ “Posts in the AI-assisted condition are significantly more likely to receive reactions (β=.074, p=.023).” |
| E4_percent | supporting | Table 3, col (b) Passive (i.e., Reacting), row AI-assisted % effect | Percentage change relative to the control mean |  | 0.223 |  |  |  |  | 1441 | 33% | 33 | percent_change | percent |  |  |  |  |  | user level | p. 14 ✓ “Relative to a baseline of .223, it represents a 33% increase (i.e., .074/.223).” | p. 14 ✓ “Relative to a baseline of .223, it represents a 33% increase (i.e., .074/.223).” |
| E4_robust | robustness | Table W5, col (c) Reaction, row AI-assisted | Logistic regression |  | -1.25 |  |  |  |  | 1441 | .38 | 0.38 | regression_coefficient | logit_or_probit | 0.17 |  | 0.02 | p=.02 |  |  | p. 56 ✓ “AI-assisted \| -.27 \| -.39 \| .38 \| .41 \|” |  |

*Why E4_main is the main estimate:* Primary linear specification in the main text table.

### E5 — In Field Experiment (Study 1), AI-only condition versus Human condition on Number of comments

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table W4, col (b) No. of Comments, row AI-only | Linear regression on count outcome |  | 10.82 |  |  |  |  | 1441 | -3.39 | -3.39 | regression_coefficient | outcome_units | 1.02 |  | 0.005 | p=.00 |  | user level | p. 56 ✓ “AI-only \| -3.39 \| .04 \|” |  |
| E5_robust | robustness | Table W5, col (b) No. of Comments, row AI-only | Poisson regression |  | 2.38 |  |  |  |  | 1441 | -.39 | -0.39 | regression_coefficient | log_points | 0.15 |  | 0.01 | p=.01 |  |  | p. 56 ✓ “AI-only \| -.31 \| -.39 \| -.11 \| .13 \|” |  |

*Why E5_main is the main estimate:* Primary linear specification referenced in the text for count outcomes.

### E6 — In Field Experiment (Study 1), AI-only condition versus Human condition on Number of reactions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table W4, col (d) No. of Reactions, row AI-only | Linear regression on count outcome |  | 0.32 |  |  |  |  | 1441 | .04 | 0.04 | regression_coefficient | outcome_units | 0.06 |  | 0.45 | p=.45 |  | user level | p. 56 ✓ “AI-only \| -3.39 \| .04 \|” |  |
| E6_robust | robustness | Table W5, col (d) No. of Reactions, row AI-only | Poisson regression |  | -1.15 |  |  |  |  | 1441 | .13 | 0.13 | regression_coefficient | log_points | 0.16 |  | 0.42 | p=.42 |  |  | p. 56 ✓ “AI-only \| -.31 \| -.39 \| -.11 \| .13 \|” |  |

*Why E6_main is the main estimate:* Primary linear specification referenced in the text for count outcomes.

### E7 — In Field Experiment (Study 1), AI-assisted condition versus Human condition on Number of comments

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table W4, col (b) No. of Comments, row AI-assisted | Linear regression on count outcome |  | 10.82 |  |  |  |  | 1441 | -3.47 | -3.47 | regression_coefficient | outcome_units | 1.02 |  | 0.005 | p=.00 |  | user level | p. 56 ✓ “AI-assisted \| -3.47 \| .16 \|” |  |
| E7_robust | robustness | Table W5, col (b) No. of Comments, row AI-assisted | Poisson regression |  | 2.38 |  |  |  |  | 1441 | -.39 | -0.39 | regression_coefficient | log_points | 0.15 |  | 0.01 | p=.01 |  |  | p. 56 ✓ “AI-assisted \| -.27 \| -.39 \| .38 \| .41 \|” |  |

*Why E7_main is the main estimate:* Primary linear specification for count outcome.

### E8 — In Field Experiment (Study 1), AI-assisted condition versus Human condition on Number of reactions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table W4, col (d) No. of Reactions, row AI-assisted | Linear regression on count outcome |  | 0.32 |  |  |  |  | 1441 | .16 | 0.16 | regression_coefficient | outcome_units | 0.06 |  | 0.01 | p=.01 |  | user level | p. 56 ✓ “AI-assisted \| -3.47 \| .16 \|” |  |
| E8_robust | robustness | Table W5, col (d) No. of Reactions, row AI-assisted | Poisson regression |  | -1.15 |  |  |  |  | 1441 | .41 | 0.41 | regression_coefficient | log_points | 0.16 |  | 0.01 | p=.01 |  |  | p. 56 ✓ “AI-assisted \| -.27 \| -.39 \| .38 \| .41 \|” |  |

*Why E8_main is the main estimate:* Primary linear specification for count outcome.

### E9 — In Field Experiment (Study 1), AI-only condition versus Human condition on Shannon entropy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 4, panel Informativeness, col Mean (AI-only), row Shannon entropy | Difference of means |  | 4.06 |  |  | 4.25 |  | 1441 |  |  | mean_difference | outcome_units |  |  | 0.0 | .000 |  |  | p. 16 ✓ “Informativeness is captured using Shannon entropy, where higher values (e.g., 4.25 vs. 4.06) indicate greater lexical diversity and information content.” | p. 16 ✓ “Informativeness is captured using Shannon entropy, where higher values (e.g., 4.25 vs. 4.06) indicate greater lexical diversity and information content.” |

*Why E9_main is the main estimate:* Primary comparison of means reported in the main text.

### E10 — In Field Experiment (Study 1), AI-only condition versus Human condition on Flesch Reading Ease score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 4, panel Complexity, col Mean (AI-only), row Readability score | Difference of means |  | 43.08 |  |  | 32.86 |  | 1441 |  |  | mean_difference | outcome_units |  |  | 0.0 | .000 |  |  | p. 16 ✓ “Readability score \| 32.86 \| 35.46 \| 43.08 \| .000 \| .000 \| .050 \|” |  |

*Why E10_main is the main estimate:* Primary comparison of means reported in the main text table.

### E11 — In Field Experiment (Study 1), AI-assisted condition versus Human condition on Shannon entropy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 4, panel Informativeness, col Mean (AI-assisted), row Shannon entropy | Difference of means |  | 4.06 |  |  | 4.33 |  | 1441 |  |  | mean_difference | outcome_units |  |  | 0.0 | .000 |  |  | p. 16 ✓ “Shannon entropy \| 4.25 \| 4.33 \| 4.06 \| .000 \| .000 \| .010 \|” |  |

*Why E11_main is the main estimate:* Primary comparison of means reported in the main text table.

### E12 — In Field Experiment (Study 1), AI-assisted condition versus Human condition on Flesch Reading Ease score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 4, panel Complexity, col Mean (AI-assisted), row Readability score | Difference of means |  | 43.08 |  |  | 35.46 |  | 1441 |  |  | mean_difference | outcome_units |  |  | 0.0 | .000 |  |  | p. 16 ✓ “Readability score \| 32.86 \| 35.46 \| 43.08 \| .000 \| .000 \| .050 \|” |  |

*Why E12_main is the main estimate:* Primary comparison of means reported in the main text table.

### E13 — In Field Experiment (Study 1), AI-only condition versus Human condition on Likelihood of receiving a comment, for excluding Human learners mentioning AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_robust | main | Table W3, col (a) Comment, row AI-only | Linear regression |  | 0.74 |  |  |  |  | 1434 | -.06 | -0.06 | regression_coefficient | outcome_units | 0.03 |  | 0.04 | p=.04 |  |  | p. 55 ✓ “AI-only \| -.06 \| -3.34 \| -.01 \| .05 \|” |  |

*Why E13_robust is the main estimate:* Sample restriction check reported in the appendix.

### E14 — In Field Experiment (Study 1), AI-only condition versus Human condition on Likelihood of receiving a reaction, for excluding Human learners mentioning AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_robust | main | Table W3, col (c) Reaction, row AI-only | Linear regression |  | 0.22 |  |  |  |  | 1434 | -.01 | -0.01 | regression_coefficient | outcome_units | 0.03 |  | 0.69 | p=.69 |  |  | p. 55 ✓ “AI-only \| -.06 \| -3.34 \| -.01 \| .05 \|” |  |

*Why E14_robust is the main estimate:* Sample restriction check reported in the appendix.

### E15 — In Field Experiment (Study 1), AI-assisted condition versus Human condition on Likelihood of receiving a comment, for excluding Human learners mentioning AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_robust | main | Table W3, col (a) Comment, row AI-assisted | Linear regression |  | 0.74 |  |  |  |  | 1434 | -.06 | -0.06 | regression_coefficient | outcome_units | 0.03 |  | 0.07 | p=.07 |  |  | p. 55 ✓ “AI-assisted \| -.06 \| -3.42 \| .08 \| .17 \|” |  |

*Why E15_robust is the main estimate:* Sample restriction check reported in the appendix.

### E16 — In Field Experiment (Study 1), AI-assisted condition versus Human condition on Likelihood of receiving a reaction, for excluding Human learners mentioning AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_robust | main | Table W3, col (c) Reaction, row AI-assisted | Linear regression |  | 0.22 |  |  |  |  | 1434 | .08 | 0.08 | regression_coefficient | outcome_units | 0.03 |  | 0.01 | p=.01 |  |  | p. 55 ✓ “AI-assisted \| -.06 \| -3.42 \| .08 \| .17 \|” |  |

*Why E16_robust is the main estimate:* Sample restriction check reported in the appendix.

### E17 — In Field Experiment (Study 1), AI-only condition versus Human condition on Number of comments, for excluding Human learners mentioning AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_robust | main | Table W3, col (b) No. of Comments, row AI-only | Linear regression on count outcome |  | 10.77 |  |  |  |  | 1434 | -3.34 | -3.34 | regression_coefficient | outcome_units | 1.02 |  | 0.005 | p=.00 |  |  | p. 55 ✓ “AI-only \| -.06 \| -3.34 \| -.01 \| .05 \|” |  |

*Why E17_robust is the main estimate:* Sample restriction check reported in the appendix.

### E18 — In Field Experiment (Study 1), AI-only condition versus Human condition on Number of reactions, for excluding Human learners mentioning AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_robust | main | Table W3, col (d) No. of Reactions, row AI-only | Linear regression on count outcome |  | 0.31 |  |  |  |  | 1434 | .05 | 0.05 | regression_coefficient | outcome_units | 0.06 |  | 0.35 | p=.35 |  |  | p. 55 ✓ “AI-only \| -.06 \| -3.34 \| -.01 \| .05 \|” |  |

*Why E18_robust is the main estimate:* Sample restriction check reported in the appendix.

### E19 — In Field Experiment (Study 1), AI-assisted condition versus Human condition on Number of comments, for excluding Human learners mentioning AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_robust | main | Table W3, col (b) No. of Comments, row AI-assisted | Linear regression on count outcome |  | 10.77 |  |  |  |  | 1434 | -3.42 | -3.42 | regression_coefficient | outcome_units | 1.02 |  | 0.005 | p=.00 |  |  | p. 55 ✓ “AI-assisted \| -.06 \| -3.42 \| .08 \| .17 \|” |  |

*Why E19_robust is the main estimate:* Sample restriction check reported in the appendix.

### E20 — In Field Experiment (Study 1), AI-assisted condition versus Human condition on Number of reactions, for excluding Human learners mentioning AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_robust | main | Table W3, col (d) No. of Reactions, row AI-assisted | Linear regression on count outcome |  | 0.31 |  |  |  |  | 1434 | .17 | 0.17 | regression_coefficient | outcome_units | 0.06 |  | 0.005 | p=.00 |  |  | p. 55 ✓ “AI-assisted \| -.06 \| -3.42 \| .08 \| .17 \|” |  |

*Why E20_robust is the main estimate:* Sample restriction check reported in the appendix.

### E21 — In Online Experiment Post Generation (Study 2), AI-only condition versus Human condition on Shannon entropy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table 5, panel Informativeness, col Mean (AI-only), row Shannon entropy | Difference of means |  | 4.25 |  |  | 4.41 |  | 178 |  |  | mean_difference | outcome_units |  |  | 0.001 | <0.001 |  |  | p. 20 ✓ “Shannon entropy \| 4.41 \| 4.39 \| 4.25 \| <0.001 \| <0.001 \| 0.65 \|” |  |

*Why E21_main is the main estimate:* Primary comparison of means reported in the main text table.

### E22 — In Online Experiment Post Generation (Study 2), AI-only condition versus Human condition on Flesch Reading Ease score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table 5, panel Complexity, col Mean (AI-only), row Readability score | Difference of means |  | 43.34 |  |  | 24.59 |  | 178 |  |  | mean_difference | outcome_units |  |  | 0.001 | <0.001 |  |  | p. 20 ✓ “Readability score \| 24.59 \| 24.92 \| 43.34 \| <0.001 \| <0.001 \| 0.86 \|” |  |

*Why E22_main is the main estimate:* Primary comparison of means reported in the main text table.

### E23 — In Online Experiment Post Generation (Study 2), AI-assisted condition versus Human condition on Shannon entropy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table 5, panel Informativeness, col Mean (AI-assisted), row Shannon entropy | Difference of means |  | 4.25 |  |  | 4.39 |  | 178 |  |  | mean_difference | outcome_units |  |  | 0.001 | <0.001 |  |  | p. 20 ✓ “Shannon entropy \| 4.41 \| 4.39 \| 4.25 \| <0.001 \| <0.001 \| 0.65 \|” |  |

*Why E23_main is the main estimate:* Primary comparison of means reported in the main text table.

### E24 — In Online Experiment Post Generation (Study 2), AI-assisted condition versus Human condition on Flesch Reading Ease score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table 5, panel Complexity, col Mean (AI-assisted), row Readability score | Difference of means |  | 43.34 |  |  | 24.92 |  | 178 |  |  | mean_difference | outcome_units |  |  | 0.001 | <0.001 |  |  | p. 20 ✓ “Readability score \| 24.59 \| 24.92 \| 43.34 \| <0.001 \| <0.001 \| 0.86 \|” |  |

*Why E24_main is the main estimate:* Primary comparison of means reported in the main text table.

### E25 — In Online Experiment Post Generation (Study 2), AI-only condition versus AI-assisted condition on Shannon entropy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table 5, panel Informativeness, col Mean (AI-only), row Shannon entropy | Difference of means |  | 4.39 |  |  | 4.41 |  | 178 |  |  | mean_difference | outcome_units |  |  | 0.65 | 0.65 |  |  | p. 20 ✓ “Shannon entropy \| 4.41 \| 4.39 \| 4.25 \| <0.001 \| <0.001 \| 0.65 \|” |  |

*Why E25_main is the main estimate:* Primary comparison of means reported in the main text table.

### E26 — In Online Experiment Post Generation (Study 2), AI-only condition versus AI-assisted condition on Flesch Reading Ease score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table 5, panel Complexity, col Mean (AI-only), row Readability score | Difference of means |  | 24.92 |  |  | 24.59 |  | 178 |  |  | mean_difference | outcome_units |  |  | 0.86 | 0.86 |  |  | p. 20 ✓ “Readability score \| 24.59 \| 24.92 \| 43.34 \| <0.001 \| <0.001 \| 0.86 \|” |  |

*Why E26_main is the main estimate:* Primary comparison of means reported in the main text table.

### E27 — In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived engagement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table 6, col Perceived Est., row AI-assisted (vs. Human) | Cross-classified linear mixed model |  | 5.783 |  |  |  |  |  | .319 | 0.319 | regression_coefficient | outcome_units | 0.123 |  | 0.01 | .010 |  |  | p. 24 ✓ “AI-assisted (vs. Human) \| .319 \| .123 \| .010 \| -.153 \| -.061 \| .104 \| .142 \| .152 \| .061 \| .089 \| .089 \|” | p. 24 ✓ “We find a significant positive main effect of AI-generated posts on perceived engagement (b=.319, p=.01; see Table 6).” |
| E27_robust | robustness | Table W8, col Perceived Est., row AI post (vs. Human) | Cross-classified linear mixed model omitting disclosure predictor |  | 5.765 |  |  |  |  |  | .271 | 0.271 | regression_coefficient | outcome_units | 0.105 |  | 0.012 | .012 |  |  | p. 61 ✓ “AI post (vs. Human) \| .271 \| .105 \| .012 \| -.117 \| -.047 \| .074 \| .112 \| .150 \| .060 \| .063 \| .018 \|” |  |

*Why E27_main is the main estimate:* Primary cross-classified linear mixed model reported in the main text.

### E28 — In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Likelihood of commenting

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table 6, col Active Est., row AI-assisted (vs. Human) | Cross-classified probit mixed model |  | -0.504 |  |  |  |  |  | -.153 | -0.153 | regression_coefficient | logit_or_probit | 0.104 |  | 0.142 | .142 |  |  | p. 24 ✓ “AI-assisted (vs. Human) \| .319 \| .123 \| .010 \| -.153 \| -.061 \| .104 \| .142 \| .152 \| .061 \| .089 \| .089 \|” | p. 24 ✓ “In contrast, active engagement does not change significantly (p=.14) although it is directionally negative similar to the field study.” |
| E28_marginal | supporting | Table 6, col Active ∆P, row AI-assisted (vs. Human) | Marginal effect from cross-classified probit mixed model |  | 0.414 |  |  |  |  |  | -.061 | -0.061 | regression_coefficient | percentage_points |  |  | 0.142 | .142 |  |  | p. 24 ✓ “AI-assisted (vs. Human) \| .319 \| .123 \| .010 \| -.153 \| -.061 \| .104 \| .142 \| .152 \| .061 \| .089 \| .089 \|” |  |
| E28_robust | robustness | Table W8, col Active Est., row AI post (vs. Human) | Cross-classified probit mixed model omitting disclosure predictor |  | -0.55 |  |  |  |  |  | -.117 | -0.117 | regression_coefficient | logit_or_probit | 0.074 |  | 0.112 | .112 |  |  | p. 61 ✓ “AI post (vs. Human) \| .271 \| .105 \| .012 \| -.117 \| -.047 \| .074 \| .112 \| .150 \| .060 \| .063 \| .018 \|” |  |
| E28_robust_marginal | robustness | Table W8, col Active ∆P, row AI post (vs. Human) | Marginal effect from cross-classified probit mixed model omitting disclosure predictor |  | 0.414 |  |  |  |  |  | -.047 | -0.047 | regression_coefficient | percentage_points |  |  |  |  |  |  | p. 61 ✓ “AI post (vs. Human) \| .271 \| .105 \| .012 \| -.117 \| -.047 \| .074 \| .112 \| .150 \| .060 \| .063 \| .018 \|” |  |

*Why E28_main is the main estimate:* Primary cross-classified probit model reported in the main text.

### E29 — In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Likelihood of reacting

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Table 6, col Passive Est., row AI-assisted (vs. Human) | Cross-classified probit mixed model |  | 0.126 |  |  |  |  |  | .152 | 0.152 | regression_coefficient | logit_or_probit | 0.089 |  | 0.089 | .089 |  |  | p. 24 ✓ “AI-assisted (vs. Human) \| .319 \| .123 \| .010 \| -.153 \| -.061 \| .104 \| .142 \| .152 \| .061 \| .089 \| .089 \|” | p. 24 ✓ “We also detect a marginally significant effect on passive engagement (b=.152, p=.09).” |
| E29_marginal | supporting | Table 6, col Passive ∆P, row AI-assisted (vs. Human) | Marginal effect from cross-classified probit mixed model |  | 0.528 |  |  |  |  |  | .061 | 0.061 | regression_coefficient | percentage_points |  |  | 0.089 | .089 |  |  | p. 24 ✓ “AI-assisted (vs. Human) \| .319 \| .123 \| .010 \| -.153 \| -.061 \| .104 \| .142 \| .152 \| .061 \| .089 \| .089 \|” | p. 24 ✓ “In terms of effect size, the results translate to a 6.1 percentage point higher likelihood for AI posts to receive a reaction (∆P=.061).” |
| E29_robust | robustness | Table W8, col Passive Est., row AI post (vs. Human) | Cross-classified probit mixed model omitting disclosure predictor |  | 0.114 |  |  |  |  |  | .150 | 0.15 | regression_coefficient | logit_or_probit | 0.063 |  | 0.018 | .018 |  |  | p. 61 ✓ “AI post (vs. Human) \| .271 \| .105 \| .012 \| -.117 \| -.047 \| .074 \| .112 \| .150 \| .060 \| .063 \| .018 \|” |  |
| E29_robust_marginal | robustness | Table W8, col Passive ∆P, row AI post (vs. Human) | Marginal effect from cross-classified probit mixed model omitting disclosure predictor |  | 0.528 |  |  |  |  |  | .060 | 0.06 | regression_coefficient | percentage_points |  |  |  |  |  |  | p. 61 ✓ “AI post (vs. Human) \| .271 \| .105 \| .012 \| -.117 \| -.047 \| .074 \| .112 \| .150 \| .060 \| .063 \| .018 \|” |  |

*Why E29_main is the main estimate:* Primary cross-classified probit model reported in the main text.

### E30 — In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived informativeness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table 7, panel Path Estimates, col Perceived Est., row a1 (Source→Info) | Cross-classified mixed model for mediation analysis |  |  |  |  |  |  |  | .591 | 0.591 | regression_coefficient | outcome_units | 0.092 |  | 0.001 | <.001 |  |  | p. 25 ✓ “a1 (Source→Info)” |  |

*Why E30_main is the main estimate:* Primary estimate of the effect of source on informativeness from the mediation model.

### E31 — In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived complexity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | Table 7, panel Path Estimates, col Perceived Est., row a2 (Source→Complexity) | Cross-classified mixed model for mediation analysis |  |  |  |  |  |  |  | .526 | 0.526 | regression_coefficient | outcome_units | 0.129 |  | 0.001 | <.001 |  |  | p. 25 ✓ “a2 (Source→Complexity)” |  |

*Why E31_main is the main estimate:* Primary estimate of the effect of source on complexity from the mediation model.

### E32 — In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived engagement, for Disclosed vs Not Disclosed

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | Table 6, col Perceived Est., row AI×Disclosure | Cross-classified linear mixed model |  |  |  |  |  |  |  | -.097 | -0.097 | regression_coefficient | outcome_units | 0.128 |  | 0.448 | .448 |  |  | p. 24 ✓ “AI×Disclosure \| -.097 \| .128 \| .448 \| .072 \| .029 \| .147 \| .628 \| -.004 \| -.002 \| .126 \| .974 \|” |  |

*Why E32_main is the main estimate:* Primary specification for the interaction effect in the main text table.

### E33 — In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Likelihood of commenting, for Disclosed vs Not Disclosed

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | Table 6, col Active Est., row AI×Disclosure | Cross-classified probit mixed model |  |  |  |  |  |  |  | .072 | 0.072 | regression_coefficient | logit_or_probit | 0.147 |  | 0.628 | .628 |  |  | p. 24 ✓ “AI×Disclosure \| -.097 \| .128 \| .448 \| .072 \| .029 \| .147 \| .628 \| -.004 \| -.002 \| .126 \| .974 \|” |  |
| E33_marginal | supporting | Table 6, col Active ∆P, row AI×Disclosure | Marginal effect from cross-classified probit mixed model |  |  |  |  |  |  |  | .029 | 0.029 | regression_coefficient | percentage_points |  |  | 0.628 | .628 |  |  | p. 24 ✓ “AI×Disclosure \| -.097 \| .128 \| .448 \| .072 \| .029 \| .147 \| .628 \| -.004 \| -.002 \| .126 \| .974 \|” |  |

*Why E33_main is the main estimate:* Primary specification for the interaction effect in the main text table.

### E34 — In Online Experiment Post Evaluation (Study 2), Evaluating AI-assisted posts versus Evaluating Human posts on Likelihood of reacting, for Disclosed vs Not Disclosed

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | Table 6, col Passive Est., row AI×Disclosure | Cross-classified probit mixed model |  |  |  |  |  |  |  | -.004 | -0.004 | regression_coefficient | logit_or_probit | 0.126 |  | 0.974 | .974 |  |  | p. 24 ✓ “AI×Disclosure \| -.097 \| .128 \| .448 \| .072 \| .029 \| .147 \| .628 \| -.004 \| -.002 \| .126 \| .974 \|” |  |
| E34_marginal | supporting | Table 6, col Passive ∆P, row AI×Disclosure | Marginal effect from cross-classified probit mixed model |  |  |  |  |  |  |  | -.002 | -0.002 | regression_coefficient | percentage_points |  |  | 0.974 | .974 |  |  | p. 24 ✓ “AI×Disclosure \| -.097 \| .128 \| .448 \| .072 \| .029 \| .147 \| .628 \| -.004 \| -.002 \| .126 \| .974 \|” |  |

*Why E34_main is the main estimate:* Primary specification for the interaction effect in the main text table.

### E35 — In Online Experiment Post Generation (Study 3), AI-only condition versus Human condition on Shannon entropy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Shannon entropy | Difference of means |  | 4.16 |  |  | 4.4 |  | 250 |  |  | mean_difference | outcome_units |  |  | 0.001 | <.001 |  |  | p. 29 ✓ “Shannon entropy \| 4.40 \| 4.41 \| 4.16 \| <.001 \| <.001 \| .786 \|” |  |

*Why E35_main is the main estimate:* Primary comparison of means reported in the main text table.

### E36 — In Online Experiment Post Generation (Study 3), AI-only condition versus Human condition on Flesch Reading Ease score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Readability score | Difference of means |  | 50.02 |  |  | 17.55 |  | 250 |  |  | mean_difference | outcome_units |  |  | 0.001 | <.001 |  |  | p. 29 ✓ “Readability score \| 17.55 \| 20.18 \| 50.02 \| <.001 \| <.001 \| .155 \|” |  |

*Why E36_main is the main estimate:* Primary comparison of means reported in the main text table.

### E37 — In Online Experiment Post Generation (Study 3), AI-assisted condition versus Human condition on Shannon entropy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_main | main | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (2) AI-assisted, row Shannon entropy | Difference of means |  | 4.16 |  |  | 4.41 |  | 250 |  |  | mean_difference | outcome_units |  |  | 0.001 | <.001 |  |  | p. 29 ✓ “Shannon entropy \| 4.40 \| 4.41 \| 4.16 \| <.001 \| <.001 \| .786 \|” |  |

*Why E37_main is the main estimate:* Primary comparison of means reported in the main text table.

### E38 — In Online Experiment Post Generation (Study 3), AI-assisted condition versus Human condition on Flesch Reading Ease score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_main | main | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (2) AI-assisted, row Readability score | Difference of means |  | 50.02 |  |  | 20.18 |  | 250 |  |  | mean_difference | outcome_units |  |  | 0.001 | <.001 |  |  | p. 29 ✓ “Readability score \| 17.55 \| 20.18 \| 50.02 \| <.001 \| <.001 \| .155 \|” |  |

*Why E38_main is the main estimate:* Primary comparison of means reported in the main text table.

### E39 — In Online Experiment Post Generation (Study 3), AI-only condition versus AI-assisted condition on Shannon entropy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_main | main | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Shannon entropy | Difference of means |  | 4.41 |  |  | 4.4 |  | 250 |  |  | mean_difference | outcome_units |  |  | 0.786 | .786 |  |  | p. 29 ✓ “Shannon entropy \| 4.40 \| 4.41 \| 4.16 \| <.001 \| <.001 \| .786 \|” |  |

*Why E39_main is the main estimate:* Primary comparison of means reported in the main text table.

### E40 — In Online Experiment Post Generation (Study 3), AI-only condition versus AI-assisted condition on Flesch Reading Ease score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_main | main | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Readability score | Difference of means |  | 20.18 |  |  | 17.55 |  | 250 |  |  | mean_difference | outcome_units |  |  | 0.155 | .155 |  |  | p. 29 ✓ “Readability score \| 17.55 \| 20.18 \| 50.02 \| <.001 \| <.001 \| .155 \|” |  |

*Why E40_main is the main estimate:* Primary comparison of means reported in the main text table.

### E41 — In Online Experiment Post Generation (Study 3), Choice-AI condition versus Choice-Human condition on Shannon entropy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_main | main | Table 8, panel Panel B: Choice Conditions, col (1) Choice-AI / (2) Choice-Human / p-value (1) vs. (2), row Shannon entropy | Two-sample Welch's t-test |  | 4.27 |  |  | 4.33 |  |  |  |  |  |  |  |  | 0.45 | .450 |  |  | p. 29 ✓ “Shannon entropy \| 4.33 \| 4.27 \| .450” |  |

*Why E41_main is the main estimate:* Only estimate provided for this estimand.

### E42 — In Online Experiment Post Generation (Study 3), Choice-AI condition versus Choice-Human condition on Flesch Reading Ease score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_main | main | Table 8, panel Panel B: Choice Conditions, col (1) Choice-AI / (2) Choice-Human / p-value (1) vs. (2), row Readability score | Two-sample Welch's t-test |  | 46.47 |  |  | 23.71 |  |  |  |  |  |  |  |  |  | <.001 |  |  | p. 29 ✓ “Readability score \| 23.71 \| 46.47 \| <.001” |  |

*Why E42_main is the main estimate:* Only estimate provided for this estimand.

### E43 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Perceived engagement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_main | main | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row AI-only (vs. Human) | Linear mixed model |  | 4.82 |  |  |  |  |  | 1.428 | 1.428 | regression_coefficient | points | 0.127 |  |  | <.001 |  | respondent and post | p. 31 ✓ “AI-only (vs. Human) \| 1.428 \| 0.127 \| <.001 \| 0.562 \| 0.213 \| 0.078 \| <.001” | p. 30 ✓ “Against a human baseline of 4.82, AI-only posts score 1.43 points higher (b= 1.428, p < .001)” |

*Why E43_main is the main estimate:* Primary text-quoted specification.

### E44 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Likelihood of reacting

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_main | main | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive ∆P, row AI-only (vs. Human) | Mixed-effects probit marginal effect |  | 0.286 |  |  |  |  |  | 0.213 | 0.213 | regression_coefficient | probability |  |  |  |  |  | respondent and post | p. 31 ✓ “AI-only (vs. Human) \| 1.428 \| 0.127 \| <.001 \| 0.562 \| 0.213 \| 0.078 \| <.001” | p. 30 ✓ “Relative to the Human baseline, AI-only posts increase the likelihood of receiving a reaction by 21.3 percentage points (b= 0.562, p < .001)” |
| E44_supporting | supporting | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive Est., row AI-only (vs. Human) | Mixed-effects probit |  | -0.565 |  |  |  |  |  | 0.562 | 0.562 | regression_coefficient | probit coefficient | 0.078 |  |  | <.001 |  | respondent and post | p. 31 ✓ “AI-only (vs. Human) \| 1.428 \| 0.127 \| <.001 \| 0.562 \| 0.213 \| 0.078 \| <.001” | p. 30 ✓ “(b= 0.562, p < .001)” |

*Why E44_main is the main estimate:* Primary interpretable marginal effect quoted in text.

### E45 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived engagement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_main | main | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row AI-assisted (vs. Human) | Linear mixed model |  | 4.82 |  |  |  |  |  | 1.074 | 1.074 | regression_coefficient | points | 0.128 |  |  | <.001 |  | respondent and post | p. 31 ✓ “AI-assisted (vs. Human) \| 1.074 \| 0.128 \| <.001 \| 0.468 \| 0.175 \| 0.078 \| <.001” | p. 30 ✓ “AI-assisted posts score 1.07 points higher (b= 1.074, p < .001)” |

*Why E45_main is the main estimate:* Primary text-quoted specification.

### E46 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Likelihood of reacting

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_main | main | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive ∆P, row AI-assisted (vs. Human) | Mixed-effects probit marginal effect |  | 0.286 |  |  |  |  |  | 0.175 | 0.175 | regression_coefficient | probability |  |  |  |  |  | respondent and post | p. 31 ✓ “AI-assisted (vs. Human) \| 1.074 \| 0.128 \| <.001 \| 0.468 \| 0.175 \| 0.078 \| <.001” | p. 30 ✓ “AI-assisted posts by 17.5 percentage points (b= 0.468, p < .001)” |
| E46_supporting | supporting | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive Est., row AI-assisted (vs. Human) | Mixed-effects probit |  | -0.565 |  |  |  |  |  | 0.468 | 0.468 | regression_coefficient | probit coefficient | 0.078 |  |  | <.001 |  | respondent and post | p. 31 ✓ “AI-assisted (vs. Human) \| 1.074 \| 0.128 \| <.001 \| 0.468 \| 0.175 \| 0.078 \| <.001” | p. 30 ✓ “(b= 0.468, p < .001)” |

*Why E46_main is the main estimate:* Primary interpretable marginal effect quoted in text.

### E47 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice posts versus Evaluating Human posts on Perceived engagement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_main | main | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row Choice (vs. Human) | Linear mixed model |  | 4.82 |  |  |  |  |  | 0.867 | 0.867 | regression_coefficient | points | 0.13 |  |  | <.001 |  | respondent and post | p. 31 ✓ “Choice (vs. Human) \| 0.867 \| 0.130 \| <.001 \| 0.386 \| 0.143 \| 0.078 \| <.001” | p. 30 ✓ “Choice posts (collapsing Choice-AI and Choice-Human) score 0.87 points higher (b= 0.867, p < .001)” |

*Why E47_main is the main estimate:* Primary text-quoted specification.

### E48 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice posts versus Evaluating Human posts on Likelihood of reacting

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_main | main | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive ∆P, row Choice (vs. Human) | Mixed-effects probit marginal effect |  | 0.286 |  |  |  |  |  | 0.143 | 0.143 | regression_coefficient | probability |  |  |  |  |  | respondent and post | p. 31 ✓ “Choice (vs. Human) \| 0.867 \| 0.130 \| <.001 \| 0.386 \| 0.143 \| 0.078 \| <.001” | p. 30 ✓ “Choice posts by 14.3 percentage points (b= 0.386, p < .001)” |
| E48_supporting | supporting | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive Est., row Choice (vs. Human) | Mixed-effects probit |  | -0.565 |  |  |  |  |  | 0.386 | 0.386 | regression_coefficient | probit coefficient | 0.078 |  |  | <.001 |  | respondent and post | p. 31 ✓ “Choice (vs. Human) \| 0.867 \| 0.130 \| <.001 \| 0.386 \| 0.143 \| 0.078 \| <.001” | p. 30 ✓ “(b= 0.386, p < .001)” |

*Why E48_main is the main estimate:* Primary interpretable marginal effect quoted in text.

### E49 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Perceived engagement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_main | main | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Perceived Est., row Choice-AI (vs. Choice-Human) | Linear mixed model |  | 4.978 |  |  |  |  |  | 1.176 | 1.176 | regression_coefficient | points | 0.213 |  |  | <.001 |  | post | p. 31 ✓ “Choice-AI (vs. Choice-Human) \| 1.176 \| 0.213 \| <.001 \| 0.398 \| 0.156 \| 0.100 \| <.001” | p. 31 ✓ “Choice-AI posts are rated 1.18 points higher than Choice-Human posts (b= 1.176, p < .001) on perceived engagement.” |

*Why E49_main is the main estimate:* Primary text-quoted specification.

### E50 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Likelihood of reacting

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_main | main | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Passive ∆P, row Choice-AI (vs. Choice-Human) | Mixed-effects probit marginal effect |  | 0.36 |  |  |  |  |  | 0.156 | 0.156 | regression_coefficient | probability |  |  |  |  |  | post | p. 31 ✓ “Choice-AI (vs. Choice-Human) \| 1.176 \| 0.213 \| <.001 \| 0.398 \| 0.156 \| 0.100 \| <.001” | p. 31 ✓ “Choice-AI posts are 15.6 percentage points more likely to receive a reaction than Choice-Human posts” |
| E50_supporting | supporting | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Passive Est., row Choice-AI (vs. Choice-Human) | Mixed-effects probit |  | -0.358 |  |  |  |  |  | 0.398 | 0.398 | regression_coefficient | probit coefficient | 0.1 |  |  | <.001 |  | post | p. 31 ✓ “Choice-AI (vs. Choice-Human) \| 1.176 \| 0.213 \| <.001 \| 0.398 \| 0.156 \| 0.100 \| <.001” | p. 31 ✓ “(b= 0.398, p < .001)” |

*Why E50_main is the main estimate:* Primary interpretable marginal effect quoted in text.

### E51 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Perceived informativeness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_main | main | Table 10, panel Path Estimates, col Perceived Est., row a11: AI-only→Inform. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 1.815 | 1.815 | regression_coefficient | points | 0.106 |  |  | <.001 |  | respondent and post | p. 32 ✓ “a11: AI-only→Inform. \| 1.815 \| 0.106 \| <.001 \| 1.813 \| — \| 0.131 \| <.001” |  |
| E51_supporting | supporting | Table 10, panel Path Estimates, col Passive Est., row a11: AI-only→Inform. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 1.813 | 1.813 | regression_coefficient | points | 0.131 |  |  | <.001 |  | respondent and post | p. 32 ✓ “a11: AI-only→Inform. \| 1.815 \| 0.106 \| <.001 \| 1.813 \| — \| 0.131 \| <.001” |  |

*Why E51_main is the main estimate:* Effect from the primary perceived engagement model.

### E52 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Perceived complexity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_main | main | Table 10, panel Path Estimates, col Perceived Est., row a21: AI-only→Complexity | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 0.104 | 0.104 | regression_coefficient | points | 0.127 |  | 0.208 | 0.208 |  | respondent and post | p. 32 ✓ “a21: AI-only→Complexity \| 0.104 \| 0.127 \| 0.208 \| 0.101 \| — \| 0.127 \| 0.213” |  |
| E52_supporting | supporting | Table 10, panel Path Estimates, col Passive Est., row a21: AI-only→Complexity | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 0.101 | 0.101 | regression_coefficient | points | 0.127 |  | 0.213 | 0.213 |  | respondent and post | p. 32 ✓ “a21: AI-only→Complexity \| 0.104 \| 0.127 \| 0.208 \| 0.101 \| — \| 0.127 \| 0.213” |  |

*Why E52_main is the main estimate:* Effect from the primary perceived engagement model.

### E53 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived informativeness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_main | main | Table 10, panel Path Estimates, col Perceived Est., row a12: AI-assisted→Inform. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 1.328 | 1.328 | regression_coefficient | points | 0.107 |  |  | <.001 |  | respondent and post | p. 32 ✓ “a12: AI-assisted→Inform. \| 1.328 \| 0.107 \| <.001 \| 1.323 \| — \| 0.131 \| <.001” |  |
| E53_supporting | supporting | Table 10, panel Path Estimates, col Passive Est., row a12: AI-assisted→Inform. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 1.323 | 1.323 | regression_coefficient | points | 0.131 |  |  | <.001 |  | respondent and post | p. 32 ✓ “a12: AI-assisted→Inform. \| 1.328 \| 0.107 \| <.001 \| 1.323 \| — \| 0.131 \| <.001” |  |

*Why E53_main is the main estimate:* Effect from the primary perceived engagement model.

### E54 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived complexity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_main | main | Table 10, panel Path Estimates, col Perceived Est., row a22: AI-assisted→Complexity | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 0.408 | 0.408 | regression_coefficient | points | 0.124 |  |  | <.001 |  | respondent and post | p. 32 ✓ “a22: AI-assisted→Complexity \| 0.408 \| 0.124 \| <.001 \| 0.404 \| — \| 0.129 \| 0.001” |  |
| E54_supporting | supporting | Table 10, panel Path Estimates, col Passive Est., row a22: AI-assisted→Complexity | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 0.404 | 0.404 | regression_coefficient | points | 0.129 |  | 0.001 | 0.001 |  | respondent and post | p. 32 ✓ “a22: AI-assisted→Complexity \| 0.408 \| 0.124 \| <.001 \| 0.404 \| — \| 0.129 \| 0.001” |  |

*Why E54_main is the main estimate:* Effect from the primary perceived engagement model.

### E55 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Human posts on Perceived informativeness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_main | main | Table 10, panel Path Estimates, col Perceived Est., row a13: Ch-AI→Inform. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 1.699 | 1.699 | regression_coefficient | points | 0.124 |  |  | <.001 |  | respondent and post | p. 32 ✓ “a13: Ch-AI→Inform. \| 1.699 \| 0.124 \| <.001 \| 1.712 \| — \| 0.155 \| <.001” |  |
| E55_supporting | supporting | Table 10, panel Path Estimates, col Passive Est., row a13: Ch-AI→Inform. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 1.712 | 1.712 | regression_coefficient | points | 0.155 |  |  | <.001 |  | respondent and post | p. 32 ✓ “a13: Ch-AI→Inform. \| 1.699 \| 0.124 \| <.001 \| 1.712 \| — \| 0.155 \| <.001” |  |

*Why E55_main is the main estimate:* Effect from the primary perceived engagement model.

### E56 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Human posts on Perceived complexity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_main | main | Table 10, panel Path Estimates, col Perceived Est., row a23: Ch-AI→Complexity | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 0.023 | 0.023 | regression_coefficient | points | 0.15 |  | 0.439 | 0.439 |  | respondent and post | p. 32 ✓ “a23: Ch-AI→Complexity \| 0.023 \| 0.150 \| 0.439 \| 0.014 \| — \| 0.151 \| 0.461” |  |
| E56_supporting | supporting | Table 10, panel Path Estimates, col Passive Est., row a23: Ch-AI→Complexity | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 0.014 | 0.014 | regression_coefficient | points | 0.151 |  | 0.461 | 0.461 |  | respondent and post | p. 32 ✓ “a23: Ch-AI→Complexity \| 0.023 \| 0.150 \| 0.439 \| 0.014 \| — \| 0.151 \| 0.461” |  |

*Why E56_main is the main estimate:* Effect from the primary perceived engagement model.

### E57 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-Human posts versus Evaluating Human posts on Perceived informativeness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_main | main | Table 10, panel Path Estimates, col Perceived Est., row a14: Ch-Hum→Inform. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 0.231 | 0.231 | regression_coefficient | points | 0.144 |  | 0.055 | 0.055 |  | respondent and post | p. 32 ✓ “a14: Ch-Hum→Inform. \| 0.231 \| 0.144 \| 0.055 \| 0.204 \| — \| 0.181 \| 0.126” |  |
| E57_supporting | supporting | Table 10, panel Path Estimates, col Passive Est., row a14: Ch-Hum→Inform. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 0.204 | 0.204 | regression_coefficient | points | 0.181 |  | 0.126 | 0.126 |  | respondent and post | p. 32 ✓ “a14: Ch-Hum→Inform. \| 0.231 \| 0.144 \| 0.055 \| 0.204 \| — \| 0.181 \| 0.126” |  |

*Why E57_main is the main estimate:* Effect from the primary perceived engagement model.

### E58 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-Human posts versus Evaluating Human posts on Perceived complexity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_main | main | Table 10, panel Path Estimates, col Perceived Est., row a24: Ch-Hum→Complexity | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 0.017 | 0.017 | regression_coefficient | points | 0.173 |  | 0.461 | 0.461 |  | respondent and post | p. 32 ✓ “a24: Ch-Hum→Complexity \| 0.017 \| 0.173 \| 0.461 \| 0.016 \| — \| 0.175 \| 0.463” |  |
| E58_supporting | supporting | Table 10, panel Path Estimates, col Passive Est., row a24: Ch-Hum→Complexity | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 0.016 | 0.016 | regression_coefficient | points | 0.175 |  | 0.463 | 0.463 |  | respondent and post | p. 32 ✓ “a24: Ch-Hum→Complexity \| 0.017 \| 0.173 \| 0.461 \| 0.016 \| — \| 0.175 \| 0.463” |  |

*Why E58_main is the main estimate:* Effect from the primary perceived engagement model.

### E59 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Perceived informativeness

*No estimate mapped.*

### E60 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Perceived complexity

*No estimate mapped.*

### E61 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Perceived diagnosticity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_robustness_perceived | robustness | Table W9, panel Path Estimates, col Perceived Est., row a11: AI-only→Diagnost. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 1.700 | 1.7 | regression_coefficient | points | 0.112 |  |  | <.001 |  | respondent and post | p. 64 ✓ “a11: AI-only→Diagnost. \| 1.700 \| 0.112 \| <.001 \| 1.699 \| — \| 0.135 \| <.001” |  |
| E61_robustness_passive | robustness | Table W9, panel Path Estimates, col Passive Est., row a11: AI-only→Diagnost. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 1.699 | 1.699 | regression_coefficient | points | 0.135 |  |  | <.001 |  | respondent and post | p. 64 ✓ “a11: AI-only→Diagnost. \| 1.700 \| 0.112 \| <.001 \| 1.699 \| — \| 0.135 \| <.001” |  |

### E62 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived diagnosticity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_robustness_perceived | robustness | Table W9, panel Path Estimates, col Perceived Est., row a12: AI-assisted→Diagnost. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 1.207 | 1.207 | regression_coefficient | points | 0.112 |  |  | <.001 |  | respondent and post | p. 64 ✓ “a12: AI-assisted→Diagnost. \| 1.207 \| 0.112 \| <.001 \| 1.202 \| — \| 0.136 \| <.001” |  |
| E62_robustness_passive | robustness | Table W9, panel Path Estimates, col Passive Est., row a12: AI-assisted→Diagnost. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 1.202 | 1.202 | regression_coefficient | points | 0.136 |  |  | <.001 |  | respondent and post | p. 64 ✓ “a12: AI-assisted→Diagnost. \| 1.207 \| 0.112 \| <.001 \| 1.202 \| — \| 0.136 \| <.001” |  |

### E63 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Human posts on Perceived diagnosticity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_robustness_perceived | robustness | Table W9, panel Path Estimates, col Perceived Est., row a13: Ch-AI→Diagnost. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 1.665 | 1.665 | regression_coefficient | points | 0.13 |  |  | <.001 |  | respondent and post | p. 64 ✓ “a13: Ch-AI→Diagnost. \| 1.665 \| 0.130 \| <.001 \| 1.684 \| — \| 0.160 \| <.001” |  |
| E63_robustness_passive | robustness | Table W9, panel Path Estimates, col Passive Est., row a13: Ch-AI→Diagnost. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 1.684 | 1.684 | regression_coefficient | points | 0.16 |  |  | <.001 |  | respondent and post | p. 64 ✓ “a13: Ch-AI→Diagnost. \| 1.665 \| 0.130 \| <.001 \| 1.684 \| — \| 0.160 \| <.001” |  |

### E64 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-Human posts versus Evaluating Human posts on Perceived diagnosticity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_robustness_perceived | robustness | Table W9, panel Path Estimates, col Perceived Est., row a14: Ch-Hum→Diagnost. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 0.147 | 0.147 | regression_coefficient | points | 0.151 |  | 0.164 | 0.164 |  | respondent and post | p. 64 ✓ “a14: Ch-Hum→Diagnost. \| 0.147 \| 0.151 \| 0.164 \| 0.110 \| — \| 0.187 \| 0.276” |  |
| E64_robustness_passive | robustness | Table W9, panel Path Estimates, col Passive Est., row a14: Ch-Hum→Diagnost. | Bayesian cross-classified mediation model |  |  |  |  |  |  |  | 0.110 | 0.11 | regression_coefficient | points | 0.187 |  | 0.276 | 0.276 |  | respondent and post | p. 64 ✓ “a14: Ch-Hum→Diagnost. \| 0.147 \| 0.151 \| 0.164 \| 0.110 \| — \| 0.187 \| 0.276” |  |

### E65 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Perceived diagnosticity

*No estimate mapped.*

### E66 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Perceived AI involvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_main | main | text | Mean comparison |  | 3.92 |  |  | 7.38 |  |  |  |  |  |  |  |  |  | <.001 |  |  | p. 35 ✓ “Posts in AI-only condition (7.38) and those in the AI-assisted condition (7.17) are rated significantly higher on perceived AI involvement than those in the Human condition (3.92; both p < .001).” |  |

*Why E66_main is the main estimate:* Only estimate provided for this estimand.

### E67 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived AI involvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_main | main | text | Mean comparison |  | 3.92 |  |  | 7.17 |  |  |  |  |  |  |  |  |  | <.001 |  |  | p. 35 ✓ “Posts in AI-only condition (7.38) and those in the AI-assisted condition (7.17) are rated significantly higher on perceived AI involvement than those in the Human condition (3.92; both p < .001).” |  |

*Why E67_main is the main estimate:* Only estimate provided for this estimand.

### E68 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-Human posts versus Evaluating Human posts on Perceived AI involvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_main | main | text | Mean comparison |  | 3.92 |  |  | 4.02 |  |  |  |  |  |  |  |  | 0.69 | .69 |  |  | p. 35 ✓ “Posts in the Choice-Human condition (4.02) are indistinguishable from the Human baseline (p=.69)” |  |

*Why E68_main is the main estimate:* Only estimate provided for this estimand.

### E69 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Human posts on Perceived AI involvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_main | main | text | Mean comparison |  | 3.92 |  |  | 6.71 |  |  |  |  |  |  |  |  |  | <.0001 |  |  | p. 35 ✓ “while those in the Choice-AI condition (6.71) are rated as more AI-generated than Human posts (p < .0001)” |  |

*Why E69_main is the main estimate:* Only estimate provided for this estimand.

### E70 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Choice-AI posts on Perceived AI involvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_main | main | text | Mean comparison |  | 6.71 |  |  | 7.38 |  |  |  |  |  |  |  |  | 0.001 | .001 |  |  | p. 35 ✓ “though somewhat less so than assigned AI posts (AI-only 35 Electronic copy available” |  |

*Why E70_main is the main estimate:* Only estimate provided for this estimand.

### E71 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Perceived engagement, for high AI detection vs low AI detection

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_robustness | main | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Lim-AI×Moderator | Linear mixed model with interaction |  |  |  |  |  |  |  | -0.208 | -0.208 | interaction | points per unit of moderator | 0.037 |  |  | <.001 |  | respondent and post | p. 66 ✓ “Lim-AI×Moderator \| -0.208 \| 0.037 \| <.001 \| -0.123 \| -0.049 \| 0.036 \| <.001” |  |

*Why E71_robustness is the main estimate:* Appendix moderation check.

### E72 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-only posts versus Evaluating Human posts on Likelihood of reacting, for high AI detection vs low AI detection

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_robustness_b | robustness | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) b, row Lim-AI×Moderator | Mixed-effects probit with interaction |  |  |  |  |  |  |  | -0.123 | -0.123 | interaction | probit coefficient per unit of moderator | 0.036 |  |  | <.001 |  | respondent and post | p. 66 ✓ “Lim-AI×Moderator \| -0.208 \| 0.037 \| <.001 \| -0.123 \| -0.049 \| 0.036 \| <.001” |  |
| E72_robustness_AME | robustness | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) ∆P, row Lim-AI×Moderator | Mixed-effects probit marginal effect of interaction |  |  |  |  |  |  |  | -0.049 | -0.049 | interaction | probability per unit of moderator |  |  |  |  |  | respondent and post | p. 66 ✓ “Lim-AI×Moderator \| -0.208 \| 0.037 \| <.001 \| -0.123 \| -0.049 \| 0.036 \| <.001” |  |

### E73 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Perceived engagement, for high AI detection vs low AI detection

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E73_robustness | main | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Iter-AI×Moderator | Linear mixed model with interaction |  |  |  |  |  |  |  | -0.236 | -0.236 | interaction | points per unit of moderator | 0.035 |  |  | <.001 |  | respondent and post | p. 66 ✓ “Iter-AI×Moderator \| -0.236 \| 0.035 \| <.001 \| -0.169 \| -0.067 \| 0.035 \| <.001” |  |

*Why E73_robustness is the main estimate:* Appendix moderation check.

### E74 — In Online Experiment Post Evaluation (Study 3), Evaluating AI-assisted posts versus Evaluating Human posts on Likelihood of reacting, for high AI detection vs low AI detection

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E74_robustness_b | robustness | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) b, row Iter-AI×Moderator | Mixed-effects probit with interaction |  |  |  |  |  |  |  | -0.169 | -0.169 | interaction | probit coefficient per unit of moderator | 0.035 |  |  | <.001 |  | respondent and post | p. 66 ✓ “Iter-AI×Moderator \| -0.236 \| 0.035 \| <.001 \| -0.169 \| -0.067 \| 0.035 \| <.001” |  |
| E74_robustness_AME | robustness | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) ∆P, row Iter-AI×Moderator | Mixed-effects probit marginal effect of interaction |  |  |  |  |  |  |  | -0.067 | -0.067 | interaction | probability per unit of moderator |  |  |  |  |  | respondent and post | p. 66 ✓ “Iter-AI×Moderator \| -0.236 \| 0.035 \| <.001 \| -0.169 \| -0.067 \| 0.035 \| <.001” |  |

### E75 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice posts versus Evaluating Human posts on Perceived engagement, for high AI detection vs low AI detection

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E75_robustness | main | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Choice×Moderator | Linear mixed model with interaction |  |  |  |  |  |  |  | -0.082 | -0.082 | interaction | points per unit of moderator | 0.031 |  | 0.008 | 0.008 |  | respondent and post | p. 66 ✓ “Choice×Moderator \| -0.082 \| 0.031 \| 0.008 \| -0.015 \| -0.006 \| 0.030 \| 0.604” |  |

*Why E75_robustness is the main estimate:* Appendix moderation check.

### E76 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice posts versus Evaluating Human posts on Likelihood of reacting, for high AI detection vs low AI detection

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E76_robustness_b | robustness | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) b, row Choice×Moderator | Mixed-effects probit with interaction |  |  |  |  |  |  |  | -0.015 | -0.015 | interaction | probit coefficient per unit of moderator | 0.03 |  | 0.604 | 0.604 |  | respondent and post | p. 66 ✓ “Choice×Moderator \| -0.082 \| 0.031 \| 0.008 \| -0.015 \| -0.006 \| 0.030 \| 0.604” |  |
| E76_robustness_AME | robustness | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) ∆P, row Choice×Moderator | Mixed-effects probit marginal effect of interaction |  |  |  |  |  |  |  | -0.006 | -0.006 | interaction | probability per unit of moderator |  |  |  |  |  | respondent and post | p. 66 ✓ “Choice×Moderator \| -0.082 \| 0.031 \| 0.008 \| -0.015 \| -0.006 \| 0.030 \| 0.604” |  |

### E77 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Perceived engagement, for high AI detection vs low AI detection

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E77_robustness | main | Table W11, panel Panel B: Choice-AI vs. Choice-Human, col Perceived Eng. b, row Choice-AI×Moderator | Linear mixed model with interaction |  |  |  |  |  |  |  | -0.178 | -0.178 | interaction | points per unit of moderator | 0.056 |  | 0.002 | 0.002 |  | post | p. 66 ✓ “Choice-AI×Moderator \| -0.178 \| 0.056 \| 0.002 \| -0.006 \| -0.002 \| 0.035 \| 0.872” |  |

*Why E77_robustness is the main estimate:* Appendix moderation check.

### E78 — In Online Experiment Post Evaluation (Study 3), Evaluating Choice-AI posts versus Evaluating Choice-Human posts on Likelihood of reacting, for high AI detection vs low AI detection

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E78_robustness_b | robustness | Table W11, panel Panel B: Choice-AI vs. Choice-Human, col Passive Eng. (React) b, row Choice-AI×Moderator | Mixed-effects probit with interaction |  |  |  |  |  |  |  | -0.006 | -0.006 | interaction | probit coefficient per unit of moderator | 0.035 |  | 0.872 | 0.872 |  | post | p. 66 ✓ “Choice-AI×Moderator \| -0.178 \| 0.056 \| 0.002 \| -0.006 \| -0.002 \| 0.035 \| 0.872” |  |
| E78_robustness_AME | robustness | Table W11, panel Panel B: Choice-AI vs. Choice-Human, col Passive Eng. (React) ∆P, row Choice-AI×Moderator | Mixed-effects probit marginal effect of interaction |  |  |  |  |  |  |  | -0.002 | -0.002 | interaction | probability per unit of moderator |  |  |  |  |  | post | p. 66 ✓ “Choice-AI×Moderator \| -0.178 \| 0.056 \| 0.002 \| -0.006 \| -0.002 \| 0.035 \| 0.872” |  |

### Estimands without a number

- E59: The contrast between Choice-AI and Choice-Human on the mediator was not printed, only the contrast in their total indirect effects.
- E60: The contrast between Choice-AI and Choice-Human on the mediator was not printed, only the contrast in their total indirect effects.
- E65: The contrast between Choice-AI and Choice-Human on the mediator was not printed, only the contrast in their total indirect effects.

### Effect estimates in the exhibits that belong to no estimand

- Table 6, Row 'Disclosure', columns 'Perceived Est.', 'Active Est.', 'Passive Est.', 'Active ∆P', 'Passive ∆P': The main effect of AI use disclosure labels compared to no disclosure on perceived, active, and passive engagement outcomes.
- Table 7, Rows 'Informativeness', 'Complexity', 'Total Indirect', 'c′ (Source→DV)', 'b1 (Info→DV)', 'b2 (Complexity→DV)': The specific indirect effects, total indirect effect, direct effect, and path estimates b1 and b2 from a mediation model where the effect of source (AI vs. Human) on engagement is mediated by informativeness and complexity.
- Table 10, Rows under 'Specific Indirect Effects (vs. Human)', 'Total Indirect Effects (vs. Human)', 'Ch-AI vs. Ch-Hum Contrast', 'b1: Inform.→DV', 'b2: Complexity→DV': The specific indirect effects, total indirect effects, total indirect effect contrast, and path estimates b1 and b2 from Bayesian cross-classified mediation models where the effects of AI generation on engagement in Study 3 are mediated by informativeness and complexity.
- Table W9, Rows under 'Specific Indirect Effects (vs. Human)', 'Total Indirect Effects (vs. Human)', 'Ch-AI vs. Ch-Hum Contrast', 'b1: Diagnost.→DV', 'b2: Complexity→DV': The specific indirect effects, total indirect effects, total indirect effect contrast, and path estimates b1 and b2 from a supplementary mediation analysis evaluating diagnosticity and complexity as mediators.
- Table W11, Panel A row 'Moderator' and row 'Choice×Moderator', Panel B row 'Moderator': The main effect of the perceived AI detection score moderator and its interaction with the Choice condition, from cross-classified mixed models.

*Pass c was asked in 2 request(s) of 40, 38 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 1 ✓) |
| identification_strategy | "random_assignment" (p. 11 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "other" [proposed: post] (p. 13 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2023 (p. 11 ✓) |
| period_start_month | 5 |
| period_end_year | 2023 (p. 11 ✓) |
| period_end_month | 7 |
| sample_size | 452 (p. 12 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| preregistration_id | "https://aspredicted.org/vcg7-w9x4.pdf" (p. 19 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 11 ✓) |
| focus_topic | "other" [proposed: user engagement] (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper includes a field RCT (Study 1) and two online experiments (Studies 2 and 3) serving as follow-up replications and extensions." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "writing weekly discussion forum posts" |
| task_label | "writing_editing" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | "Study 1 field experiment." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "learners enrolled in the online degree programs offered by a large public university in the U.S." (p. 11 ✓) |
| sample_population_type | "students" (p. 11 ✓) |
| sample_expertise | "intermediate" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["United States"] (p. 11 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "encouraged to write posts themselves (i.e., using human inputs only)" (p. 4 ✓) |
| arm_notes | "Total N = 452, but per-arm counts are not provided in the text for the analysis sample." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-only condition" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "learners enrolled in the online degree programs offered by a large public university in the U.S." (p. 11 ✓) |
| sample_population_type | "students" (p. 11 ✓) |
| sample_expertise | "intermediate" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["United States"] (p. 11 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "encouraged to use GenAI tools to craft their posts without specific guidance" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GenAI tools" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-assisted condition" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "learners enrolled in the online degree programs offered by a large public university in the U.S." (p. 11 ✓) |
| sample_population_type | "students" (p. 11 ✓) |
| sample_expertise | "intermediate" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["United States"] (p. 11 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "encouraged to interact more actively with the AI by refining prompts and editing AI-generated outputs" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GenAI tools" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "drafting a forum post on communicating with data" |
| task_label | "writing_editing" (p. 18 ✓) |
| soc_major_group | "not_applicable" (p. 18 ✓) |
| task_structure | "open_ended" (p. 19 ✓) |
| task_embodiment | "remote" (p. 19 ✓) |
| task_notes | "Study 2 Post Generation." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Human condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 19 ✓) |
| sample_population | "participants in the U.S. using the Prolific platform" (p. 19 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 19 ✓) |
| sample_expertise | "novice" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 19 ✓) |
| countries | ["United States"] (p. 19 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "access the same text box but no interface to use AI" (p. 19 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 19 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI-only condition" |
| is_baseline | false |
| control_type | null (p. 19 ✓) |
| sample_population | "participants in the U.S. using the Prolific platform" (p. 19 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 19 ✓) |
| sample_expertise | "novice" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 19 ✓) |
| countries | ["United States"] (p. 19 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "could revise the post once by sending an additional prompt" (p. 19 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini-2024-07-18" (p. 57 ✓) |
| ai_role | "open_ended_assistance" (p. 19 ✓) |
| ai_use_required | "optional" (p. 19 ✓) |
| is_agentic | false (p. 19 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "AI-assisted condition" |
| is_baseline | false |
| control_type | null (p. 19 ✓) |
| sample_population | "participants in the U.S. using the Prolific platform" (p. 19 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 19 ✓) |
| sample_expertise | "novice" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 19 ✓) |
| countries | ["United States"] (p. 19 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "could send additional prompts up to ten times" (p. 19 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini-2024-07-18" (p. 57 ✓) |
| ai_role | "open_ended_assistance" (p. 19 ✓) |
| ai_use_required | "optional" (p. 19 ✓) |
| is_agentic | false (p. 19 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "evaluating discussion forum posts" |
| task_label | "evaluating_classifying" (p. 17 ✓) |
| soc_major_group | "not_applicable" (p. 17 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 20 ✓) |
| task_notes | "Study 2 Post Evaluation step." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Evaluating Human posts" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 20 ✓) |
| sample_population | "respondents on Prolific" (p. 20 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 20 ✓) |
| sample_expertise | "novice" (p. 20 ✓) |
| sample_representativeness | "non_representative_sample" (p. 20 ✓) |
| countries | ["online, unspecified"] (p. 20 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "evaluate human-generated posts" (p. 20 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 21 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Evaluating AI-assisted posts" |
| is_baseline | false |
| control_type | null (p. 20 ✓) |
| sample_population | "respondents on Prolific" (p. 20 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 20 ✓) |
| sample_expertise | "novice" (p. 20 ✓) |
| sample_representativeness | "non_representative_sample" (p. 20 ✓) |
| countries | ["online, unspecified"] (p. 20 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "evaluate AI-assisted posts" (p. 20 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini-2024-07-18" (p. 57 ✓) |
| ai_role | "ai_prepares_inputs" (p. 21 ✓) |
| ai_use_required | "required" (p. 21 ✓) |
| is_agentic | false (p. 21 ✓) |
| ai_measure | "experimental_access" (p. 21 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "drafting a forum post on digital marketing platforms" |
| task_label | "writing_editing" (p. 27 ✓) |
| soc_major_group | "not_applicable" (p. 27 ✓) |
| task_structure | "open_ended" (p. 27 ✓) |
| task_embodiment | "remote" (p. 27 ✓) |
| task_notes | "Study 3 Post Generation." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Human condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 27 ✓) |
| sample_population | "participants on Prolific" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | 64 (p. 28 ✓) |
| arm_description | "shown the same text box but no option to use or prompt AI" (p. 27 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 27 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "AI-only condition" |
| is_baseline | false |
| control_type | null (p. 27 ✓) |
| sample_population | "participants on Prolific" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | 65 (p. 28 ✓) |
| arm_description | "must use all prompts available to them (i.e., one prompt in AI-only)" (p. 27 ✓) |
| arm_notes | null |
| ai_model | "gpt-5-mini-2025-08-07" (p. 57 ✓) |
| ai_role | "open_ended_assistance" (p. 27 ✓) |
| ai_use_required | "required" (p. 27 ✓) |
| is_agentic | false (p. 27 ✓) |
| ai_measure | "experimental_access" (p. 27 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "AI-assisted condition" |
| is_baseline | false |
| control_type | null (p. 27 ✓) |
| sample_population | "participants on Prolific" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | 63 (p. 28 ✓) |
| arm_description | "must use all prompts available to them ... three prompts in the AI-assisted condition" (p. 27 ✓) |
| arm_notes | null |
| ai_model | "gpt-5-mini-2025-08-07" (p. 57 ✓) |
| ai_role | "open_ended_assistance" (p. 27 ✓) |
| ai_use_required | "required" (p. 27 ✓) |
| is_agentic | false (p. 27 ✓) |
| ai_measure | "experimental_access" (p. 27 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Choice condition" |
| is_baseline | false |
| control_type | null (p. 27 ✓) |
| sample_population | "participants on Prolific" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | 58 (p. 28 ✓) |
| arm_description | "choose between writing the post on their own and using the AI assistant" (p. 27 ✓) |
| arm_notes | null |
| ai_model | "gpt-5-mini-2025-08-07" (p. 57 ✓) |
| ai_role | "open_ended_assistance" (p. 27 ✓) |
| ai_use_required | "optional" (p. 27 ✓) |
| is_agentic | false (p. 27 ✓) |
| ai_measure | "experimental_access" (p. 27 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Choice-Human condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 28 ✗) |
| sample_population | "participants on Prolific" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | 23 (p. 28 ✓) |
| arm_description | "chose to write manually in the Choice condition" (p. 28 ✗) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 28 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Choice-AI condition" |
| is_baseline | false |
| control_type | null (p. 28 ✓) |
| sample_population | "participants on Prolific" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | 35 (p. 28 ✓) |
| arm_description | "chose to use AI in the Choice condition" (p. 28 ✓) |
| arm_notes | null |
| ai_model | "gpt-5-mini-2025-08-07" (p. 57 ✓) |
| ai_role | "open_ended_assistance" (p. 27 ✓) |
| ai_use_required | "optional" (p. 27 ✓) |
| is_agentic | false (p. 27 ✓) |
| ai_measure | "experimental_access" (p. 28 ✗) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "evaluating digital marketing forum posts" |
| task_label | "evaluating_classifying" (p. 30 ✓) |
| soc_major_group | "not_applicable" (p. 30 ✓) |
| task_structure | "open_ended" (p. 30 ✓) |
| task_embodiment | "remote" (p. 28 ✓) |
| task_notes | "Study 3 Post Evaluation." |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Evaluating Human posts" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 28 ✓) |
| sample_population | "participants on Prolific" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | null (p. 28 ✓) |
| arm_description | "evaluate human-generated posts" (p. 28 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 28 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "Evaluating AI-only posts" |
| is_baseline | false |
| control_type | null (p. 30 ✓) |
| sample_population | "participants on Prolific" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | null (p. 30 ✓) |
| arm_description | "evaluate AI-only posts" (p. 30 ✓) |
| arm_notes | null |
| ai_model | "gpt-5-mini-2025-08-07" (p. 57 ✓) |
| ai_role | "ai_prepares_inputs" (p. 28 ✓) |
| ai_use_required | "required" (p. 28 ✓) |
| is_agentic | false (p. 28 ✓) |
| ai_measure | "experimental_access" (p. 28 ✓) |

**Arm T11**

| field | value |
|---|---|
| arm_id | "T11" |
| arm_label | "Evaluating AI-assisted posts" |
| is_baseline | false |
| control_type | null (p. 30 ✓) |
| sample_population | "participants on Prolific" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | null (p. 30 ✓) |
| arm_description | "evaluate AI-assisted posts" (p. 30 ✓) |
| arm_notes | null |
| ai_model | "gpt-5-mini-2025-08-07" (p. 57 ✓) |
| ai_role | "ai_prepares_inputs" (p. 28 ✓) |
| ai_use_required | "required" (p. 28 ✓) |
| is_agentic | false (p. 28 ✓) |
| ai_measure | "experimental_access" (p. 28 ✓) |

**Arm T12**

| field | value |
|---|---|
| arm_id | "T12" |
| arm_label | "Evaluating Choice posts" |
| is_baseline | false |
| control_type | null (p. 30 ✓) |
| sample_population | "participants on Prolific" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | null (p. 30 ✓) |
| arm_description | "evaluate posts from the Choice condition" (p. 30 ✓) |
| arm_notes | null |
| ai_model | "gpt-5-mini-2025-08-07" (p. 57 ✓) |
| ai_role | "ai_prepares_inputs" (p. 28 ✓) |
| ai_use_required | "required" (p. 28 ✓) |
| is_agentic | false (p. 28 ✓) |
| ai_measure | "experimental_access" (p. 28 ✓) |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Evaluating Choice-Human posts" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 30 ✓) |
| sample_population | "participants on Prolific" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | null (p. 30 ✓) |
| arm_description | "evaluate posts written manually in the Choice condition" (p. 30 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 28 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T13**

| field | value |
|---|---|
| arm_id | "T13" |
| arm_label | "Evaluating Choice-AI posts" |
| is_baseline | false |
| control_type | null (p. 31 ✓) |
| sample_population | "participants on Prolific" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | null (p. 31 ✓) |
| arm_description | "evaluate posts generated with AI in the Choice condition" (p. 31 ✓) |
| arm_notes | null |
| ai_model | "gpt-5-mini-2025-08-07" (p. 57 ✓) |
| ai_role | "ai_prepares_inputs" (p. 28 ✓) |
| ai_use_required | "required" (p. 28 ✓) |
| is_agentic | false (p. 28 ✓) |
| ai_measure | "experimental_access" (p. 28 ✓) |

## The assembled record and its checks

5 task(s), 20 arm(s), 151 result row(s) (38 reference-arm rows, 105 marked main). Quotes found: 546/550.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Likelihood of receiving a comment | full sample |  | reference | ✓ |  | 0.742 |  |  |  |  | Table 3, col (a) Active (i.e., Commenting), row AI-only |
| T1 | T1 | C | Likelihood of receiving a comment | full sample |  | main | ✓ |  |  |  | -.063 | 0.037 | 0.085 | Table 3, col (a) Active (i.e., Commenting), row AI-only |
| T1 | T1 | C | Likelihood of receiving a comment | full sample |  | robustness |  |  |  |  | -.31 | 0.18 | 0.09 | Table W5, col (a) Comment, row AI-only |
| T1 | C |  | Likelihood of receiving a reaction | full sample |  | reference | ✓ |  | 0.223 |  |  |  |  | Table 3, col (b) Passive (i.e., Reacting), row AI-only |
| T1 | T1 | C | Likelihood of receiving a reaction | full sample |  | main | ✓ |  |  |  | -.018 | 0.028 | 0.525 | Table 3, col (b) Passive (i.e., Reacting), row AI-only |
| T1 | T1 | C | Likelihood of receiving a reaction | full sample |  | robustness |  |  |  |  | -.11 | 0.17 | 0.52 | Table W5, col (c) Reaction, row AI-only |
| T1 | T2 | C | Likelihood of receiving a comment | full sample |  | main | ✓ |  |  |  | -.055 | 0.036 | 0.125 | Table 3, col (a) Active (i.e., Commenting), row AI-assisted |
| T1 | T2 | C | Likelihood of receiving a comment | full sample |  | robustness |  |  |  |  | -.27 | 0.18 | 0.13 | Table W5, col (a) Comment, row AI-assisted |
| T1 | T2 | C | Likelihood of receiving a reaction | full sample |  | main | ✓ |  |  |  | 0.074 | 0.032 | 0.023 | Table 3, col (b) Passive (i.e., Reacting), row AI-assisted |
| T1 | T2 | C | Likelihood of receiving a reaction | full sample |  | supporting |  |  |  |  | 33% |  |  | Table 3, col (b) Passive (i.e., Reacting), row AI-assisted % effect |
| T1 | T2 | C | Likelihood of receiving a reaction | full sample |  | robustness |  |  |  |  | .38 | 0.17 | 0.02 | Table W5, col (c) Reaction, row AI-assisted |
| T1 | C |  | Number of comments | full sample |  | reference | ✓ |  | 10.82 |  |  |  |  | Table W4, col (b) No. of Comments, row AI-only |
| T1 | T1 | C | Number of comments | full sample |  | main | ✓ |  |  |  | -3.39 | 1.02 | 0.005 | Table W4, col (b) No. of Comments, row AI-only |
| T1 | T1 | C | Number of comments | full sample |  | robustness |  |  |  |  | -.39 | 0.15 | 0.01 | Table W5, col (b) No. of Comments, row AI-only |
| T1 | C |  | Number of reactions | full sample |  | reference | ✓ |  | 0.32 |  |  |  |  | Table W4, col (d) No. of Reactions, row AI-only |
| T1 | T1 | C | Number of reactions | full sample |  | main | ✓ |  |  |  | .04 | 0.06 | 0.45 | Table W4, col (d) No. of Reactions, row AI-only |
| T1 | T1 | C | Number of reactions | full sample |  | robustness |  |  |  |  | .13 | 0.16 | 0.42 | Table W5, col (d) No. of Reactions, row AI-only |
| T1 | T2 | C | Number of comments | full sample |  | main | ✓ |  |  |  | -3.47 | 1.02 | 0.005 | Table W4, col (b) No. of Comments, row AI-assisted |
| T1 | T2 | C | Number of comments | full sample |  | robustness |  |  |  |  | -.39 | 0.15 | 0.01 | Table W5, col (b) No. of Comments, row AI-assisted |
| T1 | T2 | C | Number of reactions | full sample |  | main | ✓ |  |  |  | .16 | 0.06 | 0.01 | Table W4, col (d) No. of Reactions, row AI-assisted |
| T1 | T2 | C | Number of reactions | full sample |  | robustness |  |  |  |  | .41 | 0.16 | 0.01 | Table W5, col (d) No. of Reactions, row AI-assisted |
| T1 | C |  | Shannon entropy | full sample |  | reference | ✓ |  | 4.06 |  |  |  |  | Table 4, panel Informativeness, col Mean (AI-only), row Shannon entropy |
| T1 | T1 | C | Shannon entropy | full sample |  | main | ✓ |  | 4.25 |  |  |  | 0.0 | Table 4, panel Informativeness, col Mean (AI-only), row Shannon entropy |
| T1 | C |  | Flesch Reading Ease score | full sample |  | reference | ✓ |  | 43.08 |  |  |  |  | Table 4, panel Complexity, col Mean (AI-only), row Readability score |
| T1 | T1 | C | Flesch Reading Ease score | full sample |  | main | ✓ |  | 32.86 |  |  |  | 0.0 | Table 4, panel Complexity, col Mean (AI-only), row Readability score |
| T1 | T2 | C | Shannon entropy | full sample |  | main | ✓ |  | 4.33 |  |  |  | 0.0 | Table 4, panel Informativeness, col Mean (AI-assisted), row Shannon entropy |
| T1 | T2 | C | Flesch Reading Ease score | full sample |  | main | ✓ |  | 35.46 |  |  |  | 0.0 | Table 4, panel Complexity, col Mean (AI-assisted), row Readability score |
| T1 | C |  | Likelihood of receiving a comment | excluding Human learners mentioning AI |  | reference | ✓ |  | 0.74 |  |  |  |  | Table W3, col (a) Comment, row AI-only |
| T1 | T1 | C | Likelihood of receiving a comment | excluding Human learners mentioning AI |  | main | ✓ |  |  |  | -.06 | 0.03 | 0.04 | Table W3, col (a) Comment, row AI-only |
| T1 | C |  | Likelihood of receiving a reaction | excluding Human learners mentioning AI |  | reference | ✓ |  | 0.22 |  |  |  |  | Table W3, col (c) Reaction, row AI-only |
| T1 | T1 | C | Likelihood of receiving a reaction | excluding Human learners mentioning AI |  | main | ✓ |  |  |  | -.01 | 0.03 | 0.69 | Table W3, col (c) Reaction, row AI-only |
| T1 | T2 | C | Likelihood of receiving a comment | excluding Human learners mentioning AI |  | main | ✓ |  |  |  | -.06 | 0.03 | 0.07 | Table W3, col (a) Comment, row AI-assisted |
| T1 | T2 | C | Likelihood of receiving a reaction | excluding Human learners mentioning AI |  | main | ✓ |  |  |  | .08 | 0.03 | 0.01 | Table W3, col (c) Reaction, row AI-assisted |
| T1 | C |  | Number of comments | excluding Human learners mentioning AI |  | reference | ✓ |  | 10.77 |  |  |  |  | Table W3, col (b) No. of Comments, row AI-only |
| T1 | T1 | C | Number of comments | excluding Human learners mentioning AI |  | main | ✓ |  |  |  | -3.34 | 1.02 | 0.005 | Table W3, col (b) No. of Comments, row AI-only |
| T1 | C |  | Number of reactions | excluding Human learners mentioning AI |  | reference | ✓ |  | 0.31 |  |  |  |  | Table W3, col (d) No. of Reactions, row AI-only |
| T1 | T1 | C | Number of reactions | excluding Human learners mentioning AI |  | main | ✓ |  |  |  | .05 | 0.06 | 0.35 | Table W3, col (d) No. of Reactions, row AI-only |
| T1 | T2 | C | Number of comments | excluding Human learners mentioning AI |  | main | ✓ |  |  |  | -3.42 | 1.02 | 0.005 | Table W3, col (b) No. of Comments, row AI-assisted |
| T1 | T2 | C | Number of reactions | excluding Human learners mentioning AI |  | main | ✓ |  |  |  | .17 | 0.06 | 0.005 | Table W3, col (d) No. of Reactions, row AI-assisted |
| T2 | C2 |  | Shannon entropy | full sample |  | reference | ✓ |  | 4.25 |  |  |  |  | Table 5, panel Informativeness, col Mean (AI-only), row Shannon entropy |
| T2 | T3 | C2 | Shannon entropy | full sample |  | main | ✓ |  | 4.41 |  |  |  | <0.001 | Table 5, panel Informativeness, col Mean (AI-only), row Shannon entropy |
| T2 | C2 |  | Flesch Reading Ease score | full sample |  | reference | ✓ |  | 43.34 |  |  |  |  | Table 5, panel Complexity, col Mean (AI-only), row Readability score |
| T2 | T3 | C2 | Flesch Reading Ease score | full sample |  | main | ✓ |  | 24.59 |  |  |  | <0.001 | Table 5, panel Complexity, col Mean (AI-only), row Readability score |
| T2 | T4 | C2 | Shannon entropy | full sample |  | main | ✓ |  | 4.39 |  |  |  | <0.001 | Table 5, panel Informativeness, col Mean (AI-assisted), row Shannon entropy |
| T2 | T4 | C2 | Flesch Reading Ease score | full sample |  | main | ✓ |  | 24.92 |  |  |  | <0.001 | Table 5, panel Complexity, col Mean (AI-assisted), row Readability score |
| T2 | T4 |  | Shannon entropy | full sample |  | reference | ✓ |  | 4.39 |  |  |  |  | Table 5, panel Informativeness, col Mean (AI-only), row Shannon entropy |
| T2 | T3 | T4 | Shannon entropy | full sample |  | main | ✓ |  | 4.41 |  |  |  | 0.65 | Table 5, panel Informativeness, col Mean (AI-only), row Shannon entropy |
| T2 | T4 |  | Flesch Reading Ease score | full sample |  | reference | ✓ |  | 24.92 |  |  |  |  | Table 5, panel Complexity, col Mean (AI-only), row Readability score |
| T2 | T3 | T4 | Flesch Reading Ease score | full sample |  | main | ✓ |  | 24.59 |  |  |  | 0.86 | Table 5, panel Complexity, col Mean (AI-only), row Readability score |
| T3 | C3 |  | Perceived engagement | full sample |  | reference | ✓ |  | 5.783 |  |  |  |  | Table 6, col Perceived Est., row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Perceived engagement | full sample |  | main | ✓ |  |  |  | .319 | 0.123 | 0.01 | Table 6, col Perceived Est., row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Perceived engagement | full sample |  | robustness |  |  |  |  | .271 | 0.105 | 0.012 | Table W8, col Perceived Est., row AI post (vs. Human) |
| T3 | C3 |  | Likelihood of commenting | full sample |  | reference | ✓ |  | -0.504 |  |  |  |  | Table 6, col Active Est., row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Likelihood of commenting | full sample |  | main | ✓ |  |  |  | -.153 | 0.104 | 0.142 | Table 6, col Active Est., row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Likelihood of commenting | full sample |  | supporting |  |  |  |  | -.061 |  | 0.142 | Table 6, col Active ∆P, row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Likelihood of commenting | full sample |  | robustness |  |  |  |  | -.117 | 0.074 | 0.112 | Table W8, col Active Est., row AI post (vs. Human) |
| T3 | T5 | C3 | Likelihood of commenting | full sample |  | robustness |  |  |  |  | -.047 |  |  | Table W8, col Active ∆P, row AI post (vs. Human) |
| T3 | C3 |  | Likelihood of reacting | full sample |  | reference | ✓ |  | 0.126 |  |  |  |  | Table 6, col Passive Est., row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Likelihood of reacting | full sample |  | main | ✓ |  |  |  | .152 | 0.089 | 0.089 | Table 6, col Passive Est., row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Likelihood of reacting | full sample |  | supporting |  |  |  |  | .061 |  | 0.089 | Table 6, col Passive ∆P, row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Likelihood of reacting | full sample |  | robustness |  |  |  |  | .150 | 0.063 | 0.018 | Table W8, col Passive Est., row AI post (vs. Human) |
| T3 | T5 | C3 | Likelihood of reacting | full sample |  | robustness |  |  |  |  | .060 |  |  | Table W8, col Passive ∆P, row AI post (vs. Human) |
| T3 | C3 |  | Perceived informativeness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, panel Path Estimates, col Perceived Est., row a1 (Source→Info) |
| T3 | T5 | C3 | Perceived informativeness | full sample |  | main | ✓ |  |  |  | .591 | 0.092 | <.001 | Table 7, panel Path Estimates, col Perceived Est., row a1 (Source→Info) |
| T3 | C3 |  | Perceived complexity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, panel Path Estimates, col Perceived Est., row a2 (Source→Complexity) |
| T3 | T5 | C3 | Perceived complexity | full sample |  | main | ✓ |  |  |  | .526 | 0.129 | <.001 | Table 7, panel Path Estimates, col Perceived Est., row a2 (Source→Complexity) |
| T3 | C3 |  | Perceived engagement | Disclosed vs Not Disclosed |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Perceived Est., row AI×Disclosure |
| T3 | T5 | C3 | Perceived engagement | Disclosed vs Not Disclosed |  | main | ✓ |  |  |  | -.097 | 0.128 | 0.448 | Table 6, col Perceived Est., row AI×Disclosure |
| T3 | C3 |  | Likelihood of commenting | Disclosed vs Not Disclosed |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Active Est., row AI×Disclosure |
| T3 | T5 | C3 | Likelihood of commenting | Disclosed vs Not Disclosed |  | main | ✓ |  |  |  | .072 | 0.147 | 0.628 | Table 6, col Active Est., row AI×Disclosure |
| T3 | T5 | C3 | Likelihood of commenting | Disclosed vs Not Disclosed |  | supporting |  |  |  |  | .029 |  | 0.628 | Table 6, col Active ∆P, row AI×Disclosure |
| T3 | C3 |  | Likelihood of reacting | Disclosed vs Not Disclosed |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Passive Est., row AI×Disclosure |
| T3 | T5 | C3 | Likelihood of reacting | Disclosed vs Not Disclosed |  | main | ✓ |  |  |  | -.004 | 0.126 | 0.974 | Table 6, col Passive Est., row AI×Disclosure |
| T3 | T5 | C3 | Likelihood of reacting | Disclosed vs Not Disclosed |  | supporting |  |  |  |  | -.002 |  | 0.974 | Table 6, col Passive ∆P, row AI×Disclosure |
| T4 | C4 |  | Shannon entropy | full sample |  | reference | ✓ |  | 4.16 |  |  |  |  | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Shannon entropy |
| T4 | T6 | C4 | Shannon entropy | full sample |  | main | ✓ |  | 4.4 |  |  |  | <.001 | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Shannon entropy |
| T4 | C4 |  | Flesch Reading Ease score | full sample |  | reference | ✓ |  | 50.02 |  |  |  |  | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Readability score |
| T4 | T6 | C4 | Flesch Reading Ease score | full sample |  | main | ✓ |  | 17.55 |  |  |  | <.001 | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Readability score |
| T4 | T7 | C4 | Shannon entropy | full sample |  | main | ✓ |  | 4.41 |  |  |  | <.001 | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (2) AI-assisted, row Shannon entropy |
| T4 | T7 | C4 | Flesch Reading Ease score | full sample |  | main | ✓ |  | 20.18 |  |  |  | <.001 | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (2) AI-assisted, row Readability score |
| T4 | T7 |  | Shannon entropy | full sample |  | reference | ✓ |  | 4.41 |  |  |  |  | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Shannon entropy |
| T4 | T6 | T7 | Shannon entropy | full sample |  | main | ✓ |  | 4.4 |  |  |  | 0.786 | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Shannon entropy |
| T4 | T7 |  | Flesch Reading Ease score | full sample |  | reference | ✓ |  | 20.18 |  |  |  |  | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Readability score |
| T4 | T6 | T7 | Flesch Reading Ease score | full sample |  | main | ✓ |  | 17.55 |  |  |  | 0.155 | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Readability score |
| T4 | C5 |  | Shannon entropy | full sample |  | reference | ✓ |  | 4.27 |  |  |  |  | Table 8, panel Panel B: Choice Conditions, col (1) Choice-AI / (2) Choice-Human / p-value (1) vs. (2), row Shannon entropy |
| T4 | T9 | C5 | Shannon entropy | full sample |  | main | ✓ |  | 4.33 |  |  |  | 0.45 | Table 8, panel Panel B: Choice Conditions, col (1) Choice-AI / (2) Choice-Human / p-value (1) vs. (2), row Shannon entropy |
| T4 | C5 |  | Flesch Reading Ease score | full sample |  | reference | ✓ |  | 46.47 |  |  |  |  | Table 8, panel Panel B: Choice Conditions, col (1) Choice-AI / (2) Choice-Human / p-value (1) vs. (2), row Readability score |
| T4 | T9 | C5 | Flesch Reading Ease score | full sample |  | main | ✓ |  | 23.71 |  |  |  | <.001 | Table 8, panel Panel B: Choice Conditions, col (1) Choice-AI / (2) Choice-Human / p-value (1) vs. (2), row Readability score |
| T5 | C6 |  | Perceived engagement | full sample |  | reference | ✓ |  | 4.82 |  |  |  |  | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row AI-only (vs. Human) |
| T5 | T10 | C6 | Perceived engagement | full sample |  | main | ✓ |  |  |  | 1.428 | 0.127 | <.001 | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row AI-only (vs. Human) |
| T5 | C6 |  | Likelihood of reacting | full sample |  | reference | ✓ |  | 0.286 |  |  |  |  | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive ∆P, row AI-only (vs. Human) |
| T5 | T10 | C6 | Likelihood of reacting | full sample |  | main | ✓ |  |  |  | 0.213 |  |  | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive ∆P, row AI-only (vs. Human) |
| T5 | T10 | C6 | Likelihood of reacting | full sample |  | supporting |  |  |  |  | 0.562 | 0.078 | <.001 | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive Est., row AI-only (vs. Human) |
| T5 | T11 | C6 | Perceived engagement | full sample |  | main | ✓ |  |  |  | 1.074 | 0.128 | <.001 | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row AI-assisted (vs. Human) |
| T5 | T11 | C6 | Likelihood of reacting | full sample |  | main | ✓ |  |  |  | 0.175 |  |  | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive ∆P, row AI-assisted (vs. Human) |
| T5 | T11 | C6 | Likelihood of reacting | full sample |  | supporting |  |  |  |  | 0.468 | 0.078 | <.001 | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive Est., row AI-assisted (vs. Human) |
| T5 | T12 | C6 | Perceived engagement | full sample |  | main | ✓ |  |  |  | 0.867 | 0.13 | <.001 | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row Choice (vs. Human) |
| T5 | T12 | C6 | Likelihood of reacting | full sample |  | main | ✓ |  |  |  | 0.143 |  |  | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive ∆P, row Choice (vs. Human) |
| T5 | T12 | C6 | Likelihood of reacting | full sample |  | supporting |  |  |  |  | 0.386 | 0.078 | <.001 | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive Est., row Choice (vs. Human) |
| T5 | C7 |  | Perceived engagement | full sample |  | reference | ✓ |  | 4.978 |  |  |  |  | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Perceived Est., row Choice-AI (vs. Choice-Human) |
| T5 | T13 | C7 | Perceived engagement | full sample |  | main | ✓ |  |  |  | 1.176 | 0.213 | <.001 | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Perceived Est., row Choice-AI (vs. Choice-Human) |
| T5 | C7 |  | Likelihood of reacting | full sample |  | reference | ✓ |  | 0.36 |  |  |  |  | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Passive ∆P, row Choice-AI (vs. Choice-Human) |
| T5 | T13 | C7 | Likelihood of reacting | full sample |  | main | ✓ |  |  |  | 0.156 |  |  | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Passive ∆P, row Choice-AI (vs. Choice-Human) |
| T5 | T13 | C7 | Likelihood of reacting | full sample |  | supporting |  |  |  |  | 0.398 | 0.1 | <.001 | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Passive Est., row Choice-AI (vs. Choice-Human) |
| T5 | C6 |  | Perceived informativeness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, panel Path Estimates, col Perceived Est., row a11: AI-only→Inform. |
| T5 | T10 | C6 | Perceived informativeness | full sample |  | main | ✓ |  |  |  | 1.815 | 0.106 | <.001 | Table 10, panel Path Estimates, col Perceived Est., row a11: AI-only→Inform. |
| T5 | T10 | C6 | Perceived informativeness | full sample |  | supporting |  |  |  |  | 1.813 | 0.131 | <.001 | Table 10, panel Path Estimates, col Passive Est., row a11: AI-only→Inform. |
| T5 | C6 |  | Perceived complexity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, panel Path Estimates, col Perceived Est., row a21: AI-only→Complexity |
| T5 | T10 | C6 | Perceived complexity | full sample |  | main | ✓ |  |  |  | 0.104 | 0.127 | 0.208 | Table 10, panel Path Estimates, col Perceived Est., row a21: AI-only→Complexity |
| T5 | T10 | C6 | Perceived complexity | full sample |  | supporting |  |  |  |  | 0.101 | 0.127 | 0.213 | Table 10, panel Path Estimates, col Passive Est., row a21: AI-only→Complexity |
| T5 | T11 | C6 | Perceived informativeness | full sample |  | main | ✓ |  |  |  | 1.328 | 0.107 | <.001 | Table 10, panel Path Estimates, col Perceived Est., row a12: AI-assisted→Inform. |
| T5 | T11 | C6 | Perceived informativeness | full sample |  | supporting |  |  |  |  | 1.323 | 0.131 | <.001 | Table 10, panel Path Estimates, col Passive Est., row a12: AI-assisted→Inform. |
| T5 | T11 | C6 | Perceived complexity | full sample |  | main | ✓ |  |  |  | 0.408 | 0.124 | <.001 | Table 10, panel Path Estimates, col Perceived Est., row a22: AI-assisted→Complexity |
| T5 | T11 | C6 | Perceived complexity | full sample |  | supporting |  |  |  |  | 0.404 | 0.129 | 0.001 | Table 10, panel Path Estimates, col Passive Est., row a22: AI-assisted→Complexity |
| T5 | T13 | C6 | Perceived informativeness | full sample |  | main | ✓ |  |  |  | 1.699 | 0.124 | <.001 | Table 10, panel Path Estimates, col Perceived Est., row a13: Ch-AI→Inform. |
| T5 | T13 | C6 | Perceived informativeness | full sample |  | supporting |  |  |  |  | 1.712 | 0.155 | <.001 | Table 10, panel Path Estimates, col Passive Est., row a13: Ch-AI→Inform. |
| T5 | T13 | C6 | Perceived complexity | full sample |  | main | ✓ |  |  |  | 0.023 | 0.15 | 0.439 | Table 10, panel Path Estimates, col Perceived Est., row a23: Ch-AI→Complexity |
| T5 | T13 | C6 | Perceived complexity | full sample |  | supporting |  |  |  |  | 0.014 | 0.151 | 0.461 | Table 10, panel Path Estimates, col Passive Est., row a23: Ch-AI→Complexity |
| T5 | C7 | C6 | Perceived informativeness | full sample |  | main | ✓ |  |  |  | 0.231 | 0.144 | 0.055 | Table 10, panel Path Estimates, col Perceived Est., row a14: Ch-Hum→Inform. |
| T5 | C7 | C6 | Perceived informativeness | full sample |  | supporting |  |  |  |  | 0.204 | 0.181 | 0.126 | Table 10, panel Path Estimates, col Passive Est., row a14: Ch-Hum→Inform. |
| T5 | C7 | C6 | Perceived complexity | full sample |  | main | ✓ |  |  |  | 0.017 | 0.173 | 0.461 | Table 10, panel Path Estimates, col Perceived Est., row a24: Ch-Hum→Complexity |
| T5 | C7 | C6 | Perceived complexity | full sample |  | supporting |  |  |  |  | 0.016 | 0.175 | 0.463 | Table 10, panel Path Estimates, col Passive Est., row a24: Ch-Hum→Complexity |
| T5 | T10 | C6 | Perceived diagnosticity | full sample |  | robustness |  |  |  |  | 1.700 | 0.112 | <.001 | Table W9, panel Path Estimates, col Perceived Est., row a11: AI-only→Diagnost. |
| T5 | T10 | C6 | Perceived diagnosticity | full sample |  | robustness |  |  |  |  | 1.699 | 0.135 | <.001 | Table W9, panel Path Estimates, col Passive Est., row a11: AI-only→Diagnost. |
| T5 | T11 | C6 | Perceived diagnosticity | full sample |  | robustness |  |  |  |  | 1.207 | 0.112 | <.001 | Table W9, panel Path Estimates, col Perceived Est., row a12: AI-assisted→Diagnost. |
| T5 | T11 | C6 | Perceived diagnosticity | full sample |  | robustness |  |  |  |  | 1.202 | 0.136 | <.001 | Table W9, panel Path Estimates, col Passive Est., row a12: AI-assisted→Diagnost. |
| T5 | T13 | C6 | Perceived diagnosticity | full sample |  | robustness |  |  |  |  | 1.665 | 0.13 | <.001 | Table W9, panel Path Estimates, col Perceived Est., row a13: Ch-AI→Diagnost. |
| T5 | T13 | C6 | Perceived diagnosticity | full sample |  | robustness |  |  |  |  | 1.684 | 0.16 | <.001 | Table W9, panel Path Estimates, col Passive Est., row a13: Ch-AI→Diagnost. |
| T5 | C7 | C6 | Perceived diagnosticity | full sample |  | robustness |  |  |  |  | 0.147 | 0.151 | 0.164 | Table W9, panel Path Estimates, col Perceived Est., row a14: Ch-Hum→Diagnost. |
| T5 | C7 | C6 | Perceived diagnosticity | full sample |  | robustness |  |  |  |  | 0.110 | 0.187 | 0.276 | Table W9, panel Path Estimates, col Passive Est., row a14: Ch-Hum→Diagnost. |
| T5 | C6 |  | Perceived AI involvement | full sample |  | reference | ✓ |  | 3.92 |  |  |  |  | text |
| T5 | T10 | C6 | Perceived AI involvement | full sample |  | main | ✓ |  | 7.38 |  |  |  | <.001 | text |
| T5 | T11 | C6 | Perceived AI involvement | full sample |  | main | ✓ |  | 7.17 |  |  |  | <.001 | text |
| T5 | C7 | C6 | Perceived AI involvement | full sample |  | main | ✓ |  | 4.02 |  |  |  | 0.69 | text |
| T5 | T13 | C6 | Perceived AI involvement | full sample |  | main | ✓ |  | 6.71 |  |  |  | <.0001 | text |
| T5 | T13 |  | Perceived AI involvement | full sample |  | reference | ✓ |  | 6.71 |  |  |  |  | text |
| T5 | T10 | T13 | Perceived AI involvement | full sample |  | main | ✓ |  | 7.38 |  |  |  | 0.001 | text |
| T5 | C6 |  | Perceived engagement | high AI detection vs low AI detection |  | reference | ✓ |  |  |  |  |  |  | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Lim-AI×Moderator |
| T5 | T10 | C6 | Perceived engagement | high AI detection vs low AI detection |  | main | ✓ |  |  |  | -0.208 | 0.037 | <.001 | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Lim-AI×Moderator |
| T5 | T10 | C6 | Likelihood of reacting | high AI detection vs low AI detection |  | robustness |  |  |  |  | -0.123 | 0.036 | <.001 | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) b, row Lim-AI×Moderator |
| T5 | T10 | C6 | Likelihood of reacting | high AI detection vs low AI detection |  | robustness |  |  |  |  | -0.049 |  |  | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) ∆P, row Lim-AI×Moderator |
| T5 | T11 | C6 | Perceived engagement | high AI detection vs low AI detection |  | main | ✓ |  |  |  | -0.236 | 0.035 | <.001 | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Iter-AI×Moderator |
| T5 | T11 | C6 | Likelihood of reacting | high AI detection vs low AI detection |  | robustness |  |  |  |  | -0.169 | 0.035 | <.001 | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) b, row Iter-AI×Moderator |
| T5 | T11 | C6 | Likelihood of reacting | high AI detection vs low AI detection |  | robustness |  |  |  |  | -0.067 |  |  | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) ∆P, row Iter-AI×Moderator |
| T5 | T12 | C6 | Perceived engagement | high AI detection vs low AI detection |  | main | ✓ |  |  |  | -0.082 | 0.031 | 0.008 | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Choice×Moderator |
| T5 | T12 | C6 | Likelihood of reacting | high AI detection vs low AI detection |  | robustness |  |  |  |  | -0.015 | 0.03 | 0.604 | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) b, row Choice×Moderator |
| T5 | T12 | C6 | Likelihood of reacting | high AI detection vs low AI detection |  | robustness |  |  |  |  | -0.006 |  |  | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) ∆P, row Choice×Moderator |
| T5 | C7 |  | Perceived engagement | high AI detection vs low AI detection |  | reference | ✓ |  |  |  |  |  |  | Table W11, panel Panel B: Choice-AI vs. Choice-Human, col Perceived Eng. b, row Choice-AI×Moderator |
| T5 | T13 | C7 | Perceived engagement | high AI detection vs low AI detection |  | main | ✓ |  |  |  | -0.178 | 0.056 | 0.002 | Table W11, panel Panel B: Choice-AI vs. Choice-Human, col Perceived Eng. b, row Choice-AI×Moderator |
| T5 | T13 | C7 | Likelihood of reacting | high AI detection vs low AI detection |  | robustness |  |  |  |  | -0.006 | 0.035 | 0.872 | Table W11, panel Panel B: Choice-AI vs. Choice-Human, col Passive Eng. (React) b, row Choice-AI×Moderator |
| T5 | T13 | C7 | Likelihood of reacting | high AI detection vs low AI detection |  | robustness |  |  |  |  | -0.002 |  |  | Table W11, panel Panel B: Choice-AI vs. Choice-Human, col Passive Eng. (React) ∆P, row Choice-AI×Moderator |

### Checks: 29 failing, 278 warnings

- **fail** `tasks[3].arms[4].control_type` quote_not_found: quote not found in the PDF text (p. 28): "Within the Choice condition, posts were further classified as Choice-AI or Choice-Human based on the creator’s decision."
- **fail** `tasks[3].arms[4].arm_description` quote_not_found: quote not found in the PDF text (p. 28): "Within the Choice condition, posts were further classified as Choice-AI or Choice-Human based on the creator’s decision."
- **fail** `tasks[3].arms[5].ai_measure` quote_not_found: quote not found in the PDF text (p. 28): "chose AI"
- **fail** `tasks[4].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 28): "Human"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.742 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 0.223 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 10.82 does not appear in its quote
- **fail** `tasks[0].results[12].effect:p_value` number_not_in_quote: p_value = 0.005 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 0.32 does not appear in its quote
- **fail** `tasks[0].results[17].effect:p_value` number_not_in_quote: p_value = 0.005 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 0.74 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 0.22 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = 10.77 does not appear in its quote
- **fail** `tasks[0].results[34].effect:p_value` number_not_in_quote: p_value = 0.005 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 0.31 does not appear in its quote
- **fail** `tasks[0].results[37].effect:p_value` number_not_in_quote: p_value = 0.005 does not appear in its quote
- **fail** `tasks[0].results[38].effect:p_value` number_not_in_quote: p_value = 0.005 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 5.783 does not appear in its quote
- **fail** `tasks[2].results[3].stats:mean` number_not_in_quote: mean = -0.504 does not appear in its quote
- **fail** `tasks[2].results[8].stats:mean` number_not_in_quote: mean = 0.126 does not appear in its quote
- **fail** `tasks[2].results[14].effect:effect_value` number_not_in_quote: effect_value = 0.591 does not appear in its quote
- **fail** `tasks[2].results[16].effect:effect_value` number_not_in_quote: effect_value = 0.526 does not appear in its quote
- **fail** `tasks[4].results[11].stats:mean` number_not_in_quote: mean = 4.978 does not appear in its quote
- **fail** `tasks[4].results[47].stats:mean` number_not_in_quote: mean = 6.71 does not appear in its quote
- **fail** `tasks[4].results[48].stats:mean` number_not_in_quote: mean = 7.38 does not appear in its quote
- **fail** `estimates[E21_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 1, column 1): E21_main, E25_main
- **fail** `estimates[E22_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 3, column 1): E22_main, E26_main
- **fail** `estimates[E35_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 1, column 1): E35_main, E39_main
- **fail** `estimates[E36_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 3, column 1): E36_main, E40_main
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.037 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:p_value` number_on_page_not_in_quote: p_value = 0.09 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.028 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:p_value` number_on_page_not_in_quote: p_value = 0.52 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.036 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:p_value` number_on_page_not_in_quote: p_value = 0.13 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:p_value` number_on_page_not_in_quote: p_value = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 1.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.06 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:p_value` number_on_page_not_in_quote: p_value = 0.45 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:p_value` number_on_page_not_in_quote: p_value = 0.42 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 1.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.06 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 1434 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:p_value` number_on_page_not_in_quote: p_value = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 1434 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:p_value` number_on_page_not_in_quote: p_value = 0.69 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 1434 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:p_value` number_on_page_not_in_quote: p_value = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 1434 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 5 of 5 aligned (5 in r2); arms 20 of 20; outcomes 21 of 21
- estimands: 78 in both runs, 0 only here, 0 only in r2
- estimates: 113 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 20/20, arms 150/160
- design cells over 0 runs and the primary: 182 agree, 10 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.unit_of_analysis`: 'individual' by 2 of 3 readings; also other (1)
- `study.incentivized`: 'no' by 2 of 3 readings; also yes (1)
- `tasks[0].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also human_review (1)
- `tasks[0].arms[2].ai_role`: 'human_review' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[1].ai_role`: 'human_review' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[2].ai_role`: 'human_review' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[3].arms[1].ai_role`: 'human_review' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[3].arms[2].ai_role`: 'human_review' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[3].arms[3].ai_role`: 'human_review' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[3].arms[5].ai_role`: 'human_review' by 2 of 3 readings; also open_ended_assistance (1)
