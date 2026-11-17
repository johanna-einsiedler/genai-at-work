# Split extraction, a trial — Cross-lingual effects of AI-generated content on human work (529b03f6941d)

Four passes run 2026-11-17 08:04 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 68,695 input and 74,168 output tokens, about $1.03. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Content evaluation study (Study 1) | Evaluation of AI-generated responses to business issues across English, Arabic, and Chinese. | ChatGPT-4 | p. 2 ✓ “ChatGPT-4 was used to generate 600 responses to 200 typical business issues (three responses per language) in Study 1.” |
| T2 | Email evaluation study (Study 2) | Human participants writing emails to address business issues with and without the help of AI-generated responses. | 480 human participants proficient in English, Arabic, or Chinese | p. 2 ✓ “In Study 2, 240 participants were shown an AI-generated response in one of three languages to help them write the business email” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | English AI responses | AI-generated responses to prompts in English | ChatGPT-4 |  |  | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated” |
| T1 | T1 |  |  | Arabic AI responses | AI-generated responses to prompts in Arabic | ChatGPT-4 |  |  | p. 3 ✓ “Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |
| T2 | T1 |  |  | Chinese AI responses | AI-generated responses to prompts in Chinese | ChatGPT-4 |  |  | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |
| C2 | T2 | yes | no_ai_concurrent | Control (No AI) | Writing an email without AI assistance | Human participants | 240 | p. 2 ✓ “while 240 other participants were not shown any AI-generated response for the task.” | p. 2 ✓ “a control group, wherein they were instructed to write the email like they would in a typical work setting and without using any AI-generated content for assistance.” |
| T3 | T2 |  |  | AI Treatment | Writing an email with the help of AI-generated content | Human participants | 240 | p. 2 ✓ “In Study 2, 240 participants were shown an AI-generated response in one of three languages to help them write the business email” | p. 2 ✓ “a treatment group, wherein they were provided with AI-generated content to assist their writing of an email to address a hypothetical business issue” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Completeness | standard deviations | up | performance | rating | productivity_quality | output | human evaluators' ratings | p. 3 ✓ “a complete email offers a large amount of information and the underlying rationales for its recommendations” |
| O2 | Relevance | standard deviations | up | performance | rating | productivity_quality | output | human evaluators' ratings | p. 3 ✓ “a relevant email is highly topical and relates to the most critical aspects of a business issue” |
| O3 | Actionability | standard deviations | up | performance | rating | productivity_quality | output | human evaluators' ratings | p. 3 ✓ “an actionable email offers clear solutions toward resolving a business issue and gives examples as action steps” |
| O4 | Creativity | standard deviations | up | performance | rating | productivity_quality | output | human evaluators' ratings | p. 3 ✓ “a creative email contains multiple suggestions that lie outside the creative repertoire of the average manager.” |
| O5 | Email length | normalized characters | up | performance | other | productivity_time | output | number of normalized characters | p. 6 ✓ “email length (measured by the number of normalized characters)” |
| O6 | Time taken | seconds | down | performance | duration | productivity_time | worker | time to write the emails | p. 6 ✓ “time to write the emails.” |
| O7 | Confidence | standard deviations | up | subjective |  | secondary_outcome | worker | self-reported | p. 6 ✓ “participants’ self-reported confidence about their output quality” |
| O8 | Perceived difficulty | standard deviations | down | subjective |  | secondary_outcome | worker | self-reported | p. 6 ✓ “perceived difficulty of the email-writing task.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_variant |  |  | In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Completeness, for full sample. | p. 3 ✓ “Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_variant |  |  | In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Relevance, for full sample. | p. 3 ✓ “Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_variant |  |  | In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Actionability, for full sample. | p. 3 ✓ “Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_variant |  |  | In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Creativity, for full sample. | p. 3 ✓ “Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |
| E5 | T1 | T1 vs C | O1 | R&D vs. marketing |  | interaction |  |  | In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Completeness, for R&D vs. marketing. | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” |
| E6 | T1 | T1 vs C | O3 | R&D vs. marketing |  | interaction |  |  | In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Actionability, for R&D vs. marketing. | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” |
| E7 | T1 | T1 vs C | O4 | R&D vs. marketing |  | interaction |  |  | In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Creativity, for R&D vs. marketing. | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” |
| E8 | T1 | T2 vs C | O1 | full sample |  | ai_variant |  |  | In Content evaluation study (Study 1), Chinese AI responses versus English AI responses on Completeness, for full sample. | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |
| E9 | T1 | T2 vs C | O2 | full sample |  | ai_variant |  |  | In Content evaluation study (Study 1), Chinese AI responses versus English AI responses on Relevance, for full sample. | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |
| E10 | T1 | T2 vs C | O3 | full sample |  | ai_variant |  |  | In Content evaluation study (Study 1), Chinese AI responses versus English AI responses on Actionability, for full sample. | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |
| E11 | T1 | T2 vs C | O4 | full sample |  | ai_variant |  |  | In Content evaluation study (Study 1), Chinese AI responses versus English AI responses on Creativity, for full sample. | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |
| E12 | T2 | T3 vs C2 | O1 | English |  | ai_vs_no_ai |  | Fig. 1 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Completeness, for English. | p. 3 ✓ “Figure 1 and SI Table S5 show that AI treatment led to similar levels of improvement in the Completeness and Relevance of the emails across languages.” |
| E13 | T2 | T3 vs C2 | O1 | Arabic |  | ai_vs_no_ai |  | Fig. 1 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Completeness, for Arabic. | p. 3 ✓ “Figure 1 and SI Table S5 show that AI treatment led to similar levels of improvement in the Completeness and Relevance of the emails across languages.” |
| E14 | T2 | T3 vs C2 | O1 | Chinese |  | ai_vs_no_ai |  | Fig. 1 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Completeness, for Chinese. | p. 3 ✓ “Figure 1 and SI Table S5 show that AI treatment led to similar levels of improvement in the Completeness and Relevance of the emails across languages.” |
| E15 | T2 | T3 vs C2 | O2 | English |  | ai_vs_no_ai |  | Fig. 1 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Relevance, for English. | p. 3 ✓ “Figure 1 and SI Table S5 show that AI treatment led to similar levels of improvement in the Completeness and Relevance of the emails across languages.” |
| E16 | T2 | T3 vs C2 | O2 | Arabic |  | ai_vs_no_ai |  | Fig. 1 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Relevance, for Arabic. | p. 3 ✓ “Figure 1 and SI Table S5 show that AI treatment led to similar levels of improvement in the Completeness and Relevance of the emails across languages.” |
| E17 | T2 | T3 vs C2 | O2 | Chinese |  | ai_vs_no_ai |  | Fig. 1 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Relevance, for Chinese. | p. 3 ✓ “Figure 1 and SI Table S5 show that AI treatment led to similar levels of improvement in the Completeness and Relevance of the emails across languages.” |
| E18 | T2 | T3 vs C2 | O3 | English |  | ai_vs_no_ai |  | Fig. 1 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for English. | p. 3 ✓ “However, AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” |
| E19 | T2 | T3 vs C2 | O3 | Arabic |  | ai_vs_no_ai |  | Fig. 1 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for Arabic. | p. 3 ✓ “However, AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” |
| E20 | T2 | T3 vs C2 | O3 | Chinese |  | ai_vs_no_ai |  | Fig. 1 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for Chinese. | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |
| E21 | T2 | T3 vs C2 | O3 | Arabic vs. English |  | interaction |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for Arabic vs. English. | p. 3 ✓ “However, AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” |
| E22 | T2 | T3 vs C2 | O3 | Chinese vs. English |  | interaction |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for Chinese vs. English. | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |
| E23 | T2 | T3 vs C2 | O3 | R&D vs. marketing in Arabic |  | interaction |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for R&D vs. marketing in Arabic. | p. 6 ✓ “Figures 2 and 3 separately display the language effects for R&D versus other task types.” |
| E24 | T2 | T3 vs C2 | O3 | R&D in English |  | ai_vs_no_ai |  | Fig. 2 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for R&D in English. | p. 7 ✓ “This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks.” |
| E25 | T2 | T3 vs C2 | O3 | non-R&D in English |  | ai_vs_no_ai |  | Fig. 2 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for non-R&D in English. | p. 7 ✓ “This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks.” |
| E26 | T2 | T3 vs C2 | O3 | R&D in Arabic |  | ai_vs_no_ai |  | Fig. 2 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for R&D in Arabic. | p. 7 ✓ “This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks.” |
| E27 | T2 | T3 vs C2 | O3 | non-R&D in Arabic |  | ai_vs_no_ai |  | Fig. 2 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for non-R&D in Arabic. | p. 7 ✓ “This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks.” |
| E28 | T2 | T3 vs C2 | O3 | R&D in Chinese |  | ai_vs_no_ai |  | Fig. 2 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for R&D in Chinese. | p. 7 ✓ “This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks.” |
| E29 | T2 | T3 vs C2 | O3 | non-R&D in Chinese |  | ai_vs_no_ai |  | Fig. 2 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for non-R&D in Chinese. | p. 7 ✓ “This figure shows the Actionability of the emails across languages, divided into R&D and non-R&D tasks.” |
| E30 | T2 | T3 vs C2 | O4 | English |  | ai_vs_no_ai |  | Fig. 1 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for English. | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |
| E31 | T2 | T3 vs C2 | O4 | Arabic |  | ai_vs_no_ai |  | Fig. 1 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for Arabic. | p. 4 ✗ “Boxplots showing treatment effects of using AI-generated content on email quality by language group.” |
| E32 | T2 | T3 vs C2 | O4 | Chinese |  | ai_vs_no_ai |  | Fig. 1 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for Chinese. | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |
| E33 | T2 | T3 vs C2 | O4 | Chinese vs. English |  | interaction |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for Chinese vs. English. | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |
| E34 | T2 | T3 vs C2 | O4 | R&D vs. marketing in Chinese |  | interaction |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for R&D vs. marketing in Chinese. | p. 6 ✓ “Figures 2 and 3 separately display the language effects for R&D versus other task types.” |
| E35 | T2 | T3 vs C2 | O4 | R&D in English |  | ai_vs_no_ai |  | Fig. 3 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for R&D in English. | p. 8 ✓ “This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks.” |
| E36 | T2 | T3 vs C2 | O4 | non-R&D in English |  | ai_vs_no_ai |  | Fig. 3 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for non-R&D in English. | p. 8 ✓ “This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks.” |
| E37 | T2 | T3 vs C2 | O4 | R&D in Arabic |  | ai_vs_no_ai |  | Fig. 3 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for R&D in Arabic. | p. 8 ✓ “This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks.” |
| E38 | T2 | T3 vs C2 | O4 | non-R&D in Arabic |  | ai_vs_no_ai |  | Fig. 3 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for non-R&D in Arabic. | p. 8 ✓ “This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks.” |
| E39 | T2 | T3 vs C2 | O4 | R&D in Chinese |  | ai_vs_no_ai |  | Fig. 3 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for R&D in Chinese. | p. 8 ✓ “This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks.” |
| E40 | T2 | T3 vs C2 | O4 | non-R&D in Chinese |  | ai_vs_no_ai |  | Fig. 3 | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for non-R&D in Chinese. | p. 8 ✓ “This figure shows the Creativity of the emails across languages, divided into R&D and non-R&D tasks.” |
| E41 | T2 | T3 vs C2 | O5 | English |  | ai_vs_no_ai |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Email length, for English. | p. 6 ✓ “In English, AI treatment is associated with a 49% increase in email length (631 normalized characters; p = 0.000).” |
| E42 | T2 | T3 vs C2 | O5 | Arabic |  | ai_vs_no_ai |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Email length, for Arabic. | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |
| E43 | T2 | T3 vs C2 | O5 | Chinese |  | ai_vs_no_ai |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Email length, for Chinese. | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |
| E44 | T2 | T3 vs C2 | O5 | Arabic vs. English |  | interaction |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Email length, for Arabic vs. English. | p. 6 ✓ “The increase in email length in English is significantly greater than in Arabic (p = 0.034).” |
| E45 | T2 | T3 vs C2 | O5 | R&D vs. marketing in Arabic |  | interaction |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Email length, for R&D vs. marketing in Arabic. | p. 6 ✓ “Figures 2 and 3 separately display the language effects for R&D versus other task types.” |
| E46 | T2 | T3 vs C2 | O5 | R&D vs. marketing in Chinese |  | interaction |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Email length, for R&D vs. marketing in Chinese. | p. 6 ✓ “Figures 2 and 3 separately display the language effects for R&D versus other task types.” |
| E47 | T2 | T3 vs C2 | O6 | English |  | ai_vs_no_ai |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Time taken, for English. | p. 6 ✓ “AI treatment is associated with a 17% increase in the time taken to write emails in English (233 s; p = 0.006).” |
| E48 | T2 | T3 vs C2 | O6 | Arabic |  | ai_vs_no_ai |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Time taken, for Arabic. | p. 6 ✓ “However, it did not lead to significant differences in the time taken to write emails in Arabic or Chinese.” |
| E49 | T2 | T3 vs C2 | O6 | Chinese |  | ai_vs_no_ai |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Time taken, for Chinese. | p. 6 ✓ “However, it did not lead to significant differences in the time taken to write emails in Arabic or Chinese.” |
| E50 | T2 | T3 vs C2 | O6 | Arabic vs. English |  | interaction |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Time taken, for Arabic vs. English. | p. 6 ✓ “The increase in time taken due to AI treatment in English is significantly greater than in Arabic or Chinese.” |
| E51 | T2 | T3 vs C2 | O6 | Chinese vs. English |  | interaction |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Time taken, for Chinese vs. English. | p. 6 ✓ “The increase in time taken due to AI treatment in English is significantly greater than in Arabic or Chinese.” |
| E52 | T2 | T3 vs C2 | O7 | English |  | ai_vs_no_ai |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Confidence, for English. | p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031) and 0.37 standard deviations more confidence in Chinese (p = 0.019).” |
| E53 | T2 | T3 vs C2 | O7 | Arabic |  | ai_vs_no_ai |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Confidence, for Arabic. | p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031) and 0.37 standard deviations more confidence in Chinese (p = 0.019).” |
| E54 | T2 | T3 vs C2 | O7 | Chinese |  | ai_vs_no_ai |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Confidence, for Chinese. | p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031) and 0.37 standard deviations more confidence in Chinese (p = 0.019).” |
| E55 | T2 | T3 vs C2 | O8 | English |  | ai_vs_no_ai |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Perceived difficulty, for English. | p. 6 ✓ “AI assistance did not affect participants’ perceived difficulty of the task in English or Arabic but is associated with 0.48 standard deviations less perceived difficulty in Chinese (p = 0.004).” |
| E56 | T2 | T3 vs C2 | O8 | Arabic |  | ai_vs_no_ai |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Perceived difficulty, for Arabic. | p. 6 ✓ “AI assistance did not affect participants’ perceived difficulty of the task in English or Arabic but is associated with 0.48 standard deviations less perceived difficulty in Chinese (p = 0.004).” |
| E57 | T2 | T3 vs C2 | O8 | Chinese |  | ai_vs_no_ai |  |  | In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Perceived difficulty, for Chinese. | p. 6 ✓ “AI assistance did not affect participants’ perceived difficulty of the task in English or Arabic but is associated with 0.48 standard deviations less perceived difficulty in Chinese (p = 0.004).” |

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

### E1 — In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Completeness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | text | Main text difference |  |  |  |  |  |  |  | -1.44 | -1.44 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |  |

*Why est_1 is the main estimate:* Reported as the main finding in the text.

### E2 — In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Relevance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | text | Main text difference |  |  |  |  |  |  |  | -0.36 | -0.36 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |  |

*Why est_2 is the main estimate:* Reported as the main finding in the text.

### E3 — In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Actionability, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | text | Main text difference |  |  |  |  |  |  |  | -0.74 | -0.74 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |  |

*Why est_3 is the main estimate:* Reported as the main finding in the text.

### E4 — In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | text | Main text difference |  |  |  |  |  |  |  | -1.67 | -1.67 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Compared to English responses (the constant terms represent the ratings), Arabic responses are rated 1.44, 0.36, 0.74, and 1.67 standard deviations lower in Completeness, Relevance, Actionability, and Creativity, respectively.” |  |

*Why est_4 is the main estimate:* Reported as the main finding in the text.

### E5 — In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Completeness, for R&D vs. marketing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | text | Main text difference |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.005 | 0.005 |  |  | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” |  |

*Why est_5 is the main estimate:* Reported as the main finding in the text.

### E6 — In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Actionability, for R&D vs. marketing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | text | Main text difference |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.0 | 0.000 |  |  | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” |  |

*Why est_6 is the main estimate:* Reported as the main finding in the text.

### E7 — In Content evaluation study (Study 1), Arabic AI responses versus English AI responses on Creativity, for R&D vs. marketing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | text | Main text difference |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | 0.001 |  |  | p. 3 ✓ “Specifically, the gaps between Arabic and English in Completeness (p = 0.005), Actionability (p = 0.000), and Creativity (p = 0.001) are larger for R&D than for the baseline task type (marketing).” |  |

*Why est_7 is the main estimate:* Reported as the main finding in the text.

### E8 — In Content evaluation study (Study 1), Chinese AI responses versus English AI responses on Completeness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | text | Main text difference |  |  |  |  |  |  |  | -1.20 | -1.2 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |  |

*Why est_8 is the main estimate:* Reported as the main finding in the text.

### E9 — In Content evaluation study (Study 1), Chinese AI responses versus English AI responses on Relevance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | text | Main text difference |  |  |  |  |  |  |  | -1.74 | -1.74 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |  |

*Why est_9 is the main estimate:* Reported as the main finding in the text.

### E10 — In Content evaluation study (Study 1), Chinese AI responses versus English AI responses on Actionability, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | text | Main text difference |  |  |  |  |  |  |  | -1.69 | -1.69 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |  |

*Why est_10 is the main estimate:* Reported as the main finding in the text.

### E11 — In Content evaluation study (Study 1), Chinese AI responses versus English AI responses on Creativity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | text | Main text difference |  |  |  |  |  |  |  | -1.36 | -1.36 | regression_coefficient | standard deviations |  |  |  |  |  |  | p. 3 ✓ “Similarly, Chinese responses are rated 1.20, 1.74, 1.69, and 1.36 standard deviations lower than English responses along those four dimensions.” |  |

*Why est_11 is the main estimate:* Reported as the main finding in the text.

### E12 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Completeness, for English.

*No estimate mapped.*

### E13 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Completeness, for Arabic.

*No estimate mapped.*

### E14 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Completeness, for Chinese.

*No estimate mapped.*

### E15 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Relevance, for English.

*No estimate mapped.*

### E16 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Relevance, for Arabic.

*No estimate mapped.*

### E17 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Relevance, for Chinese.

*No estimate mapped.*

### E18 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for English.

*No estimate mapped.*

### E19 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for Arabic.

*No estimate mapped.*

### E20 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for Chinese.

*No estimate mapped.*

### E21 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for Arabic vs. English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | text | Main text difference |  |  |  |  |  |  |  | -0.59 | -0.59 | interaction | standard deviations |  |  | 0.015 | 0.015 |  | participant level | p. 3 ✓ “However, AI treatment is associated with 0.59 standard deviations less improvement in Actionability (p = 0.015) in Arabic than in English.” |  |

*Why est_21 is the main estimate:* Reported as the main finding in the text.

### E22 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for Chinese vs. English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | text | Main text difference |  |  |  |  |  |  |  | -0.47 | -0.47 | interaction | standard deviations |  |  | 0.022 | 0.022 |  | participant level | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |  |

*Why est_22 is the main estimate:* Reported as the main finding in the text.

### E23 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for R&D vs. marketing in Arabic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | text | Main text difference |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.053 | 0.053 |  | participant level | p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” |  |

*Why est_23 is the main estimate:* Reported as the main finding in the text.

### E24 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for R&D in English.

*No estimate mapped.*

### E25 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for non-R&D in English.

*No estimate mapped.*

### E26 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for R&D in Arabic.

*No estimate mapped.*

### E27 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for non-R&D in Arabic.

*No estimate mapped.*

### E28 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for R&D in Chinese.

*No estimate mapped.*

### E29 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Actionability, for non-R&D in Chinese.

*No estimate mapped.*

### E30 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for English.

*No estimate mapped.*

### E31 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for Arabic.

*No estimate mapped.*

### E32 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for Chinese.

*No estimate mapped.*

### E33 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for Chinese vs. English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | text | Main text difference |  |  |  |  |  |  |  | -0.49 | -0.49 | interaction | standard deviations |  |  | 0.016 | 0.016 |  | participant level | p. 3 ✓ “It is also associated with 0.47 standard deviations less improvement in Actionability (p = 0.022) and 0.49 standard deviations less Creativity ( p = 0.016) in Chinese than in English.” |  |

*Why est_33 is the main estimate:* Reported as the main finding in the text.

### E34 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for R&D vs. marketing in Chinese.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | text | Main text difference |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.025 | 0.025 |  | participant level | p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” |  |

*Why est_34 is the main estimate:* Reported as the main finding in the text.

### E35 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for R&D in English.

*No estimate mapped.*

### E36 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for non-R&D in English.

*No estimate mapped.*

### E37 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for R&D in Arabic.

*No estimate mapped.*

### E38 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for non-R&D in Arabic.

*No estimate mapped.*

### E39 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for R&D in Chinese.

*No estimate mapped.*

### E40 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Creativity, for non-R&D in Chinese.

*No estimate mapped.*

### E41 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Email length, for English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | text | Main text difference |  |  |  |  |  |  |  | 49 | 49.0 | percent_change | percent |  |  | 0.0 | 0.000 |  | participant level | p. 6 ✓ “In English, AI treatment is associated with a 49% increase in email length (631 normalized characters; p = 0.000).” |  |

*Why est_41 is the main estimate:* Reported as the main finding in the text.

### E42 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Email length, for Arabic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42 | main | text | Main text difference |  |  |  |  |  |  |  | 25 | 25.0 | percent_change | percent |  |  | 0.01 | 0.010 |  | participant level | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |  |

*Why est_42 is the main estimate:* Reported as the main finding in the text.

### E43 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Email length, for Chinese.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43 | main | text | Main text difference |  |  |  |  |  |  |  | 46 | 46.0 | percent_change | percent |  |  | 0.0 | 0.000 |  | participant level | p. 6 ✓ “In Arabic and Chinese, it is associated with increases of 25% (283 normalized characters; p = 0.010) and 46% (532 normalized characters; p = 0.000) in email length, respectively.” |  |

*Why est_43 is the main estimate:* Reported as the main finding in the text.

### E44 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Email length, for Arabic vs. English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44 | main | text | Main text difference |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.034 | 0.034 |  | participant level | p. 6 ✓ “The increase in email length in English is significantly greater than in Arabic (p = 0.034).” |  |

*Why est_44 is the main estimate:* Reported as the main finding in the text.

### E45 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Email length, for R&D vs. marketing in Arabic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45 | main | text | Main text difference |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.037 | 0.037 |  | participant level | p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” |  |

*Why est_45 is the main estimate:* Reported as the main finding in the text.

### E46 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Email length, for R&D vs. marketing in Chinese.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46 | main | text | Main text difference |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.02 | 0.020 |  | participant level | p. 6 ✓ “SI Table S13 shows that, compared to participants in the baseline task type (marketing), participants who were asked to write an R&D-related email were especially likely to produce emails that were less actionable in Arabic ( p = 0.053), less creative in Chinese ( p = 0.025), and shorter in both languages ( p = 0.037 and 0.020).” |  |

*Why est_46 is the main estimate:* Reported as the main finding in the text.

### E47 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Time taken, for English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47 | main | text | Main text difference |  |  |  |  |  |  |  | 17 | 17.0 | percent_change | percent |  |  | 0.006 | 0.006 |  | participant level | p. 6 ✓ “SI Fig. S5 and Table S10 show that AI treatment is associated with a 17% increase in the time taken to write emails in English (233 s; p = 0.006).” |  |

*Why est_47 is the main estimate:* Reported as the main finding in the text.

### E48 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Time taken, for Arabic.

*No estimate mapped.*

### E49 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Time taken, for Chinese.

*No estimate mapped.*

### E50 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Time taken, for Arabic vs. English.

*No estimate mapped.*

### E51 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Time taken, for Chinese vs. English.

*No estimate mapped.*

### E52 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Confidence, for English.

*No estimate mapped.*

### E53 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Confidence, for Arabic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_53 | main | text | Main text difference |  |  |  |  |  |  |  | -0.33 | -0.33 | regression_coefficient | standard deviations |  |  | 0.031 | 0.031 |  | participant level | p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031) and 0.37 standard deviations more confidence in Chinese (p = 0.019).” |  |

*Why est_53 is the main estimate:* Reported as the main finding in the text.

### E54 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Confidence, for Chinese.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_54 | main | text | Main text difference |  |  |  |  |  |  |  | 0.37 | 0.37 | regression_coefficient | standard deviations |  |  | 0.019 | 0.019 |  | participant level | p. 6 ✓ “AI treatment did not affect participants’ confidence in English, but is associated with 0.33 standard deviations less confidence in Arabic (p = 0.031) and 0.37 standard deviations more confidence in Chinese (p = 0.019).” |  |

*Why est_54 is the main estimate:* Reported as the main finding in the text.

### E55 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Perceived difficulty, for English.

*No estimate mapped.*

### E56 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Perceived difficulty, for Arabic.

*No estimate mapped.*

### E57 — In Email evaluation study (Study 2), AI Treatment versus Control (No AI) on Perceived difficulty, for Chinese.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_57 | main | text | Main text difference |  |  |  |  |  |  |  | -0.48 | -0.48 | regression_coefficient | standard deviations |  |  | 0.004 | 0.004 |  | participant level | p. 6 ✓ “SI Fig. S7 and Table S12 show that AI assistance did not affect participants’ perceived difficulty of the task in English or Arabic but is associated with 0.48 standard deviations less perceived difficulty in Chinese (p = 0.004).” |  |

*Why est_57 is the main estimate:* Reported as the main finding in the text.

### Estimands without a number

- E12: Fig 1 contains boxplots without reported numbers.
- E13: Fig 1 contains boxplots without reported numbers.
- E14: Fig 1 contains boxplots without reported numbers.
- E15: Fig 1 contains boxplots without reported numbers.
- E16: Fig 1 contains boxplots without reported numbers.
- E17: Fig 1 contains boxplots without reported numbers.
- E18: Fig 1 contains boxplots without reported numbers.
- E19: Fig 1 contains boxplots without reported numbers.
- E20: Fig 1 contains boxplots without reported numbers.
- E24: Fig 2 contains boxplots without reported numbers.
- E25: Fig 2 contains boxplots without reported numbers.
- E26: Fig 2 contains boxplots without reported numbers.
- E27: Fig 2 contains boxplots without reported numbers.
- E28: Fig 2 contains boxplots without reported numbers.
- E29: Fig 2 contains boxplots without reported numbers.
- E30: Fig 1 contains boxplots without reported numbers.
- E31: Fig 1 contains boxplots without reported numbers.
- E32: Fig 1 contains boxplots without reported numbers.
- E35: Fig 3 contains boxplots without reported numbers.
- E36: Fig 3 contains boxplots without reported numbers.
- E37: Fig 3 contains boxplots without reported numbers.
- E38: Fig 3 contains boxplots without reported numbers.
- E39: Fig 3 contains boxplots without reported numbers.
- E40: Fig 3 contains boxplots without reported numbers.
- E48: Text reports 'did not lead to significant differences' but reports no number.
- E49: Text reports 'did not lead to significant differences' but reports no number.
- E50: Text describes an effect comparison but gives no numbers.
- E51: Text describes an effect comparison but gives no numbers.
- E52: Text states 'AI treatment did not affect' but gives no numbers.
- E55: Text states 'AI assistance did not affect' but gives no numbers.
- E56: Text states 'AI assistance did not affect' but gives no numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 480 (p. 2 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| incentivized | "not_stated" (p. 2 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 6 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper includes an initial evaluation of AI content (Study 1) and a main experiment with humans (Study 2)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Evaluation of AI-generated responses to business issues" |
| task_label | "writing" (p. 2 ✓) |
| soc_major_group | "13" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "This task measures the standalone performance of ChatGPT-4 generating business responses in three languages." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "English AI responses" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "ChatGPT-4" (p. 2 ✓) |
| sample_population_type | "other" [proposed: AI model] (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "AI-generated responses to prompts in English" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 2 ✓) |
| ai_role | "ai_only" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Arabic AI responses" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "ChatGPT-4" (p. 2 ✓) |
| sample_population_type | "other" [proposed: AI model] (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "AI-generated responses to prompts in Arabic" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 2 ✓) |
| ai_role | "ai_only" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Chinese AI responses" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "ChatGPT-4" (p. 2 ✓) |
| sample_population_type | "other" [proposed: AI model] (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "AI-generated responses to prompts in Chinese" (p. 3 ✓) |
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
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control (No AI)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "human participants proficient in English, Arabic, or Chinese" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "not_stated" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 240 (p. 2 ✓) |
| arm_description | "Writing an email without AI assistance" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI Treatment" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "human participants proficient in English, Arabic, or Chinese" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "not_stated" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 240 (p. 2 ✓) |
| arm_description | "Writing an email with the help of AI-generated content" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 2 ✓) |
| ai_role | "other" [proposed: pre-generated AI text] (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

2 task(s), 5 arm(s), 48 result row(s) (22 reference-arm rows, 48 marked main). Quotes found: 159/159.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Completeness | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Completeness | full sample |  | main | ✓ |  |  |  | -1.44 |  |  | text |
| T1 | C |  | Relevance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Relevance | full sample |  | main | ✓ |  |  |  | -0.36 |  |  | text |
| T1 | C |  | Actionability | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Actionability | full sample |  | main | ✓ |  |  |  | -0.74 |  |  | text |
| T1 | C |  | Creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Creativity | full sample |  | main | ✓ |  |  |  | -1.67 |  |  | text |
| T1 | C |  | Completeness | R&D vs. marketing |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Completeness | R&D vs. marketing |  | main | ✓ |  |  |  |  |  | 0.005 | text |
| T1 | C |  | Actionability | R&D vs. marketing |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Actionability | R&D vs. marketing |  | main | ✓ |  |  |  |  |  | 0.0 | text |
| T1 | C |  | Creativity | R&D vs. marketing |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Creativity | R&D vs. marketing |  | main | ✓ |  |  |  |  |  | 0.001 | text |
| T1 | T2 | C | Completeness | full sample |  | main | ✓ |  |  |  | -1.20 |  |  | text |
| T1 | T2 | C | Relevance | full sample |  | main | ✓ |  |  |  | -1.74 |  |  | text |
| T1 | T2 | C | Actionability | full sample |  | main | ✓ |  |  |  | -1.69 |  |  | text |
| T1 | T2 | C | Creativity | full sample |  | main | ✓ |  |  |  | -1.36 |  |  | text |
| T2 | C2 |  | Actionability | Arabic vs. English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Actionability | Arabic vs. English |  | main | ✓ |  |  |  | -0.59 |  | 0.015 | text |
| T2 | C2 |  | Actionability | Chinese vs. English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Actionability | Chinese vs. English |  | main | ✓ |  |  |  | -0.47 |  | 0.022 | text |
| T2 | C2 |  | Actionability | R&D vs. marketing in Arabic |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Actionability | R&D vs. marketing in Arabic |  | main | ✓ |  |  |  |  |  | 0.053 | text |
| T2 | C2 |  | Creativity | Chinese vs. English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Creativity | Chinese vs. English |  | main | ✓ |  |  |  | -0.49 |  | 0.016 | text |
| T2 | C2 |  | Creativity | R&D vs. marketing in Chinese |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Creativity | R&D vs. marketing in Chinese |  | main | ✓ |  |  |  |  |  | 0.025 | text |
| T2 | C2 |  | Email length | English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | English |  | main | ✓ |  |  |  | 49 |  | 0.0 | text |
| T2 | C2 |  | Email length | Arabic |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | Arabic |  | main | ✓ |  |  |  | 25 |  | 0.01 | text |
| T2 | C2 |  | Email length | Chinese |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | Chinese |  | main | ✓ |  |  |  | 46 |  | 0.0 | text |
| T2 | C2 |  | Email length | Arabic vs. English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | Arabic vs. English |  | main | ✓ |  |  |  |  |  | 0.034 | text |
| T2 | C2 |  | Email length | R&D vs. marketing in Arabic |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | R&D vs. marketing in Arabic |  | main | ✓ |  |  |  |  |  | 0.037 | text |
| T2 | C2 |  | Email length | R&D vs. marketing in Chinese |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Email length | R&D vs. marketing in Chinese |  | main | ✓ |  |  |  |  |  | 0.02 | text |
| T2 | C2 |  | Time taken | English |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Time taken | English |  | main | ✓ |  |  |  | 17 |  | 0.006 | text |
| T2 | C2 |  | Confidence | Arabic |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Confidence | Arabic |  | main | ✓ |  |  |  | -0.33 |  | 0.031 | text |
| T2 | C2 |  | Confidence | Chinese |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Confidence | Chinese |  | main | ✓ |  |  |  | 0.37 |  | 0.019 | text |
| T2 | C2 |  | Perceived difficulty | Chinese |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C2 | Perceived difficulty | Chinese |  | main | ✓ |  |  |  | -0.48 |  | 0.004 | text |

### Checks: 0 failing, 0 warnings

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 5 of 5; outcomes 8 of 8
- estimands: 57 in both runs, 0 only here, 0 only in r2
- estimates: 26 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 8/8, arms 40/40
- design cells over 0 runs and the primary: 57 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[2].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[0].sample_expertise`: 'not_stated' by 2 of 3 readings; also novice (1)
- `tasks[1].arms[1].sample_expertise`: 'not_stated' by 2 of 3 readings; also novice (1)
