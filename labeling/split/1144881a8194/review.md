# Split extraction, a trial — The Uneven Impact of Generative AI on Entrepreneurial Performance (1144881a8194)

Four passes run 2026-12-03 06:41 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 281,960 input and 115,678 output tokens, about $1.95. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Running a business in Kenya | Participants ran their small or medium-sized businesses over a five-month period while having access to a generative AI business assistant or business training guides. | Kenyan SMB entrepreneurs | p. 3 ✓ “In a field experiment with Kenyan entrepreneurs, we evaluated the impact of AI advice on small business revenues and profits by randomizing access to a GPT-4-powered AI business assistant.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Business Training Guides | access to a series of business training guides that were also sent over WhatsApp | Kenyan SMB entrepreneurs | 318 | p. 69 ✓ “Sample size 640 322 318” | p. 13 ✓ “participants assigned to the control group received access to a series of business training guides that were also sent over WhatsApp.” |
| T1 | T1 |  |  | AI Business Assistant | access to the generative AI-powered business assistant | Kenyan SMB entrepreneurs | 322 | p. 69 ✓ “Sample size 640 322 318” | p. 10 ✓ “Following the third pre-treatment survey, participants were randomly assigned to either the treatment group—which received access to the generative AI-powered business assistant—or the control group” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Business performance index | s.d. | up | performance |  | other | worker | aggregates weekly and monthly profits and revenues ... standardized by subtracting the mean and dividing by the standard deviation of the control group’s post-treatment outcomes | p. 14 ✓ “Our primary outcome is a business performance index that aggregates weekly and monthly profits and revenues.” |
| O2 | Monthly Profit | Kenyan Shillings | up | performance |  | wages_earnings | worker | self-reported measures of monthly profits | p. 98 ✓ “What was the total income the business earned during the last 30 days after paying all expenses including the wages of employees, but not including any income you paid yourself.” |
| O3 | Monthly Revenue | Kenyan Shillings | up | performance |  | other | worker | self-reported measures of monthly revenue | p. 98 ✓ “Please think about all the money that came into your businesses during the past 30 days, or all the money that you collected from customers BEFORE paying for any expenses and wages.” |
| O4 | Weekly Profit | Kenyan Shillings | up | performance |  | wages_earnings | worker | self-reported measures of weekly profits | p. 98 ✓ “What was the total income the business earned during the last 7 days after paying all expenses including the wages of employees, but not including any income you paid yourself.” |
| O5 | Weekly Revenue | Kenyan Shillings | up | performance |  | other | worker | self-reported measures of weekly revenue | p. 98 ✓ “Please think about all the money that came into your businesses during the past 7 days, or all the money that you collected from customers BEFORE paying for any expenses and wages.” |
| O6 | Management Practices | index | up | behaviour |  | other | worker | a simple aggregate index taking the simple average across these variables | p. 99 ✓ “In the following set of questions, we will ask you about certain business practices that you may or may not be implementing in your business.” |
| O7 | Time management | index | up | behaviour |  | other | worker | a simple aggregate index | p. 100 ✓ “In the last seven days, how effectively did you feel you managed your time in running your business?” |
| O8 | Technology use | index | up | behaviour |  | adoption_usage | worker | a simple aggregate index | p. 101 ✓ “How frequently do you use technology (like computers, applications, software) in running your business?” |
| O9 | Innovation | index | up | behaviour |  | other | worker | a simple aggregate index | p. 101 ✓ “In the past 30 days, have you considered any new products, services, or business process ideas for your business?” |
| O10 | Info: Access stigma | index | down | subjective |  | secondary_outcome | worker | a simple aggregate index | p. 102 ✓ “In the past 30 days, how often have you felt judged or looked down upon when asking for advice, mentorship, or information for your business?” |
| O11 | Info: Accessibility & quality | index | up | subjective |  | secondary_outcome | worker | a simple aggregate index | p. 101 ✓ “In the last 30 days, how easy has it been for you to get advice, mentorship, or information for your business when you need it?” |
| O12 | Info: Relevance | index | up | subjective |  | secondary_outcome | worker | a simple aggregate index | p. 102 ✓ “In the past 30 days, is the advice, mentorship, or information you have received directly relevant to your current business needs?” |
| O13 | Changes Text Has Text? | indicator | neutral | behaviour |  | other | worker | whether an entrepreneur describes making changes | p. 21 ✓ “Table 2 shows that among treated participants, performance status does not predict whether they have available question or answer text, and among all participants, neither treatment status nor performance predicts whether they have business change text” |
| O14 | Changes Text Num. Word | count | neutral | behaviour |  | other | worker | length of their responses for business changes | p. 53 ✓ “Treatment status and baseline performance do not predict whether entrepreneurs have available text data or the length of their responses for business changes” |
| O15 | Mentions the AI? | indicator | neutral | behaviour |  | other | worker | flagging text that explicitly references the AI assistant, chatbots, or artificial intelligence | p. 30 ✓ “we identify AI-related engagement by flagging text that explicitly references the AI assistant, chatbots, or artificial intelligence.” |
| O16 | Mentions the Business Guide? | indicator | neutral | behaviour |  | other | worker | test if the raw business changes text matches the following regular expression pattern | p. 112 ✓ “test if the entrepreneur references the PDF guide we distributed to the control group” |
| O17 | Discounting or Advertising? | indicator | neutral | behaviour |  | other | worker | match whether the raw business changes text matches the following regular expression | p. 112 ✓ “test if the entrepreneur offered discounts or invested in advertising we match whether the raw business changes text matches the following regular expression” |
| O18 | Num. Uncommon Words | count | neutral | behaviour |  | other | worker | counting words used by five or fewer entrepreneurs in our sample. | p. 30 ✓ “we assess specificity by counting words used by five or fewer entrepreneurs in our sample.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 3, Figure A4 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index. | p. 16 ✓ “we find no statistically significant average treatment effect of access to the generative AI assistant on firm performance” |
| E2 | T1 | T1 vs C | O1 | Below Median |  | ai_vs_no_ai |  | Table 1, Figure 3, Figure A4 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Below Median. | p. 16 ✓ “For low performers, access to the AI assistant reduced average business performance relative to the control group” |
| E3 | T1 | T1 vs C | O1 | Above Median |  | ai_vs_no_ai |  | Table 1, Figure 3, Figure A4 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Above Median. | p. 17 ✓ “For high performers, we find suggestive evidence that AI assistance improved performance relative to control” |
| E4 | T1 | T1 vs C | O1 | Above vs Below Median |  | interaction |  | Table 1, Figure 3, Figure A4 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Above vs Below Median. | p. 17 ✓ “Initially, low-performing entrepreneurs experienced a 0.23 sd lower causal effect ... compared to high performers.” |
| E5 | T1 | T1 vs C | O1 | Female |  | ai_vs_no_ai |  | Figure A2 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Female. | p. 16 ✓ “We also prespecified testing for heterogeneity with respect to gender and prior use of ChatGPT. We report the results of these tests in Figure A2.” |
| E6 | T1 | T1 vs C | O1 | Not female |  | ai_vs_no_ai |  | Figure A2 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Not female. | p. 16 ✓ “We also prespecified testing for heterogeneity with respect to gender and prior use of ChatGPT. We report the results of these tests in Figure A2.” |
| E7 | T1 | T1 vs C | O1 | Female vs Not female |  | interaction |  | Figure A2 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Female vs Not female. | p. 16 ✓ “We also prespecified testing for heterogeneity with respect to gender and prior use of ChatGPT. We report the results of these tests in Figure A2.” |
| E8 | T1 | T1 vs C | O1 | Frequent ChatGPT |  | ai_vs_no_ai |  | Figure A2 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Frequent ChatGPT. | p. 16 ✓ “We also prespecified testing for heterogeneity with respect to gender and prior use of ChatGPT. We report the results of these tests in Figure A2.” |
| E9 | T1 | T1 vs C | O1 | Not frequent ChatGPT |  | ai_vs_no_ai |  | Figure A2 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Not frequent ChatGPT. | p. 16 ✓ “We also prespecified testing for heterogeneity with respect to gender and prior use of ChatGPT. We report the results of these tests in Figure A2.” |
| E10 | T1 | T1 vs C | O1 | Frequent vs Not frequent ChatGPT |  | interaction |  | Figure A2 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Frequent vs Not frequent ChatGPT. | p. 16 ✓ “We also prespecified testing for heterogeneity with respect to gender and prior use of ChatGPT. We report the results of these tests in Figure A2.” |
| E11 | T1 | T1 vs C | O1 | completed all post-treatment surveys |  | ai_vs_no_ai |  | Figure A3 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for completed all post-treatment surveys. | p. 18 ✓ “Figure A3 shows that the observed pattern of results—a null average effect, which masks significant heterogeneity by initial business performance—holds when we winsorize our business performance outcome at the 95% instead of the 99% level and when we exclude participants who did not complete all post-treatment surveys.” |
| E12 | T1 | T1 vs C | O1 | completed all post-treatment surveys, Below Median |  | ai_vs_no_ai |  | Figure A3 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for completed all post-treatment surveys, Below Median. | p. 18 ✓ “Figure A3 shows that the observed pattern of results—a null average effect, which masks significant heterogeneity by initial business performance—holds when we winsorize our business performance outcome at the 95% instead of the 99% level and when we exclude participants who did not complete all post-treatment surveys.” |
| E13 | T1 | T1 vs C | O1 | completed all post-treatment surveys, Above Median |  | ai_vs_no_ai |  | Figure A3 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for completed all post-treatment surveys, Above Median. | p. 18 ✓ “Figure A3 shows that the observed pattern of results—a null average effect, which masks significant heterogeneity by initial business performance—holds when we winsorize our business performance outcome at the 95% instead of the 99% level and when we exclude participants who did not complete all post-treatment surveys.” |
| E14 | T1 | T1 vs C | O1 | completed all post-treatment surveys, Above vs Below Median |  | interaction |  | Figure A3 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for completed all post-treatment surveys, Above vs Below Median. | p. 18 ✓ “Figure A3 shows that the observed pattern of results—a null average effect, which masks significant heterogeneity by initial business performance—holds when we winsorize our business performance outcome at the 95% instead of the 99% level and when we exclude participants who did not complete all post-treatment surveys.” |
| E15 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Profit. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E16 | T1 | T1 vs C | O2 | Below Median |  | ai_vs_no_ai |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Profit, for Below Median. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E17 | T1 | T1 vs C | O2 | Above Median |  | ai_vs_no_ai |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Profit, for Above Median. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E18 | T1 | T1 vs C | O2 | Above vs Below Median |  | interaction |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Profit, for Above vs Below Median. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E19 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Revenue. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E20 | T1 | T1 vs C | O3 | Below Median |  | ai_vs_no_ai |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Revenue, for Below Median. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E21 | T1 | T1 vs C | O3 | Above Median |  | ai_vs_no_ai |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Revenue, for Above Median. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E22 | T1 | T1 vs C | O3 | Above vs Below Median |  | interaction |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Revenue, for Above vs Below Median. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E23 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Profit. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E24 | T1 | T1 vs C | O4 | Below Median |  | ai_vs_no_ai |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Profit, for Below Median. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E25 | T1 | T1 vs C | O4 | Above Median |  | ai_vs_no_ai |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Profit, for Above Median. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E26 | T1 | T1 vs C | O4 | Above vs Below Median |  | interaction |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Profit, for Above vs Below Median. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E27 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Revenue. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E28 | T1 | T1 vs C | O5 | Below Median |  | ai_vs_no_ai |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Revenue, for Below Median. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E29 | T1 | T1 vs C | O5 | Above Median |  | ai_vs_no_ai |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Revenue, for Above Median. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E30 | T1 | T1 vs C | O5 | Above vs Below Median |  | interaction |  | Figure A5, Figure A6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Revenue, for Above vs Below Median. | p. 18 ✓ “Figures A5 and A6 show that we find qualitatively similar results when looking at individual components of our business performance index.” |
| E31 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Management Practices. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E32 | T1 | T1 vs C | O6 | Below Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Management Practices, for Below Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E33 | T1 | T1 vs C | O6 | Above Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Management Practices, for Above Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E34 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Time management. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E35 | T1 | T1 vs C | O7 | Below Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Time management, for Below Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E36 | T1 | T1 vs C | O7 | Above Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Time management, for Above Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E37 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Technology use. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E38 | T1 | T1 vs C | O8 | Below Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Technology use, for Below Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E39 | T1 | T1 vs C | O8 | Above Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Technology use, for Above Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E40 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Innovation. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E41 | T1 | T1 vs C | O9 | Below Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Innovation, for Below Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E42 | T1 | T1 vs C | O9 | Above Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Innovation, for Above Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E43 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Access stigma. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E44 | T1 | T1 vs C | O10 | Below Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Access stigma, for Below Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E45 | T1 | T1 vs C | O10 | Above Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Access stigma, for Above Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E46 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Accessibility & quality. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E47 | T1 | T1 vs C | O11 | Below Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Accessibility & quality, for Below Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E48 | T1 | T1 vs C | O11 | Above Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Accessibility & quality, for Above Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E49 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Relevance. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E50 | T1 | T1 vs C | O12 | Below Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Relevance, for Below Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E51 | T1 | T1 vs C | O12 | Above Median |  | ai_vs_no_ai |  | Figure A8 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Relevance, for Above Median. | p. 19 ✓ “Across the seven mechanisms tested, we do not find any evidence of statistically significant heterogeneous treatment effects.” |
| E53 | T1 | T1 vs C | O13 | Below Median |  | ai_vs_no_ai |  | Table 2 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Changes Text Has Text?, for Below Median. | p. 21 ✓ “Table 2 shows that among treated participants, performance status does not predict whether they have available question or answer text, and among all participants, neither treatment status nor performance predicts whether they have business change text” |
| E54 | T1 | T1 vs C | O13 | Above vs Below Median |  | interaction |  | Table 2 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Changes Text Has Text?, for Above vs Below Median. | p. 21 ✓ “Table 2 shows that among treated participants, performance status does not predict whether they have available question or answer text, and among all participants, neither treatment status nor performance predicts whether they have business change text” |
| E55 | T1 | T1 vs C | O14 | Below Median |  | ai_vs_no_ai |  | Table 2 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Changes Text Num. Word, for Below Median. | p. 21 ✓ “Table 2 shows that among treated participants, performance status does not predict whether they have available question or answer text, and among all participants, neither treatment status nor performance predicts whether they have business change text” |
| E56 | T1 | T1 vs C | O14 | Above vs Below Median |  | interaction |  | Table 2 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Changes Text Num. Word, for Above vs Below Median. | p. 21 ✓ “Table 2 shows that among treated participants, performance status does not predict whether they have available question or answer text, and among all participants, neither treatment status nor performance predicts whether they have business change text” |
| E57 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table A7, Figure 6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the AI?. | p. 30 ✓ “Panel A shows that treated entrepreneurs are 6.3 percentage points more likely to reference working with or learning from the AI assistant” |
| E58 | T1 | T1 vs C | O15 | Below Median |  | ai_vs_no_ai |  | Table A7, Figure 6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the AI?, for Below Median. | p. 30 ✓ “This effect is concentrated among high performers, where the increase is 10.8 percentage points ... compared to a 1.8 point increase among low performers that is not statistically significant” |
| E59 | T1 | T1 vs C | O15 | Above Median |  | ai_vs_no_ai |  | Table A7, Figure 6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the AI?, for Above Median. | p. 30 ✓ “This effect is concentrated among high performers, where the increase is 10.8 percentage points ... compared to a 1.8 point increase among low performers that is not statistically significant” |
| E60 | T1 | T1 vs C | O15 | Above vs Below Median |  | interaction |  | Table A7, Figure 6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the AI?, for Above vs Below Median. | p. 30 ✓ “This effect is concentrated among high performers, where the increase is 10.8 percentage points ... compared to a 1.8 point increase among low performers that is not statistically significant” |
| E61 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table A7 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the Business Guide?. | p. 113 ✓ “Table A7 presents regression estimates for AI mentions (Panel A), ILO business guide references (Panel B), and discounting/advertising strategies (Panel C).” |
| E62 | T1 | T1 vs C | O16 | Below Median |  | ai_vs_no_ai |  | Table A7 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the Business Guide?, for Below Median. | p. 113 ✓ “Table A7 presents regression estimates for AI mentions (Panel A), ILO business guide references (Panel B), and discounting/advertising strategies (Panel C).” |
| E63 | T1 | T1 vs C | O16 | Above Median |  | ai_vs_no_ai |  | Table A7 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the Business Guide?, for Above Median. | p. 113 ✓ “Table A7 presents regression estimates for AI mentions (Panel A), ILO business guide references (Panel B), and discounting/advertising strategies (Panel C).” |
| E64 | T1 | T1 vs C | O16 | Above vs Below Median |  | interaction |  | Table A7 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the Business Guide?, for Above vs Below Median. | p. 113 ✓ “Table A7 presents regression estimates for AI mentions (Panel A), ILO business guide references (Panel B), and discounting/advertising strategies (Panel C).” |
| E65 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  | Table A7, Figure 6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Discounting or Advertising?. | p. 30 ✓ “Panel C supports our generic implementation hypothesis: treated low performers are significantly more likely to report price cuts or advertising.” |
| E66 | T1 | T1 vs C | O17 | Below Median |  | ai_vs_no_ai |  | Table A7, Figure 6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Discounting or Advertising?, for Below Median. | p. 30 ✓ “Among low performers, 39% in the control group mention these strategies, compared to 51% in the treated group” |
| E67 | T1 | T1 vs C | O17 | Above Median |  | ai_vs_no_ai |  | Table A7, Figure 6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Discounting or Advertising?, for Above Median. | p. 30 ✓ “Among low performers, 39% in the control group mention these strategies, compared to 51% in the treated group” |
| E68 | T1 | T1 vs C | O17 | Above vs Below Median |  | interaction |  | Table A7, Figure 6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Discounting or Advertising?, for Above vs Below Median. | p. 30 ✓ “Among low performers, 39% in the control group mention these strategies, compared to 51% in the treated group” |
| E69 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  | Table A8, Figure 6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Num. Uncommon Words. | p. 30 ✓ “Panel B provides direct evidence for our tailored implementation hypothesis: treated high performers use 20% more uncommon words than those in the control group” |
| E70 | T1 | T1 vs C | O18 | Below Median |  | ai_vs_no_ai |  | Table A8, Figure 6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Num. Uncommon Words, for Below Median. | p. 30 ✓ “Panel B provides direct evidence for our tailored implementation hypothesis: treated high performers use 20% more uncommon words than those in the control group” |
| E71 | T1 | T1 vs C | O18 | Above Median |  | ai_vs_no_ai |  | Table A8, Figure 6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Num. Uncommon Words, for Above Median. | p. 30 ✓ “Panel B provides direct evidence for our tailored implementation hypothesis: treated high performers use 20% more uncommon words than those in the control group” |
| E72 | T1 | T1 vs C | O18 | Above vs Below Median |  | interaction |  | Table A8, Figure 6 | In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Num. Uncommon Words, for Above vs Below Median. | p. 30 ✓ “Panel B provides direct evidence for our tailored implementation hypothesis: treated high performers use 20% more uncommon words than those in the control group” |

## b. The exhibits as printed

### Table 1 (p. 52) — Treatment Effects of AI Assistant Access: Average Effects and Heterogeneity by Pre-Treatment Performance

Cells found on the page: 14/14 (table_cells).

|  | (A) Full Sample | (B) Below Median | (C) Above Median | (D) Full Sample |
|---|---|---|---|---|
| AI | 0.04 | -0.08** | 0.16 : | -0.07* |
| AI (SE) | (0.05) | (0.03) | (0.09) | (0.03) |
| AI ˆpě med.) |  |  |  | 0.23* |
| AI ˆpě med.) (SE) |  |  |  | (0.09) |
| Observations | 2,514 | 1,251 | 1,263 | 2,514 |

*Notes:* The impact of access to the AI assistant on firm performance. : p < 0.10, * p < 0.05, ** p < 0.01, *** p < 0.001. Columns A and D report effects across the full sample. Columns B and C report effects restricting to participants with above- or below-median pre-treatment performance. Effects are estimated controlling for pre-treatment performance, time fixed effects, stratum fixed effects, and covariates selected using double-LASSO. The outcome is winsorized at the 99% level. Standard errors are clustered at the individual level.

### Table 2 (p. 53) — Text Data Availability and Word Counts by Treatment Status and Performance Level

Cells found on the page: 38/38 (table_cells).

|  | (1) Changes Text Has Text? (OLS) | (2) Changes Text Num. Word (Poisson) | (3) Questions Text Has Text? (OLS) | (4) Questions Text Num. Words (Poisson) | (5) Answers Text Has Text? (OLS) | (6) Answers Text Num. Words (Poisson) |
|---|---|---|---|---|---|---|
| Constant | 0.8205 ˚˚˚ | 3.831˚˚˚ | 0.8820˚˚˚ | 4.662˚˚˚ | 0.8882˚˚˚ | 7.916˚˚˚ |
| Constant (SE) | (0.0308) | (0.0778) | (0.0255) | (0.1336) | (0.0249) | (0.1827) |
| AI | 0.0304 | -0.0274 |  |  |  |  |
| AI (SE) | (0.0418) | (0.1083) |  |  |  |  |
| (ěMedian) | 0.0411 | 0.1510 | -0.0402 | 0.0813 | -0.0464 | -0.2770 |
| (ěMedian) (SE) | (0.0413) | (0.1115) | (0.0387) | (0.1857) | (0.0383) | (0.2163) |
| AI ˆ (ěMedian) | -0.0376 | 0.0896 |  |  |  |  |
| AI ˆ (ěMedian) (SE) | (0.0574) | (0.1537) |  |  |  |  |
| Subsample | All | All | AI | AI | AI | AI |
| Observations | 634 | 634 | 319 | 319 | 319 | 319 |

*Notes:* Heteroskedasticity-robust standard-errors in parentheses. Signif. Codes: ***: 0.01, **: 0.05, *: 0.1. Treatment status and baseline performance do not predict whether entrepreneurs have available text data or the length of their responses for business changes, questions asked, or AI responses received. This indicates that neither text availability nor response length is systematically related to treatment assignment or performance level, supporting the validity of text-based analyses.

### Table 3 (p. 54) — Predictive Accuracy of Text Embeddings for Entrepreneur Characteristics

Cells found on the page: 31/31 (table_cells).

| Model | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Data | Questions | AI Advice | Changes | Changes | Changes |
| Prediction | High Performer | High Performer | High Performer | AI Treated | Treated ˆ High Performer |
| Classes | 2 | 2 | 2 | 2 | 4 |
| Entrepreneurs | 280 | 276 | 537 | 537 | 537 |
| No Information Rate | 0.514 | 0.518 | 0.505 | 0.505 | 0.254 |
| Accuracy | 0.432 | 0.518 | 0.584 | 0.598 | 0.338 |
| 95% CI | [0.34, 0.53] | [0.42, 0.61] | [0.52, 0.65] | [0.53, 0.66] | [0.27, 0.41] |
| P-Value [Acc ą NIR] | 0.965 | 0.538 | 0.012 | 0.004 | 0.004 |

*Notes:* Random forests fit over high-dimensional word embeddings created from the questions asked and AI generated advice cannot predict whether an entrepreneur is a low or high performer. High-dimensional Word embeddings created from the self-reported business changes can predict whether an entrepreneur is a low or high performer and whether there receive the AI treatment or not. Four entrepreneurs asked a question of the AI, but due to technical errors, received no response.

### Table 4 (p. 55) — Effects of AI Advice Content on Business Changes

Cells found on the page: 36/36 (table_cells).

| Model: | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| Constant | 0.0005 |  |  | 0.0005 |  |  |
| Constant (SE) | (0.0107) |  |  | (0.0086) |  |  |
| Answer Embedding Value | 0.2631 ˚˚˚ | 0.1274˚˚˚ | 0.1274˚˚˚ | 0.1266˚˚˚ | 0.1266˚˚˚ | 0.1280˚˚˚ |
| Answer Embedding Value (SE) | (0.0156) | (0.0102) | (0.0102) | (0.0113) | (0.0113) | (0.0115) |
| Question Embedding Value |  | 0.3450 ˚˚˚ | 0.3451˚˚˚ | 0.3320˚˚˚ | 0.3320˚˚˚ | 0.3588˚˚˚ |
| Question Embedding Value (SE) |  | (0.0127) | (0.0127) | (0.0156) | (0.0156) | (0.0152) |
| Answer ˆ Above Median |  |  |  | 0.0014 |  |  |
| Answer ˆ Above Median (SE) |  |  |  | (0.0101) |  |  |
| Question ˆ Above Median |  |  |  | 0.0267 |  |  |
| Question ˆ Above Median (SE) |  |  |  | (0.0175) |  |  |
| Performers Subsample | All | All | All | All | Low | High |
| Fixed-effects Entrepreneur |  |  | Yes | Yes | Yes | Yes |
| Observations | 731,136 | 728,064 | 728,064 | 728,064 | 371,712 | 356,352 |

*Notes:* Dependent Variable: Changes Embedding Value. Clustered (Entrepreneur & Embedding Dimension) standard-errors in parentheses. Signif. Codes: ***: 0.01, **: 0.05, *: 0.1. Regressions at the “embedding element”-entrepreneur level examine the relationship between AI advice content and business changes using embedding dimensions as observations. Model 1 shows the raw correlation (0.26 standard deviations), while Model 2 applies the backdoor criterion by controlling for question content, yielding a causal estimate of 0.13 standard deviations. The difference suggests that roughly half the correlation reflects confounding from entrepreneurs’ pre-existing plans rather than AI influence. Models 3-6 test robustness and show similar causal effects for both high and low performers, indicating that while entrepreneurs implement AI advice, the propensity to do so does not differ by performance level. Figure 5 illustrates how controlling for question content enables causal identification by blocking confounding pathways.

### Table 5 (p. 56) — Example Business Changes with High Cosine Similarity to Treatment Effect Embedding

Cells found on the page: 2/2 (table_cells).

**Panel A. High Performers**

**A. High Performers**
|  | Control Examples | AI Examples |
|---|---|---|
|  | [ . . . ] I’ve started baking honey filled muffins. Honey baked muffins. Home delivery of my products. [ . . . ] | Use of new technology of AI mentor. By doing more benchmarking on the competitors. Cooking oil, cereals. [ . . . ] |
|  | Adding more products into the business. [ . . . ] Advertising what am selling. [ . . . ] Delivering door to door services. | Improved on customer care skills after getting some tips and advice from AImentor and introduction of discounts to customers who purchased the products in bulk. [ . . . ] |
|  | [ . . . ] I have started selling hair bonnets. [ . . . ] Delivery of products to customers has really made a difference in my business. Making myself available at any time for my customers. [ . . . ] | [ . . . ] I have inserted a small salon beside my cyber [ . . . ]I got advice from AI mentor on other ways of getting power when there is electricity power black out. [ . . . ] |
|  | [ . . . ] Cooking quality food. [ . . . ] Delivering my products to customers. Advertising my business through online. [ . . . ] Giving my customers carrier bags. [ . . . ] Selling coffee | Improving the quality of chicks in my chicken roster has brought high quality chicken to my folder... I ma grateful for the Chat AI. [ . . . ]I have bought new chicks that were recommended by whe WhatsApp AI. [ . . . ] Reducing slightly the prices of my commodities [ . . . ] |
|  | [ . . . ] i introduced other kitchen ware sets like cups and plates. Delivery of goods to customers. Engaging clients. Use of media in advertising. Male clothes. [ . . . ] | [ . . . ]With the help of AI, I have been able to do more market research and discovered new ways of advertising my products. I have added cellphones, speakers and electric wires [ . . . ] I have started electronics repairs [ . . . ] I have started free delivery for Items worth 5000 and above. |

**Panel B. Low Performers**

**B. Low Performers**
|  | Control Examples | AI Examples |
|---|---|---|
|  | Increase in profit in the business. Sales of eggs. Marketing my goods online. Selling of clothes. Transport service. [ . . . ] | Giving so offers by reducing the selling price. [ . . . ] Advertising on social media platforms. [ . . . ] |
|  | [ . . . ] Getting to know what customers wants, precise record keeping and online marketing. [ . . . ] Reduced owing to reduce debts. [ . . . ] Providing loan at an interest. | Advertisement and discounts. Offering after sales service. Training of staff. [ . . . ] |
|  | Budgeting and data keeping. [ . . . ] Increased profits because I can now manage cashflow appropriately without possible losses. Maize. Mpesa services. Fruit selling. [ . . . ] | Posting online has brought more customers. [ . . . ] Discount for items above 1000. Offers for goods above 1500. [ . . . ] Selling shoes in my mtumba warehouse. [ . . . ] Cereal outside my shop |
|  | Consulting my customers. grocery. [ . . . ] using of technology. selling of cosmetics products. [ . . . ] | Isuing discounts on some products. Painting my shop as advertising strategy. Discount. Packaging. |
|  | [ . . . ] I have started selling materials for making vitenge. [ . . . ] Bodaboda service. [ . . . ] Including mitumbas in shoes selling. Selling credit. Started layering poultry | The free delivery for my products is really working out for me. [ . . . ] New Imperial leather for men. Hair dressing. [ . . . ] Rearing and selling chicken |

*Notes:* Panel A displays results for initially high performing entrepreneurs while Panel B displays results for initially low performing entrepreneurs. Table A9 and Table A10 display extended text results. Highlights correspond to the qualitative differences we observe between the control and treated text.

### Table A1 (p. 69) — Balance Table

Cells found on the page: 60/60 (table_cells).

|  | All | AI | Control | p |
|---|---|---|---|---|
| Business features |  |  |  |  |
| Pre-treatment performance |  |  |  |  |
| Monthly Profit | 19,550 | 19,010 | 20,097 | 0.52 |
| Monthly Revenue | 40,959 | 41,134 | 40,781 | 0.92 |
| Weekly Profit | 5,083 | 4,831 | 5,339 | 0.29 |
| Weekly Revenue | 12,862 | 12,641 | 13,085 | 0.75 |
| Other business features |  |  |  |  |
| Management practices count | 13.10 | 13.08 | 13.12 | 0.88 |
| Oldest bus.: less than 1 year | 0.20 | 0.20 | 0.21 | 0.86 |
| Oldest bus.: 1 year | 0.41 | 0.41 | 0.40 | 0.79 |
| Oldest bus.: 2 years | 0.23 | 0.22 | 0.24 | 0.71 |
| Oldest bus.: 3 or more years | 0.16 | 0.16 | 0.15 | 0.80 |
| Sector |  |  |  |  |
| Agriculture | 0.19 | 0.18 | 0.19 | 0.78 |
| Cosmetics | 0.07 | 0.06 | 0.08 | 0.26 |
| Carpentry | 0.00 | 0.01 | 0.00 | 0.57 |
| Information technology | 0.11 | 0.14 | 0.09 | 0.05 |
| Jewelry | 0.02 | 0.02 | 0.01 | 0.21 |
| Multimedia services | 0.03 | 0.03 | 0.02 | 0.13 |
| Clothing | 0.21 | 0.22 | 0.20 | 0.49 |
| Food | 0.27 | 0.24 | 0.30 | 0.09 |
| Tailor | 0.03 | 0.03 | 0.03 | 0.84 |
| Transportation | 0.02 | 0.02 | 0.02 | 0.98 |
| Other | 0.08 | 0.09 | 0.08 | 0.60 |
| Participant features |  |  |  |  |
| Female | 0.32 | 0.31 | 0.33 | 0.48 |
| Children | 0.73 | 0.71 | 0.76 | 0.48 |
| Age | 25.86 | 25.73 | 25.99 | 0.54 |
| Complete college | 0.53 | 0.53 | 0.53 | 0.82 |
| Started college | 0.37 | 0.37 | 0.37 | 0.90 |
| No college | 0.10 | 0.09 | 0.11 | 0.56 |
| ChatGPT at least once a week | 0.36 | 0.34 | 0.38 | 0.31 |
| Agreeableness | 9.57 | 9.46 | 9.68 | 0.09 |
| Conscientiousness | 10.21 | 10.15 | 10.27 | 0.28 |
| Extraversion | 8.45 | 8.31 | 8.60 | 0.07 |
| Openness | 10.20 | 10.13 | 10.27 | 0.23 |
| Neuroticism | 7.26 | 7.31 | 7.22 | 0.51 |
| Location (county) |  |  |  |  |
| Machakos | 0.02 | 0.02 | 0.02 | 0.81 |
| Bomet | 0.03 | 0.03 | 0.02 | 0.63 |
| Nyeri | 0.03 | 0.02 | 0.03 | 0.98 |
| Kisii | 0.03 | 0.02 | 0.04 | 0.07 |
| Mombasa | 0.03 | 0.03 | 0.03 | 0.67 |
| Kisumu | 0.04 | 0.03 | 0.05 | 0.22 |
| Kericho | 0.05 | 0.04 | 0.05 | 0.82 |
| Bungoma | 0.05 | 0.06 | 0.04 | 0.49 |
| Kakamega | 0.05 | 0.06 | 0.04 | 0.49 |
| Uasin Gishu | 0.05 | 0.05 | 0.06 | 0.83 |
| Nakuru | 0.07 | 0.07 | 0.08 | 0.62 |
| Kiambu | 0.08 | 0.07 | 0.09 | 0.45 |
| Nairobi | 0.21 | 0.21 | 0.21 | 0.99 |
| Other | 0.26 | 0.28 | 0.24 | 0.24 |
| Completed All Surveys | 0.97 | 0.97 | 0.98 | 0.35 |
| Sample size | 640 | 322 | 318 |  |

*Notes:* Mean values and balance statistics for study participants. p-values capture a comparison across the different experimental conditions.

### Table A2 (p. 70) — Summary Statistics for Business Performance

Cells found on the page: 60/60 (table_cells).

**Panel Panel A. Pre-treatment performance by group**

**Panel A. Pre-treatment performance by group**
|  | All | AI | Control |
|---|---|---|---|
| Monthly Profit (mean) | 19,550 | 19,010 | 20,097 |
| Monthly Profit (s.d.) | 23,420 | 23,807 | 23,021 |
| Weekly Profit (mean) | 5,083 | 4,831 | 5,339 |
| Weekly Profit (s.d.) | 6,889 | 6,591 | 7,172 |
| Monthly Revenue (mean) | 40,959 | 41,134 | 40,781 |
| Monthly Revenue (s.d.) | 47,038 | 48,598 | 45,428 |
| Weekly Revenue (mean) | 12,862 | 12,641 | 13,085 |
| Weekly Revenue (s.d.) | 19,841 | 19,924 | 19,764 |
| Performance Index (mean) | -0.22 | -0.20 | -0.24 |
| Performance Index (s.d.) | 0.84 | 0.85 | 0.82 |

**Panel Panel B. Post-treatment performance by group**

**Panel B. Post-treatment performance by group**
|  | All | AI | Control |
|---|---|---|---|
| Monthly Profit (mean) | 25,844 | 25,987 | 25,670 |
| Monthly Profit (s.d.) | 31,158 | 34,083 | 27,924 |
| Weekly Profit (mean) | 6,964 | 6,953 | 6,976 |
| Weekly Profit (s.d.) | 9,365 | 9,958 | 8,733 |
| Monthly Revenue (mean) | 53,116 | 54,832 | 51,392 |
| Monthly Revenue (s.d.) | 69,658 | 78,570 | 59,353 |
| Weekly Revenue (mean) | 15,833 | 15,702 | 15,965 |
| Weekly Revenue (s.d.) | 22,567 | 23,459 | 21,642 |
| Performance Index (mean) | 0.01 | 0.01 | 0.00 |
| Performance Index (s.d.) | 1.12 | 1.22 | 1.00 |

**Panel Panel C. Surveys of performance by group**

**Panel C. Surveys of performance by group**
|  | All | AI | Control |
|---|---|---|---|
| Total count of observations | 4,434 | 2,226 | 2,208 |
| Average observations/participants | 6.93 | 6.91 | 6.94 |
| p-value comparing average counts by group | 0.41 |  |  |

*Notes:* Panel A reports the pre-treatment mean and standard deviation of the four business performance index components (Monthly Profit, Weekly Profit, Monthly Revenue, Weekly Revenue) winsorized at the 99% level and our business performance index, which is standardized relative to the post-treatment control group. Panel B reports the same statistics but for the post-treatment period. Values are reported in Kenyan Shillings. Panel C reports information on the total and average number of survey responses. When submitted, every survey response included valid (non-missing) data for all four business performance measures. The final row provides a p-value from a t-test comparing the average number of survey responses between the two experimental groups.

### Table A3 (p. 71) — Multiple Inference Correction by Families of Estimates

Cells found on the page: 28/28 (table_cells).

|  | p-values (1) | BH corrected p-values (2) |
|---|---|---|
| A) Heterogeneous treatment effects |  |  |
| Pre-treatment performance | 0.01 | 0.03 |
| Gender | 0.27 | 0.41 |
| Initial ChatGPT use | 0.90 | 0.90 |
| B) Survey-based mechanism effects |  |  |
| Management practices | 0.28 | 0.66 |
| Time management | 0.04 | 0.27 |
| Technology use | 0.52 | 0.90 |
| Innovation | 0.67 | 0.92 |
| Info: Access stigma | 0.83 | 0.92 |
| Info: Accessibility & quality | 0.08 | 0.27 |
| Info: Relevance | 0.92 | 0.92 |
| C) Main performance effects |  |  |
| Average treatment effect | 0.34 | 0.34 |
| Initial low performers | 0.00 | 0.01 |
| Initial high performers | 0.07 | 0.10 |
| Het. effect by pre-treatment performance | 0.01 | 0.02 |

*Notes:* This table presents multiple inference-corrected p-values for three families of outcomes using the procedure outlined in Benjamini and Hochberg (1995) to control the false discovery rate. Column 1 shows the original p-values, and Column 2 shows p-values corrected at the family level. The three families are: heterogeneous treatment effects (Panel A), survey-based mechanism measures (Panel B), and main performance results (Panel C).

### Table A4 (p. 72) — Top 100 Most Frequent Categories of AI Assistant Recommendations, with Number of Occurrences

Cells found on the page: 60/60 (table_cells).

| Phrase | Count | Phrase | Count |
|---|---|---|---|
| Community Engagement | 55 | Executive Summary | 9 |
| Market Research | 49 | Feedback Mechanism | 9 |
| Poultry Farming | 42 | Fish Farming | 9 |
| Loyalty Program | 39 | Food Business | 9 |
| Inventory Management | 31 | Friends and Family | 9 |
| Customer Feedback | 29 | Market Demand | 9 |
| Location | 28 | Marketing & Sales Strategy | 9 |
| Value Addition | 27 | Online Presence | 9 |
| Diversify Your Product Range | 25 | Quality Assurance | 9 |
| Leverage Social Media | 25 | Risk Management | 9 |
| Partnerships | 25 | Second-hand Clothes Business (Mitumba) | 9 |
| Pricing Strategy | 25 | Soap Making Business | 9 |
| Loyalty Programs | 24 | Customer Loyalty Programs | 8 |
| Crowdfunding | 23 | Dropshipping | 8 |
| Diversification | 21 | Education | 8 |
| Customer Service | 19 | Freelance Services | 8 |
| Marketing Strategy | 19 | Laundry Services | 8 |
| Budgeting | 18 | Licenses and Permits | 8 |
| Improve Customer Service | 18 | Location Selection | 8 |
| Local Partnerships | 18 | Networking | 8 |
| Offer Value-Added Services | 18 | Personal Savings | 8 |
| Partnerships with Local Businesses | 18 | Promotions & Discounts | 8 |
| Social Media Marketing | 17 | Understand Your Customers | 8 |
| Social Media Presence | 17 | Vaccination | 8 |
| Customer Loyalty Program | 16 | Word-of-Mouth Marketing | 8 |
| Referral Program | 16 | Breed Selection | 7 |
| Agriculture | 15 | Cleaning Services | 7 |
| Business Plan | 15 | Educate Yourself | 7 |
| Improve Your Marketing | 15 | Feeding | 7 |
| Microfinance Institutions | 14 | Freelancing | 7 |
| Optimize Operations | 14 | Grants and Competitions | 7 |
| Savings | 14 | Healthcare | 7 |
| Create Customer Loyalty Programs | 13 | Improve Product Display | 7 |
| Online Tutoring | 13 | Laundry Service | 7 |
| Competition | 12 | Marketing | 7 |
| Crop Rotation | 12 | Offer Excellent Customer Service | 7 |
| Promote Your Business Locally | 12 | Offer Promotions | 7 |
| Community Involvement | 11 | Promotion | 7 |
| Competitor Analysis | 11 | Provide Excellent Customer Service | 7 |
| Legal Requirements | 11 | Regular Communication | 7 |
| Negotiate with Suppliers | 11 | Rent | 7 |
| Bulk Purchasing | 10 | Seek Professional Help | 7 |
| Market Analysis | 10 | Social Media Management | 7 |
| Microfinance Institutions (MFIs) | 10 | Start Small | 7 |
| Nutrition | 10 | Supplier Relationships | 7 |
| Promotions | 10 | Training | 7 |
| Record Keeping | 10 | Tutoring Services | 7 |
| Affiliate Marketing | 9 | Affordable Pricing | 6 |
| Email Marketing | 9 | Cash Flow Management | 6 |
| Emergency Fund | 9 | Choose the Right Breed | 6 |

### Table A5 (p. 73) — Summary Statistics Describing the Messages Entrepreneurs Sent to the AI and the Messages the AI Sent Back

Cells found on the page: 30/30 (table_cells).

**Panel Panel A: Questions Sent**

**Panel A: Questions Sent**
| Entrepreneurs (≥Median) | w/ Questions | Average | S.D. | Median | Max | Avg. Num. F ollowups | Num. W ords Per Question |
|---|---|---|---|---|---|---|---|
| 0 | 145 | 18.6 | 40.8 | 9 | 402 | 5.34 | 13.5 |
| 1 | 136 | 15.5 | 19.1 | 8.5 | 105 | 4.57 | 14.4 |

**Panel Panel B: Answers Generated**

**Panel B: Answers Generated**
| Entrepreneurs (≥Median) | w/ Answers | Average | Median | S.D. | Max | Num. W ords Per Answer |
|---|---|---|---|---|---|---|
| 0 | 145 | 21.5 | 13 | 29.8 | 247 | 168 |
| 1 | 136 | 25.6 | 11 | 39.2 | 315 | 166 |

*Notes:* Panel A reports the average number of messages sent by low and high-performing entrepreneurs to the AI assistant along with the average number of numeric followups and the average number of words in each question. Panel B reports the number of pieces of AI generated advice sent to low and high-performing entrepreneurs during our study along with the average number of words generated per message by the AI. Pieces of advice correspond to the 3-5 actionable strategies described in our system prompt. Across our entire sample the average entrepreneur sent 17.1 messages, 4.96 of these messages were numeric followups, and they on average received 23.5 pieces of AI generated advice.

### Table A6 (p. 74) — AI Advice and Entrepreneurs’ Business Changes: Bag of Words

Cells found on the page: 36/36 (table_cells).

| Model: | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| Constant | 0.1844 ˚˚˚ | 0.1740˚˚˚ |  |  |  |  |
| Constant (SE) | (0.0126) | (0.0123) |  |  |  |  |
| In AI Answer Text | 4.175 ˚˚˚ | 2.836˚˚˚ | 3.017˚˚˚ | 2.649˚˚˚ | 2.649˚˚˚ | 3.417˚˚˚ |
| In AI Answer Text (SE) | (0.3971) | (0.2497) | (0.2522) | (0.2635) | (0.2639) | (0.3394) |
| In Question Text | 15.48 ˚˚˚ | 15.55˚˚˚ | 15.40˚˚˚ | 15.40˚˚˚ | 15.62˚˚˚ |  |
| In Question Text (SE) | (1.717) | (1.700) | (1.962) | (1.965) | (2.025) |  |
| Answer ˆ Above Median |  |  |  | 0.7678 ˚˚ |  |  |
| Answer ˆ Above Median (SE) |  |  |  | (0.3365) |  |  |
| Question ˆ Above Median |  |  |  | 0.2110 |  |  |
| Question ˆ Above Median (SE) |  |  |  | (2.088) |  |  |
| Performers Subsample | All | All | All | All | Low | High |
| Fixed-effects Entrepreneur |  |  | Yes | Yes | Yes | Yes |
| Observations | 4,071,078 | 4,071,078 | 4,071,078 | 4,071,078 | 2,054,682 | 2,016,396 |

*Notes:* Dependent Variable: In Changes Text. Words that appear in the AI’s advice text increase the chance the word appears in the entrepreneur’s description of their business changes. Figure 5 shows how controlling for the content of the question ask can allow us to recover the causal impact of the advice text on business changes.

### Table A7 (p. 75) — Regressions testing the heterogeneous impact of AI treatment on entrepreneurs’ business changes.

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Mentions the AI?**

**Panel A: Mentions the AI?**
| Model: | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Constant | 0.6349 | 0.6410 | 0.6410 | 0.6289 |
| Constant (SE) | (0.4482) | (0.6410) | (0.6410) | (0.6289) |
| AI | 6.262 ˚˚˚ | 1.843 | 1.843 | 10.76 ˚˚˚ |
| AI (SE) | (1.490) | (1.388) | (1.388) | (2.612) |
| (ěMedian) |  | -0.0121 |  |  |
| (ěMedian) (SE) |  | (0.8980) |  |  |
| (ěMedian) ˆ AI |  | 8.920 ˚˚˚ |  |  |
| (ěMedian) ˆ AI (SE) |  | (2.958) |  |  |
| Subsample | All | All | ( ăMedian) | ( ěMedian) |
| Observations | 634 | 634 | 317 | 317 |

**Panel Panel B: Mentions the Business Guide?**

**Panel B: Mentions the Business Guide?**
| Model: | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Constant | 0.6349 | 0.6410 | 0.6410 | 0.6289 |
| Constant (SE) | (0.4482) | (0.6410) | (0.6410) | (0.6289) |
| AI | -0.0080 | -0.6410 | -0.6410 | 0.6369 |
| AI (SE) | (0.6300) | (0.6410) | (0.6410) | (1.092) |
| (ěMedian) |  | -0.0121 |  |  |
| (ěMedian) (SE) |  | (0.8980) |  |  |
| (ěMedian) ˆ AI |  | 1.278 |  |  |
| (ěMedian) ˆ AI (SE) |  | (1.266) |  |  |
| Subsample | All | All | ( ěMedian) | ( ěMedian) |
| Observations | 634 | 634 | 317 | 317 |

**Panel Panel C: Discounting or Advertising?**

**Panel C: Discounting or Advertising?**
| Model: | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Constant | 45.71 ˚˚˚ | 39.10˚˚˚ | 39.10˚˚˚ | 52.20˚˚˚ |
| Constant (SE) | (2.811) | (3.919) | (3.919) | (3.974) |
| AI | 5.069 | 11.83 ˚˚ | 11.83˚˚ | -1.568 |
| AI (SE) | (3.970) | (5.566) | (5.566) | (5.631) |
| (ěMedian) |  | 13.10 ˚˚ |  |  |
| (ěMedian) (SE) |  | (5.582) |  |  |
| (ěMedian) ˆ AI |  | -13.40 ˚ |  |  |
| (ěMedian) ˆ AI (SE) |  | (7.918) |  |  |
| Subsample | All | All | ( ăMedian) | ( ěMedian) |
| Observations | 634 | 634 | 317 | 317 |

*Notes:* Dependent Variable: Thanks AI Mentor? (Panel A), Thanks ILO Guide? (Panel B), Discounts or Ads? (Panel C). Heteroskedasticity-robust standard-errors in parentheses. Signif. Codes: ***: 0.01, **: 0.05, *: 0.1. Panels A and B test whether business change text mentions using the AI assistant or business training guide via regular expressions. Panel C tests for mentions of discounting or advertising strategies.

### Table A8 (p. 76) — Regressions testing the heterogeneous impact of using the AI assistant on the usage of uncommon words in the entrepreneur’s description of their business changes.

Cells found on the page: 24/24 (table_cells).

| Model: | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Constant | 1.055 ˚˚˚ | 1.097˚˚˚ | 0.8569˚˚˚ | 1.136˚˚˚ |
| Constant (SE) | (0.0593) | (0.0766) | (0.0934) | (0.0668) |
| AI | 0.0953 ˚ | -0.0360 | -0.0148 | 0.1805 ˚˚˚ |
| AI (SE) | (0.0574) | (0.0815) | (0.0829) | (0.0686) |
| (ěMedian) |  | -0.0560 |  |  |
| (ěMedian) (SE) |  | (0.0867) |  |  |
| (ěMedian) ˆ AI |  | 0.2234 ˚ |  |  |
| (ěMedian) ˆ AI (SE) |  | (0.1160) |  |  |
| Subsample | All | All | ( ăMedian) | ( ąMedian) |
| Controls | Num. Words | Num. Words | Num. Words | Num. Words |
| Observations | 537 | 537 | 265 | 272 |

*Notes:* Dependent Variable: Num. Uncommon Words. Poisson regressions. Heteroskedasticity-robust standard-errors in parentheses. Signif. Codes: ***: 0.01, **: 0.05, *: 0.1. Poisson regressions showing high performers using AI employ more uncommon words when describing business changes. Examples of uncommon words include “detergent,” “headphones,” “peanut,” “rabbit,” and “uganda.” Common words include “advertising,” “customers,” “market,” “price,” and “vegetables.” Given that entrepreneurs who write more will mechanically have more uncommon words, we control for total number of words used. We also focus on the intensive margin, restricting our sample to entrepreneurs who use at least one word in their business changes text for which we can calculate whether it is uncommon or not.

### Table A9 (p. 77) — Example Business Changes Illustrating Semantic Differences from the Treatment Effect Embedding for High Performers

Cells found on the page: 7/7 (table_cells).

| Control Example | AI T reated Example |
|---|---|
| Food Example Similarity to high and low treatment effect embeddings: 3.67, 0.7 |  |
| Baking business. I’ve started baking honey filled muffins. Honey baked muffins. Home delivery of my products. Baking and supply of honey baked muffins. | Use of new technology of AI mentor. By doing more benchmarking on the competitors. Cooking oil, cereals. Use of AI mentor. |
| Bulk Example Similarity to high and low treatment effect embeddings: 3.5, 1.39 |  |
| Adding more products into the business. Delivering gas stove door to door. Oreo biscuits. Selling cakes in wholesale. Delivering. Refilling empty gas container. Delivering door to door. Advertising what am selling. The product is called bourbon. Delivering door to door services. | It has boost on sales and customer satisfaction. Improved on customer care skills after getting some tips and advice from AImentor and introduction of discounts to customers who purchased the products in bulk.These strategies have helped in customer loyalty. Introduction of groceries products into the business to reduce inconveniencies to my clients. Yes,it has attracted new customers hence increase in sales and profit in the business. Introduced a new product line i.e selling groceries to reduce inconvenience to my clients. |
| Power Example Similarity to high and low treatment effect embeddings: 3.32, -0.4 |  |
| I have started going to the customer instead of waiting for them to come to me. I have started selling hair bonnets. I have started a delivery service. Delivery of products to customers has really made a difference in my business. Making myself available at any time for customers. I’ve started selling hair bonnets. Delivery. | AI teachings. Not Applicable. Saloon. Barbering. Use of AI to give me advice when needed. I have inserted a small salon beside my cyber to get more customers and profit. Use of solar when there’s no electricity. Salon. A solon for women hair preparations. I got advice from AI mentor on other ways of getting power when there is electricity power black out. Having a salon in my barber shop and people being massaged after services. Selling magazines. Barbecue. Barbecue |
| Chicken 2 Example Similarity to high and low treatment effect embeddings: 2.92, 0.65 |  |
| Adverting my products. Cooking quality food. Cooking chapati. Delivering my products to customers. Advertising my business through online. Forming Whatsapp group for my costumers. Selling Githeri. Giving my customers carrier bags. Selling ready cooked Githeri which has attracted many people. Delivering. Advertising my products online. Selling coffee. Delivering my products. Selling coffee | Improving the quality of chicks in my chicken roster has brought high quality chicken to my folder. I can now sell a chick that used to go for kshs 150 at 250 to 300 and this is a very great opportunity for me. I ma grateful for the Chat AI. I have used WhatsApp regularly to get information about market and business ideas. I have bought new chicks that were recommended by whe WhatsApp AI. I have regularly used bottles to drip feed my chicks. Selling of broilers and chick mash has been of great impact to my business. I don’t rely on the chick and egg sales anymore, but get income from selling broilers and chick mash. Reducing slightly the prices of my commodities to help tilt the competition in my favour. I have started selling broilers and chick mash. Providing chick vaccination to farmers. |
| AI Market Research Example Similarity to high and low treatment effect embeddings: 2.64, -0.08 |  |
| Introduction of giids delivery. Initially, clients would pick their goods at the shop but now, they are delivered at their destinations t. Using Facebook ads to advertise the business. Initially i was selling cooking pots but i introduced other kitchen ware sets like cups and plates. Delivery of goods to customers. Engaging clients. Use of media in advertising. Male clothes. Delivery of products. | The incorporation of repairs in my shop has attracted more customers increasing both my income and sales. With the help of AI, I have been able to do more market research and discovered new ways of advertising my products. I have added cellphones, speakers and electric wires to my business. I have started electronics repairs e.g. Phones and Tvs alongside my business. The sale and refill of gas cylinders has really added a fortune to my operation. I have added the sale of Gas cylinders in my shop. I have started free delivery for Items worth 5000 and above. |

### Table A10 (p. 78) — Example Business Changes Illustrating Semantic Differences from the Treatment Effect Embedding for Low Performers

Cells found on the page: 7/7 (table_cells).

| Control Example | AI T reated Example |
|---|---|
| Lower Price Example Similarity to high and low treatment effect embeddings: 0.84, 3.75 |  |
| Increase in profit in the business. Sales of eggs. Marketing my goods online. Selling of clothes. Transport service. Selling of clothes. | Giving so offers by reducing the selling price. To advertise in social media. Increase of sales. Advertising on social media platforms. Oraimo brand charger. Giving offers to some products. |
| Marketing vs. ads Example Similarity to high and low treatment effect embeddings: 1.12, 3.33 |  |
| Online marketing. Getting to know what customers wants, precise record keeping and online marketing. Groceries. Cyber services. Reduced owing to reduce debts. Precise record keeping, balance sheet of the business. Cosmetics. Printing services. Marketing. Good marketing. Groceries. Providing loan at an interest. | Advertisement and discounts. Offering after sales service. Training of staff. Training of staff. Discounts. Offering discounts. |
| More price discounts Example Similarity to high and low treatment effect embeddings: -0.49, 2.65 |  |
| Budgeting and data keeping. Budgeting and data keeping. Fruits. Mpesa services. Increased profits because I can now manage cashflow appropriately without possible losses. Planning and budgeting. Maize. Mpesa services. Fruit selling.I introduced selling of gapes ,oranges at my shop and it’s adding up. Budgeting. Budgeting , planning , Recording. Mpesa services. | Posting online has brought more customers. A discount for items above ksh 1000. I started selling shoes in my clothes shop. Posting online my products. Afflicted customers. Afflicted customers. Mpesa alongside my shop. Discount for items above 1000. Offers for goods above 1500. Offers for goods above 1500. Selling shoes in my mtumba warehouse. Posting it on social media. Cereal outside my shop |
| Yet more ads and discounts 1 Example Similarity to high and low treatment effect embeddings: 0.45, 2.44 |  |
| Consulting my customers. grocery. selling groceries. using of technology. selling of cosmetics products. Cosmetics. perfumes,. Grocery. Cosmetic shop. dealings with cosmetics products. | Isuing discounts on some products. Painting my shop as advertising strategy. Discount. Packaging. |
| More free stuff Example Similarity to high and low treatment effect embeddings: -0.81, 2.37 |  |
| The mitumbas business. I have started selling materials for making vitenge. And including mitumbas. Inclusion of mitumba. To include selling shoes. Including mitumbas in my boutique. Bodaboda service. Including mitumbas in my business. Including mitumbas in shoes selling. Selling credit. Started layering poultry | The free delivery for my products is really working out for me. To work within the budget. I have tried the new enriched Amara oil. I have offered free delivery for my customers. Free delivery services to customers within range. I have offered free delivery for my clients. New Imperial leather for men. Hair dressing. It is a gaming house containing a play station 5 and XBox. Free delivery services to my customers. Free delivery services. New saving gel. Free delivery services. Rearing and selling chicken |

### Table A11 (p. 79) — Summary Statistics for the Aggregated Text Data. The Questions, Answers, and Business Changes Text are Concatenated into a Single “Blob” per Entrepreneur.

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Aggregated Substantive Business Questions**

**Panel A: Aggregated Substantive Business Questions**
| Entrepreneurs (≥Median) | Has Question(s)? | Average Num. W ords Sent to the AI | Std. Dev. Num. W ords Sent to the AI | Median Num. W ords Sent to the AI | Max Num. W ords Sent to the AI |
|---|---|---|---|---|---|
| 0 | 161 | 0.882 | 106 | 180 | 55 | 1,506 |
| 1 | 158 | 0.842 | 115 | 186 | 64 | 1,524 |

**Panel Panel B: Aggregated AI Generated Answers**

**Panel B: Aggregated AI Generated Answers**
| Entrepreneurs (≥Median) | Has Answer(s)? | Average Num. AI Generated W ords | Std. Dev. Num. AI Generated W ords | Median Num. AI Generated W ords | Max Num. AI Generated W ords |
|---|---|---|---|---|---|
| 0 | 161 | 0.888 | 2,740 | 6,352 | 1,125 | 64,554 |
| 1 | 158 | 0.842 | 2,077 | 3,026 | 972 | 19,207 |

**Panel Panel C: Aggregated Business Changes**

**Panel C: Aggregated Business Changes**
| AI | Entrepreneurs (≥Median) | Has T ext? | Average Num. W ords to Describe Changes | Std. Dev. Num. W ords to Describe Changes | Median Num. W ords to Describe Changes | Max Num. W ords to Describe Changes |
|---|---|---|---|---|---|---|
| 0 | 0 | 156 | 0.821 | 46.1 | 44.8 | 35.5 | 219 |
| 0 | 1 | 159 | 0.862 | 53.6 | 54.0 | 42 | 358 |
| 1 | 0 | 161 | 0.851 | 44.9 | 42.9 | 34 | 182 |
| 1 | 1 | 158 | 0.854 | 57.1 | 53.2 | 40 | 224 |

*Notes:* Panel A shows that low and high performers were equally likely to ask at least one question and that they sent in questions totalling roughly 110 words. Relative to A5 there are six fewer entrepreneurs who asked questions questions. Here we only analyze the 1,392 substantive business messages sent by entrepreneurs and for six participants we observe messages sent to the AI, but they were numeric or unintelligible fragments and so we lack the substantive text data we needed for our text analysis. Panel B shows that both groups received over 2,000 words worth of AI advice. Finally, Panel C shows that treated/control and low/high performers are equally likely to describe making a business change and that on average they use about 50 words to describe these changes.

### Figure 3 (p. 47) — Effects of the AI Assistant on Business Performance

The impact of access to the AI assistant on the standardized business performance index.

| label | value |
|---|---|
| A. Effect on full sample | 0.04 |
| B. Effect on initial low performers | -0.08 |
| C. Effect on initial high performers | 0.16 |
| D. Heterogeneous effect (C-B) | 0.23 |

Numbers found on the page: 4/4.

### Figure A10 (p. 67) — Distribution of Ten Topics Across Questions Sent to the AI Assistant.

Percentage of questions from each topic for below median low performers (red) and above median high performers (blue).

| label | value |
|---|---|
| Fraction from Topic (Red/Blue) | 19.09 |
| Fraction from Topic (Red/Blue) | 18 |
| Fraction from Topic (Red/Blue) | 15.65 |
| Fraction from Topic (Red/Blue) | 16.9 |
| Fraction from Topic (Red/Blue) | 11.27 |
| Fraction from Topic (Red/Blue) | 5.95 |
| Fraction from Topic (Red/Blue) | 3.44 |
| Fraction from Topic (Red/Blue) | 4.38 |
| Fraction from Topic (Red/Blue) | 3.6 |
| Fraction from Topic (Red/Blue) | 1.72 |
| Fraction from Topic (Red/Blue) | 18.86 |
| Fraction from Topic (Red/Blue) | 14.48 |
| Fraction from Topic (Red/Blue) | 17.13 |
| Fraction from Topic (Red/Blue) | 14.61 |
| Fraction from Topic (Red/Blue) | 9.96 |
| Fraction from Topic (Red/Blue) | 9.03 |
| Fraction from Topic (Red/Blue) | 5.98 |
| Fraction from Topic (Red/Blue) | 4.12 |
| Fraction from Topic (Red/Blue) | 3.05 |
| Fraction from Topic (Red/Blue) | 2.79 |

Numbers found on the page: 20/20.

### Numbers stated in the text

- p. 3 ✓ “While we are unable to reject the null hypothesis of no average treatment effect on firm revenues and profits, we find that the effect for entrepreneurs who were low-performing at baseline is nearly 0.25 standard deviations lower than for initial high performers.” — Heterogeneous treatment effect on low vs high performers
- p. 3 ✓ “Subsample analyses show that low performers did nearly 10% worse due to the AI assistant, whereas high performers may have benefited by over 15%.” — Subsample performance changes due to AI assistant
- p. 5 ✓ “In this paper, we explore the potential of AI to impact firm performance in a randomized controlled trial (RCT) with 640 Kenyan small business entrepreneurs, half of whom were randomly assigned to receive access to a GPT- 4-powered AI assistant over WhatsApp.” — Sample size and study design
- p. 5 ✓ “We estimate that the effect of treatment for entrepreneurs with below-median baseline performance (henceforth “low performers”) is nearly 0.25 standard deviations lower than for entrepreneurs with above- median baseline performance (“high performers”).” — Heterogeneous treatment effect
- p. 5 ✗ “Subsample analysis shows that receiving the AI assistant led to a nearly 10% decrease in performance for low performers, but that for high performers receiving the AI assistant may have caused a more than 15% increase in performance relative to the control.” — Subsample percentage impact
- p. 6 ✓ “Instead, we find that low and high performers selected and then implemented different aspects of the nearly two dozen suggestions that the average entrepreneur received from our AI assistant.” — Average number of AI suggestions received
- p. 7 ✓ “Noy and Zhang (2023) found that US white-collar workers who received generative AI training completed writing tasks approximately 40% faster while simultaneously improving output quality by 18%.” — Prior literature on AI productivity
- p. 7 ✓ “Similarly, Dell’Acqua et al. (2023) studied BCG consultants worldwide and showed that those with GPT-4 assistance developed strategic plans 25% faster and received 40% higher quality ratings—with particularly strong benefits for consultants who previously struggled with such tasks.” — Prior literature on AI strategy output
- p. 9 ✓ “Given that an estimated 85% of the world’s population resides outside developed economies, understanding how AI performs in these settings is crucial for assessing the technology’s broader economic potential.” — Population context for emerging markets
- p. 10 ✓ “Our study was carried out in the East African country of Kenya, where about 80% of employment takes place in the informal sector (Kenya National Bureau of Statistics, 2023).” — Informal sector employment in Kenya
- p. 10 ✓ “For instance, it was one of the first countries to have large-scale adoption of mobile money, with M-Pesa—launched in 2007—reaching more than 34 million average monthly users in 2024 (Safaricom PLC, 2024).” — M-Pesa usage in Kenya
- p. 10 ✓ “Kenya also has had one of the highest cell phone ownership rates in the region, with approximately 95% of adults owning a mobile phone (Kamau et al., 2024), most of whom use WhatsApp for text communication (Shengale, 2025).” — Cell phone ownership in Kenya
- p. 11 ✓ “This recruitment and screening process produced a final sample of 640 Kenya SMB entrepreneurs.” — Final sample size
- p. 11 ✓ “The sample is geographically diverse: participants came from 44 of Kenya’s 47 counties, with the largest shares from Nairobi (133), Kiambu (53), and Nakuru (47) (see Figure A1).” — Geographic distribution of the sample
- p. 11 ✓ “The median entrepreneur was 26 years old, and most had at least some college education, with only 10% reporting no college experience.” — Sample demographics
- p. 11 ✓ “Women made up 32% of the sample, consistent with lower rates of female business ownership in Kenya (The World Bank Group, 2018).” — Gender distribution of the sample
- p. 11 ✓ “The most common sectors in the sample were Food and Beverage (27%), Clothing (21%), and Agriculture (19%).” — Sector distribution of the sample
- p. 12 ✓ “The average pre-treatment monthly profit was about KSh 19,550, and reported monthly profits ranged from about KSh 2,650 at the 5th percentile to about KSh 55,100 at the 95th percentile.” — Pre-treatment monthly profits
- p. 12 ✓ “Of the 640 study participants, 11 attritted from the AI-assistant group and 7 from the control group.” — Attrition counts by group
- p. 12 ✓ “The 1.2 percentage point difference in response rates between the two conditions is not statistically significant (p = 0.35).” — Attrition rate difference
- p. 13 ✗ “We collected a total of 4,434 performance observations for each of the four business performance index components, of which 2,226 were from the AI-assistant condition and 2,208 were from the control group (summary statistics for the outcome variables are provided in Table A2).” — Total performance observations collected
- p. 16 ✓ “We find no statistically significant average treatment effect of access to the AI assistant on firm performance (winsorized at the 99% level) relative to control, as shown in Estimate A in Figure 3 and Table 1 (β = 0.04 standard deviations (sd), p = 0.34, 95% CI = [-0.05, 0.15]).” — Average treatment effect on firm performance
- p. 16 ✓ “For low performers, access to the AI assistant reduced average business performance relative to the control group ( β = - 0.08 s.d., p = 0.01, 95% CI = [-0.13, -0.03]).” — Treatment effect for low performers
- p. 16 ✓ “For example, Table A2 shows average monthly revenues are 51,392 Kenyan Shillings (USD $360.90) with a standard deviation of 59,353 Shillings.” — Average monthly revenues for control group
- p. 17 ✓ “Multiplying the standard deviation by our -0.08 s.d. estimate suggests that the AI assistant caused a drop of 4,748 Shillings ( $33.34) in revenue per month; a 9.2% relative decrease.” — Revenue drop for low performers
- p. 17 ✓ “For high performers, we find suggestive evidence that AI assistance improved performance relative to control ( β = 0.16 s.d., p = 0.07, 95% CI = [-0.02, 0.33]).” — Treatment effect for high performers
- p. 17 ✓ “Again we multiply the standard deviation of monthly revenue by our estimate, now a 0 .16 s.d. increase, which suggests that AI caused an increase of 9,496 Shillings (USD $66.69) in monthly revenue; a 18% relative increase.” — Revenue increase for high performers
- p. 17 ✓ “Initially, low-performing entrepreneurs experienced a 0.23 sd lower causal effect (p = 0.01, 95% CI = [-0.41, -0.05]) of the AI assistant compared to high performers.” — Difference in causal effect between low and high performers
- p. 18 ✓ “Across these specifications, our most conservative estimate of treatment effect heterogeneity is 0.18 s.d. (p < 0.05, 95% CI = [0.02, 0.34]).” — Conservative estimate of heterogeneous treatment effect
- p. 19 ✓ “First, to test for differences in the quantity and types of questions asked, we analyze the complete set of 4,810 messages sent by the 275 treated entrepreneurs who engaged with the AI assistant at least once (47 entrepreneurs simply never asked the AI a question).” — Number of messages sent by treated entrepreneurs
- p. 20 ✗ “Almost 90% of the entrepreneurs sent the AI at least one message with the average number sent being just over 17 messages.” — AI engagement rates
- p. 20 ✓ “Given that many messages are simple numeric follow-ups or fragments (e.g. pressing “3” to learn more about option 3 or a typed reply of “y”), we focus our text analysis on 1,392 substantive business messages that exclude numeric follow-ups, fragments, and non-business content as determined by an independent pair of human coders (see Appendix Subsection H.1 for a more detailed description of our text data).” — Number of substantive messages
- p. 20 ✓ “As depicted in Figure 2, our AI assistant typically provided three to five recommendations per response, with each entrepreneur receiving an average of nearly 24 such suggestions.” — Average recommendations received
- p. 21 ✓ “Here, we generate 3,072-dimensional embedding vectors for all text using OpenAI’s text-embedding-3-large model, a high-quality embedding model that provides robust semantic representations (OpenAI, 2024).” — Dimensionality of embeddings used
- p. 23 ✓ “Following Kuhn (2008), we fit models with 500 trees and a minimum node size of 1, then use 5-fold cross-validation within the training set to determine the optimal number of randomly sampled predictors.” — Random forest hyper-parameters
- p. 24 ✓ “Panel A of Table A5 shows that the two groups have a similar likelihood of sending at least one message (88.2% for low vs. 84.2% for high performers), ask similar numbers of questions (18.6 vs. 15.5 on average), pose a similar number of numeric follow-ups (5.34 vs. 4.57), and write questions of similar length (13.5 vs. 14.4 words).” — AI interaction differences by performance group
- p. 25 ✓ “Table 3 shows that our model achieves an accuracy of only 43.2% on the test set (p = 0.97, 95% CI = [0.34, 0.53]), which is not statistically distinguishable from the “no information” random-guess benchmark of 51.4% accuracy.” — Prediction accuracy for entrepreneur performance based on questions
- p. 25 ✓ “Panel B of Table A5 shows that low and high performers receive an average of 21.5 and 25.6 pieces of advice, respectively.” — Average advice received by group
- p. 25 ✓ “The median number of suggestions is also similar: 13 for low performers and 11 for high performers.” — Median advice received by group
- p. 28 ✓ “length of AI responses is nearly identical (168 words for low performers, 166 words for high performers” — Average AI response length by group
- p. 26 ✓ “The model achieves an accuracy of only 51.8% (Table 3; p = 0.54, 95% CI = [0.42, 0.61]), which is exactly the same as the “no information” random-guess benchmark of 51.8%.” — Prediction accuracy for performance based on AI responses
- p. 26 ✓ “Model 1 shows that a one standard deviation increase in a given AI advice embedding element correlates with a 0.26 standard deviation increase in the corresponding business changes embedding element ( p < 0.0001).” — Correlation between AI advice and business changes
- p. 27 ✓ “With this control, a one standard deviation increase in an AI advice embedding dimension leads to a 0.127 standard deviation increase in the same dimension for subsequent business changes ( p < 0.0001, 95% CI = [0.1073, 0.1475]).” — Causal effect of AI advice on business changes
- p. 28 ✓ “Model 3 in Table 3 predicts whether an entrepreneur is a low or high performer based solely on their business changes text, achieving 58.4% accuracy—significantly better than the 50.5% no-information benchmark (p = 0.012, 95% CI = [0.52, 0.65]).” — Predicting performance level from business changes text
- p. 28 ✓ “Model 4 shows we can also predict treatment status with 59.8% accuracy (p = 0.004, 95% CI = [0.53, 0.66]), indicating that treated entrepreneurs make different changes than control entrepreneurs.” — Predicting treatment status from business changes text
- p. 28 ✓ “Most tellingly, Model 5 simultaneously predicts both performance level and treatment status (four categories total), achieving 33.8% accuracy compared to a 25.4% baseline ( p = 0.004, 95% CI = [0.27, 0.41]).” — Predicting performance and treatment status together
- p. 30 ✓ “Panel A shows that treated entrepreneurs are 6.3 percentage points more likely to reference working with or learning from the AI assistant ( p < 0.0001, 95% CI = [3.336; 9.188]).” — Mentions of working with AI among treated group
- p. 30 ✓ “This effect is concentrated among high performers, where the increase is 10.8 percentage points ( p < 0.001), compared to a 1.8 point increase among low performers that is not statistically significant ( p = 0.19), with the between-group difference statistically significant at p < 0.01.” — AI references by performance subgroup
- p. 30 ✓ “Panel B provides direct evidence for our tailored implementation hypothesis: treated high performers use 20% more uncommon words than those in the control group ( p < 0.05, 95% CI = [1.04; 1.36]), consistent with more specific, tailored changes.” — Use of uncommon words by high performers
- p. 30 ✓ “Among low performers, 39% in the control group mention these strategies, compared to 51% in the treated group (a difference of 11.8 percentage points, p < 0.05, 95% CI = [0.8775; 22.78]).” — Use of discounting and advertising strategies among low performers
- p. 32 ✓ “However, this potential benefit comes with an important caveat: we find robust evidence that generative AI can significantly harm low-performing businesses, with the AI assistant leading to nearly 10% worse performance for this group.” — Negative performance impact for low-performing businesses

## c. The estimates mapped to the estimands

### E1 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 1, col (A) Full Sample, row AI | OLS controlling for pre-treatment performance, time FE, stratum FE, and double-LASSO covariates |  | 0.0 |  |  |  |  | 2514 | 0.04 | 0.04 | regression_coefficient | SDs | 0.05 | [-0.05, 0.15] | 0.34 |  |  | individual level | p. 52 ✓ “AI \| 0.04 \| -0.08** \| 0.16 : \| -0.07*” | p. 16 ✓ “We find no statistically significant average treatment effect of access to the AI assistant on firm performance (winsorized at the 99% level) relative to control, as shown in Estimate A in Figure 3 and Table 1 (β = 0.04 standard deviations (sd), p = 0.34, 95% CI = [-0.05, 0.15]).” |

*Why E1_1 is the main estimate:* This is the primary estimate for the average treatment effect of the AI assistant on the main performance index in the full sample.

### E2 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 1, col (B) Below Median, row AI | OLS controlling for pre-treatment performance, time FE, stratum FE, and double-LASSO covariates |  |  |  |  |  |  | 1251 | -0.08** | -0.08 | regression_coefficient | SDs | 0.03 | [-0.13, -0.03] | 0.01 | ** |  | individual level | p. 52 ✓ “AI \| 0.04 \| -0.08** \| 0.16 : \| -0.07*” | p. 16 ✓ “For low performers, access to the AI assistant reduced average business performance relative to the control group ( β = - 0.08 s.d., p = 0.01, 95% CI = [-0.13, -0.03]).” |

*Why E2_1 is the main estimate:* This is the primary estimate for the Below Median subgroup.

### E3 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Above Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 1, col (C) Above Median, row AI | OLS controlling for pre-treatment performance, time FE, stratum FE, and double-LASSO covariates |  |  |  |  |  |  | 1263 | 0.16 : | 0.16 | regression_coefficient | SDs | 0.09 | [-0.02, 0.33] | 0.07 | : |  | individual level | p. 52 ✓ “AI \| 0.04 \| -0.08** \| 0.16 : \| -0.07*” | p. 17 ✓ “For high performers, we find suggestive evidence that AI assistance improved performance relative to control ( β = 0.16 s.d., p = 0.07, 95% CI = [-0.02, 0.33]).” |

*Why E3_1 is the main estimate:* This is the primary estimate for the Above Median subgroup.

### E4 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Above vs Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 1, col (D) Full Sample, row AI ˆpě med.) | OLS interaction model controlling for pre-treatment performance, time FE, stratum FE, and double-LASSO covariates |  |  |  |  |  |  | 2514 | 0.23* | 0.23 | regression_coefficient | SDs | 0.09 |  | 0.01 | * |  | individual level | p. 52 ✓ “AI ˆpě med.) \|  \|  \|  \| 0.23*” | p. 17 ✓ “Initially, low-performing entrepreneurs experienced a 0.23 sd lower causal effect (p = 0.01, 95% CI = [-0.41, -0.05]) of the AI assistant compared to high performers.” |

*Why E4_1 is the main estimate:* This is the primary estimate for the heterogeneous treatment effect by baseline performance.

### E5 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Female.

*No estimate mapped.*

### E6 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Not female.

*No estimate mapped.*

### E7 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Female vs Not female.

*No estimate mapped.*

### E8 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Frequent ChatGPT.

*No estimate mapped.*

### E9 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Not frequent ChatGPT.

*No estimate mapped.*

### E10 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for Frequent vs Not frequent ChatGPT.

*No estimate mapped.*

### E11 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for completed all post-treatment surveys.

*No estimate mapped.*

### E12 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for completed all post-treatment surveys, Below Median.

*No estimate mapped.*

### E13 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for completed all post-treatment surveys, Above Median.

*No estimate mapped.*

### E14 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Business performance index, for completed all post-treatment surveys, Above vs Below Median.

*No estimate mapped.*

### E15 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Profit.

*No estimate mapped.*

### E16 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Profit, for Below Median.

*No estimate mapped.*

### E17 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Profit, for Above Median.

*No estimate mapped.*

### E18 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Profit, for Above vs Below Median.

*No estimate mapped.*

### E19 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Revenue.

*No estimate mapped.*

### E20 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Revenue, for Below Median.

*No estimate mapped.*

### E21 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Revenue, for Above Median.

*No estimate mapped.*

### E22 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Monthly Revenue, for Above vs Below Median.

*No estimate mapped.*

### E23 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Profit.

*No estimate mapped.*

### E24 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Profit, for Below Median.

*No estimate mapped.*

### E25 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Profit, for Above Median.

*No estimate mapped.*

### E26 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Profit, for Above vs Below Median.

*No estimate mapped.*

### E27 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Revenue.

*No estimate mapped.*

### E28 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Revenue, for Below Median.

*No estimate mapped.*

### E29 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Revenue, for Above Median.

*No estimate mapped.*

### E30 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Weekly Revenue, for Above vs Below Median.

*No estimate mapped.*

### E31 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Management Practices.

*No estimate mapped.*

### E32 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Management Practices, for Below Median.

*No estimate mapped.*

### E33 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Management Practices, for Above Median.

*No estimate mapped.*

### E34 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Time management.

*No estimate mapped.*

### E35 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Time management, for Below Median.

*No estimate mapped.*

### E36 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Time management, for Above Median.

*No estimate mapped.*

### E37 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Technology use.

*No estimate mapped.*

### E38 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Technology use, for Below Median.

*No estimate mapped.*

### E39 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Technology use, for Above Median.

*No estimate mapped.*

### E40 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Innovation.

*No estimate mapped.*

### E41 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Innovation, for Below Median.

*No estimate mapped.*

### E42 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Innovation, for Above Median.

*No estimate mapped.*

### E43 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Access stigma.

*No estimate mapped.*

### E44 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Access stigma, for Below Median.

*No estimate mapped.*

### E45 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Access stigma, for Above Median.

*No estimate mapped.*

### E46 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Accessibility & quality.

*No estimate mapped.*

### E47 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Accessibility & quality, for Below Median.

*No estimate mapped.*

### E48 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Accessibility & quality, for Above Median.

*No estimate mapped.*

### E49 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Relevance.

*No estimate mapped.*

### E50 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Relevance, for Below Median.

*No estimate mapped.*

### E51 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Info: Relevance, for Above Median.

*No estimate mapped.*

### E53 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Changes Text Has Text?, for Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_1 | main | Table 2, col (1) Changes Text Has Text? (OLS), row AI | OLS regression of text availability on treatment and performance |  | 0.8205 |  |  |  |  | 634 | 0.0304 | 0.0304 | regression_coefficient | proportion | 0.0418 |  |  |  |  |  | p. 53 ✓ “AI \| 0.0304 \| -0.0274 \|  \|  \|  \|  \|” |  |

*Why E53_1 is the main estimate:* Primary estimate of the effect on the outcome for below median sample in the mechanism table.

### E54 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Changes Text Has Text?, for Above vs Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_1 | main | Table 2, col (1) Changes Text Has Text? (OLS), row AI ˆ (ěMedian) | OLS regression of text availability on treatment and performance |  |  |  |  |  |  | 634 | -0.0376 | -0.0376 | regression_coefficient | proportion | 0.0574 |  |  |  |  |  | p. 53 ✓ “AI ˆ (ěMedian) \| -0.0376 \| 0.0896 \|  \|  \|  \|  \|” |  |

*Why E54_1 is the main estimate:* Interaction test for this outcome in the mechanism table.

### E55 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Changes Text Num. Word, for Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | Table 2, col (2) Changes Text Num. Word (Poisson), row AI | Poisson regression of text length on treatment and performance |  | 3.831 |  |  |  |  | 634 | -0.0274 | -0.0274 | regression_coefficient | log points | 0.1083 |  |  |  |  |  | p. 53 ✓ “AI \| 0.0304 \| -0.0274 \|  \|  \|  \|  \|” |  |

*Why E55_1 is the main estimate:* Primary estimate of the effect on the outcome for below median sample in the mechanism table.

### E56 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Changes Text Num. Word, for Above vs Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_1 | main | Table 2, col (2) Changes Text Num. Word (Poisson), row AI ˆ (ěMedian) | Poisson regression of text length on treatment and performance |  |  |  |  |  |  | 634 | 0.0896 | 0.0896 | regression_coefficient | log points | 0.1537 |  |  |  |  |  | p. 53 ✓ “AI ˆ (ěMedian) \| -0.0376 \| 0.0896 \|  \|  \|  \|  \|” |  |

*Why E56_1 is the main estimate:* Interaction test for this outcome in the mechanism table.

### E57 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the AI?.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_1 | main | Table A7, panel Panel A: Mentions the AI?, col (1), row AI | OLS regression testing heterogeneous impact |  | 0.6349 |  |  |  |  | 634 | 6.262 ˚˚˚ | 6.262 | regression_coefficient | percentage points | 1.49 | [3.336, 9.188] | 0.0001 | ˚˚˚ |  |  | p. 75 ✓ “AI \| 6.262 ˚˚˚ \| 1.843 \| 1.843 \| 10.76 ˚˚˚ \|” | p. 30 ✓ “Panel A shows that treated entrepreneurs are 6.3 percentage points more likely to reference working with or learning from the AI assistant ( p < 0.0001, 95% CI = [3.336; 9.188]).” |

*Why E57_1 is the main estimate:* Primary full sample estimate.

### E58 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the AI?, for Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_1 | main | Table A7, panel Panel A: Mentions the AI?, col (2), row AI | OLS regression testing heterogeneous impact |  | 0.641 |  |  |  |  | 634 | 1.843 | 1.843 | regression_coefficient | percentage points | 1.388 |  | 0.19 |  |  |  | p. 75 ✓ “AI \| 6.262 ˚˚˚ \| 1.843 \| 1.843 \| 10.76 ˚˚˚ \|” | p. 30 ✓ “This effect is concentrated among high performers... compared to a 1.8 point increase among low performers that is not statistically significant ( p = 0.19)...” |
| E58_2 | robustness | Table A7, panel Panel A: Mentions the AI?, col (3), row AI | OLS regression testing heterogeneous impact (split sample) |  | 0.641 |  |  |  |  | 317 | 1.843 | 1.843 | regression_coefficient | percentage points | 1.388 |  |  |  |  |  | p. 75 ✓ “AI \| 6.262 ˚˚˚ \| 1.843 \| 1.843 \| 10.76 ˚˚˚ \|” |  |

*Why E58_1 is the main estimate:* Primary estimate of the effect on below median sample from the fully interacted model.

### E59 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the AI?, for Above Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_1 | main | Table A7, panel Panel A: Mentions the AI?, col (4), row AI | OLS regression testing heterogeneous impact |  | 0.6289 |  |  |  |  | 317 | 10.76 ˚˚˚ | 10.76 | regression_coefficient | percentage points | 2.612 |  |  | ˚˚˚ |  |  | p. 75 ✓ “AI \| 6.262 ˚˚˚ \| 1.843 \| 1.843 \| 10.76 ˚˚˚ \|” | p. 30 ✓ “This effect is concentrated among high performers, where the increase is 10.8 percentage points ( p < 0.001)...” |

*Why E59_1 is the main estimate:* Primary estimate of the effect on above median sample.

### E60 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the AI?, for Above vs Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_1 | main | Table A7, panel Panel A: Mentions the AI?, col (2), row (ěMedian) ˆ AI | OLS regression testing heterogeneous impact |  |  |  |  |  |  | 634 | 8.920 ˚˚˚ | 8.92 | regression_coefficient | percentage points | 2.958 |  |  | ˚˚˚ |  |  | p. 75 ✓ “(ěMedian) ˆ AI \|  \| 8.920 ˚˚˚ \|  \|  \|” |  |

*Why E60_1 is the main estimate:* Interaction test for this outcome.

### E61 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the Business Guide?.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_1 | main | Table A7, panel Panel B: Mentions the Business Guide?, col (1), row AI | OLS regression testing heterogeneous impact |  | 0.6349 |  |  |  |  | 634 | -0.0080 | -0.008 | regression_coefficient | percentage points | 0.63 |  |  |  |  |  | p. 75 ✓ “AI \| -0.0080 \| -0.6410 \| -0.6410 \| 0.6369 \|” |  |

*Why E61_1 is the main estimate:* Primary full sample estimate.

### E62 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the Business Guide?, for Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_1 | main | Table A7, panel Panel B: Mentions the Business Guide?, col (2), row AI | OLS regression testing heterogeneous impact |  | 0.641 |  |  |  |  | 634 | -0.6410 | -0.641 | regression_coefficient | percentage points | 0.641 |  |  |  |  |  | p. 75 ✓ “AI \| -0.0080 \| -0.6410 \| -0.6410 \| 0.6369 \|” |  |
| E62_2 | robustness | Table A7, panel Panel B: Mentions the Business Guide?, col (3), row AI | OLS regression testing heterogeneous impact (split sample) |  | 0.641 |  |  |  |  | 317 | -0.6410 | -0.641 | regression_coefficient | percentage points | 0.641 |  |  |  |  |  | p. 75 ✓ “AI \| -0.0080 \| -0.6410 \| -0.6410 \| 0.6369 \|” |  |

*Why E62_1 is the main estimate:* Primary estimate of the effect on below median sample.

### E63 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the Business Guide?, for Above Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_1 | main | Table A7, panel Panel B: Mentions the Business Guide?, col (4), row AI | OLS regression testing heterogeneous impact |  | 0.6289 |  |  |  |  | 317 | 0.6369 | 0.6369 | regression_coefficient | percentage points | 1.092 |  |  |  |  |  | p. 75 ✓ “AI \| -0.0080 \| -0.6410 \| -0.6410 \| 0.6369 \|” |  |

*Why E63_1 is the main estimate:* Primary estimate of the effect on above median sample.

### E64 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Mentions the Business Guide?, for Above vs Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_1 | main | Table A7, panel Panel B: Mentions the Business Guide?, col (2), row (ěMedian) ˆ AI | OLS regression testing heterogeneous impact |  |  |  |  |  |  | 634 | 1.278 | 1.278 | regression_coefficient | percentage points | 1.266 |  |  |  |  |  | p. 75 ✓ “(ěMedian) ˆ AI \|  \| 1.278 \|  \|  \|” |  |

*Why E64_1 is the main estimate:* Interaction test for this outcome.

### E65 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Discounting or Advertising?.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_1 | main | Table A7, panel Panel C: Discounting or Advertising?, col (1), row AI | OLS regression testing heterogeneous impact |  | 45.71 |  |  |  |  | 634 | 5.069 | 5.069 | regression_coefficient | percentage points | 3.97 |  |  |  |  |  | p. 75 ✓ “AI \| 5.069 \| 11.83 ˚˚ \| 11.83˚˚ \| -1.568 \|” |  |

*Why E65_1 is the main estimate:* Primary full sample estimate.

### E66 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Discounting or Advertising?, for Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_1 | main | Table A7, panel Panel C: Discounting or Advertising?, col (2), row AI | OLS regression testing heterogeneous impact |  | 39.1 |  |  |  |  | 634 | 11.83 ˚˚ | 11.83 | regression_coefficient | percentage points | 5.566 | [0.8775, 22.78] | 0.05 | ˚˚ |  |  | p. 75 ✓ “AI \| 5.069 \| 11.83 ˚˚ \| 11.83˚˚ \| -1.568 \|” | p. 30 ✓ “Among low performers, 39% in the control group mention these strategies, compared to 51% in the treated group (a difference of 11.8 percentage points, p < 0.05, 95% CI = [0.8775; 22.78]).” |
| E66_2 | robustness | Table A7, panel Panel C: Discounting or Advertising?, col (3), row AI | OLS regression testing heterogeneous impact (split sample) |  | 39.1 |  |  |  |  | 317 | 11.83˚˚ | 11.83 | regression_coefficient | percentage points | 5.566 |  |  | ˚˚ |  |  | p. 75 ✓ “AI \| 5.069 \| 11.83 ˚˚ \| 11.83˚˚ \| -1.568 \|” |  |

*Why E66_1 is the main estimate:* Primary estimate of the effect on below median sample.

### E67 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Discounting or Advertising?, for Above Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_1 | main | Table A7, panel Panel C: Discounting or Advertising?, col (4), row AI | OLS regression testing heterogeneous impact |  | 52.2 |  |  |  |  | 317 | -1.568 | -1.568 | regression_coefficient | percentage points | 5.631 |  |  |  |  |  | p. 75 ✓ “AI \| 5.069 \| 11.83 ˚˚ \| 11.83˚˚ \| -1.568 \|” |  |

*Why E67_1 is the main estimate:* Primary estimate of the effect on above median sample.

### E68 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Discounting or Advertising?, for Above vs Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_1 | main | Table A7, panel Panel C: Discounting or Advertising?, col (2), row (ěMedian) ˆ AI | OLS regression testing heterogeneous impact |  |  |  |  |  |  | 634 | -13.40 ˚ | -13.4 | regression_coefficient | percentage points | 7.918 |  |  | ˚ |  |  | p. 75 ✓ “(ěMedian) ˆ AI \|  \| -13.40 ˚ \|  \|  \|” |  |

*Why E68_1 is the main estimate:* Interaction test for this outcome.

### E69 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Num. Uncommon Words.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_1 | main | Table A8, col (1), row AI | Poisson regression testing heterogeneous impact controlling for number of words |  | 1.055 |  |  |  |  | 537 | 0.0953 ˚ | 0.0953 | regression_coefficient | log points | 0.0574 |  |  | ˚ |  |  | p. 76 ✓ “AI \| 0.0953 ˚ \| -0.0360 \| -0.0148 \| 0.1805 ˚˚˚ \|” |  |

*Why E69_1 is the main estimate:* Primary full sample estimate.

### E70 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Num. Uncommon Words, for Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_1 | main | Table A8, col (2), row AI | Poisson regression testing heterogeneous impact controlling for number of words |  | 1.097 |  |  |  |  | 537 | -0.0360 | -0.036 | regression_coefficient | log points | 0.0815 |  |  |  |  |  | p. 76 ✓ “AI \| 0.0953 ˚ \| -0.0360 \| -0.0148 \| 0.1805 ˚˚˚ \|” |  |
| E70_2 | robustness | Table A8, col (3), row AI | Poisson regression testing heterogeneous impact controlling for number of words (split sample) |  | 0.8569 |  |  |  |  | 265 | -0.0148 | -0.0148 | regression_coefficient | log points | 0.0829 |  |  |  |  |  | p. 76 ✓ “AI \| 0.0953 ˚ \| -0.0360 \| -0.0148 \| 0.1805 ˚˚˚ \|” |  |

*Why E70_1 is the main estimate:* Primary estimate of the effect on below median sample.

### E71 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Num. Uncommon Words, for Above Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_1 | main | Table A8, col (4), row AI | Poisson regression testing heterogeneous impact controlling for number of words |  | 1.136 |  |  |  |  | 272 | 0.1805 ˚˚˚ | 0.1805 | regression_coefficient | log points | 0.0686 |  |  | ˚˚˚ |  |  | p. 76 ✓ “AI \| 0.0953 ˚ \| -0.0360 \| -0.0148 \| 0.1805 ˚˚˚ \|” | p. 30 ✓ “Panel B provides direct evidence for our tailored implementation hypothesis: treated high performers use 20% more uncommon words than those in the control group ( p < 0.05, 95% CI = [1.04; 1.36]).” |

*Why E71_1 is the main estimate:* Primary estimate of the effect on above median sample.

### E72 — In Running a business in Kenya, AI Business Assistant versus Business Training Guides on Num. Uncommon Words, for Above vs Below Median.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_1 | main | Table A8, col (2), row (ěMedian) ˆ AI | Poisson regression testing heterogeneous impact controlling for number of words |  |  |  |  |  |  | 537 | 0.2234 ˚ | 0.2234 | regression_coefficient | log points | 0.116 |  |  | ˚ |  |  | p. 76 ✓ “(ěMedian) ˆ AI \|  \| 0.2234 ˚ \|  \|  \|” |  |

*Why E72_1 is the main estimate:* Interaction test for this outcome.

### Estimands without a number

- E5: Figure A2 displays heterogeneous effects by gender graphically but lacks printed numbers for the estimates.
- E6: Figure A2 displays heterogeneous effects by gender graphically but lacks printed numbers for the estimates.
- E7: Figure A2 displays heterogeneous effects by gender graphically but lacks printed numbers for the estimates.
- E8: Figure A2 displays heterogeneous effects by prior ChatGPT use graphically but lacks printed numbers for the estimates.
- E9: Figure A2 displays heterogeneous effects by prior ChatGPT use graphically but lacks printed numbers for the estimates.
- E10: Figure A2 displays heterogeneous effects by prior ChatGPT use graphically but lacks printed numbers for the estimates.
- E11: Figure A3 displays robustness tests for survey completers graphically but prints no numbers.
- E12: Figure A3 displays robustness tests for survey completers graphically but prints no numbers.
- E13: Figure A3 displays robustness tests for survey completers graphically but prints no numbers.
- E14: Figure A3 displays robustness tests for survey completers graphically but prints no numbers.
- E15: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E16: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E17: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E18: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E19: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E20: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E21: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E22: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E23: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E24: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E25: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E26: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E27: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E28: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E29: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E30: Figure A5 and Figure A6 display effects on individual performance components graphically but print no numbers.
- E31: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E32: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E33: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E34: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E35: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E36: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E37: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E38: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E39: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E40: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E41: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E42: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E43: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E44: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E45: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E46: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E47: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E48: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E49: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E50: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.
- E51: Figure A8 displays effects on survey-based mechanisms graphically but lacks printed numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "meso" (p. 3 ✓) |
| research_design | "field_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "individual" (p. 17 ✓) |
| data_source | ["experimental_data", "worker_household_survey"] (p. 15 ✓) |
| period_start_year | 2023 (p. 11 ✓) |
| period_start_month | 5 |
| period_end_year | 2023 (p. 36 ✓) |
| period_end_month | 11 |
| sample_size | 640 (p. 11 ✓) |
| preregistered | "yes" (p. 15 ✓) |
| preregistration_id | "https://osf.io/64kws/files/osfstorage/64e386ae62e5ee196a3ab9c9" (p. 15 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 11 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Running a business in Kenya" |
| task_label | null (p. 3 ✓) |
| soc_major_group | "11" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "physical" (p. 11 ✓) |
| task_notes | "Participants carried out their general day-to-day operations and made business decisions over a five-month span, so this is classified as general work." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Business Training Guides" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 13 ✓) |
| sample_population | "Kenya SMB entrepreneurs" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Kenya"] (p. 10 ✓) |
| n_arm | 318 (p. 69 ✓) |
| arm_description | "access to a series of business training guides that were also sent over WhatsApp" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 15 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Business Assistant" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "Kenya SMB entrepreneurs" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Kenya"] (p. 10 ✓) |
| n_arm | 322 (p. 69 ✓) |
| arm_description | "access to the generative AI-powered business assistant" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 13 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| ai_use_required | "optional" (p. 19 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 52 result row(s) (24 reference-arm rows, 48 marked main). Quotes found: 125/125.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Business performance index | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, col (A) Full Sample, row AI |
| T1 | T1 | C | Business performance index | full sample |  | main | ✓ |  |  |  | 0.04 | 0.05 | 0.34 | Table 1, col (A) Full Sample, row AI |
| T1 | C |  | Business performance index | Below Median |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (B) Below Median, row AI |
| T1 | T1 | C | Business performance index | Below Median |  | main | ✓ |  |  |  | -0.08** | 0.03 | ** | Table 1, col (B) Below Median, row AI |
| T1 | C |  | Business performance index | Above Median |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (C) Above Median, row AI |
| T1 | T1 | C | Business performance index | Above Median |  | main | ✓ |  |  |  | 0.16 : | 0.09 | 0.07 | Table 1, col (C) Above Median, row AI |
| T1 | C |  | Business performance index | Above vs Below Median |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (D) Full Sample, row AI ˆpě med.) |
| T1 | T1 | C | Business performance index | Above vs Below Median |  | main | ✓ |  |  |  | 0.23* | 0.09 | * | Table 1, col (D) Full Sample, row AI ˆpě med.) |
| T1 | C |  | Changes Text Has Text? | Below Median |  | reference | ✓ |  | 0.8205 |  |  |  |  | Table 2, col (1) Changes Text Has Text? (OLS), row AI |
| T1 | T1 | C | Changes Text Has Text? | Below Median |  | main | ✓ |  |  |  | 0.0304 | 0.0418 |  | Table 2, col (1) Changes Text Has Text? (OLS), row AI |
| T1 | C |  | Changes Text Has Text? | Above vs Below Median |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1) Changes Text Has Text? (OLS), row AI ˆ (ěMedian) |
| T1 | T1 | C | Changes Text Has Text? | Above vs Below Median |  | main | ✓ |  |  |  | -0.0376 | 0.0574 |  | Table 2, col (1) Changes Text Has Text? (OLS), row AI ˆ (ěMedian) |
| T1 | C |  | Changes Text Num. Word | Below Median |  | reference | ✓ |  | 3.831 |  |  |  |  | Table 2, col (2) Changes Text Num. Word (Poisson), row AI |
| T1 | T1 | C | Changes Text Num. Word | Below Median |  | main | ✓ |  |  |  | -0.0274 | 0.1083 |  | Table 2, col (2) Changes Text Num. Word (Poisson), row AI |
| T1 | C |  | Changes Text Num. Word | Above vs Below Median |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2) Changes Text Num. Word (Poisson), row AI ˆ (ěMedian) |
| T1 | T1 | C | Changes Text Num. Word | Above vs Below Median |  | main | ✓ |  |  |  | 0.0896 | 0.1537 |  | Table 2, col (2) Changes Text Num. Word (Poisson), row AI ˆ (ěMedian) |
| T1 | C |  | Mentions the AI? | full sample |  | reference | ✓ |  | 0.6349 |  |  |  |  | Table A7, panel Panel A: Mentions the AI?, col (1), row AI |
| T1 | T1 | C | Mentions the AI? | full sample |  | main | ✓ |  |  |  | 6.262 ˚˚˚ | 1.49 | 0.0001 | Table A7, panel Panel A: Mentions the AI?, col (1), row AI |
| T1 | C |  | Mentions the AI? | Below Median |  | reference | ✓ |  | 0.641 |  |  |  |  | Table A7, panel Panel A: Mentions the AI?, col (2), row AI |
| T1 | T1 | C | Mentions the AI? | Below Median |  | main | ✓ |  |  |  | 1.843 | 1.388 | 0.19 | Table A7, panel Panel A: Mentions the AI?, col (2), row AI |
| T1 | T1 | C | Mentions the AI? | Below Median |  | robustness |  |  |  |  | 1.843 | 1.388 |  | Table A7, panel Panel A: Mentions the AI?, col (3), row AI |
| T1 | C |  | Mentions the AI? | Above Median |  | reference | ✓ |  | 0.6289 |  |  |  |  | Table A7, panel Panel A: Mentions the AI?, col (4), row AI |
| T1 | T1 | C | Mentions the AI? | Above Median |  | main | ✓ |  |  |  | 10.76 ˚˚˚ | 2.612 | ˚˚˚ | Table A7, panel Panel A: Mentions the AI?, col (4), row AI |
| T1 | C |  | Mentions the AI? | Above vs Below Median |  | reference | ✓ |  |  |  |  |  |  | Table A7, panel Panel A: Mentions the AI?, col (2), row (ěMedian) ˆ AI |
| T1 | T1 | C | Mentions the AI? | Above vs Below Median |  | main | ✓ |  |  |  | 8.920 ˚˚˚ | 2.958 | ˚˚˚ | Table A7, panel Panel A: Mentions the AI?, col (2), row (ěMedian) ˆ AI |
| T1 | C |  | Mentions the Business Guide? | full sample |  | reference | ✓ |  | 0.6349 |  |  |  |  | Table A7, panel Panel B: Mentions the Business Guide?, col (1), row AI |
| T1 | T1 | C | Mentions the Business Guide? | full sample |  | main | ✓ |  |  |  | -0.0080 | 0.63 |  | Table A7, panel Panel B: Mentions the Business Guide?, col (1), row AI |
| T1 | C |  | Mentions the Business Guide? | Below Median |  | reference | ✓ |  | 0.641 |  |  |  |  | Table A7, panel Panel B: Mentions the Business Guide?, col (2), row AI |
| T1 | T1 | C | Mentions the Business Guide? | Below Median |  | main | ✓ |  |  |  | -0.6410 | 0.641 |  | Table A7, panel Panel B: Mentions the Business Guide?, col (2), row AI |
| T1 | T1 | C | Mentions the Business Guide? | Below Median |  | robustness |  |  |  |  | -0.6410 | 0.641 |  | Table A7, panel Panel B: Mentions the Business Guide?, col (3), row AI |
| T1 | C |  | Mentions the Business Guide? | Above Median |  | reference | ✓ |  | 0.6289 |  |  |  |  | Table A7, panel Panel B: Mentions the Business Guide?, col (4), row AI |
| T1 | T1 | C | Mentions the Business Guide? | Above Median |  | main | ✓ |  |  |  | 0.6369 | 1.092 |  | Table A7, panel Panel B: Mentions the Business Guide?, col (4), row AI |
| T1 | C |  | Mentions the Business Guide? | Above vs Below Median |  | reference | ✓ |  |  |  |  |  |  | Table A7, panel Panel B: Mentions the Business Guide?, col (2), row (ěMedian) ˆ AI |
| T1 | T1 | C | Mentions the Business Guide? | Above vs Below Median |  | main | ✓ |  |  |  | 1.278 | 1.266 |  | Table A7, panel Panel B: Mentions the Business Guide?, col (2), row (ěMedian) ˆ AI |
| T1 | C |  | Discounting or Advertising? | full sample |  | reference | ✓ |  | 45.71 |  |  |  |  | Table A7, panel Panel C: Discounting or Advertising?, col (1), row AI |
| T1 | T1 | C | Discounting or Advertising? | full sample |  | main | ✓ |  |  |  | 5.069 | 3.97 |  | Table A7, panel Panel C: Discounting or Advertising?, col (1), row AI |
| T1 | C |  | Discounting or Advertising? | Below Median |  | reference | ✓ |  | 39.1 |  |  |  |  | Table A7, panel Panel C: Discounting or Advertising?, col (2), row AI |
| T1 | T1 | C | Discounting or Advertising? | Below Median |  | main | ✓ |  |  |  | 11.83 ˚˚ | 5.566 | 0.05 | Table A7, panel Panel C: Discounting or Advertising?, col (2), row AI |
| T1 | T1 | C | Discounting or Advertising? | Below Median |  | robustness |  |  |  |  | 11.83˚˚ | 5.566 | ˚˚ | Table A7, panel Panel C: Discounting or Advertising?, col (3), row AI |
| T1 | C |  | Discounting or Advertising? | Above Median |  | reference | ✓ |  | 52.2 |  |  |  |  | Table A7, panel Panel C: Discounting or Advertising?, col (4), row AI |
| T1 | T1 | C | Discounting or Advertising? | Above Median |  | main | ✓ |  |  |  | -1.568 | 5.631 |  | Table A7, panel Panel C: Discounting or Advertising?, col (4), row AI |
| T1 | C |  | Discounting or Advertising? | Above vs Below Median |  | reference | ✓ |  |  |  |  |  |  | Table A7, panel Panel C: Discounting or Advertising?, col (2), row (ěMedian) ˆ AI |
| T1 | T1 | C | Discounting or Advertising? | Above vs Below Median |  | main | ✓ |  |  |  | -13.40 ˚ | 7.918 | ˚ | Table A7, panel Panel C: Discounting or Advertising?, col (2), row (ěMedian) ˆ AI |
| T1 | C |  | Num. Uncommon Words | full sample |  | reference | ✓ |  | 1.055 |  |  |  |  | Table A8, col (1), row AI |
| T1 | T1 | C | Num. Uncommon Words | full sample |  | main | ✓ |  |  |  | 0.0953 ˚ | 0.0574 | ˚ | Table A8, col (1), row AI |
| T1 | C |  | Num. Uncommon Words | Below Median |  | reference | ✓ |  | 1.097 |  |  |  |  | Table A8, col (2), row AI |
| T1 | T1 | C | Num. Uncommon Words | Below Median |  | main | ✓ |  |  |  | -0.0360 | 0.0815 |  | Table A8, col (2), row AI |
| T1 | T1 | C | Num. Uncommon Words | Below Median |  | robustness |  |  |  |  | -0.0148 | 0.0829 |  | Table A8, col (3), row AI |
| T1 | C |  | Num. Uncommon Words | Above Median |  | reference | ✓ |  | 1.136 |  |  |  |  | Table A8, col (4), row AI |
| T1 | T1 | C | Num. Uncommon Words | Above Median |  | main | ✓ |  |  |  | 0.1805 ˚˚˚ | 0.0686 | ˚˚˚ | Table A8, col (4), row AI |
| T1 | C |  | Num. Uncommon Words | Above vs Below Median |  | reference | ✓ |  |  |  |  |  |  | Table A8, col (2), row (ěMedian) ˆ AI |
| T1 | T1 | C | Num. Uncommon Words | Above vs Below Median |  | main | ✓ |  |  |  | 0.2234 ˚ | 0.116 | ˚ | Table A8, col (2), row (ěMedian) ˆ AI |

### Checks: 37 failing, 103 warnings

- **fail** `tasks[0].results[5].effect:se` number_not_in_quote: se = 0.09 does not appear in its quote
- **fail** `tasks[0].results[7].effect:se` number_not_in_quote: se = 0.09 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 0.8205 does not appear in its quote
- **fail** `tasks[0].results[9].effect:se` number_not_in_quote: se = 0.0418 does not appear in its quote
- **fail** `tasks[0].results[11].effect:se` number_not_in_quote: se = 0.0574 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 3.831 does not appear in its quote
- **fail** `tasks[0].results[13].effect:se` number_not_in_quote: se = 0.1083 does not appear in its quote
- **fail** `tasks[0].results[15].effect:se` number_not_in_quote: se = 0.1537 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 0.6349 does not appear in its quote
- **fail** `tasks[0].results[17].effect:se` number_not_in_quote: se = 1.49 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 0.641 does not appear in its quote
- **fail** `tasks[0].results[19].effect:se` number_not_in_quote: se = 1.388 does not appear in its quote
- **fail** `tasks[0].results[20].effect:se` number_not_in_quote: se = 1.388 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 0.6289 does not appear in its quote
- **fail** `tasks[0].results[22].effect:se` number_not_in_quote: se = 2.612 does not appear in its quote
- **fail** `tasks[0].results[24].effect:se` number_not_in_quote: se = 2.958 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 0.6349 does not appear in its quote
- **fail** `tasks[0].results[26].effect:se` number_not_in_quote: se = 0.63 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 0.6289 does not appear in its quote
- **fail** `tasks[0].results[31].effect:se` number_not_in_quote: se = 1.092 does not appear in its quote
- **fail** `tasks[0].results[33].effect:se` number_not_in_quote: se = 1.266 does not appear in its quote
- **fail** `tasks[0].results[34].stats:mean` number_not_in_quote: mean = 45.71 does not appear in its quote
- **fail** `tasks[0].results[35].effect:se` number_not_in_quote: se = 3.97 does not appear in its quote
- **fail** `tasks[0].results[36].stats:mean` number_not_in_quote: mean = 39.1 does not appear in its quote
- **fail** `tasks[0].results[37].effect:se` number_not_in_quote: se = 5.566 does not appear in its quote
- **fail** `tasks[0].results[38].effect:se` number_not_in_quote: se = 5.566 does not appear in its quote
- **fail** `tasks[0].results[39].stats:mean` number_not_in_quote: mean = 52.2 does not appear in its quote
- **fail** `tasks[0].results[40].effect:se` number_not_in_quote: se = 5.631 does not appear in its quote
- **fail** `tasks[0].results[42].effect:se` number_not_in_quote: se = 7.918 does not appear in its quote
- **fail** `tasks[0].results[43].stats:mean` number_not_in_quote: mean = 1.055 does not appear in its quote
- **fail** `tasks[0].results[44].effect:se` number_not_in_quote: se = 0.0574 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 1.097 does not appear in its quote
- **fail** `tasks[0].results[46].effect:se` number_not_in_quote: se = 0.0815 does not appear in its quote
- **fail** `tasks[0].results[47].effect:se` number_not_in_quote: se = 0.0829 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 1.136 does not appear in its quote
- **fail** `tasks[0].results[49].effect:se` number_not_in_quote: se = 0.0686 does not appear in its quote
- **fail** `tasks[0].results[51].effect:se` number_not_in_quote: se = 0.116 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 2514 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 1251 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 1263 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 2514 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 634 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[11].effect:n_obs` n_not_in_quote: n_obs = 634 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 634 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:n_obs` n_not_in_quote: n_obs = 634 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[17].effect:n_obs` n_not_in_quote: n_obs = 634 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[19].effect:n_obs` n_not_in_quote: n_obs = 634 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[20].effect:n_obs` n_not_in_quote: n_obs = 317 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[22].effect:n_obs` n_not_in_quote: n_obs = 317 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[24].effect:n_obs` n_not_in_quote: n_obs = 634 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[26].effect:n_obs` n_not_in_quote: n_obs = 634 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[28].effect:n_obs` n_not_in_quote: n_obs = 634 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[29].effect:n_obs` n_not_in_quote: n_obs = 317 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[31].effect:n_obs` n_not_in_quote: n_obs = 317 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[33].effect:n_obs` n_not_in_quote: n_obs = 634 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[35].effect:n_obs` n_not_in_quote: n_obs = 634 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[37].effect:n_obs` n_not_in_quote: n_obs = 634 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[38].effect:n_obs` n_not_in_quote: n_obs = 317 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[40].effect:n_obs` n_not_in_quote: n_obs = 317 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[42].effect:n_obs` n_not_in_quote: n_obs = 634 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[44].effect:n_obs` n_not_in_quote: n_obs = 537 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[46].effect:n_obs` n_not_in_quote: n_obs = 537 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[47].effect:n_obs` n_not_in_quote: n_obs = 265 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[49].effect:n_obs` n_not_in_quote: n_obs = 272 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[51].effect:n_obs` n_not_in_quote: n_obs = 537 is not in the quote (counts are often stated elsewhere)
- **warn** `estimates[E1_1]` number_not_in_source_row: ci_high = 0.15 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E1_1]` number_not_in_source_row: p_value = 0.34 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E1_1]` number_not_in_source_row: mean_ref = 0.0 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E2_1]` number_not_in_source_row: ci_low = -0.13 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E2_1]` number_not_in_source_row: p_value = 0.01 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E3_1]` number_not_in_source_row: ci_low = -0.02 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E3_1]` number_not_in_source_row: ci_high = 0.33 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E4_1]` number_not_in_source_row: p_value = 0.01 is not in the cited row “AI ˆpě med.)” nor its SE row
- **warn** `estimates[E53_1]` number_not_in_source_row: mean_ref = 0.8205 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E55_1]` number_not_in_source_row: mean_ref = 3.831 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E57_1]` number_not_in_source_row: ci_low = 3.336 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E57_1]` number_not_in_source_row: ci_high = 9.188 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E57_1]` number_not_in_source_row: p_value = 0.0001 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E57_1]` number_not_in_source_row: mean_ref = 0.6349 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E58_1]` number_not_in_source_row: p_value = 0.19 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E58_1]` number_not_in_source_row: mean_ref = 0.641 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E58_2]` number_not_in_source_row: mean_ref = 0.641 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E59_1]` number_not_in_source_row: mean_ref = 0.6289 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E61_1]` number_not_in_source_row: mean_ref = 0.6349 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E63_1]` number_not_in_source_row: mean_ref = 0.6289 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E65_1]` number_not_in_source_row: mean_ref = 45.71 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E66_1]` number_not_in_source_row: ci_low = 0.8775 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E66_1]` number_not_in_source_row: ci_high = 22.78 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E66_1]` number_not_in_source_row: p_value = 0.05 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E66_1]` number_not_in_source_row: mean_ref = 39.1 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E66_2]` number_not_in_source_row: mean_ref = 39.1 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E67_1]` number_not_in_source_row: mean_ref = 52.2 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E69_1]` number_not_in_source_row: mean_ref = 1.055 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E70_1]` number_not_in_source_row: mean_ref = 1.097 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E70_2]` number_not_in_source_row: mean_ref = 0.8569 is not in the cited row “AI” nor its SE row
- **warn** `estimates[E71_1]` number_not_in_source_row: mean_ref = 1.136 is not in the cited row “AI” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[0]` exhibit_row_unreferenced: row “Constant” of Table 2 carries coefficients but no estimate cites it
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 18 of 18
- estimands: 71 in both runs, 0 only here, 0 only in r2
- estimates: 28 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 31 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.scale`: 'meso' by 2 of 3 readings; also micro (1)
- `study.unit_of_analysis`: 'firm' by 2 of 3 readings; also individual (1)
- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'worker_household_survey') (1)
