# Split extraction, a trial — Cross-lingual effects of AI-generated content on human work (529b03f6941d)

Four passes run 2026-11-20 04:11 with gemini-3.1-pro-preview, prompt version 2b9af957a9+c10c2460c9; 69,192 input and 85,280 output tokens, about $1.16. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Study 1: Content evaluation study | Evaluates the quality of AI-generated responses to business issues across three languages. | ChatGPT-4 | p. 2 ✓ “Study 1 (the content evaluation study) evaluates the quality of AI-generated responses to common business issues in English, Arabic, and Chinese.” |
| T2 | Study 2: Email evaluation study | Participants write emails to address business issues with or without the assistance of AI-generated responses. | 480 human participants | p. 2 ✓ “Study 2 (the email evaluation study) is an experiment involving three groups of human participants (English-speaking, Arabic-speaking, and Chinese-speaking) writing emails to address business issues.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | English AI-generated responses | AI-generated responses to prompts in English. | ChatGPT-4 | 200 | p. 2 ✓ “ChatGPT-4 was used to generate 600 responses to 200 typical business issues (three responses per language)” | p. 2 ✓ “ChatGPT-4 was then used to generate responses to each prompt in all three languages, resulting in 600 AI-generated responses” |
| T1 | T1 |  |  | Arabic AI-generated responses | AI-generated responses to prompts in Arabic. | ChatGPT-4 | 200 | p. 2 ✓ “ChatGPT-4 was used to generate 600 responses to 200 typical business issues (three responses per language)” | p. 2 ✓ “These prompts were carefully designed to cover a wide range of real-world scenarios and were translated into English, Arabic, and Chinese.” |
| T2 | T1 |  |  | Chinese AI-generated responses | AI-generated responses to prompts in Chinese. | ChatGPT-4 | 200 | p. 2 ✓ “ChatGPT-4 was used to generate 600 responses to 200 typical business issues (three responses per language)” | p. 2 ✓ “Each evaluator assessed the 200 responses in their native language, providing ratings for the four dimensions.” |
| C2 | T2 | yes | no_ai_concurrent | Control group | Participants were instructed to complete the task without using AI-generated content. | human participants | 240 | p. 2 ✓ “while 240 other participants were not shown any AI-generated response for the task.” | p. 2 ✓ “a control group, wherein they were instructed to write the email like they would in a typical work setting and without using any AI-generated content for assistance.” |
| T3 | T2 |  |  | AI treatment group | Participants were provided with AI-generated content to assist in writing an email. | human participants | 240 | p. 2 ✓ “240 participants were shown an AI-generated response in one of three languages to help them write the business email” | p. 2 ✓ “a treatment group, wherein they were provided with AI-generated content to assist their writing of an email to address a hypothetical business issue” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_comp_AI | AI Content Completeness | standard deviations | up | performance | rating | productivity_quality | output | Evaluators assessed AI responses and provided ratings | p. 2 ✓ “The evaluators underwent a rigorous two-week training program to consistently understand the evaluation criteria, which included four dimensions: Completeness, Relevance, Actionability, and Creativity.” |
| O_rel_AI | AI Content Relevance | standard deviations | up | performance | rating | productivity_quality | output | Evaluators assessed AI responses and provided ratings | p. 2 ✓ “The evaluators underwent a rigorous two-week training program to consistently understand the evaluation criteria, which included four dimensions: Completeness, Relevance, Actionability, and Creativity.” |
| O_act_AI | AI Content Actionability | standard deviations | up | performance | rating | productivity_quality | output | Evaluators assessed AI responses and provided ratings | p. 2 ✓ “The evaluators underwent a rigorous two-week training program to consistently understand the evaluation criteria, which included four dimensions: Completeness, Relevance, Actionability, and Creativity.” |
| O_cre_AI | AI Content Creativity | standard deviations | up | performance | rating | productivity_quality | output | Evaluators assessed AI responses and provided ratings | p. 2 ✓ “The evaluators underwent a rigorous two-week training program to consistently understand the evaluation criteria, which included four dimensions: Completeness, Relevance, Actionability, and Creativity.” |
| O_comp | Completeness | rating | up | performance | rating | productivity_quality | output | rated by six trained evaluators | p. 3 ✓ “Simply put, a complete email offers a large amount of information and the underlying rationales for its recommendations” |
| O_rel | Relevance | rating | up | performance | rating | productivity_quality | output | rated by six trained evaluators | p. 3 ✓ “a relevant email is highly topical and relates to the most critical aspects of a business issue” |
| O_act | Actionability | rating | up | performance | rating | productivity_quality | output | rated by six trained evaluators | p. 3 ✓ “an actionable email offers clear solutions toward resolving a business issue and gives examples as action steps” |
| O_cre | Creativity | rating | up | performance | rating | productivity_quality | output | rated by six trained evaluators | p. 3 ✓ “and a creative email contains multiple suggestions that lie outside the creative repertoire of the average manager.” |
| O_len | Email length | normalized characters | neutral | performance | other | productivity_time | output | measured by the number of normalized characters | p. 6 ✓ “This research also examines the email length (measured by the number of normalized characters) and the time to write the emails.” |
| O_time | Time taken | seconds | down | performance | duration | productivity_time | worker | time taken to write emails | p. 6 ✓ “This research also examines the email length (measured by the number of normalized characters) and the time to write the emails.” |
| O_conf | Confidence about output quality | standard deviations | up | subjective |  | secondary_outcome | worker | self-reported by participants | p. 6 ✓ “SI Fig. S6 and Table S11 document results on participants’ self-reported confidence about their output quality and perceived difficulty of the email-writing task.” |
| O_diff | Perceived difficulty of the task | standard deviations | down | subjective |  | secondary_outcome | worker | self-reported by participants | p. 6 ✓ “SI Fig. S6 and Table S11 document results on participants’ self-reported confidence about their output quality and perceived difficulty of the email-writing task.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_comp_AI | full sample |  | ai_variant |  |  | In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Completeness, for full sample. | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |
| E2 | T1 | T1 vs C | O_rel_AI | full sample |  | ai_variant |  |  | In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Relevance, for full sample. | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |
| E3 | T1 | T1 vs C | O_act_AI | full sample |  | ai_variant |  |  | In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Actionability, for full sample. | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |
| E4 | T1 | T1 vs C | O_cre_AI | full sample |  | ai_variant |  |  | In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Creativity, for full sample. | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |
| E5 | T1 | T2 vs C | O_comp_AI | full sample |  | ai_variant |  |  | In Study 1: Content evaluation study, Chinese AI-generated responses versus English AI-generated responses on AI Content Completeness, for full sample. | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |
| E6 | T1 | T2 vs C | O_rel_AI | full sample |  | ai_variant |  |  | In Study 1: Content evaluation study, Chinese AI-generated responses versus English AI-generated responses on AI Content Relevance, for full sample. | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |
| E7 | T1 | T2 vs C | O_act_AI | full sample |  | ai_variant |  |  | In Study 1: Content evaluation study, Chinese AI-generated responses versus English AI-generated responses on AI Content Actionability, for full sample. | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |
| E8 | T1 | T2 vs C | O_cre_AI | full sample |  | ai_variant |  |  | In Study 1: Content evaluation study, Chinese AI-generated responses versus English AI-generated responses on AI Content Creativity, for full sample. | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |
| E9 | T1 | T1 vs C | O_comp_AI | R&D vs marketing |  | interaction |  |  | In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Completeness, for R&D vs marketing. | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” |
| E10 | T1 | T1 vs C | O_act_AI | R&D vs marketing |  | interaction |  |  | In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Actionability, for R&D vs marketing. | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” |
| E11 | T1 | T1 vs C | O_cre_AI | R&D vs marketing |  | interaction |  |  | In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Creativity, for R&D vs marketing. | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” |
| E12 | T2 | T3 vs C2 | O_comp | English |  | ai_vs_no_ai |  | Fig. 1 | In Study 2: Email evaluation study, AI treatment group versus Control group on Completeness, for English. | p. 3 ✓ “Figure 1 and SI Table S5 show that AI treatment led to similar levels of improvement in the Completeness and Relevance of the emails across languages.” |
| E13 | T2 | T3 vs C2 | O_rel | English |  | ai_vs_no_ai |  | Fig. 1 | In Study 2: Email evaluation study, AI treatment group versus Control group on Relevance, for English. | p. 3 ✓ “Figure 1 and SI Table S5 show that AI treatment led to similar levels of improvement in the Completeness and Relevance of the emails across languages.” |
| E14 | T2 | T3 vs C2 | O_act | English |  | ai_vs_no_ai |  | Fig. 1 | In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for English. | p. 3 ✓ “However, AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” |
| E15 | T2 | T3 vs C2 | O_cre | English |  | ai_vs_no_ai |  | Fig. 1 | In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for English. | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |
| E16 | T2 | T3 vs C2 | O_len | English |  | ai_vs_no_ai |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Email length, for English. | p. 6 ✓ “In English, AI treatment is associated with a 49% increase in email length (631 normalized characters; p = 0.000).” |
| E17 | T2 | T3 vs C2 | O_time | English |  | ai_vs_no_ai |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Time taken, for English. | p. 6 ✓ “SI Fig. S5 and Table S10 show that AI treatment is associated with a 17% increase in the time taken to write emails in English (233 s; p = 0.006).” |
| E18 | T2 | T3 vs C2 | O_conf | English |  | ai_vs_no_ai |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Confidence about output quality, for English. | p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic” |
| E19 | T2 | T3 vs C2 | O_diff | English |  | ai_vs_no_ai |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Perceived difficulty of the task, for English. | p. 6 ✓ “SI Fig. S7 and Table S12 show that AI assistance did not affect participants’ perceived difficulty of the task in English or Arabic” |
| E20 | T2 | T3 vs C2 | O_comp | Arabic |  | ai_vs_no_ai |  | Fig. 1 | In Study 2: Email evaluation study, AI treatment group versus Control group on Completeness, for Arabic. | p. 3 ✓ “Figure 1 and SI Table S5 show that AI treatment led to similar levels of improvement in the Completeness and Relevance of the emails across languages.” |
| E21 | T2 | T3 vs C2 | O_rel | Arabic |  | ai_vs_no_ai |  | Fig. 1 | In Study 2: Email evaluation study, AI treatment group versus Control group on Relevance, for Arabic. | p. 3 ✓ “Figure 1 and SI Table S5 show that AI treatment led to similar levels of improvement in the Completeness and Relevance of the emails across languages.” |
| E22 | T2 | T3 vs C2 | O_act | Arabic |  | ai_vs_no_ai |  | Fig. 1 | In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Arabic. | p. 3 ✓ “However, AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” |
| E23 | T2 | T3 vs C2 | O_cre | Arabic |  | ai_vs_no_ai |  | Fig. 1 | In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Arabic. | p. 4 ✓ “This figure shows the treatment effects of using AI-generated content by language group. From left to right, the three languages in each subplot are English, Arabic, and Chinese.” |
| E24 | T2 | T3 vs C2 | O_len | Arabic |  | ai_vs_no_ai |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Email length, for Arabic. | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |
| E25 | T2 | T3 vs C2 | O_time | Arabic |  | ai_vs_no_ai |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Time taken, for Arabic. | p. 6 ✓ “However, it did not lead to significant differences in the time taken to write emails in Arabic or Chinese.” |
| E26 | T2 | T3 vs C2 | O_conf | Arabic |  | ai_vs_no_ai |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Confidence about output quality, for Arabic. | p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic” |
| E27 | T2 | T3 vs C2 | O_diff | Arabic |  | ai_vs_no_ai |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Perceived difficulty of the task, for Arabic. | p. 6 ✓ “SI Fig. S7 and Table S12 show that AI assistance did not affect participants’ perceived difficulty of the task in English or Arabic” |
| E28 | T2 | T3 vs C2 | O_comp | Chinese |  | ai_vs_no_ai |  | Fig. 1 | In Study 2: Email evaluation study, AI treatment group versus Control group on Completeness, for Chinese. | p. 3 ✓ “Figure 1 and SI Table S5 show that AI treatment led to similar levels of improvement in the Completeness and Relevance of the emails across languages.” |
| E29 | T2 | T3 vs C2 | O_rel | Chinese |  | ai_vs_no_ai |  | Fig. 1 | In Study 2: Email evaluation study, AI treatment group versus Control group on Relevance, for Chinese. | p. 3 ✓ “Figure 1 and SI Table S5 show that AI treatment led to similar levels of improvement in the Completeness and Relevance of the emails across languages.” |
| E30 | T2 | T3 vs C2 | O_act | Chinese |  | ai_vs_no_ai |  | Fig. 1 | In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Chinese. | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |
| E31 | T2 | T3 vs C2 | O_cre | Chinese |  | ai_vs_no_ai |  | Fig. 1 | In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Chinese. | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |
| E32 | T2 | T3 vs C2 | O_len | Chinese |  | ai_vs_no_ai |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Email length, for Chinese. | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |
| E33 | T2 | T3 vs C2 | O_time | Chinese |  | ai_vs_no_ai |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Time taken, for Chinese. | p. 6 ✓ “However, it did not lead to significant differences in the time taken to write emails in Arabic or Chinese.” |
| E34 | T2 | T3 vs C2 | O_conf | Chinese |  | ai_vs_no_ai |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Confidence about output quality, for Chinese. | p. 6 ✓ “and 0.37 standard deviations more confidence in Chinese (p = 0.019).” |
| E35 | T2 | T3 vs C2 | O_diff | Chinese |  | ai_vs_no_ai |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Perceived difficulty of the task, for Chinese. | p. 6 ✓ “but is associated with 0.48 standard deviations less perceived difficulty in Chinese (p = 0.004).” |
| E36 | T2 | T3 vs C2 | O_act | Arabic vs English |  | interaction |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Arabic vs English. | p. 3 ✓ “However, AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” |
| E37 | T2 | T3 vs C2 | O_act | Chinese vs English |  | interaction |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Chinese vs English. | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |
| E38 | T2 | T3 vs C2 | O_cre | Chinese vs English |  | interaction |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Chinese vs English. | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |
| E39 | T2 | T3 vs C2 | O_len | Arabic vs English |  | interaction |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Email length, for Arabic vs English. | p. 6 ✓ “The increase in email length in English is significantly greater than in Arabic (p = 0.034).” |
| E40 | T2 | T3 vs C2 | O_time | Arabic vs English |  | interaction |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Time taken, for Arabic vs English. | p. 6 ✓ “The increase in time taken due to AI treatment in English is significantly greater than in Arabic or Chinese.” |
| E41 | T2 | T3 vs C2 | O_time | Chinese vs English |  | interaction |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Time taken, for Chinese vs English. | p. 6 ✓ “The increase in time taken due to AI treatment in English is significantly greater than in Arabic or Chinese.” |
| E42 | T2 | T3 vs C2 | O_act | Arabic, R&D vs marketing |  | interaction |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Arabic, R&D vs marketing. | p. 6 ✓ “compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053)” |
| E43 | T2 | T3 vs C2 | O_cre | Chinese, R&D vs marketing |  | interaction |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Chinese, R&D vs marketing. | p. 6 ✓ “less creative in Chinese ( p = 0.025)” |
| E44 | T2 | T3 vs C2 | O_len | Arabic, R&D vs marketing |  | interaction |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Email length, for Arabic, R&D vs marketing. | p. 6 ✓ “and shorter in both languages ( p = 0.037 and 0.020).” |
| E45 | T2 | T3 vs C2 | O_len | Chinese, R&D vs marketing |  | interaction |  |  | In Study 2: Email evaluation study, AI treatment group versus Control group on Email length, for Chinese, R&D vs marketing. | p. 6 ✓ “and shorter in both languages ( p = 0.037 and 0.020).” |
| E46 | T2 | T3 vs C2 | O_act | English, R&D tasks |  | ai_vs_no_ai |  | Fig. 2 | In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for English, R&D tasks. | p. 7 ✓ “Fig. 2. Email Actionability by Task Type (R&D vs. non-R&D). This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks.” |
| E47 | T2 | T3 vs C2 | O_act | Arabic, R&D tasks |  | ai_vs_no_ai |  | Fig. 2 | In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Arabic, R&D tasks. | p. 7 ✓ “Fig. 2. Email Actionability by Task Type (R&D vs. non-R&D). This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks.” |
| E48 | T2 | T3 vs C2 | O_act | Chinese, R&D tasks |  | ai_vs_no_ai |  | Fig. 2 | In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Chinese, R&D tasks. | p. 7 ✓ “Fig. 2. Email Actionability by Task Type (R&D vs. non-R&D). This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks.” |
| E49 | T2 | T3 vs C2 | O_act | English, non-R&D tasks |  | ai_vs_no_ai |  | Fig. 2 | In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for English, non-R&D tasks. | p. 7 ✓ “Fig. 2. Email Actionability by Task Type (R&D vs. non-R&D). This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks.” |
| E50 | T2 | T3 vs C2 | O_act | Arabic, non-R&D tasks |  | ai_vs_no_ai |  | Fig. 2 | In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Arabic, non-R&D tasks. | p. 7 ✓ “Fig. 2. Email Actionability by Task Type (R&D vs. non-R&D). This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks.” |
| E51 | T2 | T3 vs C2 | O_act | Chinese, non-R&D tasks |  | ai_vs_no_ai |  | Fig. 2 | In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Chinese, non-R&D tasks. | p. 7 ✓ “Fig. 2. Email Actionability by Task Type (R&D vs. non-R&D). This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks.” |
| E52 | T2 | T3 vs C2 | O_cre | English, R&D tasks |  | ai_vs_no_ai |  | Fig. 3 | In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for English, R&D tasks. | p. 8 ✓ “Fig. 3. Email Creativity by Task Type (R&D vs. non-R&D). This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks.” |
| E53 | T2 | T3 vs C2 | O_cre | Arabic, R&D tasks |  | ai_vs_no_ai |  | Fig. 3 | In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Arabic, R&D tasks. | p. 8 ✓ “Fig. 3. Email Creativity by Task Type (R&D vs. non-R&D). This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks.” |
| E54 | T2 | T3 vs C2 | O_cre | Chinese, R&D tasks |  | ai_vs_no_ai |  | Fig. 3 | In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Chinese, R&D tasks. | p. 8 ✓ “Fig. 3. Email Creativity by Task Type (R&D vs. non-R&D). This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks.” |
| E55 | T2 | T3 vs C2 | O_cre | English, non-R&D tasks |  | ai_vs_no_ai |  | Fig. 3 | In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for English, non-R&D tasks. | p. 8 ✓ “Fig. 3. Email Creativity by Task Type (R&D vs. non-R&D). This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks.” |
| E56 | T2 | T3 vs C2 | O_cre | Arabic, non-R&D tasks |  | ai_vs_no_ai |  | Fig. 3 | In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Arabic, non-R&D tasks. | p. 8 ✓ “Fig. 3. Email Creativity by Task Type (R&D vs. non-R&D). This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks.” |
| E57 | T2 | T3 vs C2 | O_cre | Chinese, non-R&D tasks |  | ai_vs_no_ai |  | Fig. 3 | In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Chinese, non-R&D tasks. | p. 8 ✓ “Fig. 3. Email Creativity by Task Type (R&D vs. non-R&D). This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks.” |

## b. The exhibits as printed

### Fig. 1 (p. 4) — Fig. 1. Email Quality by Language and AI Treatment. This figure shows the treatment effects of using AI-generated content by language group. From left to right, the three languages in each subplot are English, Arabic, and Chinese. The figure contains boxplots. In a boxplot, the solid black line in the middle represents the sample’s median. The box represents the interquartile range (IQR), the range between the 1st and 3rd quartiles. The hinges at the top and bottom ends are the minimum and maximum values, excluding outliers.

The figure illustrates the distribution and treatment effects of using AI-generated content on email quality across English, Arabic, and Chinese language groups using boxplots.

### Fig. 2 (p. 7) — Fig. 2. Email Actionability by Task Type (R&D vs. non-R&D). This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks. The subheading under Fig. 1 explains how to interpret boxplots.

The figure compares the actionability of emails across languages and tasks.

### Fig. 3 (p. 8) — Fig. 3. Email Creativity by Task Type (R&D vs. non-R&D). This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks. The subheading under Fig. 1 explains how to interpret boxplots.

The figure compares the creativity of emails across languages and tasks.

### Numbers stated in the text

- p. 2 ✓ “ChatGPT-4 was used to generate 600 responses to 200 typical business issues (three responses per language) in Study 1.” — Sample size of AI-generated responses evaluated in Study 1.
- p. 2 ✓ “In Study 2, 240 participants were shown an AI-generated response in one of three languages to help them write the business email, while 240 other participants were not shown any AI-generated response for the task.” — Participant sample sizes for the treatment and control groups in Study 2.
- p. 2 ✓ “ChatGPT-4 was then used to generate responses to each prompt in all three languages, resulting in 600 AI-generated responses (200 prompts × 3 languages).” — Total number of AI-generated responses across the languages.
- p. 2 ✓ “To evaluate the quality of these responses, a team of six native speakers (two for each language) with prior experience in the relevant business domains were recruited.” — Number of human evaluators recruited to assess AI-generated responses.
- p. 2 ✓ “Specifically, a preregistered experiment was implemented, which involved 480 human participants (160 per language) proficient in English, Arabic, or Chinese.” — Total human participant sample size in Study 2.
- p. 2 ✓ “For an effect size of 0.3 on a 5-point Likert scale with a standard deviation of 0.7, obtaining a type-I error rate of 0.05 with a power of 0.8 would require 68 participants in a treatment or control group.” — Power analysis specifying required sample size per experimental arm.
- p. 3 ✓ “The sample includes all responses that passed the attention check and in which participants took more than the 15-minute suggested time.” — Exclusion criterion specifying the minimum time taken by participants to be included in the sample.
- p. 3 ✓ “In SI Fig. S2 and Table S1, Arabic and Chinese show negative and statistically significant coefficients across all four dimensions (p < 0.001 for all eight coefficients).” — Significance of lower quality ratings for AI-generated responses in Arabic and Chinese.
- p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” — Effect sizes for quality deficits of AI-generated responses in Arabic relative to English.
- p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” — Effect sizes for quality deficits of AI-generated responses in Chinese relative to English.
- p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” — Significance of task type interaction effects on quality rating gaps.
- p. 3 ✓ “However, AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” — Treatment effect difference on email Actionability between Arabic and English.
- p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” — Treatment effect difference on email Actionability and Creativity between Chinese and English.
- p. 5 ✓ “Within the prompts with AI treatment, Arabic and Chinese prompts are 35% and 23% shorter than English prompts.” — Length differences in treatment prompts across languages.
- p. 6 ✓ “In English, AI treatment is associated with a 49% increase in email length (631 normalized characters; p = 0.000).” — Effect of AI treatment on email length in the English-speaking group.
- p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” — Effects of AI treatment on email length in the Arabic and Chinese groups.
- p. 6 ✓ “The increase in email length in English is significantly greater than in Arabic (p = 0.034).” — Significance of the difference in the email length treatment effect between English and Arabic.
- p. 6 ✓ “SI Fig. S5 and Table S10 show that AI treatment is associated with a 17% increase in the time taken to write emails in English (233 s; p = 0.006).” — Effect of AI treatment on the time participants took to write English emails.
- p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031) and 0.37 standard deviations more confidence in Chinese (p = 0.019).” — Effects of AI treatment on participant confidence across languages.
- p. 6 ✓ “SI Fig. S7 and Table S12 show that AI assistance did not affect participants’ perceived difficulty of the task in English or Arabic but is associated with 0.48 standard deviations less perceived difficulty in Chinese (p = 0.004).” — Effect of AI assistance on participants' perceived difficulty of tasks across languages.
- p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” — Interaction effects of R&D task type on email quality dimensions and length.
- p. 9 ✓ “Finally, the sample of human participants in Study 2 may lack representativeness, as they are younger (average age of 31) and likely more tech-savvy than the general population.” — Average age of the human participants in Study 2.

## c. The estimates mapped to the estimands

### E1 — In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Completeness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_text | main | text | Difference in AI response quality across languages |  |  |  |  |  |  |  |  | -1.44 | standardized_difference | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |

*Why E1_text is the main estimate:* Stated in the text as a main result of Study 1

### E2 — In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Relevance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_text | main | text | Difference in AI response quality across languages |  |  |  |  |  |  |  |  | -0.36 | standardized_difference | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |

*Why E2_text is the main estimate:* Stated in the text as a main result of Study 1

### E3 — In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Actionability, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_text | main | text | Difference in AI response quality across languages |  |  |  |  |  |  |  |  | -0.74 | standardized_difference | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |

*Why E3_text is the main estimate:* Stated in the text as a main result of Study 1

### E4 — In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_text | main | text | Difference in AI response quality across languages |  |  |  |  |  |  |  |  | -1.67 | standardized_difference | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |

*Why E4_text is the main estimate:* Stated in the text as a main result of Study 1

### E5 — In Study 1: Content evaluation study, Chinese AI-generated responses versus English AI-generated responses on AI Content Completeness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_text | main | text | Difference in AI response quality across languages |  |  |  |  |  |  |  |  | -1.2 | standardized_difference | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |

*Why E5_text is the main estimate:* Stated in the text as a main result of Study 1

### E6 — In Study 1: Content evaluation study, Chinese AI-generated responses versus English AI-generated responses on AI Content Relevance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_text | main | text | Difference in AI response quality across languages |  |  |  |  |  |  |  |  | -1.74 | standardized_difference | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |

*Why E6_text is the main estimate:* Stated in the text as a main result of Study 1

### E7 — In Study 1: Content evaluation study, Chinese AI-generated responses versus English AI-generated responses on AI Content Actionability, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_text | main | text | Difference in AI response quality across languages |  |  |  |  |  |  |  |  | -1.69 | standardized_difference | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |

*Why E7_text is the main estimate:* Stated in the text as a main result of Study 1

### E8 — In Study 1: Content evaluation study, Chinese AI-generated responses versus English AI-generated responses on AI Content Creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_text | main | text | Difference in AI response quality across languages |  |  |  |  |  |  |  |  | -1.36 | standardized_difference | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |

*Why E8_text is the main estimate:* Stated in the text as a main result of Study 1

### E9 — In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Completeness, for R&D vs marketing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_text | main | text | Interaction between language and R&D vs marketing task type |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.005 | p = 0.005 |  |  | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” |

*Why E9_text is the main estimate:* Stated in the text to report interaction effects

### E10 — In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Actionability, for R&D vs marketing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_text | main | text | Interaction between language and R&D vs marketing task type |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.0 | p = 0.000 |  |  | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” |

*Why E10_text is the main estimate:* Stated in the text to report interaction effects

### E11 — In Study 1: Content evaluation study, Arabic AI-generated responses versus English AI-generated responses on AI Content Creativity, for R&D vs marketing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_text | main | text | Interaction between language and R&D vs marketing task type |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.001 | p = 0.001 |  |  | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” |

*Why E11_text is the main estimate:* Stated in the text to report interaction effects

### E12 — In Study 2: Email evaluation study, AI treatment group versus Control group on Completeness, for English.

*No estimate mapped.*

### E13 — In Study 2: Email evaluation study, AI treatment group versus Control group on Relevance, for English.

*No estimate mapped.*

### E14 — In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for English.

*No estimate mapped.*

### E15 — In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for English.

*No estimate mapped.*

### E16 — In Study 2: Email evaluation study, AI treatment group versus Control group on Email length, for English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_pct | main | text | Effect of AI treatment on email length in English |  |  |  |  |  |  |  |  | 49.0 | percent_change | percent |  |  | 0.0 | p = 0.000 |  |  | p. 6 ✓ “In English, AI treatment is associated with a 49% increase in email length (631 normalized characters; p = 0.000).” | p. 6 ✓ “In English, AI treatment is associated with a 49% increase in email length (631 normalized characters; p = 0.000).” |
| E16_chars | supporting | text | Effect of AI treatment on email length in English |  |  |  |  |  |  |  |  | 631.0 | mean_difference | normalized characters |  |  | 0.0 | p = 0.000 |  |  | p. 6 ✓ “In English, AI treatment is associated with a 49% increase in email length (631 normalized characters; p = 0.000).” | p. 6 ✓ “In English, AI treatment is associated with a 49% increase in email length (631 normalized characters; p = 0.000).” |

*Why E16_pct is the main estimate:* Stated in the text to report productivity effects

### E17 — In Study 2: Email evaluation study, AI treatment group versus Control group on Time taken, for English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_pct | main | text | Effect of AI treatment on time taken in English |  |  |  |  |  |  |  |  | 17.0 | percent_change | percent |  |  | 0.006 | p = 0.006 |  |  | p. 6 ✓ “SI Fig. S5 and Table S10 show that AI treatment is associated with a 17% increase in the time taken to write emails in English (233 s; p = 0.006).” | p. 6 ✓ “SI Fig. S5 and Table S10 show that AI treatment is associated with a 17% increase in the time taken to write emails in English (233 s; p = 0.006).” |
| E17_sec | supporting | text | Effect of AI treatment on time taken in English |  |  |  |  |  |  |  |  | 233.0 | mean_difference | seconds |  |  | 0.006 | p = 0.006 |  |  | p. 6 ✓ “SI Fig. S5 and Table S10 show that AI treatment is associated with a 17% increase in the time taken to write emails in English (233 s; p = 0.006).” | p. 6 ✓ “SI Fig. S5 and Table S10 show that AI treatment is associated with a 17% increase in the time taken to write emails in English (233 s; p = 0.006).” |

*Why E17_pct is the main estimate:* Stated in the text to report productivity effects

### E18 — In Study 2: Email evaluation study, AI treatment group versus Control group on Confidence about output quality, for English.

*No estimate mapped.*

### E19 — In Study 2: Email evaluation study, AI treatment group versus Control group on Perceived difficulty of the task, for English.

*No estimate mapped.*

### E20 — In Study 2: Email evaluation study, AI treatment group versus Control group on Completeness, for Arabic.

*No estimate mapped.*

### E21 — In Study 2: Email evaluation study, AI treatment group versus Control group on Relevance, for Arabic.

*No estimate mapped.*

### E22 — In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Arabic.

*No estimate mapped.*

### E23 — In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Arabic.

*No estimate mapped.*

### E24 — In Study 2: Email evaluation study, AI treatment group versus Control group on Email length, for Arabic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_pct | main | text | Effect of AI treatment on email length in Arabic |  |  |  |  |  |  |  |  | 25.0 | percent_change | percent |  |  | 0.01 | p = 0.010 |  |  | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |
| E24_chars | supporting | text | Effect of AI treatment on email length in Arabic |  |  |  |  |  |  |  |  | 283.0 | mean_difference | normalized characters |  |  |  |  |  |  | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |

*Why E24_pct is the main estimate:* Stated in the text to report productivity effects

### E25 — In Study 2: Email evaluation study, AI treatment group versus Control group on Time taken, for Arabic.

*No estimate mapped.*

### E26 — In Study 2: Email evaluation study, AI treatment group versus Control group on Confidence about output quality, for Arabic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_text | main | text | Effect of AI treatment on confidence in Arabic |  |  |  |  |  |  |  |  | -0.33 | standardized_difference | standard deviations |  |  | 0.031 | p = 0.031 |  |  | p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031) and 0.37 standard deviations more confidence in Chinese (p = 0.019).” | p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031) and 0.37 standard deviations more confidence in Chinese (p = 0.019).” |

*Why E26_text is the main estimate:* Stated in the text to report perceptions effects

### E27 — In Study 2: Email evaluation study, AI treatment group versus Control group on Perceived difficulty of the task, for Arabic.

*No estimate mapped.*

### E28 — In Study 2: Email evaluation study, AI treatment group versus Control group on Completeness, for Chinese.

*No estimate mapped.*

### E29 — In Study 2: Email evaluation study, AI treatment group versus Control group on Relevance, for Chinese.

*No estimate mapped.*

### E30 — In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Chinese.

*No estimate mapped.*

### E31 — In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Chinese.

*No estimate mapped.*

### E32 — In Study 2: Email evaluation study, AI treatment group versus Control group on Email length, for Chinese.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_pct | main | text | Effect of AI treatment on email length in Chinese |  |  |  |  |  |  |  |  | 46.0 | percent_change | percent |  |  | 0.0 | p = 0.000 |  |  | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |
| E32_chars | supporting | text | Effect of AI treatment on email length in Chinese |  |  |  |  |  |  |  |  | 532.0 | mean_difference | normalized characters |  |  |  |  |  |  | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |

*Why E32_pct is the main estimate:* Stated in the text to report productivity effects

### E33 — In Study 2: Email evaluation study, AI treatment group versus Control group on Time taken, for Chinese.

*No estimate mapped.*

### E34 — In Study 2: Email evaluation study, AI treatment group versus Control group on Confidence about output quality, for Chinese.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_text | main | text | Effect of AI treatment on confidence in Chinese |  |  |  |  |  |  |  |  | 0.37 | standardized_difference | standard deviations |  |  | 0.019 | p = 0.019 |  |  | p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031) and 0.37 standard deviations more confidence in Chinese (p = 0.019).” | p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031) and 0.37 standard deviations more confidence in Chinese (p = 0.019).” |

*Why E34_text is the main estimate:* Stated in the text to report perceptions effects

### E35 — In Study 2: Email evaluation study, AI treatment group versus Control group on Perceived difficulty of the task, for Chinese.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_text | main | text | Effect of AI assistance on perceived difficulty in Chinese |  |  |  |  |  |  |  |  | -0.48 | standardized_difference | standard deviations |  |  | 0.004 | p = 0.004 |  |  | p. 6 ✓ “SI Fig. S7 and Table S12 show that AI assistance did not affect participants’ perceived difficulty of the task in English or Arabic but is associated with 0.48 standard deviations less perceived difficulty in Chinese (p = 0.004).” | p. 6 ✓ “SI Fig. S7 and Table S12 show that AI assistance did not affect participants’ perceived difficulty of the task in English or Arabic but is associated with 0.48 standard deviations less perceived difficulty in Chinese (p = 0.004).” |

*Why E35_text is the main estimate:* Stated in the text to report perceptions effects

### E36 — In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Arabic vs English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_text | main | text | Interaction between AI treatment and language |  |  |  |  |  |  |  |  | -0.59 | interaction | standard deviations |  |  | 0.015 | p = 0.015 |  |  | p. 3 ✓ “However, AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” | p. 3 ✓ “However, AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” |

*Why E36_text is the main estimate:* Stated in the text as a main result of Study 2 interaction effects

### E37 — In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Chinese vs English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_text | main | text | Interaction between AI treatment and language |  |  |  |  |  |  |  |  | -0.47 | interaction | standard deviations |  |  | 0.022 | p = 0.022 |  |  | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |

*Why E37_text is the main estimate:* Stated in the text as a main result of Study 2 interaction effects

### E38 — In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Chinese vs English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_text | main | text | Interaction between AI treatment and language |  |  |  |  |  |  |  |  | -0.49 | interaction | standard deviations |  |  | 0.016 | p = 0.016 |  |  | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |

*Why E38_text is the main estimate:* Stated in the text as a main result of Study 2 interaction effects

### E39 — In Study 2: Email evaluation study, AI treatment group versus Control group on Email length, for Arabic vs English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_text | main | text | Interaction between AI treatment and language on email length |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.034 | p = 0.034 |  |  | p. 6 ✓ “The increase in email length in English is significantly greater than in Arabic (p = 0.034).” | p. 6 ✓ “The increase in email length in English is significantly greater than in Arabic (p = 0.034).” |

*Why E39_text is the main estimate:* Stated in the text as a main result of Study 2 interaction effects

### E40 — In Study 2: Email evaluation study, AI treatment group versus Control group on Time taken, for Arabic vs English.

*No estimate mapped.*

### E41 — In Study 2: Email evaluation study, AI treatment group versus Control group on Time taken, for Chinese vs English.

*No estimate mapped.*

### E42 — In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Arabic, R&D vs marketing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_text | main | text | Interaction effect of AI treatment and R&D task type on Actionability in Arabic |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.053 | p = 0.053 |  |  | p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” | p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” |

*Why E42_text is the main estimate:* Stated in the text to report task interaction effects

### E43 — In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Chinese, R&D vs marketing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_text | main | text | Interaction effect of AI treatment and R&D task type on Creativity in Chinese |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.025 | p = 0.025 |  |  | p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” | p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” |

*Why E43_text is the main estimate:* Stated in the text to report task interaction effects

### E44 — In Study 2: Email evaluation study, AI treatment group versus Control group on Email length, for Arabic, R&D vs marketing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_text | main | text | Interaction effect of AI treatment and R&D task type on Email length in Arabic |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.037 | p = 0.037 |  |  | p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” | p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” |

*Why E44_text is the main estimate:* Stated in the text to report task interaction effects

### E45 — In Study 2: Email evaluation study, AI treatment group versus Control group on Email length, for Chinese, R&D vs marketing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_text | main | text | Interaction effect of AI treatment and R&D task type on Email length in Chinese |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.02 | p = 0.020 |  |  | p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” | p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” |

*Why E45_text is the main estimate:* Stated in the text to report task interaction effects

### E46 — In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for English, R&D tasks.

*No estimate mapped.*

### E47 — In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Arabic, R&D tasks.

*No estimate mapped.*

### E48 — In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Chinese, R&D tasks.

*No estimate mapped.*

### E49 — In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for English, non-R&D tasks.

*No estimate mapped.*

### E50 — In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Arabic, non-R&D tasks.

*No estimate mapped.*

### E51 — In Study 2: Email evaluation study, AI treatment group versus Control group on Actionability, for Chinese, non-R&D tasks.

*No estimate mapped.*

### E52 — In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for English, R&D tasks.

*No estimate mapped.*

### E53 — In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Arabic, R&D tasks.

*No estimate mapped.*

### E54 — In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Chinese, R&D tasks.

*No estimate mapped.*

### E55 — In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for English, non-R&D tasks.

*No estimate mapped.*

### E56 — In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Arabic, non-R&D tasks.

*No estimate mapped.*

### E57 — In Study 2: Email evaluation study, AI treatment group versus Control group on Creativity, for Chinese, non-R&D tasks.

*No estimate mapped.*

### Estimands without a number

- E12: Fig. 1 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E13: Fig. 1 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E14: Fig. 1 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E15: Fig. 1 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E18: The text states 'AI treatment did not affect participants’ confidence in English' but prints no number.
- E19: The text states 'AI assistance did not affect participants’ perceived difficulty of the task in English' but prints no number.
- E20: Fig. 1 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E21: Fig. 1 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E22: Fig. 1 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E23: Fig. 1 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E25: The text states 'it did not lead to significant differences in the time taken to write emails in Arabic' but prints no number.
- E27: The text states 'AI assistance did not affect participants’ perceived difficulty of the task in ... Arabic' but prints no number.
- E28: Fig. 1 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E29: Fig. 1 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E30: Fig. 1 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E31: Fig. 1 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E33: The text states 'it did not lead to significant differences in the time taken to write emails in Arabic or Chinese' but prints no number.
- E40: The text states 'The increase in time taken due to AI treatment in English is significantly greater than in Arabic or Chinese' but prints no number.
- E41: The text states 'The increase in time taken due to AI treatment in English is significantly greater than in Arabic or Chinese' but prints no number.
- E46: Fig. 2 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E47: Fig. 2 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E48: Fig. 2 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E49: Fig. 2 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E50: Fig. 2 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E51: Fig. 2 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E52: Fig. 3 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E53: Fig. 3 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E54: Fig. 3 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E55: Fig. 3 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E56: Fig. 3 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.
- E57: Fig. 3 displays the treatment effect visually using boxplots but prints no numerical value for the estimate.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 9 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 480 (p. 2 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| incentivized | "not_stated" |
| focus_topic | "inequality" (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Study 1 is an AI evaluation study, Study 2 is a human experiment with AI." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "generating responses to business issues" |
| task_label | "writing" (p. 2 ✓) |
| soc_major_group | "13" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "AI generating content for human evaluators." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "English AI-generated responses" |
| is_baseline | true |
| control_type | "other_ai" (p. 2 ✓) |
| sample_population | "ChatGPT-4" (p. 2 ✓) |
| sample_population_type | "ai_alone" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 200 (p. 2 ✓) |
| arm_description | "AI-generated responses to prompts in English." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 2 ✓) |
| ai_role | "ai_only" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Arabic AI-generated responses" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "ChatGPT-4" (p. 2 ✓) |
| sample_population_type | "ai_alone" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 200 (p. 2 ✓) |
| arm_description | "AI-generated responses to prompts in Arabic." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 2 ✓) |
| ai_role | "ai_only" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Chinese AI-generated responses" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "ChatGPT-4" (p. 2 ✓) |
| sample_population_type | "ai_alone" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 200 (p. 2 ✓) |
| arm_description | "AI-generated responses to prompts in Chinese." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 2 ✓) |
| ai_role | "ai_only" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "writing emails to address business issues" |
| task_label | "writing" (p. 2 ✓) |
| soc_major_group | "13" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Participants wrote an email responding to a prompt, some using pre-generated AI text." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "human participants" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 2 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 240 (p. 2 ✓) |
| arm_description | "Participants were instructed to complete the task without using AI-generated content." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI treatment group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "human participants" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 2 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 240 (p. 2 ✓) |
| arm_description | "Participants were provided with AI-generated content to assist in writing an email." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 2 ✓) |
| ai_role | "other" [proposed: pre-generated AI responses] (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

2 task(s), 5 arm(s), 52 result row(s) (22 reference-arm rows, 48 marked main). Quotes found: 165/166.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | AI Content Completeness | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | AI Content Completeness | full sample |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | C |  | AI Content Relevance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | AI Content Relevance | full sample |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | C |  | AI Content Actionability | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | AI Content Actionability | full sample |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | C |  | AI Content Creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | AI Content Creativity | full sample |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | AI Content Completeness | full sample |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | AI Content Relevance | full sample |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | AI Content Actionability | full sample |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | AI Content Creativity | full sample |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | C |  | AI Content Completeness | R&D vs marketing |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | AI Content Completeness | R&D vs marketing |  | main | ✓ |  |  |  |  |  | 0.005 | text |
| T1 | C |  | AI Content Actionability | R&D vs marketing |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | AI Content Actionability | R&D vs marketing |  | main | ✓ |  |  |  |  |  | 0.0 | text |
| T1 | C |  | AI Content Creativity | R&D vs marketing |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | AI Content Creativity | R&D vs marketing |  | main | ✓ |  |  |  |  |  | 0.001 | text |
| T2 | C2 |  | Actionability | Arabic vs English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Actionability | Arabic vs English |  | main | ✓ |  |  |  |  |  | 0.015 | text |
| T2 | C2 |  | Actionability | Chinese vs English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Actionability | Chinese vs English |  | main | ✓ |  |  |  |  |  | 0.022 | text |
| T2 | C2 |  | Creativity | Chinese vs English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Creativity | Chinese vs English |  | main | ✓ |  |  |  |  |  | 0.016 | text |
| T2 | C2 |  | Email length | English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | English |  | main | ✓ |  |  |  |  |  | 0.0 | text |
| T2 | T3 | C2 | Email length | English |  | supporting |  |  |  |  |  |  | 0.0 | text |
| T2 | C2 |  | Email length | Arabic |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | Arabic |  | main | ✓ |  |  |  |  |  | 0.01 | text |
| T2 | T3 | C2 | Email length | Arabic |  | supporting |  |  |  |  |  |  |  | text |
| T2 | C2 |  | Email length | Chinese |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | Chinese |  | main | ✓ |  |  |  |  |  | 0.0 | text |
| T2 | T3 | C2 | Email length | Chinese |  | supporting |  |  |  |  |  |  |  | text |
| T2 | C2 |  | Email length | Arabic vs English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | Arabic vs English |  | main | ✓ |  |  |  |  |  | 0.034 | text |
| T2 | C2 |  | Time taken | English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Time taken | English |  | main | ✓ |  |  |  |  |  | 0.006 | text |
| T2 | T3 | C2 | Time taken | English |  | supporting |  |  |  |  |  |  | 0.006 | text |
| T2 | C2 |  | Confidence about output quality | Arabic |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Confidence about output quality | Arabic |  | main | ✓ |  |  |  |  |  | 0.031 | text |
| T2 | C2 |  | Confidence about output quality | Chinese |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Confidence about output quality | Chinese |  | main | ✓ |  |  |  |  |  | 0.019 | text |
| T2 | C2 |  | Perceived difficulty of the task | Chinese |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Perceived difficulty of the task | Chinese |  | main | ✓ |  |  |  |  |  | 0.004 | text |
| T2 | C2 |  | Actionability | Arabic, R&D vs marketing |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Actionability | Arabic, R&D vs marketing |  | main | ✓ |  |  |  |  |  | 0.053 | text |
| T2 | C2 |  | Creativity | Chinese, R&D vs marketing |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Creativity | Chinese, R&D vs marketing |  | main | ✓ |  |  |  |  |  | 0.025 | text |
| T2 | C2 |  | Email length | Arabic, R&D vs marketing |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | Arabic, R&D vs marketing |  | main | ✓ |  |  |  |  |  | 0.037 | text |
| T2 | C2 |  | Email length | Chinese, R&D vs marketing |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | Chinese, R&D vs marketing |  | main | ✓ |  |  |  |  |  | 0.02 | text |

### Checks: 2 failing, 0 warnings

- **fail** `tasks[1].knowledge_education` quote_not_found: quote not found in the PDF text (p. 2): "proficient in English, Arabic, or Chinese... write an email to address a hypothetical business issue"
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 600 exceeds sample_size 480

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 5 of 5; outcomes 12 of 12
- estimands: 57 in both runs, 0 only here, 0 only in r2
- estimates: 30 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 8/8, arms 34/40
- design cells over 0 runs and the primary: 53 agree, 9 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also None (1)
- `study.focus_topic`: 'inequality' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('inequality',) (1)
- `tasks[0].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[2].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[0].sample_expertise`: 'not_stated' by 2 of 3 readings; also novice (1)
- `tasks[1].arms[1].sample_expertise`: 'not_stated' by 2 of 3 readings; also novice (1)
- `tasks[1].arms[1].ai_role`: 'other' by 2 of 3 readings; also open_ended_assistance (1)
