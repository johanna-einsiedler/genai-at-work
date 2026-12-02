# Split extraction, a trial — Cross-lingual effects of AI-generated content on human work (529b03f6941d)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 64,563 input and 70,384 output tokens, about $0.97. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Evaluate AI-generated responses (Study 1) | ChatGPT-4 generated responses to 200 prompts in English, Arabic, and Chinese, which were then evaluated by trained native speakers on four quality dimensions. | AI output evaluated by human raters | p. 2 ✓ “ChatGPT-4 was used to generated responses to a diverse set of 200 prompts related to common business issues in marketing, customer service, human resources, and R&D.” |
| T2 | Email writing experiment (Study 2) | Human participants proficient in English, Arabic, or Chinese wrote an email to address a business issue. The treatment group received AI-generated content to assist them, while the control group did not. | 480 human participants | p. 2 ✓ “The participants were randomly assigned to either a treatment group, wherein they were provided with AI-generated content to assist their writing of an email to address a hypothetical business issue; or a control group” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | English AI responses | AI-generated responses in English | AI output | 200 | p. 2 ✓ “resulting in 600 AI-generated responses (200 prompts × 3 languages).” | p. 2 ✓ “Each evaluator assessed the 200 responses in their native language, providing ratings for the four dimensions.” |
| T1 | T1 |  |  | Arabic AI responses | AI-generated responses in Arabic | AI output | 200 |  | p. 2 ✓ “ChatGPT-4 was then used to generate responses to each prompt in all three languages” |
| T2 | T1 |  |  | Chinese AI responses | AI-generated responses in Chinese | AI output | 200 |  | p. 2 ✓ “evaluates the quality of AI-generated responses to common business issues in English, Arabic, and Chinese.” |
| C2 | T2 | yes | no_ai_concurrent | Control (No AI) | Instructed to write the email without using any AI-generated content | Human participants | 240 | p. 2 ✓ “while 240 other participants were not shown any AI-generated response for the task.” | p. 2 ✓ “a control group, wherein they were instructed to write the email like they would in a typical work setting and without using any AI-generated content for assistance.” |
| T3 | T2 |  |  | Treatment (AI assistance) | Provided with AI-generated content to assist their writing | Human participants | 240 | p. 2 ✓ “In Study 2, 240 participants were shown an AI-generated response in one of three languages to help them write the business email” | p. 2 ✓ “a treatment group, wherein they were provided with AI-generated content to assist their writing of an email to address a hypothetical business issue” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Completeness of AI response | rating | up | performance | rating | productivity_quality | output | rated by human evaluators on a scale | p. 2 ✓ “The evaluators underwent a rigorous two-week training program to consistently understand the evaluation criteria, which included four dimensions: Completeness, Relevance, Actionability, and Creativity.” |
| O2 | Relevance of AI response | rating | up | performance | rating | productivity_quality | output | rated by human evaluators on a scale | p. 2 ✓ “Each evaluator assessed the 200 responses in their native language, providing ratings for the four dimensions.” |
| O3 | Actionability of AI response | rating | up | performance | rating | productivity_quality | output | rated by human evaluators on a scale | p. 3 ✓ “Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |
| O4 | Creativity of AI response | rating | up | performance | rating | productivity_quality | output | rated by human evaluators on a scale | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |
| O5 | Completeness of human-written email | rating | up | performance | rating | productivity_quality | output | rated by human evaluators on a scale | p. 2 ✓ “To evaluate email quality, six evaluators were trained to rate the quality of the emails along the same four dimensions as in Study 1” |
| O6 | Relevance of human-written email | rating | up | performance | rating | productivity_quality | output | rated by human evaluators on a scale | p. 3 ✓ “The primary outcome variables were the four dimensions of email quality: Completeness, Relevance, Actionability, and Creativity.” |
| O7 | Actionability of human-written email | rating | up | performance | rating | productivity_quality | output | rated by human evaluators on a scale | p. 3 ✓ “AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” |
| O8 | Creativity of human-written email | rating | up | performance | rating | productivity_quality | output | rated by human evaluators on a scale | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |
| O9 | Email length | normalized characters | neutral | performance | other | other | output | number of normalized characters | p. 6 ✓ “This research also examines the email length (measured by the number of normalized characters) and the time to write the emails.” |
| O10 | Time taken to write email | seconds | down | performance | duration | productivity_time | worker | time tracked during the experiment | p. 6 ✓ “AI treatment is associated with a 17% increase in the time taken to write emails in English (233 s; p = 0.006).” |
| O11 | Confidence about output quality | standard deviations | up | subjective |  | secondary_outcome | worker | self-reported on a scale | p. 6 ✓ “results on participants’ self-reported confidence about their output quality and perceived difficulty of the email-writing task.” |
| O12 | Perceived difficulty of the task | standard deviations | down | subjective |  | secondary_outcome | worker | self-reported on a scale | p. 6 ✓ “AI assistance did not affect participants’ perceived difficulty of the task in English or Arabic but is associated with 0.48 standard deviations less perceived difficulty in Chinese” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_ai |  |  | In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Completeness of AI response, for full sample. | p. 3 ✓ “Arabic and Chinese show negative and statistically significant coefficients across all four dimensions” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_ai |  |  | In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Relevance of AI response, for full sample. | p. 3 ✓ “The results reveal significant differences in response quality across languages.” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_ai |  |  | In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Actionability of AI response, for full sample. | p. 3 ✓ “Compared to English responses ... Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_ai |  |  | In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Creativity of AI response, for full sample. | p. 2 ✓ “evaluates the quality of AI-generated responses to common business issues in English, Arabic, and Chinese.” |
| E5 | T1 | T2 vs C | O1 | full sample |  | ai_vs_ai |  |  | In Evaluate AI-generated responses (Study 1), Chinese AI responses versus English AI responses on Completeness of AI response, for full sample. | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |
| E6 | T1 | T2 vs C | O2 | full sample |  | ai_vs_ai |  |  | In Evaluate AI-generated responses (Study 1), Chinese AI responses versus English AI responses on Relevance of AI response, for full sample. | p. 3 ✓ “The first study involved trained human evaluators’ ratings of AI-generated responses across three languages (English, Arabic, and Chinese).” |
| E7 | T1 | T2 vs C | O3 | full sample |  | ai_vs_ai |  |  | In Evaluate AI-generated responses (Study 1), Chinese AI responses versus English AI responses on Actionability of AI response, for full sample. | p. 6 ✓ “First, AI-generated content in Arabic and Chinese was rated as less complete, relevant, actionable, and creative than English content.” |
| E8 | T1 | T2 vs C | O4 | full sample |  | ai_vs_ai |  |  | In Evaluate AI-generated responses (Study 1), Chinese AI responses versus English AI responses on Creativity of AI response, for full sample. | p. 6 ✓ “This research evaluates both AI-generated responses and human-written emails across English, Arabic, and Chinese.” |
| E9 | T1 | T1 vs C | O1 | R&D vs marketing tasks |  | interaction |  |  | In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Completeness of AI response, for R&D vs marketing tasks. | p. 3 ✓ “Arabic is additionally penalized when Arabic responses pertain to the category of R&D.” |
| E10 | T1 | T1 vs C | O3 | R&D vs marketing tasks |  | interaction |  |  | In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Actionability of AI response, for R&D vs marketing tasks. | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” |
| E11 | T1 | T1 vs C | O4 | R&D vs marketing tasks |  | interaction |  |  | In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Creativity of AI response, for R&D vs marketing tasks. | p. 3 ✓ “Next, this research examines the moderation effect of the type of work task” |
| E12 | T2 | T3 vs C2 | O5 | English |  | ai_vs_no_ai |  | Fig. 1 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Completeness of human-written email, for English. | p. 3 ✓ “Figure 1 and SI Table S5 show that AI treatment led to similar levels of improvement in the Completeness and Relevance of the emails across languages.” |
| E13 | T2 | T3 vs C2 | O5 | Arabic |  | ai_vs_no_ai |  | Fig. 1 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Completeness of human-written email, for Arabic. | p. 3 ✓ “This specification is employed within each language group to derive the average treatment effect (ATE) of AI assistance on outcome variables” |
| E14 | T2 | T3 vs C2 | O5 | Chinese |  | ai_vs_no_ai |  | Fig. 1 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Completeness of human-written email, for Chinese. | p. 3 ✓ “The overall treatment effect of AI assistance is estimated by the following ordinary least squares (OLS) specification:” |
| E15 | T2 | T3 vs C2 | O6 | English |  | ai_vs_no_ai |  | Fig. 1 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Relevance of human-written email, for English. | p. 4 ✓ “This figure shows the treatment effects of using AI-generated content by language group.” |
| E16 | T2 | T3 vs C2 | O6 | Arabic |  | ai_vs_no_ai |  | Fig. 1 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Relevance of human-written email, for Arabic. | p. 4 ✓ “From left to right, the three languages in each subplot are English, Arabic, and Chinese.” |
| E17 | T2 | T3 vs C2 | O6 | Chinese |  | ai_vs_no_ai |  | Fig. 1 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Relevance of human-written email, for Chinese. | p. 4 ✗ “Boxplots showing treatment effects of using AI-generated content on email quality by language group.” |
| E18 | T2 | T3 vs C2 | O7 | Arabic vs English |  | interaction |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Arabic vs English. | p. 3 ✓ “AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” |
| E19 | T2 | T3 vs C2 | O7 | Chinese vs English |  | interaction |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Chinese vs English. | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |
| E20 | T2 | T3 vs C2 | O7 | English |  | ai_vs_no_ai |  | Fig. 1 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for English. | p. 3 ✓ “T o compare the level of treatment effects across language groups, the following OLS specification with language interaction terms is employed” |
| E21 | T2 | T3 vs C2 | O7 | Arabic |  | ai_vs_no_ai |  | Fig. 1 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Arabic. | p. 3 ✓ “where Y_i is the rating of email i, AI Treatment_i is a binary variable indicating whether email i was written with AI assistance” |
| E22 | T2 | T3 vs C2 | O7 | Chinese |  | ai_vs_no_ai |  | Fig. 1 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Chinese. | p. 3 ✓ “β_4 and β_5 capture the interaction effects between AI treatment and language.” |
| E23 | T2 | T3 vs C2 | O8 | Chinese vs English |  | interaction |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Chinese vs English. | p. 6 ✓ “This research documents four noteworthy findings.” |
| E24 | T2 | T3 vs C2 | O8 | English |  | ai_vs_no_ai |  | Fig. 1 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for English. | p. 6 ✓ “Second, relative to English, providing AI-generated content to human participants in Arabic and Chinese was associated with less actionable and less creative work output” |
| E25 | T2 | T3 vs C2 | O8 | Arabic |  | ai_vs_no_ai |  | Fig. 1 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Arabic. | p. 4 ✓ “While this study finds that Arabic and Chinese speakers benefit less from the AI treatment than English speakers” |
| E26 | T2 | T3 vs C2 | O8 | Chinese |  | ai_vs_no_ai |  | Fig. 1 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Chinese. | p. 4 ✓ “with the former producing less actionable and less creative emails” |
| E27 | T2 | T3 vs C2 | O7 | English, R&D tasks |  | ai_vs_no_ai |  | Fig. 2 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for English, R&D tasks. | p. 7 ✓ “This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks.” |
| E28 | T2 | T3 vs C2 | O7 | English, non-R&D tasks |  | ai_vs_no_ai |  | Fig. 2 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for English, non-R&D tasks. | p. 7 ✗ “Boxplots showing email actionability across languages by task type.” |
| E29 | T2 | T3 vs C2 | O7 | Arabic, R&D tasks |  | ai_vs_no_ai |  | Fig. 2 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Arabic, R&D tasks. | p. 3 ✓ “To investigate the language interaction effects across work types” |
| E30 | T2 | T3 vs C2 | O7 | Arabic, non-R&D tasks |  | ai_vs_no_ai |  | Fig. 2 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Arabic, non-R&D tasks. | p. 3 ✓ “the above specification is adopted within subsamples.” |
| E31 | T2 | T3 vs C2 | O7 | Chinese, R&D tasks |  | ai_vs_no_ai |  | Fig. 2 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Chinese, R&D tasks. | p. 6 ✓ “This research studies how cross-lingual AI treatment effects vary across tasks.” |
| E32 | T2 | T3 vs C2 | O7 | Chinese, non-R&D tasks |  | ai_vs_no_ai |  | Fig. 2 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Chinese, non-R&D tasks. | p. 6 ✓ “It focuses on four tasks: marketing, customer service, human resources, and R&D.” |
| E33 | T2 | T3 vs C2 | O8 | English, R&D tasks |  | ai_vs_no_ai |  | Fig. 3 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for English, R&D tasks. | p. 8 ✓ “This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks.” |
| E34 | T2 | T3 vs C2 | O8 | English, non-R&D tasks |  | ai_vs_no_ai |  | Fig. 3 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for English, non-R&D tasks. | p. 8 ✗ “Boxplots showing email creativity across languages by task type.” |
| E35 | T2 | T3 vs C2 | O8 | Arabic, R&D tasks |  | ai_vs_no_ai |  | Fig. 3 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Arabic, R&D tasks. | p. 6 ✓ “Figures 2 and 3 separately display the language effects for R&D versus other task types.” |
| E36 | T2 | T3 vs C2 | O8 | Arabic, non-R&D tasks |  | ai_vs_no_ai |  | Fig. 3 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Arabic, non-R&D tasks. | p. 6 ✓ “Fourth, the evaluations of both AI-generated content and human-written emails show that ChatGPT-4 fared especially poorly in Arabic and Chinese relative to English when it involved R&D tasks” |
| E37 | T2 | T3 vs C2 | O8 | Chinese, R&D tasks |  | ai_vs_no_ai |  | Fig. 3 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Chinese, R&D tasks. | p. 6 ✓ “Additionally, it is notable that R&D-related emails were rated particularly low with AI treatment regarding its Actionability and Creativity.” |
| E38 | T2 | T3 vs C2 | O8 | Chinese, non-R&D tasks |  | ai_vs_no_ai |  | Fig. 3 | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Chinese, non-R&D tasks. | p. 7 ✓ “The practical implication of the R&D result is that the usage and deployment of LLMs must consider the specific requirements of different work contexts across languages” |
| E39 | T2 | T3 vs C2 | O7 | Arabic vs English, R&D vs marketing tasks |  | interaction |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Arabic vs English, R&D vs marketing tasks. | p. 6 ✓ “compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053)” |
| E40 | T2 | T3 vs C2 | O8 | Chinese vs English, R&D vs marketing tasks |  | interaction |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Chinese vs English, R&D vs marketing tasks. | p. 6 ✓ “less creative in Chinese ( p = 0.025)” |
| E41 | T2 | T3 vs C2 | O9 | English |  | ai_vs_no_ai |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for English. | p. 6 ✓ “In English, AI treatment is associated with a 49% increase in email length (631 normalized characters; p = 0.000).” |
| E42 | T2 | T3 vs C2 | O9 | Arabic |  | ai_vs_no_ai |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for Arabic. | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |
| E43 | T2 | T3 vs C2 | O9 | Chinese |  | ai_vs_no_ai |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for Chinese. | p. 6 ✓ “whereas AI treatment led to significantly longer emails being written in all three languages” |
| E44 | T2 | T3 vs C2 | O9 | Arabic vs English |  | interaction |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for Arabic vs English. | p. 6 ✓ “The increase in email length in English is significantly greater than in Arabic (p = 0.034).” |
| E45 | T2 | T3 vs C2 | O9 | Chinese vs English |  | interaction |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for Chinese vs English. | p. 6 ✓ “the increase in email length was uneven across languages.” |
| E46 | T2 | T3 vs C2 | O9 | Arabic vs English, R&D vs marketing tasks |  | interaction |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for Arabic vs English, R&D vs marketing tasks. | p. 6 ✓ “and shorter in both languages ( p = 0.037 and 0.020).” |
| E47 | T2 | T3 vs C2 | O9 | Chinese vs English, R&D vs marketing tasks |  | interaction |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for Chinese vs English, R&D vs marketing tasks. | p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were” |
| E48 | T2 | T3 vs C2 | O10 | English |  | ai_vs_no_ai |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Time taken to write email, for English. | p. 6 ✓ “AI treatment is associated with a 17% increase in the time taken to write emails in English (233 s; p = 0.006).” |
| E49 | T2 | T3 vs C2 | O10 | Arabic |  | ai_vs_no_ai |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Time taken to write email, for Arabic. | p. 6 ✓ “However, it did not lead to significant differences in the time taken to write emails in Arabic or Chinese.” |
| E50 | T2 | T3 vs C2 | O10 | Chinese |  | ai_vs_no_ai |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Time taken to write email, for Chinese. | p. 6 ✓ “SI Fig. S5 and Table S10 show that” |
| E51 | T2 | T3 vs C2 | O10 | Arabic vs English |  | interaction |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Time taken to write email, for Arabic vs English. | p. 6 ✓ “The increase in time taken due to AI treatment in English is significantly greater than in Arabic or Chinese.” |
| E52 | T2 | T3 vs C2 | O10 | Chinese vs English |  | interaction |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Time taken to write email, for Chinese vs English. | p. 6 ✓ “These findings suggest that, during one-off interactions between users and AI, using AI-generated content may lead to significantly different levels of output quality and productivity across languages.” |
| E53 | T2 | T3 vs C2 | O11 | English |  | ai_vs_no_ai |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Confidence about output quality, for English. | p. 6 ✓ “AI treatment did not affect participants’ confidence in English” |
| E54 | T2 | T3 vs C2 | O11 | Arabic |  | ai_vs_no_ai |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Confidence about output quality, for Arabic. | p. 6 ✓ “but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031)” |
| E55 | T2 | T3 vs C2 | O11 | Chinese |  | ai_vs_no_ai |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Confidence about output quality, for Chinese. | p. 6 ✓ “and 0.37 standard deviations more confidence in Chinese (p = 0.019).” |
| E56 | T2 | T3 vs C2 | O12 | English |  | ai_vs_no_ai |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Perceived difficulty of the task, for English. | p. 6 ✓ “AI assistance did not affect participants’ perceived difficulty of the task in English or Arabic” |
| E57 | T2 | T3 vs C2 | O12 | Arabic |  | ai_vs_no_ai |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Perceived difficulty of the task, for Arabic. | p. 6 ✓ “SI Fig. S7 and Table S12 show that” |
| E58 | T2 | T3 vs C2 | O12 | Chinese |  | ai_vs_no_ai |  |  | In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Perceived difficulty of the task, for Chinese. | p. 6 ✓ “but is associated with 0.48 standard deviations less perceived difficulty in Chinese (p = 0.004).” |

## b. The exhibits as printed

### Fig. 1 (p. 4) — Email Quality by Language and AI Treatment. This figure shows the treatment effects of using AI-generated content by language group. From left to right, the three languages in each subplot are English, Arabic, and Chinese. The figure contains boxplots. In a boxplot, the solid black line in the middle represents the sample’s median. The box represents the interquartile range (IQR), the range between the 1st and 3rd quartiles. The hinges at the top and bottom ends are the minimum and maximum values, excluding outliers.

Boxplots showing treatment effects of using AI-generated content on email quality by language group.

### Fig. 2 (p. 7) — Email Actionability by Task Type (R&D vs. non-R&D). This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks. The subheading under Fig. 1 explains how to interpret boxplots.

Boxplots showing email actionability across languages by task type.

### Fig. 3 (p. 8) — Email Creativity by Task Type (R&D vs. non-R&D). This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks. The subheading under Fig. 1 explains how to interpret boxplots.

Boxplots showing email creativity across languages by task type.

### Numbers stated in the text

- p. 1 ✓ “Prior literature suggests that AI technologies can help non-English speakers narrow the gap relative to English speakers in scientific work13, as more than 80% of the world population does not speak English.” — Share of non-English speakers globally
- p. 1 ✓ “In Arabic, 97% of the written text omits or does not explicitly show the diacritical marks for short vowels in words18.” — Percentage of Arabic written text omitting diacritical marks
- p. 2 ✓ “ChatGPT-4 was used to generate 600 responses to 200 typical business issues (three responses per language) in Study 1.” — Study 1 AI-generated responses sample size
- p. 2 ✓ “In Study 2, 240 participants were shown an AI-generated response in one of three languages to help them write the business email, while 240 other participants were not shown any AI-generated response for the task.” — Study 2 participant allocation by treatment arm
- p. 2 ✓ “ChatGPT-4 was then used to generate responses to each prompt in all three languages, resulting in 600 AI-generated responses (200 prompts × 3 languages).” — Breakdown of Study 1 AI responses sample size
- p. 2 ✓ “To evaluate the quality of these responses, a team of six native speakers (two for each language) with prior experience in the relevant business domains were recruited.” — Sample size of evaluators for Study 1
- p. 2 ✓ “Each evaluator assessed the 200 responses in their native language, providing ratings for the four dimensions.” — Task volume per evaluator in Study 1
- p. 2 ✓ “Specifically, a preregistered experiment was implemented, which involved 480 human participants (160 per language) proficient in English, Arabic, or Chinese.” — Participant sample size for Study 2
- p. 2 ✓ “For an effect size of 0.3 on a 5-point Likert scale with a standard deviation of 0.7, obtaining a type-I error rate of 0.05 with a power of 0.8 would require 68 participants in a treatment or control group.” — Statistical power analysis for participant sample size
- p. 2 ✓ “To evaluate email quality, six evaluators were trained to rate the quality of the emails along the same four dimensions as in Study 1 (i.e., Completeness, Relevance, Actionability, Creativity).” — Sample size of evaluators for Study 2
- p. 3 ✓ “The sample includes all responses that passed the attention check and in which participants took more than the 15-minute suggested time.” — Minimum time taken for sample inclusion
- p. 3 ✓ “In SI Fig. S2 and Table S1, Arabic and Chinese show negative and statistically significant coefficients across all four dimensions (p < 0.001 for all eight coefficients).” — Statistical significance of negative ratings for non-English responses
- p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” — Difference in quality ratings for Arabic AI responses vs English
- p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” — Difference in quality ratings for Chinese AI responses vs English
- p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” — Significance of Arabic gap penalty in R&D vs marketing
- p. 3 ✓ “However, AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” — Treatment effect difference on Actionability between Arabic and English
- p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” — Treatment effect difference on Actionability and Creativity for Chinese vs English
- p. 5 ✓ “Within the prompts with AI treatment, Arabic and Chinese prompts are 35% and 23% shorter than English prompts.” — Relative prompt lengths in Arabic and Chinese versus English
- p. 6 ✓ “In English, AI treatment is associated with a 49% increase in email length (631 normalized characters; p = 0.000).” — Treatment effect on English email length
- p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” — Treatment effect on Arabic and Chinese email lengths
- p. 6 ✓ “The increase in email length in English is significantly greater than in Arabic (p = 0.034).” — Significance of difference in email length increase between English and Arabic
- p. 6 ✓ “SI Fig. S5 and Table S10 show that AI treatment is associated with a 17% increase in the time taken to write emails in English (233 s; p = 0.006).” — Treatment effect on time taken to write emails in English
- p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031) and 0.37 standard deviations more confidence in Chinese (p = 0.019).” — Treatment effect on participant confidence in Arabic and Chinese
- p. 6 ✓ “SI Fig. S7 and Table S12 show that AI assistance did not affect participants’ perceived difficulty of the task in English or Arabic but is associated with 0.48 standard deviations less perceived difficulty in Chinese (p = 0.004).” — Treatment effect on perceived task difficulty in Chinese
- p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” — Effects of R&D task type on email quality across languages
- p. 6 ✓ “More than 80% of the world does not speak English, but the most popular LLMs are primarily trained on data in the English language.” — Share of non-English speakers globally
- p. 9 ✓ “Finally, the sample of human participants in Study 2 may lack representativeness, as they are younger (average age of 31) and likely more tech-savvy than the general population.” — Average age of Study 2 participants

## c. The estimates mapped to the estimands

### E1 — In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Completeness of AI response, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | text | Difference relative to English baseline |  |  |  |  |  |  |  | -1.44 | -1.44 | regression_coefficient | standard deviations |  |  |  |  |  | participant | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |  |

*Why est_1 is the main estimate:* Sole estimate of this estimand reported in the main text.

### E2 — In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Relevance of AI response, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | text | Difference relative to English baseline |  |  |  |  |  |  |  | -0.36 | -0.36 | regression_coefficient | standard deviations |  |  |  |  |  | participant | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |  |

*Why est_2 is the main estimate:* Sole estimate of this estimand reported in the main text.

### E3 — In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Actionability of AI response, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | text | Difference relative to English baseline |  |  |  |  |  |  |  | -0.74 | -0.74 | regression_coefficient | standard deviations |  |  |  |  |  | participant | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |  |

*Why est_3 is the main estimate:* Sole estimate of this estimand reported in the main text.

### E4 — In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Creativity of AI response, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | text | Difference relative to English baseline |  |  |  |  |  |  |  | -1.67 | -1.67 | regression_coefficient | standard deviations |  |  |  |  |  | participant | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |  |

*Why est_4 is the main estimate:* Sole estimate of this estimand reported in the main text.

### E5 — In Evaluate AI-generated responses (Study 1), Chinese AI responses versus English AI responses on Completeness of AI response, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | text | Difference relative to English baseline |  |  |  |  |  |  |  | -1.20 | -1.2 | regression_coefficient | standard deviations |  |  |  |  |  | participant | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |  |

*Why est_5 is the main estimate:* Sole estimate of this estimand reported in the main text.

### E6 — In Evaluate AI-generated responses (Study 1), Chinese AI responses versus English AI responses on Relevance of AI response, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | text | Difference relative to English baseline |  |  |  |  |  |  |  | -1.74 | -1.74 | regression_coefficient | standard deviations |  |  |  |  |  | participant | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |  |

*Why est_6 is the main estimate:* Sole estimate of this estimand reported in the main text.

### E7 — In Evaluate AI-generated responses (Study 1), Chinese AI responses versus English AI responses on Actionability of AI response, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | text | Difference relative to English baseline |  |  |  |  |  |  |  | -1.69 | -1.69 | regression_coefficient | standard deviations |  |  |  |  |  | participant | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |  |

*Why est_7 is the main estimate:* Sole estimate of this estimand reported in the main text.

### E8 — In Evaluate AI-generated responses (Study 1), Chinese AI responses versus English AI responses on Creativity of AI response, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | text | Difference relative to English baseline |  |  |  |  |  |  |  | -1.36 | -1.36 | regression_coefficient | standard deviations |  |  |  |  |  | participant | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |  |

*Why est_8 is the main estimate:* Sole estimate of this estimand reported in the main text.

### E9 — In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Completeness of AI response, for R&D vs marketing tasks.

*No estimate mapped.*

### E10 — In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Actionability of AI response, for R&D vs marketing tasks.

*No estimate mapped.*

### E11 — In Evaluate AI-generated responses (Study 1), Arabic AI responses versus English AI responses on Creativity of AI response, for R&D vs marketing tasks.

*No estimate mapped.*

### E12 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Completeness of human-written email, for English.

*No estimate mapped.*

### E13 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Completeness of human-written email, for Arabic.

*No estimate mapped.*

### E14 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Completeness of human-written email, for Chinese.

*No estimate mapped.*

### E15 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Relevance of human-written email, for English.

*No estimate mapped.*

### E16 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Relevance of human-written email, for Arabic.

*No estimate mapped.*

### E17 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Relevance of human-written email, for Chinese.

*No estimate mapped.*

### E18 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Arabic vs English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | text | Difference in AI treatment effect between Arabic and English |  |  |  |  |  |  |  | -0.59 | -0.59 | interaction | standard deviations |  |  | 0.015 |  |  | participant | p. 3 ✓ “However, AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” |  |

*Why est_9 is the main estimate:* Sole estimate of this estimand reported in the main text.

### E19 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Chinese vs English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | text | Difference in AI treatment effect between Chinese and English |  |  |  |  |  |  |  | -0.47 | -0.47 | interaction | standard deviations |  |  | 0.022 |  |  | participant | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |  |

*Why est_10 is the main estimate:* Sole estimate of this estimand reported in the main text.

### E20 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for English.

*No estimate mapped.*

### E21 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Arabic.

*No estimate mapped.*

### E22 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Chinese.

*No estimate mapped.*

### E23 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Chinese vs English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | text | Difference in AI treatment effect between Chinese and English |  |  |  |  |  |  |  | -0.49 | -0.49 | interaction | standard deviations |  |  | 0.016 |  |  | participant | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |  |

*Why est_11 is the main estimate:* Sole estimate of this estimand reported in the main text.

### E24 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for English.

*No estimate mapped.*

### E25 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Arabic.

*No estimate mapped.*

### E26 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Chinese.

*No estimate mapped.*

### E27 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for English, R&D tasks.

*No estimate mapped.*

### E28 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for English, non-R&D tasks.

*No estimate mapped.*

### E29 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Arabic, R&D tasks.

*No estimate mapped.*

### E30 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Arabic, non-R&D tasks.

*No estimate mapped.*

### E31 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Chinese, R&D tasks.

*No estimate mapped.*

### E32 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Chinese, non-R&D tasks.

*No estimate mapped.*

### E33 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for English, R&D tasks.

*No estimate mapped.*

### E34 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for English, non-R&D tasks.

*No estimate mapped.*

### E35 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Arabic, R&D tasks.

*No estimate mapped.*

### E36 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Arabic, non-R&D tasks.

*No estimate mapped.*

### E37 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Chinese, R&D tasks.

*No estimate mapped.*

### E38 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Chinese, non-R&D tasks.

*No estimate mapped.*

### E39 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Actionability of human-written email, for Arabic vs English, R&D vs marketing tasks.

*No estimate mapped.*

### E40 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Creativity of human-written email, for Chinese vs English, R&D vs marketing tasks.

*No estimate mapped.*

### E41 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | text | Effect of AI treatment on English email length in percent |  |  |  |  |  |  |  | 49 | 49.0 | percent_change | percent |  |  | 0.0 |  |  | participant | p. 6 ✓ “In English, AI treatment is associated with a 49% increase in email length (631 normalized characters; p = 0.000).” |  |
| est_13 | supporting | text | Effect of AI treatment on English email length in raw characters |  |  |  |  |  |  |  | 631 | 631.0 | regression_coefficient | normalized characters |  |  | 0.0 |  |  | participant | p. 6 ✓ “In English, AI treatment is associated with a 49% increase in email length (631 normalized characters; p = 0.000).” |  |

*Why est_12 is the main estimate:* Percent increase leads the finding in the text.

### E42 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for Arabic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | text | Effect of AI treatment on Arabic email length in percent |  |  |  |  |  |  |  | 25 | 25.0 | percent_change | percent |  |  | 0.01 |  |  | participant | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |  |
| est_15 | supporting | text | Effect of AI treatment on Arabic email length in raw characters |  |  |  |  |  |  |  | 283 | 283.0 | regression_coefficient | normalized characters |  |  | 0.01 |  |  | participant | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |  |

*Why est_14 is the main estimate:* Percent increase leads the finding in the text.

### E43 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for Chinese.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | text | Effect of AI treatment on Chinese email length in percent |  |  |  |  |  |  |  | 46 | 46.0 | percent_change | percent |  |  | 0.0 |  |  | participant | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |  |
| est_17 | supporting | text | Effect of AI treatment on Chinese email length in raw characters |  |  |  |  |  |  |  | 532 | 532.0 | regression_coefficient | normalized characters |  |  | 0.0 |  |  | participant | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |  |

*Why est_16 is the main estimate:* Percent increase leads the finding in the text.

### E44 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for Arabic vs English.

*No estimate mapped.*

### E45 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for Chinese vs English.

*No estimate mapped.*

### E46 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for Arabic vs English, R&D vs marketing tasks.

*No estimate mapped.*

### E47 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Email length, for Chinese vs English, R&D vs marketing tasks.

*No estimate mapped.*

### E48 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Time taken to write email, for English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | text | Effect of AI treatment on English email writing time in percent |  |  |  |  |  |  |  | 17 | 17.0 | percent_change | percent |  |  | 0.006 |  |  | participant | p. 6 ✓ “SI Fig. S5 and Table S10 show that AI treatment is associated with a 17% increase in the time taken to write emails in English (233 s; p = 0.006).” |  |
| est_19 | supporting | text | Effect of AI treatment on English email writing time in seconds |  |  |  |  |  |  |  | 233 | 233.0 | regression_coefficient | s |  |  | 0.006 |  |  | participant | p. 6 ✓ “SI Fig. S5 and Table S10 show that AI treatment is associated with a 17% increase in the time taken to write emails in English (233 s; p = 0.006).” |  |

*Why est_18 is the main estimate:* Percent increase leads the finding in the text.

### E49 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Time taken to write email, for Arabic.

*No estimate mapped.*

### E50 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Time taken to write email, for Chinese.

*No estimate mapped.*

### E51 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Time taken to write email, for Arabic vs English.

*No estimate mapped.*

### E52 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Time taken to write email, for Chinese vs English.

*No estimate mapped.*

### E53 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Confidence about output quality, for English.

*No estimate mapped.*

### E54 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Confidence about output quality, for Arabic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | text | Effect of AI treatment on confidence in Arabic |  |  |  |  |  |  |  | -0.33 | -0.33 | regression_coefficient | standard deviations |  |  | 0.031 |  |  | participant | p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031) and 0.37 standard deviations more confidence in Chinese (p = 0.019).” |  |

*Why est_20 is the main estimate:* Sole estimate of this estimand reported in the main text.

### E55 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Confidence about output quality, for Chinese.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | text | Effect of AI treatment on confidence in Chinese |  |  |  |  |  |  |  | 0.37 | 0.37 | regression_coefficient | standard deviations |  |  | 0.019 |  |  | participant | p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031) and 0.37 standard deviations more confidence in Chinese (p = 0.019).” |  |

*Why est_21 is the main estimate:* Sole estimate of this estimand reported in the main text.

### E56 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Perceived difficulty of the task, for English.

*No estimate mapped.*

### E57 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Perceived difficulty of the task, for Arabic.

*No estimate mapped.*

### E58 — In Email writing experiment (Study 2), Treatment (AI assistance) versus Control (No AI) on Perceived difficulty of the task, for Chinese.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | text | Effect of AI treatment on perceived difficulty in Chinese |  |  |  |  |  |  |  | -0.48 | -0.48 | regression_coefficient | standard deviations |  |  | 0.004 |  |  | participant | p. 6 ✓ “SI Fig. S7 and Table S12 show that AI assistance did not affect participants’ perceived difficulty of the task in English or Arabic but is associated with 0.48 standard deviations less perceived difficulty in Chinese (p = 0.004).” |  |

*Why est_22 is the main estimate:* Sole estimate of this estimand reported in the main text.

### Estimands without a number

- E9: p-value is reported but no effect estimate is printed.
- E10: p-value is reported but no effect estimate is printed.
- E11: p-value is reported but no effect estimate is printed.
- E12: Fig. 1 shows boxplots without printed numbers.
- E13: Fig. 1 shows boxplots without printed numbers.
- E14: Fig. 1 shows boxplots without printed numbers.
- E15: Fig. 1 shows boxplots without printed numbers.
- E16: Fig. 1 shows boxplots without printed numbers.
- E17: Fig. 1 shows boxplots without printed numbers.
- E20: Fig. 1 shows boxplots without printed numbers.
- E21: Fig. 1 shows boxplots without printed numbers.
- E22: Fig. 1 shows boxplots without printed numbers.
- E24: Fig. 1 shows boxplots without printed numbers.
- E25: Fig. 1 shows boxplots without printed numbers.
- E26: Fig. 1 shows boxplots without printed numbers.
- E27: Fig. 2 shows boxplots without printed numbers.
- E28: Fig. 2 shows boxplots without printed numbers.
- E29: Fig. 2 shows boxplots without printed numbers.
- E30: Fig. 2 shows boxplots without printed numbers.
- E31: Fig. 2 shows boxplots without printed numbers.
- E32: Fig. 2 shows boxplots without printed numbers.
- E33: Fig. 3 shows boxplots without printed numbers.
- E34: Fig. 3 shows boxplots without printed numbers.
- E35: Fig. 3 shows boxplots without printed numbers.
- E36: Fig. 3 shows boxplots without printed numbers.
- E37: Fig. 3 shows boxplots without printed numbers.
- E38: Fig. 3 shows boxplots without printed numbers.
- E39: p-value is reported but no effect estimate is printed.
- E40: p-value is reported but no effect estimate is printed.
- E44: p-value is reported but no effect estimate is printed.
- E45: No result is printed or discussed in the text for this comparison.
- E46: p-value is reported but no effect estimate is printed.
- E47: p-value is reported but no effect estimate is printed.
- E49: Text states the treatment did not lead to significant differences, but prints no numbers.
- E50: Text states the treatment did not lead to significant differences, but prints no numbers.
- E51: Text states the difference is significant, but prints no numbers.
- E52: Text states the difference is significant, but prints no numbers.
- E53: Text states the treatment did not affect confidence, but prints no numbers.
- E56: Text states the treatment did not affect difficulty, but prints no numbers.
- E57: Text states the treatment did not affect difficulty, but prints no numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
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
| preregistration_id | "https://osf.io/u7s2g" (p. 3 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 6 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper features Study 1 (AI generating content across languages) and Study 2 (human participants writing emails with or without AI-generated assistance)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Evaluate AI-generated responses (Study 1)" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "This entry relates to the AI-only outputs generated in Study 1 which were then evaluated; there are no human participants producing work here." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "English AI responses" |
| is_baseline | true |
| control_type | "other_ai" (p. 2 ✓) |
| sample_population | "English AI responses" (p. 2 ✓) |
| sample_population_type | "ai_alone" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 2 ✓) |
| sample_representativeness | null |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 200 (p. 2 ✓) |
| arm_description | "AI-generated responses in English" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 2 ✓) |
| ai_role | "ai_only" (p. 2 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Arabic AI responses" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "Arabic AI responses" (p. 2 ✓) |
| sample_population_type | "ai_alone" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 2 ✓) |
| sample_representativeness | null |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 200 (p. 2 ✓) |
| arm_description | "AI-generated responses in Arabic" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 2 ✓) |
| ai_role | "ai_only" (p. 2 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Chinese AI responses" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "Chinese AI responses" (p. 2 ✓) |
| sample_population_type | "ai_alone" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 2 ✓) |
| sample_representativeness | null |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 200 (p. 2 ✓) |
| arm_description | "AI-generated responses in Chinese" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 2 ✓) |
| ai_role | "ai_only" (p. 2 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Email writing experiment (Study 2)" |
| task_label | "writing_editing" (p. 2 ✓) |
| soc_major_group | "11" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "Study 2 evaluates human productivity and quality when writing an email either with or without AI-generated assistance." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control (No AI)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "human participants proficient in English, Arabic, or Chinese" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 2 ✓) |
| sample_expertise | "not_stated" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 240 (p. 2 ✓) |
| arm_description | "Instructed to write the email without using any AI-generated content" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Treatment (AI assistance)" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "human participants proficient in English, Arabic, or Chinese" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 2 ✓) |
| sample_expertise | "not_stated" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 240 (p. 2 ✓) |
| arm_description | "Provided with AI-generated content to assist their writing" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 2 ✓) |
| ai_role | "ai_prepares_inputs" (p. 10 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

2 task(s), 5 arm(s), 36 result row(s) (14 reference-arm rows, 32 marked main). Quotes found: 143/143.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Completeness of AI response | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Completeness of AI response | full sample |  | main | ✓ |  |  |  | -1.44 |  |  | text |
| T1 | C |  | Relevance of AI response | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Relevance of AI response | full sample |  | main | ✓ |  |  |  | -0.36 |  |  | text |
| T1 | C |  | Actionability of AI response | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Actionability of AI response | full sample |  | main | ✓ |  |  |  | -0.74 |  |  | text |
| T1 | C |  | Creativity of AI response | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Creativity of AI response | full sample |  | main | ✓ |  |  |  | -1.67 |  |  | text |
| T1 | T2 | C | Completeness of AI response | full sample |  | main | ✓ |  |  |  | -1.20 |  |  | text |
| T1 | T2 | C | Relevance of AI response | full sample |  | main | ✓ |  |  |  | -1.74 |  |  | text |
| T1 | T2 | C | Actionability of AI response | full sample |  | main | ✓ |  |  |  | -1.69 |  |  | text |
| T1 | T2 | C | Creativity of AI response | full sample |  | main | ✓ |  |  |  | -1.36 |  |  | text |
| T2 | C2 |  | Actionability of human-written email | Arabic vs English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Actionability of human-written email | Arabic vs English |  | main | ✓ |  |  |  | -0.59 |  | 0.015 | text |
| T2 | C2 |  | Actionability of human-written email | Chinese vs English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Actionability of human-written email | Chinese vs English |  | main | ✓ |  |  |  | -0.47 |  | 0.022 | text |
| T2 | C2 |  | Creativity of human-written email | Chinese vs English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Creativity of human-written email | Chinese vs English |  | main | ✓ |  |  |  | -0.49 |  | 0.016 | text |
| T2 | C2 |  | Email length | English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | English |  | main | ✓ |  |  |  | 49 |  | 0.0 | text |
| T2 | T3 | C2 | Email length | English |  | supporting |  |  |  |  | 631 |  | 0.0 | text |
| T2 | C2 |  | Email length | Arabic |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | Arabic |  | main | ✓ |  |  |  | 25 |  | 0.01 | text |
| T2 | T3 | C2 | Email length | Arabic |  | supporting |  |  |  |  | 283 |  | 0.01 | text |
| T2 | C2 |  | Email length | Chinese |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | Chinese |  | main | ✓ |  |  |  | 46 |  | 0.0 | text |
| T2 | T3 | C2 | Email length | Chinese |  | supporting |  |  |  |  | 532 |  | 0.0 | text |
| T2 | C2 |  | Time taken to write email | English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Time taken to write email | English |  | main | ✓ |  |  |  | 17 |  | 0.006 | text |
| T2 | T3 | C2 | Time taken to write email | English |  | supporting |  |  |  |  | 233 |  | 0.006 | text |
| T2 | C2 |  | Confidence about output quality | Arabic |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Confidence about output quality | Arabic |  | main | ✓ |  |  |  | -0.33 |  | 0.031 | text |
| T2 | C2 |  | Confidence about output quality | Chinese |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Confidence about output quality | Chinese |  | main | ✓ |  |  |  | 0.37 |  | 0.019 | text |
| T2 | C2 |  | Perceived difficulty of the task | Chinese |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Perceived difficulty of the task | Chinese |  | main | ✓ |  |  |  | -0.48 |  | 0.004 | text |

### Checks: 3 failing, 18 warnings

- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 200 does not appear in its quote
- **fail** `tasks[0].arms[2].n_arm` number_not_in_quote: n_arm = 200 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 600 exceeds sample_size 480
- **info** `estimates[est_9]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_10]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_11]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_12]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_13]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_13]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_14]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_15]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_15]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_16]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_17]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_17]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_18]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_19]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_19]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_20]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_21]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_22]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 5 of 5; outcomes 12 of 12
- estimands: 58 in both runs, 0 only here, 0 only in r2
- estimates: 22 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/8, arms 37/40
- design cells over 0 runs and the primary: 53 agree, 8 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also inequality (1)
- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].task_label`: None by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[0].soc_major_group`: 3 readings, no majority: not_applicable (1), 13 (1), 11 (1)
- `tasks[0].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also None (1)
- `tasks[0].arms[2].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also None (1)
- `tasks[1].task_label`: 'analytical_problem_solving' by 2 of 3 readings; also writing_editing (1)
- `tasks[1].soc_major_group`: '11' by 2 of 3 readings; also 13 (1)
