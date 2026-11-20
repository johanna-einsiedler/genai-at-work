# Split extraction, a trial — Adoption of Generative AI in the Workplace: Increasing and Shifting the Balance of Productivity and Communication Activity (86a666357ac1)

Four passes run 2026-11-20 03:33 with gemini-3.1-pro-preview, prompt version 2b9af957a9+c10c2460c9; 39,601 input and 10,918 output tokens, about $0.21. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Workplace application use | Employees performed their normal duties using Microsoft 365 applications (productivity tools like Word, Excel, PowerPoint, and communication tools like Outlook, Teams). Action counts and specific behaviors were tracked via digital trace data before and after Copilot enablement. | Knowledge workers across 11 international companies | p. 3 ✓ “The dataset tracks employee-trigger actions in communication tools (e.g., email, chat, video meetings) and productivity tools (e.g., document, spreadsheet, and presentation applications) before and after AI adoption.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (Later Adopters) | Did not have Copilot enabled during the 30-week observation window; enabled it later. | Matched knowledge workers |  |  | p. 10 ✓ “In the control groups, there are users who enabled Copilot after September 1, 2024, but had been in the company for the same amount of time as the treatment group.” |
| T1 | T1 |  |  | Copilot (>=100 uses) | Copilot enabled and used at least 100 times in the first 20 weeks | Knowledge workers | 7831 | p. 10 ✓ “7,831 users used Copilot more than 100 times in the first 20 weeks of adoption.” | p. 4 ✓ “The treatment group consists of users who enabled Copilot and used it at least 100 times during the enablement period.” |
| T2 | T1 |  |  | Copilot (>=200 uses) | Copilot enabled and used at least 200 times | Knowledge workers |  |  | p. 17 ✓ “with the treatment group defined as users who generated at least 200 Gen-AI inputs within the first 20 weeks of Gen-AI enablement” |
| T3 | T1 |  |  | Copilot (>=300 uses) | Copilot enabled and used at least 300 times | Knowledge workers |  |  | p. 17 ✓ “with the treatment group defined as users who generated at least 300 Gen-AI inputs within the first 20 weeks of Gen-AI enablement” |
| T4 | T1 |  |  | Copilot (>=400 uses) | Copilot enabled and used at least 400 times | Knowledge workers |  |  | p. 18 ✓ “with the treatment group defined as users who generated at least 400 Gen-AI inputs within the first 20 weeks of Gen-AI enablement” |
| T5 | T1 |  |  | Copilot (>=500 uses) | Copilot enabled and used at least 500 times | Knowledge workers |  |  | p. 18 ✓ “with the treatment group defined as users who generated at least 500 Gen-AI inputs within the first 20 weeks of Gen-AI enablement” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Productivity application action count | actions | up | performance | output_count | productivity_time | worker | internal action count data from productivity applications including Word, PowerPoint, Excel, Loop, and OneNote | p. 4 ✓ “productivity application actions significantly rise from Week 0 to Week 20 (compared to the control group) when treatment group users first adopt Copilot.” |
| O2 | Communication application action count | actions | up | performance | output_count | productivity_time | worker | internal action count data from communication applications including Outlook, Teams, and Streams | p. 10 ✓ “To quantify work-related action outcomes, we use internal action count data from two types of work applications: communication applications including Outlook, Teams, and Streams” |
| O3 | Productivity application use ratio | percentage | up | behaviour |  | task_shift | worker | calculated as the number of human actions in productivity apps divided by the total number of human actions in both productivity and communication apps | p. 4 ✓ “we compute the productivity application use ratio (mean = 22.8%, sd = 20.1%, max = 1, min = 0), which simply divides productivity application action count by the total action count” |
| O4 | Specific actions in Word (e.g., Paste, Open App) | actions | up | performance | output_count | productivity_time | worker | top 10 specific actions extracted from the internal action data | p. 6 ✓ “in Figure 3(A), we observe that the counts of nearly all specific actions increase in Word.” |
| O5 | Specific actions in Outlook (e.g., Organize, Read, Move) | actions | neutral | performance | output_count | productivity_time | worker | top 10 specific actions extracted from the internal action data for Outlook | p. 6 ✓ “we observe significant decreases in organizing and reading email, indicating a decrease in direct consumption of information” |
| O6 | Small group emails sent | emails | neutral | performance | output_count | productivity_time | worker | dataset that tracks emails sent with fewer than 10 recipients | p. 6 ✓ “there is a significant decrease in 4.7% (p <0.05) in the number of small group emails sent” |
| O7 | Unique users (recipients) | users | neutral | behaviour |  | other | worker | dataset that tracks emails sent with fewer than 10 recipients | p. 6 ✓ “1.6% (p<0.05) in the number of unique users, and 2.1% (p<0.05) in rounds of email conversation for users who use Copilot at least 100 times.” |
| O8 | Rounds of email conversation | rounds | neutral | performance | output_count | productivity_time | worker | dataset that tracks emails sent with fewer than 10 recipients | p. 6 ✓ “1.6% (p<0.05) in the number of unique users, and 2.1% (p<0.05) in rounds of email conversation for users who use Copilot at least 100 times.” |
| O9 | Relative increase in specific communication actions associated with Summarization prompt usage | percentage | neutral | behaviour |  | other | worker | relative increase in specific communication actions compared to the increase observed in a control group, correlated with AI inputs | p. 6 ✓ “Specifically, we conduct a correlation study to assess how the frequency of specific AI actions in Outlook (e.g., Summarize) relates to changes in specific Outlook behaviors” |
| O10 | Relative increase in specific communication actions associated with Suggested Replies prompt usage | percentage | neutral | behaviour |  | other | worker | relative increase in specific communication actions compared to the increase observed in a control group, correlated with AI inputs | p. 8 ✓ “(B) Association between suggested-reply prompt usage counts and the top five Outlook actions. Error bars represent 95% confidence intervals.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table S1, Figure 1, Figure 2 | In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Productivity application action count, for full sample. | p. 4 ✓ “Using a DiD design, we observe a 21.2% increase (p<0.05) weekly compared with propensity score-matched users who gain enablement after week 20, among users who used Copilot at least 100 times.” |
| E2 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table S2, Figure 2 | In Workplace application use, Copilot (>=200 uses) versus Control (Later Adopters) on Productivity application action count, for full sample. | p. 5 ✓ “users who adopt Copilot more than 100 to 500 times receive a 21.2% to 27.0% increase, respectively” |
| E3 | T1 | T3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table S3, Figure 2 | In Workplace application use, Copilot (>=300 uses) versus Control (Later Adopters) on Productivity application action count, for full sample. | p. 5 ✓ “(A) Percentage increase in human actions within productivity applications, conditional on users who used AI at least 100, 200, 300, 400, and 500 times.” |
| E4 | T1 | T4 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table S4, Figure 2 | In Workplace application use, Copilot (>=400 uses) versus Control (Later Adopters) on Productivity application action count, for full sample. | p. 18 ✓ “Table S4: OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using productivity application action count as the dependent variable” |
| E5 | T1 | T5 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table S5, Figure 2 | In Workplace application use, Copilot (>=500 uses) versus Control (Later Adopters) on Productivity application action count, for full sample. | p. 18 ✓ “Table S5: OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using productivity application action count as the dependent variable” |
| E6 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table S6, Figure 1, Figure 2 | In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Communication application action count, for full sample. | p. 4 ✓ “we see a 7.1% (p<0.05) weekly increase compared with users who gain enablement after week 20.” |
| E7 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table S7, Figure 2 | In Workplace application use, Copilot (>=200 uses) versus Control (Later Adopters) on Communication application action count, for full sample. | p. 5 ✓ “when Copilot use increases from 100 to 500 times, Copilot users receive a 7.1% to 13.0% increase” |
| E8 | T1 | T3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table S8, Figure 2 | In Workplace application use, Copilot (>=300 uses) versus Control (Later Adopters) on Communication application action count, for full sample. | p. 5 ✓ “(C) Percentage increase in human actions within communication applications, conditional on users who used AI at least 100, 200, 300, 400, and 500 times.” |
| E9 | T1 | T4 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table S9, Figure 2 | In Workplace application use, Copilot (>=400 uses) versus Control (Later Adopters) on Communication application action count, for full sample. | p. 20 ✓ “Table S9: OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using communication application action count as the dependent variable” |
| E10 | T1 | T5 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table S10, Figure 2 | In Workplace application use, Copilot (>=500 uses) versus Control (Later Adopters) on Communication application action count, for full sample. | p. 21 ✓ “Table S10: OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using communication application action count as the dependent variable” |
| E11 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table S11, Figure 1, Figure 2 | In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Productivity application use ratio, for full sample. | p. 5 ✓ “In the DiD model, we observe a 1.4% shift toward productivity action (see Table S11 in the SI).” |
| E12 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table S12, Figure 2 | In Workplace application use, Copilot (>=200 uses) versus Control (Later Adopters) on Productivity application use ratio, for full sample. | p. 5 ✓ “Altogether, the shift toward the productivity action ratio is from 1.4% to 2.1% (see Tables S11–S15 in the SI).” |
| E13 | T1 | T3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table S13, Figure 2 | In Workplace application use, Copilot (>=300 uses) versus Control (Later Adopters) on Productivity application use ratio, for full sample. | p. 5 ✓ “(B) Percentage increase in the Productivity App Use Ratio ... conditional on users who used AI at least 100, 200, 300, 400, and 500 times.” |
| E14 | T1 | T4 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table S14, Figure 2 | In Workplace application use, Copilot (>=400 uses) versus Control (Later Adopters) on Productivity application use ratio, for full sample. | p. 23 ✓ “Table S14: OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using the ratio of productivity application action count as the dependent variable” |
| E15 | T1 | T5 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table S15, Figure 2 | In Workplace application use, Copilot (>=500 uses) versus Control (Later Adopters) on Productivity application use ratio, for full sample. | p. 23 ✓ “Table S15: OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using the ratio of productivity application action count as the dependent variable” |
| E16 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Specific actions in Word (e.g., Paste, Open App), for full sample. | p. 7 ✓ “(A) Percentage increase in the top weekly actions in Word, representing changes in human activity within productivity applications. Error bars indicate 95% confidence intervals.” |
| E17 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Specific actions in Outlook (e.g., Organize, Read, Move), for full sample. | p. 7 ✓ “(B) Percentage increase in the top weekly actions in Outlook, representing changes in human activity within communication applications. Error bars indicate 95% confidence intervals.” |
| E18 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Small group emails sent, for full sample. | p. 7 ✓ “Percentage increase in weekly small-group email actions in Outlook, representing changes in human activity within communication applications.” |
| E19 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Unique users (recipients), for full sample. | p. 7 ✓ “We observe a significant decrease in small, group email activity, including the number of emails, recipients, and communication rounds–as well as a substantial reduction” |
| E20 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Rounds of email conversation, for full sample. | p. 7 ✓ “Figure 3: Case study on how specific human actions change after AI enablement. We observe a significant decrease in small, group email activity” |
| E21 | T1 | T1 vs C | O9 | full sample |  | association |  | Figure 4 | In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Relative increase in specific communication actions associated with Summarization prompt usage, for full sample. | p. 8 ✓ “(A) Association between summarization prompt usage counts and the top five Outlook actions. Error bars represent 95% confidence intervals.” |
| E22 | T1 | T1 vs C | O10 | full sample |  | association |  | Figure 4 | In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Relative increase in specific communication actions associated with Suggested Replies prompt usage, for full sample. | p. 8 ✓ “We examine two main AI functionalities: (1) automatically generated replies, which assist users in creating new information, and (2) summarization, which condenses existing information.” |

## b. The exhibits as printed

### Table S1 (p. 16) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using productivity application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:Productitity Application ActionCount | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 4.2004 | 0.013 | 323.729 | 0.000 | 4.175 | 4.226 |
| T enant1 | 2.2122 | 0.015 | 144.005 | 0.000 | 2.182 | 2.242 |
| T enant2 | 1.4142 | 0.018 | 78.241 | 0.000 | 1.379 | 1.450 |
| T enant3 | 0.6189 | 0.015 | 41.248 | 0.000 | 0.590 | 0.648 |
| T enant4 | 1.3089 | 0.014 | 92.692 | 0.000 | 1.281 | 1.337 |
| T enant5 | 2.1161 | 0.024 | 89.588 | 0.000 | 2.070 | 2.162 |
| T enant6 | 2.2670 | 0.013 | 177.127 | 0.000 | 2.242 | 2.292 |
| T enant7 | 1.4636 | 0.016 | 90.066 | 0.000 | 1.432 | 1.495 |
| T enant8 | 1.3904 | 0.014 | 99.437 | 0.000 | 1.363 | 1.418 |
| T enant9 | 1.8018 | 0.012 | 145.190 | 0.000 | 1.777 | 1.826 |
| T enant10 | 1.8695 | 0.014 | 131.215 | 0.000 | 1.842 | 1.897 |
| D | 0.2546 | 0.010 | 25.287 | 0.000 | 0.235 | 0.274 |
| T | 0.0543 | 0.012 | 4.552 | 0.000 | 0.031 | 0.078 |
| D T | 0.2127 | 0.012 | 17.488 | 0.000 | 0.189 | 0.237 |
| week | 0.0013 | 0.001 | 2.451 | 0.014 | 0.000 | 0.002 |
| No. Observations: | 473733 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 473718 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.102 | Adj. R-squared: | 0.102 | F-statistic: | 3856.0 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | -9.8727e+05 | AIC: | 1.975e+06 |  |
| BIC: | 1.975e+06 | Omnibus: | 105083.353 | Prob(Omnibus): | 0.000 |  |
| Skew: | -1.313 | Kurtosis: | 5.041 | Durbin-W atson: | 1.095 |  |
| Jarque-Bera (JB): | 218396.013 | Prob(JB): | 0.000 | Cond. No.: | 137 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 100 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S2 (p. 17) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using productivity application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:Productitity Application ActionCount | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 4.1810 | 0.017 | 241.363 | 0.000 | 4.147 | 4.215 |
| T enant1 | 2.2532 | 0.021 | 106.223 | 0.000 | 2.212 | 2.295 |
| T enant2 | 1.5253 | 0.031 | 49.658 | 0.000 | 1.465 | 1.585 |
| T enant3 | 0.7757 | 0.021 | 37.060 | 0.000 | 0.735 | 0.817 |
| T enant4 | 1.3975 | 0.019 | 72.725 | 0.000 | 1.360 | 1.435 |
| T enant5 | 2.2126 | 0.037 | 60.099 | 0.000 | 2.140 | 2.285 |
| T enant6 | 2.3170 | 0.017 | 137.700 | 0.000 | 2.284 | 2.350 |
| T enant7 | 1.5054 | 0.022 | 68.413 | 0.000 | 1.462 | 1.548 |
| T enant8 | 1.4344 | 0.019 | 75.156 | 0.000 | 1.397 | 1.472 |
| T enant9 | 1.8929 | 0.016 | 115.409 | 0.000 | 1.861 | 1.925 |
| T enant10 | 1.8767 | 0.019 | 97.075 | 0.000 | 1.839 | 1.915 |
| D | 0.2519 | 0.014 | 17.430 | 0.000 | 0.224 | 0.280 |
| T | 0.0358 | 0.017 | 2.091 | 0.037 | 0.002 | 0.069 |
| D T | 0.2542 | 0.017 | 14.554 | 0.000 | 0.220 | 0.288 |
| week | 0.0037 | 0.001 | 4.824 | 0.000 | 0.002 | 0.005 |
| No. Observations: | 226277 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 226262 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.114 | Adj. R-squared: | 0.114 | F-statistic: | 2088.0 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | -4.6990e+05 | AIC: | 9.398e+05 |  |
| BIC: | 9.400e+05 | Omnibus: | 52190.256 | Prob(Omnibus): | 0.000 |  |
| Skew: | -1.340 | Kurtosis: | 5.195 | Durbin-W atson: | 1.099 |  |
| Jarque-Bera (JB): | 113175.896 | Prob(JB): | 0.000 | Cond. No.: | 127 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 200 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S3 (p. 17) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using productivity application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:Productitity Application ActionCount | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 4.1897 | 0.022 | 189.558 | 0.000 | 4.146 | 4.233 |
| T enant1 | 2.2619 | 0.027 | 82.353 | 0.000 | 2.208 | 2.316 |
| T enant2 | 1.6935 | 0.046 | 36.942 | 0.000 | 1.604 | 1.783 |
| T enant3 | 0.7085 | 0.027 | 26.637 | 0.000 | 0.656 | 0.761 |
| T enant4 | 1.4255 | 0.024 | 58.871 | 0.000 | 1.378 | 1.473 |
| T enant5 | 2.3379 | 0.058 | 40.392 | 0.000 | 2.225 | 2.451 |
| T enant6 | 2.3439 | 0.021 | 110.668 | 0.000 | 2.302 | 2.385 |
| T enant7 | 1.5758 | 0.029 | 54.592 | 0.000 | 1.519 | 1.632 |
| T enant8 | 1.4407 | 0.024 | 59.125 | 0.000 | 1.393 | 1.488 |
| T enant9 | 1.8793 | 0.021 | 89.460 | 0.000 | 1.838 | 1.920 |
| T enant10 | 1.9123 | 0.025 | 75.556 | 0.000 | 1.863 | 1.962 |
| D | 0.2808 | 0.019 | 14.866 | 0.000 | 0.244 | 0.318 |
| T | 0.0289 | 0.022 | 1.289 | 0.197 | -0.015 | 0.073 |
| D T | 0.2534 | 0.023 | 11.098 | 0.000 | 0.209 | 0.298 |
| week | 0.0046 | 0.001 | 4.570 | 0.000 | 0.003 | 0.007 |
| No. Observations: | 133456 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 133441 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.123 | Adj. R-squared: | 0.123 | F-statistic: | 1341.0 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | -2.7768e+05 | AIC: | 5.554e+05 |  |
| BIC: | 5.555e+05 | Omnibus: | 30788.623 | Prob(Omnibus): | 0.000 |  |
| Skew: | -1.342 | Kurtosis: | 5.187 | Durbin-W atson: | 1.086 |  |
| Jarque-Bera (JB): | 66633.487 | Prob(JB): | 0.000 | Cond. No.: | 129 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 300 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S4 (p. 18) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using productivity application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:Productitity Application ActionCount | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 4.1763 | 0.026 | 158.358 | 0.000 | 4.125 | 4.228 |
| T enant1 | 2.3110 | 0.033 | 69.070 | 0.000 | 2.245 | 2.377 |
| T enant2 | 1.8697 | 0.060 | 31.028 | 0.000 | 1.752 | 1.988 |
| T enant3 | 0.7110 | 0.032 | 22.172 | 0.000 | 0.648 | 0.774 |
| T enant4 | 1.4375 | 0.029 | 48.960 | 0.000 | 1.380 | 1.495 |
| T enant5 | 2.4374 | 0.078 | 31.247 | 0.000 | 2.285 | 2.590 |
| T enant6 | 2.3152 | 0.025 | 92.589 | 0.000 | 2.266 | 2.364 |
| T enant7 | 1.5896 | 0.036 | 44.713 | 0.000 | 1.520 | 1.659 |
| T enant8 | 1.4298 | 0.030 | 48.249 | 0.000 | 1.372 | 1.488 |
| T enant9 | 1.9028 | 0.025 | 75.926 | 0.000 | 1.854 | 1.952 |
| T enant10 | 1.9888 | 0.031 | 64.443 | 0.000 | 1.928 | 2.049 |
| D | 0.2966 | 0.024 | 12.561 | 0.000 | 0.250 | 0.343 |
| T | 0.0270 | 0.028 | 0.962 | 0.336 | -0.028 | 0.082 |
| D T | 0.2731 | 0.029 | 9.568 | 0.000 | 0.217 | 0.329 |
| week | 0.0059 | 0.001 | 4.699 | 0.000 | 0.003 | 0.008 |
| No. Observations: | 87407 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 87392 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.132 | Adj. R-squared: | 0.132 | F-statistic: | 950.7 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | -1.8288e+05 | AIC: | 3.658e+05 |  |
| BIC: | 3.659e+05 | Omnibus: | 19787.534 | Prob(Omnibus): | 0.000 |  |
| Skew: | -1.327 | Kurtosis: | 5.122 | Durbin-W atson: | 1.070 |  |
| Jarque-Bera (JB): | 42036.421 | Prob(JB): | 0.000 | Cond. No.: | 129 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 400 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S5 (p. 18) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using productivity application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:Productitity Application ActionCount | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 4.2202 | 0.032 | 131.692 | 0.000 | 4.157 | 4.283 |
| T enant1 | 2.3425 | 0.041 | 57.130 | 0.000 | 2.262 | 2.423 |
| T enant2 | 1.8124 | 0.080 | 22.522 | 0.000 | 1.655 | 1.970 |
| T enant3 | 0.7317 | 0.039 | 18.834 | 0.000 | 0.656 | 0.808 |
| T enant4 | 1.3777 | 0.035 | 39.535 | 0.000 | 1.309 | 1.446 |
| T enant5 | 2.4929 | 0.092 | 27.234 | 0.000 | 2.313 | 2.672 |
| T enant6 | 2.3039 | 0.030 | 76.921 | 0.000 | 2.245 | 2.363 |
| T enant7 | 1.6128 | 0.047 | 34.541 | 0.000 | 1.521 | 1.704 |
| T enant8 | 1.5502 | 0.037 | 42.414 | 0.000 | 1.479 | 1.622 |
| T enant9 | 1.9005 | 0.030 | 62.374 | 0.000 | 1.841 | 1.960 |
| T enant10 | 1.9124 | 0.037 | 51.127 | 0.000 | 1.839 | 1.986 |
| D | 0.2692 | 0.028 | 9.562 | 0.000 | 0.214 | 0.324 |
| T | 0.0194 | 0.033 | 0.579 | 0.563 | -0.046 | 0.085 |
| D T | 0.2703 | 0.034 | 7.941 | 0.000 | 0.204 | 0.337 |
| week | 0.0053 | 0.002 | 3.509 | 0.000 | 0.002 | 0.008 |
| No. Observations: | 61375 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 61360 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.127 | Adj. R-squared: | 0.127 | F-statistic: | 638.8 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | -1.2835e+05 | AIC: | 2.567e+05 |  |
| BIC: | 2.569e+05 | Omnibus: | 14510.173 | Prob(Omnibus): | 0.000 |  |
| Skew: | -1.365 | Kurtosis: | 5.246 | Durbin-W atson: | 1.069 |  |
| Jarque-Bera (JB): | 31957.309 | Prob(JB): | 0.000 | Cond. No.: | 131 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 500 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S6 (p. 19) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using communication application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:Communication Application ActionCount | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 8.0868 | 0.007 | 1229.850 | 0.000 | 8.074 | 8.100 |
| T enant1 | -0.2121 | 0.008 | -27.201 | 0.000 | -0.227 | -0.197 |
| T enant2 | -0.2991 | 0.009 | -32.508 | 0.000 | -0.317 | -0.281 |
| T enant3 | -0.9319 | 0.008 | -122.351 | 0.000 | -0.947 | -0.917 |
| T enant4 | -0.7450 | 0.007 | -104.456 | 0.000 | -0.759 | -0.731 |
| T enant5 | -0.3554 | 0.012 | -29.629 | 0.000 | -0.379 | -0.332 |
| T enant6 | -0.4618 | 0.006 | -71.122 | 0.000 | -0.475 | -0.449 |
| T enant7 | -0.1690 | 0.008 | -20.534 | 0.000 | -0.185 | -0.153 |
| T enant8 | -0.4402 | 0.007 | -61.917 | 0.000 | -0.454 | -0.426 |
| T enant9 | -0.0608 | 0.006 | -9.651 | 0.000 | -0.073 | -0.048 |
| T enant10 | -0.1989 | 0.007 | -27.512 | 0.000 | -0.213 | -0.185 |
| D | 0.0934 | 0.005 | 18.316 | 0.000 | 0.083 | 0.103 |
| T | -0.0093 | 0.006 | -1.535 | 0.125 | -0.021 | 0.003 |
| D T | 0.0711 | 0.006 | 11.528 | 0.000 | 0.059 | 0.083 |
| week | -0.0089 | 0.000 | -32.589 | 0.000 | -0.009 | -0.008 |
| No. Observations: | 474471 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 474456 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.080 | Adj. R-squared: | 0.080 | F-statistic: | 2966.0 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | -6.6722e+05 | AIC: | 1.334e+06 |  |
| BIC: | 1.335e+06 | Omnibus: | 283450.705 | Prob(Omnibus): | 0.000 |  |
| Skew: | -2.638 | Kurtosis: | 16.189 | Durbin-W atson: | 1.033 |  |
| Jarque-Bera (JB): | 3989180.034 | Prob(JB): | 0.000 | Cond. No.: | 137 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 100 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S7 (p. 19) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using communication application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:Communication Application ActionCount | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 8.0934 | 0.009 | 923.365 | 0.000 | 8.076 | 8.111 |
| T enant1 | -0.2109 | 0.011 | -19.631 | 0.000 | -0.232 | -0.190 |
| T enant2 | -0.2382 | 0.016 | -15.272 | 0.000 | -0.269 | -0.208 |
| T enant3 | -0.9030 | 0.011 | -85.133 | 0.000 | -0.924 | -0.882 |
| T enant4 | -0.7479 | 0.010 | -77.231 | 0.000 | -0.767 | -0.729 |
| T enant5 | -0.2710 | 0.019 | -14.507 | 0.000 | -0.308 | -0.234 |
| T enant6 | -0.4449 | 0.009 | -52.173 | 0.000 | -0.462 | -0.428 |
| T enant7 | -0.1815 | 0.011 | -16.293 | 0.000 | -0.203 | -0.160 |
| T enant8 | -0.4226 | 0.010 | -43.555 | 0.000 | -0.442 | -0.404 |
| T enant9 | -0.0472 | 0.008 | -5.674 | 0.000 | -0.063 | -0.031 |
| T enant10 | -0.2126 | 0.010 | -21.695 | 0.000 | -0.232 | -0.193 |
| D | 0.0936 | 0.007 | 12.816 | 0.000 | 0.079 | 0.108 |
| T | -0.0092 | 0.009 | -1.057 | 0.291 | -0.026 | 0.008 |
| D T | 0.0923 | 0.009 | 10.442 | 0.000 | 0.075 | 0.110 |
| week | -0.0095 | 0.000 | -24.205 | 0.000 | -0.010 | -0.009 |
| No. Observations: | 226742 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 226727 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.081 | Adj. R-squared: | 0.081 | F-statistic: | 1428.0 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | -3.1685e+05 | AIC: | 6.337e+05 |  |
| BIC: | 6.339e+05 | Omnibus: | 138253.059 | Prob(Omnibus): | 0.000 |  |
| Skew: | -2.696 | Kurtosis: | 16.651 | Durbin-W atson: | 1.056 |  |
| Jarque-Bera (JB): | 2035259.083 | Prob(JB): | 0.000 | Cond. No.: | 127 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 200 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S8 (p. 20) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using communication application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:Communication Application ActionCount | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 8.0672 | 0.011 | 727.073 | 0.000 | 8.045 | 8.089 |
| T enant1 | -0.2038 | 0.014 | -14.749 | 0.000 | -0.231 | -0.177 |
| T enant2 | -0.1779 | 0.023 | -7.671 | 0.000 | -0.223 | -0.132 |
| T enant3 | -0.8371 | 0.013 | -62.591 | 0.000 | -0.863 | -0.811 |
| T enant4 | -0.6754 | 0.012 | -55.768 | 0.000 | -0.699 | -0.652 |
| T enant5 | -0.2232 | 0.029 | -7.657 | 0.000 | -0.280 | -0.166 |
| T enant6 | -0.3997 | 0.011 | -37.542 | 0.000 | -0.421 | -0.379 |
| T enant7 | -0.1057 | 0.014 | -7.294 | 0.000 | -0.134 | -0.077 |
| T enant8 | -0.3963 | 0.012 | -32.227 | 0.000 | -0.420 | -0.372 |
| T enant9 | 0.0000 | 0.011 | 0.000 | 1.000 | -0.021 | 0.021 |
| T enant10 | -0.1564 | 0.013 | -12.283 | 0.000 | -0.181 | -0.131 |
| D | 0.1017 | 0.009 | 10.725 | 0.000 | 0.083 | 0.120 |
| T | -0.0168 | 0.011 | -1.491 | 0.136 | -0.039 | 0.005 |
| D T | 0.1117 | 0.011 | 9.742 | 0.000 | 0.089 | 0.134 |
| week | -0.0102 | 0.001 | -20.114 | 0.000 | -0.011 | -0.009 |
| No. Observations: | 133743 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 133728 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.081 | Adj. R-squared: | 0.081 | F-statistic: | 842.9 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | -1.8648e+05 | AIC: | 3.730e+05 |  |
| BIC: | 3.731e+05 | Omnibus: | 79574.794 | Prob(Omnibus): | 0.000 |  |
| Skew: | -2.629 | Kurtosis: | 16.038 | Durbin-W atson: | 1.059 |  |
| Jarque-Bera (JB): | 1101348.527 | Prob(JB): | 0.000 | Cond. No.: | 129 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 300 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S9 (p. 20) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using communication application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:Communication Application ActionCount | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 8.0964 | 0.013 | 615.100 | 0.000 | 8.071 | 8.122 |
| T enant1 | -0.2677 | 0.017 | -15.990 | 0.000 | -0.301 | -0.235 |
| T enant2 | -0.2278 | 0.030 | -7.524 | 0.000 | -0.287 | -0.168 |
| T enant3 | -0.8897 | 0.016 | -55.456 | 0.000 | -0.921 | -0.858 |
| T enant4 | -0.7961 | 0.015 | -54.535 | 0.000 | -0.825 | -0.767 |
| T enant5 | -0.2320 | 0.039 | -5.936 | 0.000 | -0.309 | -0.155 |
| T enant6 | -0.4378 | 0.013 | -34.999 | 0.000 | -0.462 | -0.413 |
| T enant7 | -0.1565 | 0.018 | -8.803 | 0.000 | -0.191 | -0.122 |
| T enant8 | -0.4244 | 0.015 | -28.488 | 0.000 | -0.454 | -0.395 |
| T enant9 | -0.0195 | 0.013 | -1.554 | 0.120 | -0.044 | 0.005 |
| T enant10 | -0.1655 | 0.015 | -10.719 | 0.000 | -0.196 | -0.135 |
| D | 0.1253 | 0.012 | 10.632 | 0.000 | 0.102 | 0.148 |
| T | -0.0239 | 0.014 | -1.708 | 0.088 | -0.051 | 0.004 |
| D T | 0.1289 | 0.014 | 9.034 | 0.000 | 0.101 | 0.157 |
| week | -0.0103 | 0.001 | -16.285 | 0.000 | -0.012 | -0.009 |
| No. Observations: | 87614 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 87599 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.095 | Adj. R-squared: | 0.095 | F-statistic: | 656.1 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | -1.2276e+05 | AIC: | 2.456e+05 |  |
| BIC: | 2.457e+05 | Omnibus: | 52408.313 | Prob(Omnibus): | 0.000 |  |
| Skew: | -2.645 | Kurtosis: | 16.117 | Durbin-W atson: | 1.056 |  |
| Jarque-Bera (JB): | 730301.113 | Prob(JB): | 0.000 | Cond. No.: | 129 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 400 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S10 (p. 21) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using communication application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:Communication Application ActionCount | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 8.0994 | 0.016 | 511.181 | 0.000 | 8.068 | 8.130 |
| T enant1 | -0.2769 | 0.020 | -13.616 | 0.000 | -0.317 | -0.237 |
| T enant2 | -0.2718 | 0.040 | -6.785 | 0.000 | -0.350 | -0.193 |
| T enant3 | -0.8548 | 0.019 | -44.408 | 0.000 | -0.893 | -0.817 |
| T enant4 | -0.7937 | 0.017 | -46.249 | 0.000 | -0.827 | -0.760 |
| T enant5 | -0.2586 | 0.045 | -5.687 | 0.000 | -0.348 | -0.169 |
| T enant6 | -0.4163 | 0.015 | -28.050 | 0.000 | -0.445 | -0.387 |
| T enant7 | -0.1877 | 0.023 | -8.108 | 0.000 | -0.233 | -0.142 |
| T enant8 | -0.3958 | 0.018 | -21.732 | 0.000 | -0.432 | -0.360 |
| T enant9 | -0.0455 | 0.015 | -3.013 | 0.003 | -0.075 | -0.016 |
| T enant10 | -0.1254 | 0.019 | -6.757 | 0.000 | -0.162 | -0.089 |
| D | 0.1352 | 0.014 | 9.708 | 0.000 | 0.108 | 0.162 |
| T | -0.0143 | 0.017 | -0.864 | 0.388 | -0.047 | 0.018 |
| D T | 0.1307 | 0.017 | 7.758 | 0.000 | 0.098 | 0.164 |
| week | -0.0114 | 0.001 | -15.293 | 0.000 | -0.013 | -0.010 |
| No. Observations: | 61553 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 61538 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.093 | Adj. R-squared: | 0.093 | F-statistic: | 453.3 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | -8.5626e+04 | AIC: | 1.713e+05 |  |
| BIC: | 1.714e+05 | Omnibus: | 35829.497 | Prob(Omnibus): | 0.000 |  |
| Skew: | -2.574 | Kurtosis: | 15.434 | Durbin-W atson: | 1.083 |  |
| Jarque-Bera (JB): | 464516.219 | Prob(JB): | 0.000 | Cond. No.: | 131 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 500 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S11 (p. 21) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using the ratio of productivity application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:productivity application action count ratio | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 0.0647 | 0.001 | 65.270 | 0.000 | 0.063 | 0.067 |
| T enant1 | 0.1733 | 0.001 | 147.654 | 0.000 | 0.171 | 0.176 |
| T enant2 | 0.1110 | 0.001 | 80.329 | 0.000 | 0.108 | 0.114 |
| T enant3 | 0.0993 | 0.001 | 86.518 | 0.000 | 0.097 | 0.102 |
| T enant4 | 0.1450 | 0.001 | 134.791 | 0.000 | 0.143 | 0.147 |
| T enant5 | 0.2041 | 0.002 | 113.147 | 0.000 | 0.201 | 0.208 |
| T enant6 | 0.2079 | 0.001 | 212.472 | 0.000 | 0.206 | 0.210 |
| T enant7 | 0.1164 | 0.001 | 93.793 | 0.000 | 0.114 | 0.119 |
| T enant8 | 0.1351 | 0.001 | 126.480 | 0.000 | 0.133 | 0.137 |
| T enant9 | 0.1186 | 0.001 | 125.053 | 0.000 | 0.117 | 0.120 |
| T enant10 | 0.1332 | 0.001 | 122.362 | 0.000 | 0.131 | 0.135 |
| D | 0.0025 | 0.001 | 3.217 | 0.001 | 0.001 | 0.004 |
| T | 0.0034 | 0.001 | 3.720 | 0.000 | 0.002 | 0.005 |
| D T | 0.0144 | 0.001 | 15.456 | 0.000 | 0.013 | 0.016 |
| week | 0.0007 | 4.11e-05 | 18.214 | 0.000 | 0.001 | 0.001 |
| No. Observations: | 473763 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 473748 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.109 | Adj. R-squared: | 0.109 | F-statistic: | 4148.0 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | 2.3105e+05 | AIC: | -4.621e+05 |  |
| BIC: | -4.619e+05 | Omnibus: | 24773.080 | Prob(Omnibus): | 0.000 |  |
| Skew: | 0.559 | Kurtosis: | 2.667 | Durbin-W atson: | 0.949 |  |
| Jarque-Bera (JB): | 26877.700 | Prob(JB): | 0.000 | Cond. No.: | 137 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 100 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S12 (p. 22) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using the ratio of productivity application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:productivity application action count ratio | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 0.0624 | 0.001 | 46.973 | 0.000 | 0.060 | 0.065 |
| T enant1 | 0.1766 | 0.002 | 108.575 | 0.000 | 0.173 | 0.180 |
| T enant2 | 0.1141 | 0.002 | 48.358 | 0.000 | 0.109 | 0.119 |
| T enant3 | 0.1076 | 0.002 | 66.911 | 0.000 | 0.104 | 0.111 |
| T enant4 | 0.1533 | 0.001 | 104.248 | 0.000 | 0.150 | 0.156 |
| T enant5 | 0.1973 | 0.003 | 69.856 | 0.000 | 0.192 | 0.203 |
| T enant6 | 0.2063 | 0.001 | 159.759 | 0.000 | 0.204 | 0.209 |
| T enant7 | 0.1226 | 0.002 | 72.598 | 0.000 | 0.119 | 0.126 |
| T enant8 | 0.1397 | 0.001 | 95.480 | 0.000 | 0.137 | 0.143 |
| T enant9 | 0.1246 | 0.001 | 99.027 | 0.000 | 0.122 | 0.127 |
| T enant10 | 0.1331 | 0.001 | 89.765 | 0.000 | 0.130 | 0.136 |
| D | 0.0036 | 0.001 | 3.235 | 0.001 | 0.001 | 0.006 |
| T | 0.0022 | 0.001 | 1.668 | 0.095 | -0.000 | 0.005 |
| D T | 0.0166 | 0.001 | 12.411 | 0.000 | 0.014 | 0.019 |
| week | 0.0009 | 5.93e-05 | 14.631 | 0.000 | 0.001 | 0.001 |
| No. Observations: | 226179 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 226164 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.120 | Adj. R-squared: | 0.120 | F-statistic: | 2206.0 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | 1.1106e+05 | AIC: | -2.221e+05 |  |
| BIC: | -2.219e+05 | Omnibus: | 11314.016 | Prob(Omnibus): | 0.000 |  |
| Skew: | 0.537 | Kurtosis: | 2.648 | Durbin-W atson: | 0.962 |  |
| Jarque-Bera (JB): | 12016.577 | Prob(JB): | 0.000 | Cond. No.: | 127 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 200 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S13 (p. 22) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using the ratio of productivity application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:productivity application action count ratio | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 0.0659 | 0.002 | 38.931 | 0.000 | 0.063 | 0.069 |
| T enant1 | 0.1772 | 0.002 | 84.245 | 0.000 | 0.173 | 0.181 |
| T enant2 | 0.1224 | 0.004 | 34.814 | 0.000 | 0.116 | 0.129 |
| T enant3 | 0.0972 | 0.002 | 47.601 | 0.000 | 0.093 | 0.101 |
| T enant4 | 0.1477 | 0.002 | 79.812 | 0.000 | 0.144 | 0.151 |
| T enant5 | 0.2116 | 0.004 | 47.743 | 0.000 | 0.203 | 0.220 |
| T enant6 | 0.2058 | 0.002 | 126.794 | 0.000 | 0.203 | 0.209 |
| T enant7 | 0.1174 | 0.002 | 53.058 | 0.000 | 0.113 | 0.122 |
| T enant8 | 0.1395 | 0.002 | 74.772 | 0.000 | 0.136 | 0.143 |
| T enant9 | 0.1226 | 0.002 | 76.237 | 0.000 | 0.119 | 0.126 |
| T enant10 | 0.1255 | 0.002 | 64.782 | 0.000 | 0.122 | 0.129 |
| D | 0.0035 | 0.001 | 2.418 | 0.016 | 0.001 | 0.006 |
| T | 0.0014 | 0.002 | 0.812 | 0.417 | -0.002 | 0.005 |
| D T | 0.0198 | 0.002 | 11.322 | 0.000 | 0.016 | 0.023 |
| week | 0.0008 | 7.75e-05 | 10.617 | 0.000 | 0.001 | 0.001 |
| No. Observations: | 133340 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 133325 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.129 | Adj. R-squared: | 0.129 | F-statistic: | 1406.0 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | 6.5160e+04 | AIC: | -1.303e+05 |  |
| BIC: | -1.301e+05 | Omnibus: | 6474.973 | Prob(Omnibus): | 0.000 |  |
| Skew: | 0.530 | Kurtosis: | 2.659 | Durbin-W atson: | 0.965 |  |
| Jarque-Bera (JB): | 6892.922 | Prob(JB): | 0.000 | Cond. No.: | 129 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 300 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S14 (p. 23) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using the ratio of productivity application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:productivity application action count ratio | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 0.0629 | 0.002 | 31.389 | 0.000 | 0.059 | 0.067 |
| T enant1 | 0.1858 | 0.003 | 73.197 | 0.000 | 0.181 | 0.191 |
| T enant2 | 0.1527 | 0.005 | 33.325 | 0.000 | 0.144 | 0.162 |
| T enant3 | 0.0992 | 0.002 | 40.627 | 0.000 | 0.094 | 0.104 |
| T enant4 | 0.1501 | 0.002 | 67.554 | 0.000 | 0.146 | 0.154 |
| T enant5 | 0.2294 | 0.006 | 38.715 | 0.000 | 0.218 | 0.241 |
| T enant6 | 0.2055 | 0.002 | 108.146 | 0.000 | 0.202 | 0.209 |
| T enant7 | 0.1186 | 0.003 | 43.844 | 0.000 | 0.113 | 0.124 |
| T enant8 | 0.1418 | 0.002 | 62.973 | 0.000 | 0.137 | 0.146 |
| T enant9 | 0.1266 | 0.002 | 66.531 | 0.000 | 0.123 | 0.130 |
| T enant10 | 0.1338 | 0.002 | 57.065 | 0.000 | 0.129 | 0.138 |
| D | 0.0049 | 0.002 | 2.718 | 0.007 | 0.001 | 0.008 |
| T | 0.0023 | 0.002 | 1.080 | 0.280 | -0.002 | 0.006 |
| D T | 0.0211 | 0.002 | 9.718 | 0.000 | 0.017 | 0.025 |
| week | 0.0008 | 9.61e-05 | 8.479 | 0.000 | 0.001 | 0.001 |
| No. Observations: | 87364 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 87349 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.141 | Adj. R-squared: | 0.140 | F-statistic: | 1021.0 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | 4.2387e+04 | AIC: | -8.474e+04 |  |
| BIC: | -8.460e+04 | Omnibus: | 4143.583 | Prob(Omnibus): | 0.000 |  |
| Skew: | 0.530 | Kurtosis: | 2.681 | Durbin-W atson: | 0.963 |  |
| Jarque-Bera (JB): | 4455.120 | Prob(JB): | 0.000 | Cond. No.: | 129 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 400 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Table S15 (p. 23) — OLS regression with Results from the Difference-in-Differences design and Ordinary Least Squares regression, using the ratio of productivity application action count as the dependent variable and enablement/adoption of AI tools as the key independent variable.

Cells found on the page: 60/60 (table_cells).

| Dep. V ariable:productivity application action count ratio | coef | std err | t | P>|t| | [0.025 | 0.975] |
|---|---|---|---|---|---|---|
| Intercept | 0.0613 | 0.002 | 25.316 | 0.000 | 0.057 | 0.066 |
| T enant1 | 0.1977 | 0.003 | 63.730 | 0.000 | 0.192 | 0.204 |
| T enant2 | 0.1556 | 0.006 | 25.520 | 0.000 | 0.144 | 0.168 |
| T enant3 | 0.1039 | 0.003 | 35.300 | 0.000 | 0.098 | 0.110 |
| T enant4 | 0.1445 | 0.003 | 55.113 | 0.000 | 0.139 | 0.150 |
| T enant5 | 0.1997 | 0.007 | 28.815 | 0.000 | 0.186 | 0.213 |
| T enant6 | 0.2069 | 0.002 | 91.408 | 0.000 | 0.203 | 0.211 |
| T enant7 | 0.1116 | 0.004 | 31.486 | 0.000 | 0.105 | 0.119 |
| T enant8 | 0.1488 | 0.003 | 53.872 | 0.000 | 0.143 | 0.154 |
| T enant9 | 0.1298 | 0.002 | 56.398 | 0.000 | 0.125 | 0.134 |
| T enant10 | 0.1257 | 0.003 | 44.443 | 0.000 | 0.120 | 0.131 |
| D | 0.0055 | 0.002 | 2.599 | 0.009 | 0.001 | 0.010 |
| T | 0.0015 | 0.003 | 0.594 | 0.552 | -0.003 | 0.006 |
| D T | 0.0214 | 0.003 | 8.310 | 0.000 | 0.016 | 0.026 |
| week | 0.0008 | 0.000 | 6.920 | 0.000 | 0.001 | 0.001 |
| No. Observations: | 61409 | Model: | OLS | Method: | Least Squares |  |
| Df Residuals: | 61394 | Df Model: | 14 | Covariance Type: | nonrobust |  |
| R-squared: | 0.143 | Adj. R-squared: | 0.143 | F-statistic: | 732.4 |  |
| Prob (F-statistic): | 0.000 | Log-Likelihood: | 30114.0 | AIC: | -6.020e+04 |  |
| BIC: | -6.006e+04 | Omnibus: | 2826.570 | Prob(Omnibus): | 0.000 |  |
| Skew: | 0.521 | Kurtosis: | 2.687 | Durbin-W atson: | 0.968 |  |
| Jarque-Bera (JB): | 3033.781 | Prob(JB): | 0.000 | Cond. No.: | 131 |  |

*Notes:* The sample includes only human-triggered actions (AI-triggered actions excluded). In the model, D denotes the treatment indicator (with the treatment group defined as users who generated at least 500 Gen-AI inputs within the first 20 weeks of Gen-AI enablement), T denotes the post-enablement time period, and D×T represents the treatment effect. week corresponds to the number of weeks relative to the enablement event.

### Figure 1 (p. 3) — Figure 1: Human actions in productivity applications show much greater gains when compared to communication applications. (A) Temporal trend of human actions in productivity apps (including Word, Excel, and PowerPoint)–showing average weekly actions and 95% confidence intervals for 10 weeks before and 20 weeks after AI enablement. The action count is normalized by converting it to percentiles. (B) Temporal trend of human actions in communication apps (including Outlook and Teams)–showing average weekly actions and 95% confidence intervals for 10 weeks before and 20 weeks after AI enablement. The action count is normalized by converting it to percentiles. (C) Ratio of productivity app use over time, calculated as the number of human actions in productivity apps divided by the total number of human actions in both productivity and communication apps.

Temporal trends of human actions in productivity and communication applications before and after AI enablement.

### Figure 2 (p. 5) — Figure 2: Human actions across productivity and communication applications increase as users engage more frequently with AI tools at work. (A) Percentage increase in human actions within productivity applications, conditional on users who used AI at least 100, 200, 300, 400, and 500 times. Error bars represent 95% confidence intervals. (B) Percentage increase in the Productivity App Use Ratio, defined as human actions in productivity applications divided by the total human actions in productivity and communication applications, conditional on users who used AI at least 100, 200, 300, 400, and 500 times. Error bars represent 95% confidence intervals. (C) Percentage increase in human actions within communication applications, conditional on users who used AI at least 100, 200, 300, 400, and 500 times. Error bars represent 95% confidence intervals.

Percentage increase in human actions in productivity and communication apps conditionally on different levels of AI usage.

### Figure 3 (p. 7) — Figure 3: Case study on how specific human actions change after AI enablement. We observe a significant decrease in small, group email activity, including the number of emails, recipients, and communication rounds–as well as a substantial reduction in overall email consumption. (A) Percentage increase in the top weekly actions in Word, representing changes in human activity within productivity applications. Error bars indicate 95% confidence intervals. (B) Percentage increase in the top weekly actions in Outlook, representing changes in human activity within communication applications. Error bars indicate 95% confidence intervals. (C) Percentage increase in weekly small-group email actions in Outlook, representing changes in human activity within communication applications. Error bars indicate 95% confidence intervals.

Changes in specific human actions in Word and Outlook after AI enablement.

### Figure 4 (p. 8) — Figure 4: Case study on how specific email actions relate to different functions of AI use. We examine two main AI functionalities: (1) automatically generated replies, which assist users in creating new information, and (2) summarization, which condenses existing information. (A) Association between summarization prompt usage counts and the top five Outlook actions. Error bars represent 95% confidence intervals.(B) Association between suggested-reply prompt usage counts and the top five Outlook actions. Error bars represent 95% confidence intervals.

Association between specific email actions and AI functionalities such as summarization and suggested replies.

### Numbers stated in the text

- p. 4 ✓ “We first conduct a model-free descriptive analysis by comparing the average number of user-initiated actions (which exclude AI-triggered actions) in productivity and communication applications over two periods: 10 weeks before and 20 weeks after Copilot enablement.” — periods before and after Copilot enablement
- p. 4 ✓ “The treatment group consists of users who enabled Copilot and used it at least 100 times during the enablement period.” — definition of the treatment group AI usage threshold
- p. 4 ✓ “For comparison, we also present results for a control group of users who enabled Copilot after our observation window (post-20 weeks).” — definition of the control group
- p. 4 ✓ “Figure 1(A) indicates that productivity application actions significantly rise from Week 0 to Week 20 (compared to the control group) when treatment group users first adopt Copilot.” — period of rise in productivity actions
- p. 4 ✓ “Using a DiD design, we observe a 21.2% increase (p<0.05) weekly compared with propensity score-matched users who gain enablement after week 20, among users who used Copilot at least 100 times.” — weekly increase in productivity application actions
- p. 4 ✓ “In Figure 1(B), while we do not observe clear evidence when comparing the treatment and control groups before and after the adoption of AI, in the DiD design, we see a 7.1% (p<0.05) weekly increase compared with users who gain enablement after week 20.” — weekly increase in communication application actions
- p. 4 ✓ “In the model-free evidence, we also observe a decrease in both the treatment and control groups in weeks 5 and 15.” — weeks with observed decrease in actions
- p. 4 ✓ “Putting it all together, we observe a significant gain in productivity adoption actions and a mild gain in communication actions (21.2% vs 7.1%), which indicates a shift toward productivity actions (see Tables S1 and S6 in the SI).” — comparison of gains in productivity vs communication actions
- p. 4 ✓ “To do this, we compute the productivity application use ratio (mean = 22.8%, sd = 20.1%, max = 1, min = 0), which simply divides productivity application action count by the total action count that includes both productivity and communication app actions.” — descriptive statistics of productivity application use ratio
- p. 5 ✓ “In the DiD model, we observe a 1.4% shift toward productivity action (see Table S11 in the SI).” — shift toward productivity action
- p. 5 ✓ “While the increase in this measurement seems small, our baseline action in communication is much higher; on average, weekly communication app actions is 2.43 times larger than productivity app actions.” — ratio of communication to productivity app actions
- p. 5 ✓ “To test this, we conduct a Difference-in-Differences analysis by filtering users who used Copilot at least 100, 200, 300, 400, or 500 times within the first 20 weeks after enablement.” — AI usage thresholds for filtering users
- p. 5 ✓ “Figure 2(A) shows that we observe a significant increase: users who adopt Copilot more than 100 to 500 times receive a 21.2% to 27.0% increase, respectively (see Tables S1–S5 in the SI).” — increase in productivity actions by AI usage level
- p. 5 ✓ “Like the increase in productivity actions, this happens at a similar rate: when Copilot use increases from 100 to 500 times, Copilot users receive a 7.1% to 13.0% increase (see Tables S6–S10 in the SI).” — increase in communication actions by AI usage level
- p. 5 ✓ “Altogether, the shift toward the productivity action ratio is from 1.4% to 2.1% (see Tables S11–S15 in the SI).” — shift toward productivity action ratio by AI usage level
- p. 6 ✓ “We primarily look at Word, PowerPoint, and Excel for productivity applications, as they represent 94.6% of total productivity actions with better data quality.” — percentage of total productivity actions
- p. 6 ✓ “We consider Outlook and Teams, which represent the two primary types of communication channels and also represent 99.1% of communication applications actions.” — percentage of total communication applications actions
- p. 6 ✓ “We retrieved the top 10 specific actions for each application and conducted a DiD analysis similar to the previous analysis, changing the outcome variable to the gain in specific actions (e.g., use of the “Reply All” function in Outlook), in order to better understand AI adoption and its impact on particular user behaviors.” — number of specific actions retrieved per application
- p. 6 ✓ “For example, the adoption of AI leads to a 4.4% increase in Paste (p<0.05) and 7.1% in Open App (p<0.05), both of which indicate working more in the application.” — increases in specific actions in Word
- p. 6 ✓ “However, at the same time, we observe significant decreases in organizing and reading email, indicating a decrease in direct consumption of information by 5.5% (p<0.05) and a decrease in managing mail (moving mail) by 7% (p<0.05).” — decreases in direct consumption of information and managing mail
- p. 6 ✓ “We access a different dataset that tracks emails sent with fewer than 10 recipients (we focus on this group of users to avoid counting emails without meaningful information, such as large group emails).” — threshold for number of recipients in tracked emails
- p. 6 ✓ “After the adoption of AI, while we observe no significant effect (p<0.05) in total emails sent (including all group emails or calendar invites), there is a significant decrease in 4.7% (p <0.05) in the number of small group emails sent, 1.6% (p<0.05) in the number of unique users, and 2.1% (p<0.05) in rounds of email conversation for users who use Copilot at least 100 times.” — decreases in small group email activity metrics
- p. 6 ✓ “We retrieve data labeled by the product partner and determine the top five uses of prompts in communication, including summarizing, suggested replies, elaboration, coaching, and chat window.” — number of top uses of prompts in communication
- p. 10 ✓ “We consider 11 international companies across different industries, collectively employing more than 10,000 employees, with at least 1,000 Copilot licenses enabled between weeks 10 and 15.” — sample of companies and employees
- p. 10 ✓ “Due to data restrictions, our analysis covers the period from January 2024 to September 2024.” — observation period
- p. 10 ✓ “In total, we have 40,164 users who are enabled during this time, and 7,831 users used Copilot more than 100 times in the first 20 weeks of adoption.” — sample size of enabled users and heavy Copilot users
- p. 10 ✓ “Using this framework, we can track work actions 10 weeks before and 20 weeks after the adoption of Copilot.” — tracking periods before and after AI adoption
- p. 10 ✓ “In the control groups, there are users who enabled Copilot after September 1, 2024, but had been in the company for the same amount of time as the treatment group.” — definition of control group based on enablement date
- p. 10 ✓ “We retain employees with recorded work activity in at least 25 of the 30 observed weeks.” — filtering condition for retaining employees based on activity
- p. 10 ✓ “Among the retained employees, 97.16% have recorded work activity in all 30 weeks.” — percentage of retained employees active in all observed weeks
- p. 10 ✓ “The primary applications used are Word, PowerPoint, Excel, Outlook, and Teams, since they account for 97.8% of all actions.” — percentage of total actions by primary applications
- p. 10 ✓ “Within the action data, we also extract the top 10 specific actions within the major applications, including Teams, Outlook, Word, PowerPoint, and Excel, to further understand the impact of AI on specific actions [50].” — extraction of top specific actions

## c. The estimates mapped to the estimands

### E1 — In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Productivity application action count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_main | main | Table S1, col coef, row D T | Difference-in-Differences, OLS, 100 uses threshold |  |  |  |  |  |  | 473733 | 0.2127 | 0.2127 | difference_in_differences |  | 0.012 | [0.189, 0.237] | 0.0 |  | 17.488 |  | p. 16 ✓ “D T \| 0.2127 \| 0.012 \| 17.488 \| 0.000 \| 0.189 \| 0.237” | p. 4 ✓ “Using a DiD design, we observe a 21.2% increase (p<0.05) weekly compared with propensity score-matched users who gain enablement after week 20, among users who used Copilot at least 100 times.” |

*Why est_E1_main is the main estimate:* Primary text finding for the 100-use threshold on productivity applications.

### E2 — In Workplace application use, Copilot (>=200 uses) versus Control (Later Adopters) on Productivity application action count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_robust | main | Table S2, col coef, row D T | Difference-in-Differences, OLS, 200 uses threshold |  |  |  |  |  |  | 226277 | 0.2542 | 0.2542 | difference_in_differences |  | 0.017 | [0.22, 0.288] | 0.0 |  | 14.554 |  | p. 17 ✓ “D T \| 0.2542 \| 0.017 \| 14.554 \| 0.000 \| 0.220 \| 0.288” | p. 5 ✓ “Figure 2(A) shows that we observe a significant increase: users who adopt Copilot more than 100 to 500 times receive a 21.2% to 27.0% increase, respectively (see Tables S1–S5 in the SI).” |

*Why est_E2_robust is the main estimate:* An alternative treatment definition based on a higher usage threshold (200 times).

### E3 — In Workplace application use, Copilot (>=300 uses) versus Control (Later Adopters) on Productivity application action count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_robust | main | Table S3, col coef, row D T | Difference-in-Differences, OLS, 300 uses threshold |  |  |  |  |  |  | 133456 | 0.2534 | 0.2534 | difference_in_differences |  | 0.023 | [0.209, 0.298] | 0.0 |  | 11.098 |  | p. 17 ✓ “D T \| 0.2534 \| 0.023 \| 11.098 \| 0.000 \| 0.209 \| 0.298” |  |

*Why est_E3_robust is the main estimate:* An alternative treatment definition based on a higher usage threshold (300 times).

### E4 — In Workplace application use, Copilot (>=400 uses) versus Control (Later Adopters) on Productivity application action count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_robust | main | Table S4, col coef, row D T | Difference-in-Differences, OLS, 400 uses threshold |  |  |  |  |  |  | 87407 | 0.2731 | 0.2731 | difference_in_differences |  | 0.029 | [0.217, 0.329] | 0.0 |  | 9.568 |  | p. 18 ✓ “D T \| 0.2731 \| 0.029 \| 9.568 \| 0.000 \| 0.217 \| 0.329” |  |

*Why est_E4_robust is the main estimate:* An alternative treatment definition based on a higher usage threshold (400 times).

### E5 — In Workplace application use, Copilot (>=500 uses) versus Control (Later Adopters) on Productivity application action count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_robust | main | Table S5, col coef, row D T | Difference-in-Differences, OLS, 500 uses threshold |  |  |  |  |  |  | 61375 | 0.2703 | 0.2703 | difference_in_differences |  | 0.034 | [0.204, 0.337] | 0.0 |  | 7.941 |  | p. 18 ✓ “D T \| 0.2703 \| 0.034 \| 7.941 \| 0.000 \| 0.204 \| 0.337” | p. 5 ✓ “Figure 2(A) shows that we observe a significant increase: users who adopt Copilot more than 100 to 500 times receive a 21.2% to 27.0% increase, respectively (see Tables S1–S5 in the SI).” |

*Why est_E5_robust is the main estimate:* An alternative treatment definition based on a higher usage threshold (500 times).

### E6 — In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Communication application action count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_main | main | Table S6, col coef, row D T | Difference-in-Differences, OLS, 100 uses threshold |  |  |  |  |  |  | 474471 | 0.0711 | 0.0711 | difference_in_differences |  | 0.006 | [0.059, 0.083] | 0.0 |  | 11.528 |  | p. 19 ✓ “D T \| 0.0711 \| 0.006 \| 11.528 \| 0.000 \| 0.059 \| 0.083” | p. 4 ✓ “In Figure 1(B), while we do not observe clear evidence when comparing the treatment and control groups before and after the adoption of AI, in the DiD design, we see a 7.1% (p<0.05) weekly increase compared with users who gain enablement after week 20.” |

*Why est_E6_main is the main estimate:* Primary estimate of the 100-use threshold for communication applications.

### E7 — In Workplace application use, Copilot (>=200 uses) versus Control (Later Adopters) on Communication application action count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_robust | main | Table S7, col coef, row D T | Difference-in-Differences, OLS, 200 uses threshold |  |  |  |  |  |  | 226742 | 0.0923 | 0.0923 | difference_in_differences |  | 0.009 | [0.075, 0.11] | 0.0 |  | 10.442 |  | p. 19 ✓ “D T \| 0.0923 \| 0.009 \| 10.442 \| 0.000 \| 0.075 \| 0.110” | p. 5 ✓ “Like the increase in productivity actions, this happens at a similar rate: when Copilot use increases from 100 to 500 times, Copilot users receive a 7.1% to 13.0% increase (see Tables S6–S10 in the SI).” |

*Why est_E7_robust is the main estimate:* An alternative treatment definition based on a higher usage threshold (200 times).

### E8 — In Workplace application use, Copilot (>=300 uses) versus Control (Later Adopters) on Communication application action count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_robust | main | Table S8, col coef, row D T | Difference-in-Differences, OLS, 300 uses threshold |  |  |  |  |  |  | 133743 | 0.1117 | 0.1117 | difference_in_differences |  | 0.011 | [0.089, 0.134] | 0.0 |  | 9.742 |  | p. 20 ✓ “D T \| 0.1117 \| 0.011 \| 9.742 \| 0.000 \| 0.089 \| 0.134” |  |

*Why est_E8_robust is the main estimate:* An alternative treatment definition based on a higher usage threshold (300 times).

### E9 — In Workplace application use, Copilot (>=400 uses) versus Control (Later Adopters) on Communication application action count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_robust | main | Table S9, col coef, row D T | Difference-in-Differences, OLS, 400 uses threshold |  |  |  |  |  |  | 87614 | 0.1289 | 0.1289 | difference_in_differences |  | 0.014 | [0.101, 0.157] | 0.0 |  | 9.034 |  | p. 20 ✓ “D T \| 0.1289 \| 0.014 \| 9.034 \| 0.000 \| 0.101 \| 0.157” |  |

*Why est_E9_robust is the main estimate:* An alternative treatment definition based on a higher usage threshold (400 times).

### E10 — In Workplace application use, Copilot (>=500 uses) versus Control (Later Adopters) on Communication application action count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_robust | main | Table S10, col coef, row D T | Difference-in-Differences, OLS, 500 uses threshold |  |  |  |  |  |  | 61553 | 0.1307 | 0.1307 | difference_in_differences |  | 0.017 | [0.098, 0.164] | 0.0 |  | 7.758 |  | p. 21 ✓ “D T \| 0.1307 \| 0.017 \| 7.758 \| 0.000 \| 0.098 \| 0.164” | p. 5 ✓ “Like the increase in productivity actions, this happens at a similar rate: when Copilot use increases from 100 to 500 times, Copilot users receive a 7.1% to 13.0% increase (see Tables S6–S10 in the SI).” |

*Why est_E10_robust is the main estimate:* An alternative treatment definition based on a higher usage threshold (500 times).

### E11 — In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Productivity application use ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_main | main | Table S11, col coef, row D T | Difference-in-Differences, OLS, 100 uses threshold |  |  |  |  |  |  | 473763 | 0.0144 | 0.0144 | difference_in_differences |  | 0.001 | [0.013, 0.016] | 0.0 |  | 15.456 |  | p. 21 ✓ “D T \| 0.0144 \| 0.001 \| 15.456 \| 0.000 \| 0.013 \| 0.016” | p. 5 ✓ “In the DiD model, we observe a 1.4% shift toward productivity action (see Table S11 in the SI).” |

*Why est_E11_main is the main estimate:* Primary estimate of the 100-use threshold for the productivity use ratio.

### E12 — In Workplace application use, Copilot (>=200 uses) versus Control (Later Adopters) on Productivity application use ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_robust | main | Table S12, col coef, row D T | Difference-in-Differences, OLS, 200 uses threshold |  |  |  |  |  |  | 226179 | 0.0166 | 0.0166 | difference_in_differences |  | 0.001 | [0.014, 0.019] | 0.0 |  | 12.411 |  | p. 22 ✓ “D T \| 0.0166 \| 0.001 \| 12.411 \| 0.000 \| 0.014 \| 0.019” | p. 5 ✓ “Altogether, the shift toward the productivity action ratio is from 1.4% to 2.1% (see Tables S11–S15 in the SI).” |

*Why est_E12_robust is the main estimate:* An alternative treatment definition based on a higher usage threshold (200 times).

### E13 — In Workplace application use, Copilot (>=300 uses) versus Control (Later Adopters) on Productivity application use ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_robust | main | Table S13, col coef, row D T | Difference-in-Differences, OLS, 300 uses threshold |  |  |  |  |  |  | 133340 | 0.0198 | 0.0198 | difference_in_differences |  | 0.002 | [0.016, 0.023] | 0.0 |  | 11.322 |  | p. 22 ✓ “D T \| 0.0198 \| 0.002 \| 11.322 \| 0.000 \| 0.016 \| 0.023” |  |

*Why est_E13_robust is the main estimate:* An alternative treatment definition based on a higher usage threshold (300 times).

### E14 — In Workplace application use, Copilot (>=400 uses) versus Control (Later Adopters) on Productivity application use ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_robust | main | Table S14, col coef, row D T | Difference-in-Differences, OLS, 400 uses threshold |  |  |  |  |  |  | 87364 | 0.0211 | 0.0211 | difference_in_differences |  | 0.002 | [0.017, 0.025] | 0.0 |  | 9.718 |  | p. 23 ✓ “D T \| 0.0211 \| 0.002 \| 9.718 \| 0.000 \| 0.017 \| 0.025” |  |

*Why est_E14_robust is the main estimate:* An alternative treatment definition based on a higher usage threshold (400 times).

### E15 — In Workplace application use, Copilot (>=500 uses) versus Control (Later Adopters) on Productivity application use ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_robust | main | Table S15, col coef, row D T | Difference-in-Differences, OLS, 500 uses threshold |  |  |  |  |  |  | 61409 | 0.0214 | 0.0214 | difference_in_differences |  | 0.003 | [0.016, 0.026] | 0.0 |  | 8.310 |  | p. 23 ✓ “D T \| 0.0214 \| 0.003 \| 8.310 \| 0.000 \| 0.016 \| 0.026” | p. 5 ✓ “Altogether, the shift toward the productivity action ratio is from 1.4% to 2.1% (see Tables S11–S15 in the SI).” |

*Why est_E15_robust is the main estimate:* An alternative treatment definition based on a higher usage threshold (500 times).

### E16 — In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Specific actions in Word (e.g., Paste, Open App), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_1 | main | text | Paste action, Difference-in-Differences |  |  |  |  |  |  |  | 4.4 | 4.4 | difference_in_differences | percent |  |  |  | <0.05 |  |  | p. 6 ✓ “For example, the adoption of AI leads to a 4.4% increase in Paste (p<0.05) and 7.1% in Open App (p<0.05), both of which indicate working more in the application.” |  |
| est_E16_2 | main | text | Open App action, Difference-in-Differences |  |  |  |  |  |  |  | 7.1 | 7.1 | difference_in_differences | percent |  |  |  | <0.05 |  |  | p. 6 ✓ “For example, the adoption of AI leads to a 4.4% increase in Paste (p<0.05) and 7.1% in Open App (p<0.05), both of which indicate working more in the application.” |  |

*Why est_E16_1 is the main estimate:* The sole quantitative report in the text for the Word Paste action.

### E17 — In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Specific actions in Outlook (e.g., Organize, Read, Move), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_1 | main | text | Organizing and reading email action, Difference-in-Differences |  |  |  |  |  |  |  | 5.5 | 5.5 | difference_in_differences | percent |  |  |  | <0.05 |  |  | p. 6 ✓ “However, at the same time, we observe significant decreases in organizing and reading email, indicating a decrease in direct consumption of information by 5.5% (p<0.05) and a decrease in managing mail (moving mail) by 7% (p<0.05).” |  |
| est_E17_2 | main | text | Managing mail (moving mail) action, Difference-in-Differences |  |  |  |  |  |  |  | 7 | 7.0 | difference_in_differences | percent |  |  |  | <0.05 |  |  | p. 6 ✓ “However, at the same time, we observe significant decreases in organizing and reading email, indicating a decrease in direct consumption of information by 5.5% (p<0.05) and a decrease in managing mail (moving mail) by 7% (p<0.05).” |  |

*Why est_E17_1 is the main estimate:* The sole quantitative report in the text for the Outlook organizing and reading email action.

### E18 — In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Small group emails sent, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_main | main | text | Difference-in-Differences, small group emails sent, 100 uses threshold |  |  |  |  |  |  |  | 4.7 | 4.7 | difference_in_differences | percent |  |  |  | <0.05 |  |  | p. 6 ✓ “After the adoption of AI, while we observe no significant effect (p<0.05) in total emails sent (including all group emails or calendar invites), there is a significant decrease in 4.7% (p <0.05) in the number of small group emails sent” |  |

*Why est_E18_main is the main estimate:* This is the only estimate of this estimand reported in the text.

### E19 — In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Unique users (recipients), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_main | main | text | Difference-in-Differences, unique users, 100 uses threshold |  |  |  |  |  |  |  | 1.6 | 1.6 | difference_in_differences | percent |  |  |  | <0.05 |  |  | p. 6 ✓ “1.6% (p<0.05) in the number of unique users” |  |

*Why est_E19_main is the main estimate:* This is the only estimate of this estimand reported in the text.

### E20 — In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Rounds of email conversation, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_main | main | text | Difference-in-Differences, rounds of email conversation, 100 uses threshold |  |  |  |  |  |  |  | 2.1 | 2.1 | difference_in_differences | percent |  |  |  | <0.05 |  |  | p. 6 ✓ “and 2.1% (p<0.05) in rounds of email conversation for users who use Copilot at least 100 times.” |  |

*Why est_E20_main is the main estimate:* This is the only estimate of this estimand reported in the text.

### E21 — In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Relative increase in specific communication actions associated with Summarization prompt usage, for full sample.

*No estimate mapped.*

### E22 — In Workplace application use, Copilot (>=100 uses) versus Control (Later Adopters) on Relative increase in specific communication actions associated with Suggested Replies prompt usage, for full sample.

*No estimate mapped.*

### Estimands without a number

- E21: Figure 4 presents the associations without numbers, and the text only mentions qualitative findings (e.g., 'highly significant effect') without providing specific numerical estimates.
- E22: Figure 4 presents the associations without numbers, and the text only qualitatively states 'Suggested replies significantly reduce read actions' without providing the point estimate.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "quasi_experiment" (p. 3 ✓) |
| identification_strategy | "difference_in_differences" (p. 2 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 10 ✓) |
| data_source | ["private_admin_data"] (p. 1 ✓) |
| period_start_year | 2024 (p. 10 ✓) |
| period_start_month | 1 |
| period_end_year | 2024 (p. 10 ✓) |
| period_end_month | 9 |
| sample_size | 40164 (p. 10 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✗) |
| study_notes | "Observational Difference-in-Differences studying the staggered enablement of Microsoft Copilot among knowledge workers in 11 companies." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "knowledge work using Microsoft 365" |
| task_label | "other" [proposed: general knowledge work] (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✗) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "Observational study of digital trace data capturing normal workplace tasks performed within Microsoft 365 applications." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (Later Adopters)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "users who enabled Copilot after our observation window" (p. 4 ✓) |
| sample_population_type | "other" [proposed: knowledge workers] (p. 10 ✗) |
| sample_expertise | "expert" (p. 10 ✗) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "Did not have Copilot enabled during the 30-week observation window; enabled it later." (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Copilot (>=100 uses)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "users who enabled Copilot and used it at least 100 times" (p. 4 ✓) |
| sample_population_type | "other" [proposed: knowledge workers] (p. 10 ✗) |
| sample_expertise | "expert" (p. 10 ✗) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 7831 (p. 10 ✓) |
| arm_description | "Copilot enabled and used at least 100 times in the first 20 weeks" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Copilot (>=200 uses)" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "users who used Copilot at least 200 times" (p. 5 ✓) |
| sample_population_type | "other" [proposed: knowledge workers] (p. 10 ✗) |
| sample_expertise | "expert" (p. 10 ✗) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 17 ✓) |
| arm_description | "Copilot enabled and used at least 200 times" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 5 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Copilot (>=300 uses)" |
| is_baseline | false |
| control_type | null (p. 17 ✓) |
| sample_population | "users who used Copilot at least 300 times" (p. 5 ✓) |
| sample_population_type | "other" [proposed: knowledge workers] (p. 10 ✗) |
| sample_expertise | "expert" (p. 10 ✗) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 17 ✓) |
| arm_description | "Copilot enabled and used at least 300 times" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 5 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Copilot (>=400 uses)" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "users who used Copilot at least 400 times" (p. 5 ✓) |
| sample_population_type | "other" [proposed: knowledge workers] (p. 10 ✗) |
| sample_expertise | "expert" (p. 10 ✗) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 18 ✓) |
| arm_description | "Copilot enabled and used at least 400 times" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 5 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Copilot (>=500 uses)" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "users who used Copilot at least 500 times" (p. 5 ✓) |
| sample_population_type | "other" [proposed: knowledge workers] (p. 10 ✗) |
| sample_expertise | "expert" (p. 10 ✗) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 18 ✓) |
| arm_description | "Copilot enabled and used at least 500 times" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 30 result row(s) (8 reference-arm rows, 30 marked main). Quotes found: 124/139.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Productivity application action count | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, col coef, row D T |
| T1 | T1 | C | Productivity application action count | full sample |  | main | ✓ |  |  |  | 0.2127 | 0.012 | 0.0 | Table S1, col coef, row D T |
| T1 | T2 | C | Productivity application action count | full sample |  | main | ✓ |  |  |  | 0.2542 | 0.017 | 0.0 | Table S2, col coef, row D T |
| T1 | T3 | C | Productivity application action count | full sample |  | main | ✓ |  |  |  | 0.2534 | 0.023 | 0.0 | Table S3, col coef, row D T |
| T1 | T4 | C | Productivity application action count | full sample |  | main | ✓ |  |  |  | 0.2731 | 0.029 | 0.0 | Table S4, col coef, row D T |
| T1 | T5 | C | Productivity application action count | full sample |  | main | ✓ |  |  |  | 0.2703 | 0.034 | 0.0 | Table S5, col coef, row D T |
| T1 | C |  | Communication application action count | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S6, col coef, row D T |
| T1 | T1 | C | Communication application action count | full sample |  | main | ✓ |  |  |  | 0.0711 | 0.006 | 0.0 | Table S6, col coef, row D T |
| T1 | T2 | C | Communication application action count | full sample |  | main | ✓ |  |  |  | 0.0923 | 0.009 | 0.0 | Table S7, col coef, row D T |
| T1 | T3 | C | Communication application action count | full sample |  | main | ✓ |  |  |  | 0.1117 | 0.011 | 0.0 | Table S8, col coef, row D T |
| T1 | T4 | C | Communication application action count | full sample |  | main | ✓ |  |  |  | 0.1289 | 0.014 | 0.0 | Table S9, col coef, row D T |
| T1 | T5 | C | Communication application action count | full sample |  | main | ✓ |  |  |  | 0.1307 | 0.017 | 0.0 | Table S10, col coef, row D T |
| T1 | C |  | Productivity application use ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S11, col coef, row D T |
| T1 | T1 | C | Productivity application use ratio | full sample |  | main | ✓ |  |  |  | 0.0144 | 0.001 | 0.0 | Table S11, col coef, row D T |
| T1 | T2 | C | Productivity application use ratio | full sample |  | main | ✓ |  |  |  | 0.0166 | 0.001 | 0.0 | Table S12, col coef, row D T |
| T1 | T3 | C | Productivity application use ratio | full sample |  | main | ✓ |  |  |  | 0.0198 | 0.002 | 0.0 | Table S13, col coef, row D T |
| T1 | T4 | C | Productivity application use ratio | full sample |  | main | ✓ |  |  |  | 0.0211 | 0.002 | 0.0 | Table S14, col coef, row D T |
| T1 | T5 | C | Productivity application use ratio | full sample |  | main | ✓ |  |  |  | 0.0214 | 0.003 | 0.0 | Table S15, col coef, row D T |
| T1 | C |  | Specific actions in Word (e.g., Paste, Open App) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Specific actions in Word (e.g., Paste, Open App) | full sample |  | main | ✓ |  |  |  | 4.4 |  | <0.05 | text |
| T1 | T1 | C | Specific actions in Word (e.g., Paste, Open App) | full sample |  | main | ✓ |  |  |  | 7.1 |  | <0.05 | text |
| T1 | C |  | Specific actions in Outlook (e.g., Organize, Read, Move) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Specific actions in Outlook (e.g., Organize, Read, Move) | full sample |  | main | ✓ |  |  |  | 5.5 |  | <0.05 | text |
| T1 | T1 | C | Specific actions in Outlook (e.g., Organize, Read, Move) | full sample |  | main | ✓ |  |  |  | 7 |  | <0.05 | text |
| T1 | C |  | Small group emails sent | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Small group emails sent | full sample |  | main | ✓ |  |  |  | 4.7 |  | <0.05 | text |
| T1 | C |  | Unique users (recipients) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Unique users (recipients) | full sample |  | main | ✓ |  |  |  | 1.6 |  | <0.05 | text |
| T1 | C |  | Rounds of email conversation | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Rounds of email conversation | full sample |  | main | ✓ |  |  |  | 2.1 |  | <0.05 | text |

### Checks: 17 failing, 328 warnings

- **fail** `study.focus_dimension` quote_not_found: quote not found in the PDF text (p. 1): "examine how the introduction of generative AI tools in knowledge work shifts the balance between two major activities am"
- **fail** `tasks[0].soc_major_group` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].knowledge_education` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].arms[2].sample_population_type` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].arms[3].sample_population_type` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].arms[3].sample_expertise` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].arms[4].sample_population_type` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].arms[4].sample_expertise` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].arms[5].sample_population_type` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].arms[5].sample_expertise` quote_not_found: quote not found in the PDF text (p. 10): "knowledge workers across 11 international companies"
- **fail** `tasks[0].results[20]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[23]` duplicate_main: a second main row for the same estimand
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 473733 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 226277 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 133456 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 87407 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 61375 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 474471 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 226742 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 133743 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 87614 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 61553 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 473763 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 226179 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 133340 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 87364 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 61409 is on the cited page but not in the quote
- **warn** `exhibits[Table S1].panels[0].rows[1]` exhibit_row_unreferenced: row “T enant1” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[2]` exhibit_row_unreferenced: row “T enant2” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[3]` exhibit_row_unreferenced: row “T enant3” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[4]` exhibit_row_unreferenced: row “T enant4” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[5]` exhibit_row_unreferenced: row “T enant5” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[6]` exhibit_row_unreferenced: row “T enant6” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[7]` exhibit_row_unreferenced: row “T enant7” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[8]` exhibit_row_unreferenced: row “T enant8” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[9]` exhibit_row_unreferenced: row “T enant9” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[10]` exhibit_row_unreferenced: row “T enant10” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[11]` exhibit_row_unreferenced: row “D” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[12]` exhibit_row_unreferenced: row “T” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[14]` exhibit_row_unreferenced: row “week” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[16]` exhibit_row_unreferenced: row “Df Residuals:” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[18]` exhibit_row_unreferenced: row “Prob (F-statistic):” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[20]` exhibit_row_unreferenced: row “Skew:” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].rows[21]` exhibit_row_unreferenced: row “Jarque-Bera (JB):” of Table S1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[0].header[5]` exhibit_column_unreferenced: column “[0.025” of Table S1 is never cited although the panel is in use
- **warn** `exhibits[Table S1].panels[0].header[6]` exhibit_column_unreferenced: column “0.975]” of Table S1 is never cited although the panel is in use
- **warn** `exhibits[Table S2].panels[0].rows[1]` exhibit_row_unreferenced: row “T enant1” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[2]` exhibit_row_unreferenced: row “T enant2” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[3]` exhibit_row_unreferenced: row “T enant3” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[4]` exhibit_row_unreferenced: row “T enant4” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[5]` exhibit_row_unreferenced: row “T enant5” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[6]` exhibit_row_unreferenced: row “T enant6” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[7]` exhibit_row_unreferenced: row “T enant7” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[8]` exhibit_row_unreferenced: row “T enant8” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[9]` exhibit_row_unreferenced: row “T enant9” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[10]` exhibit_row_unreferenced: row “T enant10” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[11]` exhibit_row_unreferenced: row “D” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[12]` exhibit_row_unreferenced: row “T” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[14]` exhibit_row_unreferenced: row “week” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[16]` exhibit_row_unreferenced: row “Df Residuals:” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[18]` exhibit_row_unreferenced: row “Prob (F-statistic):” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[20]` exhibit_row_unreferenced: row “Skew:” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[21]` exhibit_row_unreferenced: row “Jarque-Bera (JB):” of Table S2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].header[5]` exhibit_column_unreferenced: column “[0.025” of Table S2 is never cited although the panel is in use
- **warn** `exhibits[Table S2].panels[0].header[6]` exhibit_column_unreferenced: column “0.975]” of Table S2 is never cited although the panel is in use
- **warn** `exhibits[Table S3].panels[0].rows[1]` exhibit_row_unreferenced: row “T enant1” of Table S3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S3].panels[0].rows[2]` exhibit_row_unreferenced: row “T enant2” of Table S3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S3].panels[0].rows[3]` exhibit_row_unreferenced: row “T enant3” of Table S3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S3].panels[0].rows[4]` exhibit_row_unreferenced: row “T enant4” of Table S3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S3].panels[0].rows[5]` exhibit_row_unreferenced: row “T enant5” of Table S3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S3].panels[0].rows[6]` exhibit_row_unreferenced: row “T enant6” of Table S3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table S3].panels[0].rows[7]` exhibit_row_unreferenced: row “T enant7” of Table S3 carries coefficients but no estimate cites it
- …
