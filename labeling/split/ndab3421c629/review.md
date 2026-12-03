# Split extraction, a trial — Competition in Creative Tasks, Gender Gaps and the Mitigating Role of AI: Experimental Evidence (ndab3421c629)

Four passes run 2026-12-03 05:34 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 146,965 input and 115,849 output tokens, about $1.68. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Creative writing and competition entry | Participants completed a short creative composition, selected between piece-rate and tournament compensation schemes, and guessed their expected rank in a competitive group. | primarily university students, native Italian speakers | p. 6 ✓ “In Stage 1, participants were asked to complete a creative writing task based on the following prompt, originally proposed by Charness and Grieco (2019): “If you had the talent to invent things just by thinking of them, what would you create?”” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Piece Rate | Participants completed the task without AI and were compensated via a piece-rate scheme based on their creativity score. | primarily university students | 52 | p. 10 ✓ “Observations \| 52 \| 47 \| 88 \| 62” | p. 6 ✓ “In the Piece Rate treatment (PR), participants received 0.6 euros multiplied by the average creativity score assigned by external evaluators.” |
| C2 | T1 | yes | no_ai_concurrent | Tournament | Participants completed the task without AI and were assigned to a gender-balanced competitive tournament scheme. | primarily university students | 47 | p. 10 ✓ “Observations \| 52 \| 47 \| 88 \| 62” | p. 6 ✓ “In the Tournament treatment (T), participants were randomly assigned to groups of four participants composed of two women and two men.” |
| C3 | T1 | yes | no_ai_concurrent | No AI (pooled PR and T) | Participants completed the task without access to the generative AI assistant (pooled across incentive schemes). | primarily university students | 99 | p. 13 ✓ “Observations 99 99 99” | p. 6 ✓ “We implement a 22 experimental design, varying the incentive scheme under which subjects performed the task (Piece Rate vs Tournament) and whether Artificial Intelligence was available or not (AI vs No-AI).” |
| T1 | T1 |  |  | Piece Rate & AI | Participants completed the task with access to the AI assistant and were compensated via a piece-rate scheme. | primarily university students | 88 | p. 10 ✓ “Observations \| 52 \| 47 \| 88 \| 62” | p. 6 ✗ “participants in treatments PR and PR&AI were informed that, should they choose the tournament scheme, they would be matched with three participants from the corresponding tournament treatment” |
| T2 | T1 |  |  | Tournament & AI | Participants completed the task with access to the AI assistant and were assigned to a competitive tournament scheme. | primarily university students | 62 | p. 10 ✓ “Observations \| 52 \| 47 \| 88 \| 62” | p. 6 ✓ “Participants could interact freely with the AI assistant during the task, with no restrictions on the number of prompts submitted.” |
| T3 | T1 |  |  | AI (pooled PR&AI and T&AI) | Participants completed the task with access to the generative AI assistant (pooled across incentive schemes). | primarily university students | 150 | p. 13 ✓ “Observations 150” | p. 6 ✓ “Participants assigned to AI treatments (PR&AI and T&AI) were provided with access to a generative AI assistant implemented through the GPT-4.2 API and integrated directly into the experimental interface.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Creative performance | points | up | performance | rating | productivity_quality | output | average creativity score from 0 to 10 assigned by four independent external evaluators | p. 11 ✓ “Creative performance is the mean of the four creativity scores assigned to the participant’s writing by independent external evaluators in the survey experiment.” |
| O2 | Competition entry | dummy | neutral | behaviour |  | other | worker | whether the participant selected the tournament incentive over the piece rate | p. 11 ✓ “Competition entry is a dummy equal to 1 if the participant chooses the tournament compensation scheme in Stage 2.” |
| O3 | Underconfidence | difference in rank | neutral | subjective |  | secondary_outcome | worker | difference between the participant's subjective expected rank and a modal benchmark simulated rank | p. 17 ✓ “Underconfidence is then measured as the difference between the participant’s subjective rank belief and this modal rank.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, Tournament versus Piece Rate on Creative performance. | p. 11 ✓ “performance does not differ significantly between Tournament and Piece Rate (column 2)” |
| E2 | T1 | C2 vs C | O1 | Women |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, Tournament versus Piece Rate on Creative performance, for Women. | p. 11 ✓ “we find no statistically significant difference between the Tournament and Piece-Rate treatments (p = 0.510)” |
| E3 | T1 | C2 vs C | O1 | Men |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, Tournament versus Piece Rate on Creative performance, for Men. | p. 13 ✓ “Column (3) includes the interaction between and . Column” |
| E4 | T1 | C2 vs C | O1 | Men vs Women |  | interaction |  | Table 2 | In Creative writing and competition entry, Tournament versus Piece Rate on Creative performance, for Men vs Women. | p. 11 ✓ “nor does the effect of the incentive scheme differ significantly between women and men (column 3)” |
| E5 | T1 | T3 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Creative performance. | p. 11 ✓ “In Column (4), we observe that the coefficient on is positive and statistically significant” |
| E6 | T1 | C vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, Piece Rate versus Tournament on Creative performance. | p. 12 ✓ “Column (5) investigates whether the association between AI and performance differs across treatments by replacing the aggregate AI indicator with treatment-specific indicators” |
| E7 | T1 | T1 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, Piece Rate & AI versus Tournament on Creative performance. | p. 12 ✓ “the coefficient on is positive but statistically insignificant” |
| E8 | T1 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance. | p. 12 ✓ “the coefficient on T&AI is positive and statistically significant” |
| E9 | T1 | C vs C2 | O1 | Women |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, Piece Rate versus Tournament on Creative performance, for Women. | p. 12 ✓ “In Column (6), we observe that none of these treatment effects vary by gender as the treatment-by-gender interactions are not statistically significant.” |
| E10 | T1 | T1 vs C2 | O1 | Women |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, Piece Rate & AI versus Tournament on Creative performance, for Women. | p. 13 ✓ “Column (6) includes the interactions between Male and the treatment indicators.” |
| E11 | T1 | T2 vs C2 | O1 | Women |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Women. | p. 12 ✓ “Therefore, AI does not generate a statistically different response to the two incentive schemes for either gender.” |
| E12 | T1 | C vs C2 | O1 | Men |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, Piece Rate versus Tournament on Creative performance, for Men. | p. 12 ✓ “Table 2 Creative performance” |
| E13 | T1 | T1 vs C2 | O1 | Men |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, Piece Rate & AI versus Tournament on Creative performance, for Men. | p. 12 ✗ “panel Full sample: columns: \| (1) \| (2) \| (3) \| (4) \| (5) \| (6) \| (7) \| (8) \| (9)” |
| E14 | T1 | T2 vs C2 | O1 | Men |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Men. | p. 12 ✗ “rows: Male; Male (SE);” |
| E15 | T1 | C vs C2 | O1 | Men vs Women |  | interaction |  | Table 2 | In Creative writing and competition entry, Piece Rate versus Tournament on Creative performance, for Men vs Women. | p. 13 ✓ “This table reports OLS estimates with robust standard errors in parentheses.” |
| E16 | T1 | T1 vs C2 | O1 | Men vs Women |  | interaction |  | Table 2 | In Creative writing and competition entry, Piece Rate & AI versus Tournament on Creative performance, for Men vs Women. | p. 13 ✓ “The dependent variable is the participant’s Creative performance, computed as the mean of the four evaluations assigned by independent external evaluators.” |
| E17 | T1 | T2 vs C2 | O1 | Men vs Women |  | interaction |  | Table 2 | In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Men vs Women. | p. 13 ✓ “Columns (1)–(3) use the subsample of participants without AI.” |
| E18 | T1 | T3 vs C3 | O1 | Active AI users |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Creative performance, for Active AI users. | p. 13 ✓ “Relative to participants without access to AI, active AI users achieve significantly higher creativity scores.” |
| E19 | T1 | T3 vs C3 | O1 | AI non-users |  | ai_vs_no_ai |  | Table 2 | In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Creative performance, for AI non-users. | p. 13 ✓ “whereas the coefficient on AI no-use is close to zero and statistically insignificant” |
| E20 | T1 | T2 vs C2 | O1 | Women competitors |  | ai_vs_no_ai |  | Table 6 | In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Women competitors. | p. 22 ✓ “In the absence of AI, women who enter competition have a slightly higher average creative-performance score than women who do not enter” |
| E21 | T1 | T2 vs C2 | O1 | Men competitors |  | ai_vs_no_ai |  | Table 6 | In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Men competitors. | p. 23 ✓ “The difference is 0.5 points in the absence of AI and 0.43 points when AI is available.” |
| E22 | T1 | T2 vs C2 | O1 | Women non-competitors |  | ai_vs_no_ai |  | Table 6 | In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Women non-competitors. | p. 22 ✓ “When AI is available, this difference disappears and becomes slightly negative” |
| E23 | T1 | T2 vs C2 | O1 | Men non-competitors |  | ai_vs_no_ai |  | Table 6 | In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Men non-competitors. | p. 23 ✓ “Table 6 Creative Performance and Ranking by Treatment, Gender, and Competition Choice” |
| E24 | T1 | T2 vs C2 | O2 | Women |  | ai_vs_no_ai |  | Table 3, Table 4 | In Creative writing and competition entry, Tournament & AI versus Tournament on Competition entry, for Women. | p. 15 ✓ “Table 3 Gender differences in competition entry” |
| E25 | T1 | T2 vs C2 | O2 | Men |  | ai_vs_no_ai |  | Table 3, Table 4 | In Creative writing and competition entry, Tournament & AI versus Tournament on Competition entry, for Men. | p. 16 ✓ “In column (4), we examine whether this pattern is robust to controlling for risk attitude, competitive preference, self-esteem, cultural capital, and prior exposure to AI technologies.” |
| E26 | T1 | T2 vs C2 | O2 | Men vs Women |  | interaction |  | Table 3, Table 4 | In Creative writing and competition entry, Tournament & AI versus Tournament on Competition entry, for Men vs Women. | p. 16 ✓ “the estimated gender gap decreases from percentage points in T to percentage points in . Thus, the point” |
| E27 | T1 | T1 vs C | O2 | Women |  | ai_vs_no_ai |  | Table 3, Table 4 | In Creative writing and competition entry, Piece Rate & AI versus Piece Rate on Competition entry, for Women. | p. 18 ✓ “Table 4 Underconfidence and competition entry” |
| E28 | T1 | T1 vs C | O2 | Men |  | ai_vs_no_ai |  | Table 3, Table 4 | In Creative writing and competition entry, Piece Rate & AI versus Piece Rate on Competition entry, for Men. | p. 18 ✓ “Column (1) reproduces the baseline specification reported in Table 3, including treatment-by-gender interactions” |
| E29 | T1 | T1 vs C | O2 | Men vs Women |  | interaction |  | Table 3, Table 4 | In Creative writing and competition entry, Piece Rate & AI versus Piece Rate on Competition entry, for Men vs Women. | p. 16 ✓ “a similar difference is observed also in the PR treatment and in the PR&AI treatment, although the estimated magnitudes become progressively smaller.” |
| E30 | T1 | T3 vs C3 | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Underconfidence. | p. 20 ✓ “Table 5 Determinants of underconfidence” |
| E31 | T1 | T3 vs C3 | O3 | Women |  | ai_vs_no_ai |  | Table 5 | In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Underconfidence, for Women. | p. 21 ✓ “The estimated AI effect is negative and statistically significant among women” |
| E32 | T1 | T3 vs C3 | O3 | Men |  | ai_vs_no_ai |  | Table 5 | In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Underconfidence, for Men. | p. 21 ✓ “whereas the corresponding estimate for men is also negative but statistically insignificant (p = 0.150).” |
| E33 | T1 | T3 vs C3 | O3 | Men vs Women |  | interaction |  | Table 5 | In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Underconfidence, for Men vs Women. | p. 20 ✓ “In Column (2) we examine whether the association between AI and underconfidence differs by gender.” |

## b. The exhibits as printed

### Table 1 (p. 9) — Table 1 Descriptive statistics by treatment

Cells found on the page: 60/60 (table_cells).

| Outcome variables |  |  |  |  |
|---|---|---|---|---|
| Creative performance | 5.615 | 5.681 | 6.281 | 6.000 |
| Creative performance (SE) | (1.317) | (1.089) | (1.363) | (1.363) |
| Female | 5.865 | 5.617 | 6.301 | 5.934 |
| Female (SE) | (1.281) | (1.102) | (1.266) | (1.312) |
| Male | 5.365 | 5.794 | 6.261 | 6.104 |
| Male (SE) | (1.329) | (1.091) | (1.468) | (1.461) |
| Competition entry | 0.404 | 0.426 | 0.477 | 0.387 |
| Competition entry (SE) | (0.495) | (0.500) | (0.502) | (0.491) |
| Female | 0.231 | 0.333 | 0.364 | 0.342 |
| Female (SE) | (0.430) | (0.479) | (0.487) | (0.481) |
| Male | 0.577 | 0.588 | 0.591 | 0.458 |
| Male (SE) | (0.504) | (0.507) | (0.497) | (0.509) |
| Individual characteristics |  |  |  |  |
| Male | 0.500 | 0.362 | 0.500 | 0.387 |
| Male (SE) | (0.505) | (0.486) | (0.503) | (0.491) |
| Risk attitude | 4.173 | 3.809 | 4.000 | 3.661 |
| Risk attitude (SE) | (1.530) | (1.952) | (1.516) | (1.536) |
| Competitive preference | 2.981 | 3.085 | 3.307 | 3.048 |
| Competitive preference (SE) | (1.093) | (1.195) | (1.010) | (1.179) |
| Self-esteem | 1.885 | 1.957 | 1.875 | 1.806 |
| Self-esteem (SE) | (0.646) | (0.588) | (0.622) | (0.649) |
| Books owned | 3.000 | 2.979 | 2.909 | 3.097 |
| Books owned (SE) | (1.066) | (1.093) | (1.002) | (0.936) |
| AI exposure | 3.577 | 3.277 | 3.773 | 3.484 |
| AI exposure (SE) | (1.334) | (1.410) | (1.239) | (1.446) |
| DAT score | 83.705 | 82.582 | 83.518 | 83.535 |
| DAT score (SE) | (6.323) | (5.231) | (4.834) | (5.070) |
| AI-related variables |  |  |  |  |
| AI use |  |  | 0.818 | 0.677 |
| AI use (SE) |  |  | (0.388) | (0.471) |
| Number of queries |  |  | 2.625 | 3.113 |
| Number of queries (SE) |  |  | (2.641) | (3.694) |
| Observations | 52 | 47 | 88 | 62 |

*Notes:* Notes. This table reports descriptive statistics (standard deviations in parentheses) by treatment. Competition entry is a dummy equal to 1 if the participant chooses the tournament compensation scheme in Stage 2. Creative performance is the mean of the four creativity scores assigned to the participant’s writing by independent external evaluators in the survey experiment. Male is a dummy equal to 1 for male participants. Risk attitude is measured on a scale from 1 to 7, with higher values indicating a greater willingness to take risks. Competitive preference measures agreement with the statement “I enjoy competition” on a five-point Likert scale, with higher values indicating a stronger preference for competitive environments. Self-esteem is constructed from the Rosenberg Self-Esteem Scale (Rosenberg, 1965) and ranges from 1 to 3, with higher values indicating more positive self-evaluations. DAT score is the Divergent Association Task (DAT) score (Olson et al., 2021), computed as the average semantic distance (ranging from 0 to 100) between the words provided by the participant, with higher values indicating greater divergent-thinking ability. Books owned indicates the number of books owned by the participant at home (either in physical or electronic form) and is measured on a categorical scale: 0 = No books; 1 = Between 1 and 10 books; 2 = Between 11 and 50 books; 3 = Between 51 and 100 books; 4 = More than 100 books. AI exposure indicates how often the participant used AI tools in the last 12 months and is measured on a categorical scale: 0 = Never; 1 = Less than once per month; 2 = Once per month; 3 = Once per week; 4 = More than once per week; 5 = More than once per day. AI use is a dummy equal to 1 if the participant submitted at least one query to the AI assistant, and Number of queries is the total number of submitted prompts.

### Table 2 (p. 12) — Table 2 Creative performance

Cells found on the page: 60/60 (table_cells).

**Panel Full sample**

**Full sample**
|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
|---|---|---|---|---|---|---|---|---|---|
| Male | -0.090 | -0.088 | -0.355 | 0.011 | -0.007 | -0.385 | -0.008 | -0.090 | 0.031 |
| Male (SE) | (0.239) | (0.245) | (0.330) | (0.170) | (0.172) | (0.328) | (0.167) | (0.239) | (0.221) |
|  |  |  |  | 0.484*** |  |  |  |  |  |
| (SE) |  |  |  | (0.161) |  |  |  |  |  |
|  |  | 0.017 | -0.223 |  | 0.042 | -0.220 |  |  |  |
| (SE) |  | (0.250) | (0.336) |  | (0.239) | (0.331) |  |  |  |
|  |  |  |  |  | 0.618*** | 0.457 |  |  |  |
| (SE) |  |  |  |  | (0.222) | (0.326) |  |  |  |
|  |  |  |  |  | 0.343 | 0.069 |  |  |  |
| (SE) |  |  |  |  | (0.241) | (0.336) |  |  |  |
| Male |  |  | 0.573 |  |  | 0.592 |  |  |  |
| Male (SE) |  |  | (0.479) |  |  | (0.475) |  |  |  |
| Male |  |  |  |  |  | 0.331 |  |  |  |
| Male (SE) |  |  |  |  |  | (0.440) |  |  |  |
| Male |  |  |  |  |  | 0.604 |  |  |  |
| Male (SE) |  |  |  |  |  | (0.483) |  |  |  |
| AI use |  |  |  |  |  |  | 0.641*** |  |  |
| AI use (SE) |  |  |  |  |  |  | (0.168) |  |  |
| AI no-use |  |  |  |  |  |  | -0.007 |  |  |
| AI no-use (SE) |  |  |  |  |  |  | (0.273) |  |  |
| Number of queries |  |  |  |  |  |  |  |  | 0.320*** |
| Number of queries (SE) |  |  |  |  |  |  |  |  | (0.076) |
| Number of queries2 |  |  |  |  |  |  |  |  | -0.022*** |
| Number of queries2 (SE) |  |  |  |  |  |  |  |  | (0.005) |
| DAT score | 0.609*** | 0.608*** | 0.582*** | 0.535*** | 0.525*** | 0.495*** | 0.507** | 0.609*** | 0.229 |
| DAT score (SE) | (0.185) | (0.188) | (0.183) | (0.195) | (0.197) | (0.188) | (0.205) | (0.185) | (0.476) |
| DAT score2 | -0.004*** | -0.004*** | -0.003*** | -0.003** | -0.003** | -0.003** | -0.003** | -0.004*** | -0.001 |
| DAT score2 (SE) | (0.001) | (0.001) | (0.001) | (0.001) | (0.001) | (0.001) | (0.001) | (0.001) | (0.003) |
| Constant | -19.825*** | -19.783*** | -18.643*** | -17.048** | -16.662** | -15.314** | -15.956* | -19.825*** | -4.550 |
| Constant (SE) | (7.126) | (7.203) | (7.007) | (7.869) | (7.905) | (7.568) | (8.292) | (7.126) | (19.625) |
| F-test | 6.24 | 4.67 | 4.32 | 5.23 | 3.78 | 3.01 | 5.42 | 6.24 | 5.43 |
| Prob > F | 0.001 | 0.002 | 0.001 | 0.001 | 0.001 | 0.002 | 0.000 | 0.001 | 0.000 |
| Observations | 99 | 99 | 99 | 249 | 249 | 249 | 249 | 99 | 150 |

*Notes:* Notes. This table reports OLS estimates with robust standard errors in parentheses. The dependent variable is the participant’s Creative performance, computed as the mean of the four evaluations assigned by independent external evaluators. Columns (1)–(3) use the subsample of participants without AI. Columns (4)–(7) use the full sample, while columns (8) and (9) estimate the determinants of performance separately for the and subsamples. All specifications control for DAT score and its squared term. In Columns (2), (3), (5), and (6), treatment and female participants are the reference categories. Column (3) includes the interaction between and . Column (6) includes the interactions between and the treatment indicators. AI use is a dummy equal to one if the participant used the AI tool, whereas AI no-use is a dummy equal to one if no prompt was submitted. Number of queries2 and DAT score2 are the squared terms of Number of queries and DAT score, respectively. The other remarks of Table 1 apply. Significance levels: , , .

### Table 3 (p. 15) — Table 3 Gender differences in competition entry

Cells found on the page: 42/42 (table_cells).

|  | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Gender difference | 0.225*** | 0.279*** |  |  |
| Gender difference (SE) | (0.056) | (0.082) |  |  |
| Gender difference in |  |  | 0.346*** | 0.255** |
| Gender difference in (SE) |  |  | (0.128) | (0.122) |
| Gender difference in |  |  | 0.255* | 0.125 |
| Gender difference in (SE) |  |  | (0.147) | (0.141) |
| Gender difference in |  |  | 0.227** | 0.077 |
| Gender difference in (SE) |  |  | (0.104) | (0.097) |
| Gender difference in |  |  | 0.116 | -0.063 |
| Gender difference in (SE) |  |  | (0.128) | (0.118) |
| Risk attitude |  |  |  | 0.053*** |
| Risk attitude (SE) |  |  |  | (0.020) |
| Competitive preference |  |  |  | 0.094*** |
| Competitive preference (SE) |  |  |  | (0.028) |
| Self-esteem |  |  |  | 0.123*** |
| Self-esteem (SE) |  |  |  | (0.045) |
| Books owned |  |  |  | -0.008 |
| Books owned (SE) |  |  |  | (0.027) |
| AI exposure |  |  |  | -0.046** |
| AI exposure (SE) |  |  |  | (0.020) |
| Wald | 13.43 | 8.58 | 15.89 | 58.25 |
| Prob | 0.000 | 0.003 | 0.026 | 0.000 |
| Observations | 249 | 99 | 249 | 249 |

*Notes:* Notes. This table reports average marginal effects from Probit models with robust standard errors in parentheses. The dependent variable equals one if the participant chooses tournament compensation in Stage 2. Column (2) restricts the sample to treatments without AI availability. All other notes to Table 1 apply. Significance levels: , , .

### Table 4 (p. 18) — Table 4 Underconfidence and competition entry

Cells found on the page: 42/42 (table_cells).

|  | Self-esteem (1) | Underconfidence (2) |
|---|---|---|
| Gender difference in | 0.255** | 0.204* |
| Gender difference in (SE) | (0.122) | (0.120) |
| Gender difference in | 0.125 | 0.146 |
| Gender difference in (SE) | (0.141) | (0.138) |
| Gender difference in | 0.077 | 0.096 |
| Gender difference in (SE) | (0.097) | (0.094) |
| Gender difference in | -0.063 | -0.046 |
| Gender difference in (SE) | (0.118) | (0.118) |
| Confidence measures |  |  |
| Self-esteem | 0.123*** |  |
| Self-esteem (SE) | (0.045) |  |
| Underconfidence |  | -0.082*** |
| Underconfidence (SE) |  | (0.020) |
| Additional controls |  |  |
| Risk attitude | 0.053*** | 0.052*** |
| Risk attitude (SE) | (0.020) | (0.020) |
| Competitive preference | 0.094*** | 0.090*** |
| Competitive preference (SE) | (0.028) | (0.028) |
| Books owned | -0.008 | 0.002 |
| Books owned (SE) | (0.027) | (0.027) |
| AI exposure | -0.046** | -0.039* |
| AI exposure (SE) | (0.020) | (0.020) |
| Wald | 58.25 | 72.72 |
| Prob > | 0.000 | 0.000 |
| Observations | 249 | 249 |

*Notes:* Notes. This table reports average marginal effects from Probit models of competition entry, with robust standard errors in parentheses. The dependent variable equals one if the participant chooses tournament compensation in Stage 2. Column (1) reproduces the baseline specification reported in Table 3, including treatment-by-gender interactions, risk attitude, competitive preference, self-esteem, books owned, and prior AI exposure. Column (2) replaces self-esteem with the underconfidence measure. Underconfidence is defined as the difference between the participant’s subjective rank belief and the modal rank obtained from 1, 000 simulations of randomly generated gender-balanced comparison groups. Positive values indicate greater underconfidence. The other remarks of Table 3 apply. Significance levels: , , .

### Table 5 (p. 20) — Table 5 Determinants of underconfidence

Cells found on the page: 30/30 (table_cells).

|  | Average AI effect (1) | Gender-specific AI effects (2) |
|---|---|---|
| Male | -0.187 | -0.223 |
| Male (SE) | (0.135) | (0.216) |
| Self-esteem | -0.208** | -0.211** |
| Self-esteem (SE) | (0.106) | (0.106) |
| Number of queries filled | 0.173*** | 0.173*** |
| Number of queries filled (SE) | (0.050) | (0.050) |
| Number of queries filled2 | -0.010*** | -0.010*** |
| Number of queries filled2 (SE) | (0.003) | (0.003) |
| AI effects |  |  |
| AI | -0.381** |  |
| AI (SE) | (0.167) |  |
| AI (women) |  | -0.407** |
| AI (women) (SE) |  | (0.195) |
| AI (men) |  | -0.347 |
| AI (men) (SE) |  | (0.241) |
| Wald | 20.81 | 20.84 |
| Prob > | 0.001 | 0.002 |
| Observations | 249 | 249 |

*Notes:* Notes. This table reports ordered probit coefficients, with robust standard errors in parentheses. The dependent variable is the underconfidence measure. Column (1) estimates the average effect of AI availability on underconfidence. Column (2) allows the effect of AI to vary by gender. Both specifications additionally control for gender, self-esteem, and the intensity of AI use, measured by the number of submitted queries and its squared term. The reported effects for women and men are obtained from post-estimation linear combinations. The other remarks of Tables 3 and 4 apply. Significance levels: , , .

### Table 6 (p. 23) — Table 6 Creative Performance and Ranking by Treatment, Gender, and Competition Choice

Cells found on the page: 56/56 (table_cells).

**Panel Panel A: Creative performance score**

**Panel A: Creative performance score**
|  | Do not compete T | Do not compete T&AI | Compete T | Compete T&AI |
|---|---|---|---|---|
| Women | 5.825 | 6.366 | 6.000 | 6.188 |
| Women (SE) | (1.293) | (1.252) | (1.351) | (1.324) |
| Women (median) | [5.875] | [6.250] | [5.500] | [6.375] |
| Men | 5.182 | 6.014 | 5.500 | 6.433 |
| Men (SE) | (0.936) | (1.561) | (1.575) | (1.405) |
| Men (median) | [5.500] | [6.000] | [5.750] | [6.000] |

**Panel Panel B: Benchmark rank**

**Panel B: Benchmark rank**
|  | Do not compete T | Do not compete T&AI | Compete T | Compete T&AI |
|---|---|---|---|---|
| Women | 2.167 | 2.464 | 2.167 | 2.375 |
| Women (SE) | (0.983) | (0.999) | (0.983) | (1.088) |
| Women (median) | [2.000] | [2.000] | [2.000] | [2.000] |
| Men | 2.818 | 2.611 | 2.533 | 2.577 |
| Men (SE) | (0.982) | (1.145) | (1.187) | (1.206) |
| Men (median) | [3.000] | [3.000] | [3.000] | [3.000] |
| Observations | 20 | 28 | 6 | 16 |
|  | 11 | 18 | 15 | 26 |

*Notes:* Notes: Means are reported first, standard deviations in parentheses, and medians in square brackets. The creative-performance score is the average score assigned by the external evaluators. The benchmark rank is the modal rank obtained from 1, 000 Monte Carlo simulations of randomly generated gender-balanced comparison groups; see Table 4 for details. Lower values indicate better relative performance. The first row of observations refers to women and the second row to men.

### Table 1 (p. 30) — Table 1 Creative performance: robustness checks

Cells found on the page: 60/60 (table_cells).

**Panel Full sample**

**Full sample**
|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| Male | -0.022 | -0.032 | -0.398 | -0.044 | -0.147 | 0.057 |
| Male (SE) | (0.178) | (0.180) | (0.335) | (0.173) | (0.256) | (0.243) |
|  | 0.504*** |  |  |  |  |  |
| (SE) | (0.160) |  |  |  |  |  |
|  |  | 0.069 | -0.185 |  |  |  |
| (SE) |  | (0.242) | (0.334) |  |  |  |
|  |  |  |  |  | 0.657*** | 0.531* |
| (SE) |  |  |  |  | (0.219) | (0.321) |
|  |  |  |  |  | 0.371 | 0.073 |
| (SE) |  |  |  |  | (0.240) | (0.341) |
| Male |  |  | 0.582 |  |  |  |
| Male (SE) |  |  | (0.472) |  |  |  |
| Male |  |  |  |  |  | 0.263 |
| Male (SE) |  |  |  |  |  | (0.431) |
| Male |  |  |  |  |  | 0.665 |
| Male (SE) |  |  |  |  |  | (0.490) |
| AI use |  |  |  | 0.678*** |  |  |
| AI use (SE) |  |  |  | (0.166) |  |  |
| AI no-use |  |  |  | -0.018 |  |  |
| AI no-use (SE) |  |  |  | (0.274) |  |  |
| Number of queries |  |  |  |  |  | 0.317*** |
| Number of queries (SE) |  |  |  |  |  | (0.077) |
| Number of queries2 |  |  |  |  |  | -0.022*** |
| Number of queries2 (SE) |  |  |  |  |  | (0.005) |
| DAT score | 0.542** | 0.532** | 0.503** | 0.515** | 0.679*** | 0.180 |
| DAT score (SE) | (0.212) | (0.214) | (0.207) | (0.227) | (0.170) | (0.485) |
| DAT score2 | -0.003** | -0.003** | -0.003** | -0.003** | -0.004*** | -0.001 |
| DAT score2 (SE) | (0.001) | (0.001) | (0.001) | (0.001) | (0.001) | (0.003) |
| Risk attitude | 0.038 | 0.038 | 0.038 | 0.036 | 0.148* | -0.080 |
| Risk attitude (SE) | (0.065) | (0.065) | (0.064) | (0.063) | (0.083) | (0.094) |
| Competitive preference | -0.095 | -0.103 | -0.104 | -0.094 | -0.154 | -0.012 |
| Competitive preference (SE) | (0.090) | (0.089) | (0.090) | (0.088) | (0.110) | (0.138) |
| Self-esteem | 0.123 | 0.117 | 0.098 | 0.150 | 0.088 | 0.119 |
| Self-esteem (SE) | (0.135) | (0.134) | (0.133) | (0.128) | (0.180) | (0.173) |
| Books owned | 0.073 | 0.082 | 0.098 | 0.103 | 0.045 | 0.126 |
| Books owned (SE) | (0.076) | (0.078) | (0.082) | (0.075) | (0.105) | (0.108) |
| AI exposure | 0.051 | 0.046 | 0.049 | 0.035 | -0.052 | 0.100 |
| AI exposure (SE) | (0.066) | (0.067) | (0.068) | (0.066) | (0.100) | (0.089) |
| Constant | -17.804** | -17.388** | -16.113* | -16.761* | -22.745*** | -3.250 |
| Constant (SE) | (8.612) | (8.661) | (8.364) | (9.239) | (6.556) | (19.973) |
| F-test | 2.68 | 2.47 | 2.17 | 3.51 | 3.98 | 3.28 |
| Prob > F | 0.006 | 0.006 | 0.009 | 0.000 | 0.001 | 0.001 |
| Observations | 249 | 249 | 249 | 249 | 99 | 150 |

*Notes:* Notes. This table reports OLS estimates with robust standard errors in parentheses. The dependent variable is the participant’s Creative performance, computed as the mean of the four evaluations assigned by independent external evaluators. All specifications include the controls used in the corresponding columns of Table 2 in the main paper and additionally control for risk attitude, competitive preference, self-esteem, books owned, and AI exposure. The other remarks of Table 2 in the paper apply. Significance levels: , , .

### Table 2 (p. 32) — Table 2 Balance of individual characteristics across treatments

Cells found on the page: 47/47 (table_cells).

|  | Risk attitude (1) | Competitive preference (2) | Self-esteem (3) | Books owned (4) | AI exposure (5) |
|---|---|---|---|---|---|
|  | -0.229 | 0.085 | 0.132 | -0.021 | -0.229 |
| (SE) | (0.229) | (0.218) | (0.223) | (0.217) | (0.206) |
|  | -0.115 | 0.294* | -0.018 | -0.091 | 0.184 |
| (SE) | (0.168) | (0.175) | (0.202) | (0.182) | (0.186) |
|  | -0.330* | 0.067 | -0.143 | 0.097 | -0.076 |
| (SE) | (0.181) | (0.200) | (0.221) | (0.190) | (0.207) |
| Constant |  |  |  | 3.000*** |  |
| Constant (SE) |  |  |  | (0.148) |  |
| Wald /F-test | 3.69 | 3.55 | 1.63 | 0.46 | 5.47 |
| Prob > /F | 0.297 | 0.315 | 0.653 | 0.709 | 0.140 |
| Observations | 249 | 249 | 249 | 249 | 249 |

*Notes:* Notes. This table reports robust ordered probit estimates in columns (1)–(3) and (5), and OLS estimates with robust standard errors in column (4). The dependent variables are, respectively, risk attitude, competitive preference, self-esteem, books owned, and AI exposure, as measured in the post-experimental questionnaire. The purpose of these estimations is to test whether individual characteristics are balanced across treatment groups. Treatment is the reference category in all specifications. The table reports the Wald statistic for the ordered probit models and the statistic for the OLS model. Significance levels: , , .

### Figure 1 (p. 7) — Figure 1 Time flow of the experimental study

A visual diagram of the experimental study time flow with no numbers printed in the text layer.

### Figure 2 (p. 22) — Figure 2 Creative performance distributions by gender and competition choice

Kernel-density plots of creative-performance scores by gender, treatment, and competition choice. No numbers printed in the text layer.

### Numbers stated in the text

- p. 6 ✓ “We implement a 22 experimental design, varying the incentive scheme under which subjects performed the task (Piece Rate vs Tournament) and whether Artificial Intelligence was available or not (AI vs No-AI).” — Experimental design.
- p. 6 ✓ “In the Piece Rate treatment ( ), participants received 0.6 euros multiplied by the average creativity score assigned by external evaluators.” — Piece rate payment multiplier.
- p. 6 ✓ “The participant obtaining the highest creativity score within the group received 2.4 euros multiplied by the average creativity score assigned by external evaluators, while all other group members received zero.” — Tournament payment multiplier.
- p. 7 ✓ “Sessions included up to twenty participants and lasted approximately fifty minutes.” — Session size and duration.
- p. 8 ✓ “Creativity was measured on a scale ranging from 0 to 10.” — Creativity measurement scale.
- p. 11 ✓ “In Column (4), we observe that the coefficient on is positive and statistically significant (), indicating that participants assigned to AI treatments achieve, on average, creativity scores approximately 0.48 points higher than participants in the non-AI treatments.” — AI effect on creative performance.
- p. 15 ✓ “Male participants are approximately 22.5 percentage points more likely than female participants to choose tournament compensation ().” — Gender difference in competition entry.
- p. 16 ✓ “In the absence of AI, men are 27.9 percentage points more likely than women to enter competition ().” — Gender gap in tournament entry without AI.
- p. 17 ✓ “In Stage 3 of the laboratory experiment, participants were asked to report the rank they expected to obtain in a gender-balanced tournament group, ranging from first to fourth.7” — Expected rank elicitation scale.
- p. 17 ✓ “In Stage 3 of the laboratory experiment, participants were asked to report the rank they expected to obtain in a gender-balanced tournament group, ranging from first to  fourth.7 Their reports were incentivized: participants received €2 for each correct prediction.” — Payment for correct rank predictions.
- p. 19 ✓ “A one-unit increase in underconfidence is associated with an 8.2 percentage point lower probability of entering competition.” — Association between underconfidence and competition entry.
- p. 27 ✓ “A total of 20 people are participating in this experiment.” — Sample size of an experimental session.
- p. 27 ✓ “The experiment consists of 3 consecutive phases: Phase 1, Phase 2, and Phase 3.” — Experimental design phases.
- p. 27 ✓ “In addition to the earnings you obtain during the experiment, you will receive € 3 for arriving on time.” — Fixed payment for laboratory participants.
- p. 27 ✓ “At the end of this session, your composition will be sent to 4 evaluators randomly selected from approximately 2000 Italian-speaking individuals (male or female) registered on the Prolific platform.” — Sample of external evaluators.
- p. 27 ✓ “We suggest that you do not exceed 150 words and do not spend more than 15 minutes completing your composition.” — Task instructions guidelines.
- p. 28 ✓ “Specifically, for each composition, the arithmetic mean of the 4 evaluations will be calculated.” — Creative score calculation.
- p. 28 ✓ “Specifically, each group consists of 4 participants: 2 men and 2 women.” — Tournament group composition.
- p. 28 ✓ “Each evaluator will be asked to carefully read your composition and answer the following question: “In general, from 0 to 10, where 0 is the minimum and 10 is the maximum, how do you rate the level of creativity of this composition?”” — Creativity evaluation scale instructions.
- p. 29 ✓ “The expected duration of the experiment, including the time required to complete the questionnaire, is approximately 15 minutes.” — Session duration for evaluators.
- p. 29 ✓ “How are earnings determined in Phase 3? For each correct guess, you will earn € 2.” — Payment for correct guesses in Stage 3.
- p. 29 ✓ “For participating in this experiment, you will receive a payment of £3 (British pounds).” — Evaluators payment.

## c. The estimates mapped to the estimands

### E1 — In Creative writing and competition entry, Tournament versus Piece Rate on Creative performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | supporting | Table 1, row Creative performance | Descriptive means | 52 | 5.615 | 1.317 | 47 | 5.681 | 1.089 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “\| Creative performance \| 5.615 \| 5.681 \| 6.281 \| 6.000 \|” |  |
| est_2 | main | Table 2, panel Full sample, col (2) | OLS with DAT score controls, no-AI subsample |  | 5.615 |  |  |  |  | 99 | 0.017 | 0.017 | regression_coefficient | points | 0.25 |  |  |  |  |  | p. 12 ✓ “\|  \|  \| 0.017 \| -0.223 \|  \| 0.042 \| -0.220 \|  \|  \|  \|” | p. 11 ✓ “performance does not differ significantly between Tournament and Piece Rate (column 2)” |
| est_3 | robustness | Table 1, panel Full sample, col (2) | OLS with extended individual controls |  | 5.615 |  |  |  |  | 249 | 0.069 | 0.069 | regression_coefficient | points | 0.242 |  |  |  |  |  | p. 30 ✓ “\|  \|  \| 0.069 \| -0.185 \|  \|  \|  \|” |  |

*Why est_2 is the main estimate:* Main regression specification for this comparison stated in the text.

### E2 — In Creative writing and competition entry, Tournament versus Piece Rate on Creative performance, for Women.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | supporting | Table 1, row Female | Descriptive means |  | 5.865 | 1.281 |  | 5.617 | 1.102 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “\| Female \| 5.865 \| 5.617 \| 6.301 \| 5.934 \|” |  |
| est_5 | main | Table 2, panel Full sample, col (3) | OLS with DAT controls and treatment interaction, no-AI subsample |  | 5.865 |  |  |  |  | 99 | -0.223 | -0.223 | regression_coefficient | points | 0.336 |  |  |  |  |  | p. 12 ✓ “\|  \|  \| 0.017 \| -0.223 \|  \| 0.042 \| -0.220 \|  \|  \|  \|” |  |
| est_6 | robustness | Table 1, panel Full sample, col (3) | OLS with extended individual controls |  | 5.865 |  |  |  |  | 249 | -0.185 | -0.185 | regression_coefficient | points | 0.334 |  |  |  |  |  | p. 30 ✓ “\|  \|  \| 0.069 \| -0.185 \|  \|  \|  \|” |  |

*Why est_5 is the main estimate:* Main regression specification with interaction term evaluating the effect for women.

### E3 — In Creative writing and competition entry, Tournament versus Piece Rate on Creative performance, for Men.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 1, row Male | Descriptive means |  | 5.365 | 1.329 |  | 5.794 | 1.091 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “\| Male \| 5.365 \| 5.794 \| 6.261 \| 6.104 \|” |  |

*Why est_7 is the main estimate:* Descriptive statistics without a test; effect is not directly printed as a separate coefficient.

### E4 — In Creative writing and competition entry, Tournament versus Piece Rate on Creative performance, for Men vs Women.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 2, panel Full sample, col (3), row Male | OLS interaction model |  |  |  |  |  |  | 99 | 0.573 | 0.573 | interaction | points | 0.479 |  |  |  |  |  | p. 12 ✓ “\| Male \|  \|  \| 0.573 \|  \|  \| 0.592 \|  \|  \|  \|” |  |
| est_9 | robustness | Table 1, panel Full sample, col (3), row Male | OLS interaction model with additional controls |  |  |  |  |  |  | 249 | 0.582 | 0.582 | interaction | points | 0.472 |  |  |  |  |  | p. 30 ✓ “\| Male \|  \|  \| 0.582 \|  \|  \|  \|” |  |

*Why est_8 is the main estimate:* Main interaction regression.

### E5 — In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Creative performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 2, panel Full sample, col (4) | OLS with DAT controls, full sample |  |  |  |  |  |  | 249 | 0.484*** | 0.484 | regression_coefficient | points | 0.161 |  |  |  |  |  | p. 12 ✓ “\|  \|  \|  \|  \| 0.484*** \|  \|  \|  \|  \|  \|” | p. 11 ✓ “In Column (4), we observe that the coefficient on is positive and statistically significant (), indicating that participants assigned to AI treatments achieve, on average, creativity scores approximately 0.48 points higher than participants in the non-AI treatments.” |
| est_11 | robustness | Table 1, panel Full sample, col (4) | OLS with extended individual controls |  |  |  |  |  |  | 249 | 0.504*** | 0.504 | regression_coefficient | points | 0.16 |  |  |  |  |  | p. 30 ✓ “\|  \| 0.504*** \|  \|  \|  \|  \|  \|” |  |

*Why est_10 is the main estimate:* Main pooled treatment effect emphasized in the text.

### E6 — In Creative writing and competition entry, Piece Rate versus Tournament on Creative performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 2, panel Full sample, col (5) | OLS with DAT controls, full sample |  | 5.681 |  |  |  |  | 249 | 0.042 | 0.042 | regression_coefficient | points | 0.239 |  |  |  |  |  | p. 12 ✓ “\|  \|  \| 0.017 \| -0.223 \|  \| 0.042 \| -0.220 \|  \|  \|  \|” |  |

*Why est_12 is the main estimate:* Main text specifies T as the reference group for this regression.

### E7 — In Creative writing and competition entry, Piece Rate & AI versus Tournament on Creative performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 2, panel Full sample, col (5) | OLS with DAT controls |  | 5.681 |  |  |  |  | 249 | 0.618*** | 0.618 | regression_coefficient | points | 0.222 |  |  |  |  |  | p. 12 ✓ “\|  \|  \|  \|  \|  \| 0.618*** \| 0.457 \|  \|  \|  \|” |  |
| est_14 | robustness | Table 1, panel Full sample, col (5) | OLS with extended individual controls |  | 5.681 |  |  |  |  | 249 | 0.657*** | 0.657 | regression_coefficient | points | 0.219 |  |  |  |  |  | p. 30 ✓ “\|  \|  \|  \|  \|  \| 0.657*** \| 0.531* \|” |  |

*Why est_13 is the main estimate:* Main regression comparing PR&AI to T.

### E8 — In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 2, panel Full sample, col (5) | OLS with DAT controls |  | 5.681 |  |  |  |  | 249 | 0.343 | 0.343 | regression_coefficient | points | 0.241 |  |  |  |  |  | p. 12 ✓ “\|  \|  \|  \|  \|  \| 0.343 \| 0.069 \|  \|  \|  \|” |  |
| est_16 | robustness | Table 1, panel Full sample, col (5) | OLS with extended individual controls |  | 5.681 |  |  |  |  | 249 | 0.371 | 0.371 | regression_coefficient | points | 0.24 |  |  |  |  |  | p. 30 ✓ “\|  \|  \|  \|  \|  \| 0.371 \| 0.073 \|” |  |

*Why est_15 is the main estimate:* Main regression comparing T&AI to T.

### E9 — In Creative writing and competition entry, Piece Rate versus Tournament on Creative performance, for Women.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 2, panel Full sample, col (6) | OLS with treatment and gender interactions |  | 5.617 |  |  |  |  | 249 | -0.220 | -0.22 | regression_coefficient | points | 0.331 |  |  |  |  |  | p. 12 ✓ “\|  \|  \| 0.017 \| -0.223 \|  \| 0.042 \| -0.220 \|  \|  \|  \|” |  |

*Why est_17 is the main estimate:* Main regression specifying treatment T and female as reference.

### E10 — In Creative writing and competition entry, Piece Rate & AI versus Tournament on Creative performance, for Women.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 2, panel Full sample, col (6) | OLS with treatment and gender interactions |  | 5.617 |  |  |  |  | 249 | 0.457 | 0.457 | regression_coefficient | points | 0.326 |  |  |  |  |  | p. 12 ✓ “\|  \|  \|  \|  \|  \| 0.618*** \| 0.457 \|  \|  \|  \|” |  |
| est_19 | robustness | Table 1, panel Full sample, col (6) | OLS with extended individual controls and interactions |  | 5.617 |  |  |  |  | 249 | 0.531* | 0.531 | regression_coefficient | points | 0.321 |  |  |  |  |  | p. 30 ✓ “\|  \|  \|  \|  \|  \| 0.657*** \| 0.531* \|” |  |

*Why est_18 is the main estimate:* Main regression estimating the effect of PR&AI for women.

### E11 — In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Women.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 2, panel Full sample, col (6) | OLS with treatment and gender interactions |  | 5.617 |  |  |  |  | 249 | 0.069 | 0.069 | regression_coefficient | points | 0.336 |  |  |  |  |  | p. 12 ✓ “\|  \|  \|  \|  \|  \| 0.343 \| 0.069 \|  \|  \|  \|” |  |
| est_21 | robustness | Table 1, panel Full sample, col (6) | OLS with extended individual controls and interactions |  | 5.617 |  |  |  |  | 249 | 0.073 | 0.073 | regression_coefficient | points | 0.341 |  |  |  |  |  | p. 30 ✓ “\|  \|  \|  \|  \|  \| 0.371 \| 0.073 \|” |  |

*Why est_20 is the main estimate:* Main regression estimating the effect of T&AI for women.

### E12 — In Creative writing and competition entry, Piece Rate versus Tournament on Creative performance, for Men.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 1, row Male | Descriptive means |  | 5.794 | 1.091 |  | 5.365 | 1.329 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “\| Male \| 5.365 \| 5.794 \| 6.261 \| 6.104 \|” |  |

*Why est_22 is the main estimate:* Descriptive statistics presented without a test.

### E13 — In Creative writing and competition entry, Piece Rate & AI versus Tournament on Creative performance, for Men.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 1, row Male | Descriptive means |  | 5.794 | 1.091 |  | 6.261 | 1.468 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “\| Male \| 5.365 \| 5.794 \| 6.261 \| 6.104 \|” |  |

*Why est_23 is the main estimate:* Descriptive statistics presented without a test.

### E14 — In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Men.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 1, row Male | Descriptive means |  | 5.794 | 1.091 |  | 6.104 | 1.461 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “\| Male \| 5.365 \| 5.794 \| 6.261 \| 6.104 \|” |  |

*Why est_24 is the main estimate:* Descriptive statistics presented without a test.

### E15 — In Creative writing and competition entry, Piece Rate versus Tournament on Creative performance, for Men vs Women.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 2, panel Full sample, col (6), row Male | OLS interaction model |  |  |  |  |  |  | 249 | 0.592 | 0.592 | interaction | points | 0.475 |  |  |  |  |  | p. 12 ✓ “\| Male \|  \|  \| 0.573 \|  \|  \| 0.592 \|  \|  \|  \|” |  |

*Why est_25 is the main estimate:* Main interaction regression.

### E16 — In Creative writing and competition entry, Piece Rate & AI versus Tournament on Creative performance, for Men vs Women.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 2, panel Full sample, col (6), row Male | OLS interaction model |  |  |  |  |  |  | 249 | 0.331 | 0.331 | interaction | points | 0.44 |  |  |  |  |  | p. 12 ✓ “\| Male \|  \|  \|  \|  \|  \| 0.331 \|  \|  \|  \|” |  |
| est_27 | robustness | Table 1, panel Full sample, col (6), row Male | OLS interaction model with extended individual controls |  |  |  |  |  |  | 249 | 0.263 | 0.263 | interaction | points | 0.431 |  |  |  |  |  | p. 30 ✓ “\| Male \|  \|  \|  \|  \|  \| 0.263 \|” |  |

*Why est_26 is the main estimate:* Main interaction regression.

### E17 — In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Men vs Women.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 2, panel Full sample, col (6), row Male | OLS interaction model |  |  |  |  |  |  | 249 | 0.604 | 0.604 | interaction | points | 0.483 |  |  |  |  |  | p. 12 ✓ “\| Male \|  \|  \|  \|  \|  \| 0.604 \|  \|  \|  \|” |  |
| est_29 | robustness | Table 1, panel Full sample, col (6), row Male | OLS interaction model with extended individual controls |  |  |  |  |  |  | 249 | 0.665 | 0.665 | interaction | points | 0.49 |  |  |  |  |  | p. 30 ✓ “\| Male \|  \|  \|  \|  \|  \| 0.665 \|” |  |

*Why est_28 is the main estimate:* Main interaction regression.

### E18 — In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Creative performance, for Active AI users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 2, panel Full sample, col (7), row AI use | OLS with AI usage dummies |  |  |  |  |  |  | 249 | 0.641*** | 0.641 | regression_coefficient | points | 0.168 |  |  |  |  |  | p. 12 ✓ “\| AI use \|  \|  \|  \|  \|  \|  \| 0.641*** \|  \|  \|” | p. 13 ✓ “The coefficient on is ( ), whereas the coefficient on is close to zero and statistically insignificant” |
| est_31 | robustness | Table 1, panel Full sample, col (4), row AI use | OLS with AI usage dummies and extended individual controls |  |  |  |  |  |  | 249 | 0.678*** | 0.678 | regression_coefficient | points | 0.166 |  |  |  |  |  | p. 30 ✓ “\| AI use \|  \|  \|  \| 0.678*** \|  \|  \|” |  |

*Why est_30 is the main estimate:* Main regression specifying AI use explicitly.

### E19 — In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Creative performance, for AI non-users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table 2, panel Full sample, col (7), row AI no-use | OLS with AI usage dummies |  |  |  |  |  |  | 249 | -0.007 | -0.007 | regression_coefficient | points | 0.273 |  |  |  |  |  | p. 12 ✓ “\| AI no-use \|  \|  \|  \|  \|  \|  \| -0.007 \|  \|  \|” | p. 13 ✓ “whereas the coefficient on is close to zero and statistically insignificant ( , )” |
| est_33 | robustness | Table 1, panel Full sample, col (4), row AI no-use | OLS with AI usage dummies and extended individual controls |  |  |  |  |  |  | 249 | -0.018 | -0.018 | regression_coefficient | points | 0.274 |  |  |  |  |  | p. 30 ✓ “\| AI no-use \|  \|  \|  \| -0.018 \|  \|  \|” |  |

*Why est_32 is the main estimate:* Main regression specifying AI non-use explicitly.

### E20 — In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Women competitors.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table 6, panel Panel A: Creative performance score, col Compete T, row Women | Descriptive means | 6 | 6.0 | 1.351 | 16 | 6.188 | 1.324 |  |  |  |  |  |  |  |  |  |  |  | p. 23 ✓ “\| Women \| 5.825 \| 6.366 \| 6.000 \| 6.188 \|” |  |

*Why est_34 is the main estimate:* Descriptive statistic breaking down performance by competition entry choice.

### E21 — In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Men competitors.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table 6, panel Panel A: Creative performance score, col Compete T, row Men | Descriptive means | 15 | 5.5 | 1.575 | 26 | 6.433 | 1.405 |  |  |  |  |  |  |  |  |  |  |  | p. 23 ✓ “\| Men \| 5.182 \| 6.014 \| 5.500 \| 6.433 \|” |  |

*Why est_35 is the main estimate:* Descriptive statistic breaking down performance by competition entry choice.

### E22 — In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Women non-competitors.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table 6, panel Panel A: Creative performance score, col Do not compete T, row Women | Descriptive means | 20 | 5.825 | 1.293 | 28 | 6.366 | 1.252 |  |  |  |  |  |  |  |  |  |  |  | p. 23 ✓ “\| Women \| 5.825 \| 6.366 \| 6.000 \| 6.188 \|” |  |

*Why est_36 is the main estimate:* Descriptive statistic breaking down performance by competition entry choice.

### E23 — In Creative writing and competition entry, Tournament & AI versus Tournament on Creative performance, for Men non-competitors.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table 6, panel Panel A: Creative performance score, col Do not compete T, row Men | Descriptive means | 11 | 5.182 | 0.936 | 18 | 6.014 | 1.561 |  |  |  |  |  |  |  |  |  |  |  | p. 23 ✓ “\| Men \| 5.182 \| 6.014 \| 5.500 \| 6.433 \|” |  |

*Why est_37 is the main estimate:* Descriptive statistic breaking down performance by competition entry choice.

### E24 — In Creative writing and competition entry, Tournament & AI versus Tournament on Competition entry, for Women.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table 1, row Female | Descriptive proportions |  | 0.333 |  |  | 0.342 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “\| Female \| 0.231 \| 0.333 \| 0.364 \| 0.342 \|” |  |

*Why est_38 is the main estimate:* Descriptive statistic, as this specific contrast was not explicitly estimated via regression in Table 3.

### E25 — In Creative writing and competition entry, Tournament & AI versus Tournament on Competition entry, for Men.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table 1, row Male | Descriptive proportions |  | 0.588 |  |  | 0.458 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “\| Male \| 0.577 \| 0.588 \| 0.591 \| 0.458 \|” |  |

*Why est_39 is the main estimate:* Descriptive statistic, as this specific contrast was not explicitly estimated via regression in Table 3.

### E26 — In Creative writing and competition entry, Tournament & AI versus Tournament on Competition entry, for Men vs Women.

*No estimate mapped.*

### E27 — In Creative writing and competition entry, Piece Rate & AI versus Piece Rate on Competition entry, for Women.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table 1, row Female | Descriptive proportions |  | 0.231 |  |  | 0.364 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “\| Female \| 0.231 \| 0.333 \| 0.364 \| 0.342 \|” |  |

*Why est_40 is the main estimate:* Descriptive statistic, as this specific contrast was not explicitly estimated via regression in Table 3.

### E28 — In Creative writing and competition entry, Piece Rate & AI versus Piece Rate on Competition entry, for Men.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Table 1, row Male | Descriptive proportions |  | 0.577 |  |  | 0.591 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “\| Male \| 0.577 \| 0.588 \| 0.591 \| 0.458 \|” |  |

*Why est_41 is the main estimate:* Descriptive statistic, as this specific contrast was not explicitly estimated via regression in Table 3.

### E29 — In Creative writing and competition entry, Piece Rate & AI versus Piece Rate on Competition entry, for Men vs Women.

*No estimate mapped.*

### E30 — In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Underconfidence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42 | main | Table 5, col (1), row AI | Ordered probit controlling for individual characteristics and use intensity |  |  |  |  |  |  | 249 | -0.381** | -0.381 | regression_coefficient | ordered probit coefficients | 0.167 |  |  |  |  |  | p. 20 ✓ “\| AI \| -0.381** \|  \|” |  |

*Why est_42 is the main estimate:* Main regression of AI on underconfidence.

### E31 — In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Underconfidence, for Women.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43 | main | Table 5, col (2), row AI (women) | Ordered probit controlling for individual characteristics and use intensity |  |  |  |  |  |  | 249 | -0.407** | -0.407 | regression_coefficient | ordered probit coefficients | 0.195 |  |  |  |  |  | p. 20 ✓ “\| AI (women) \|  \| -0.407** \|” |  |

*Why est_43 is the main estimate:* Main regression estimating AI effect for women via post-estimation linear combination.

### E32 — In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Underconfidence, for Men.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44 | main | Table 5, col (2), row AI (men) | Ordered probit controlling for individual characteristics and use intensity |  |  |  |  |  |  | 249 | -0.347 | -0.347 | regression_coefficient | ordered probit coefficients | 0.241 |  |  |  |  |  | p. 20 ✓ “\| AI (men) \|  \| -0.347 \|” |  |

*Why est_44 is the main estimate:* Main regression estimating AI effect for men via post-estimation linear combination.

### E33 — In Creative writing and competition entry, AI (pooled PR&AI and T&AI) versus No AI (pooled PR and T) on Underconfidence, for Men vs Women.

*No estimate mapped.*

### Estimands without a number

- E26: The paper maps interactions for men vs women on creative performance, but did not estimate the men vs women treatment effect difference of AI vs no AI explicitly on competition entry.
- E29: The paper does not estimate the men vs women treatment effect difference of AI vs no AI on competition entry.
- E33: The interaction parameter estimating the gender difference in the effect of AI on underconfidence is not printed.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Col (1), row Gender difference: Men vs Women on Competition entry, full sample
- Table 3, Col (2), row Gender difference: Men vs Women on Competition entry, No AI subsample
- Table 3, Col (3), row Gender difference in: Men vs Women on Competition entry within a specific treatment arm
- Table 4, Col (2), row Underconfidence: Effect of Underconfidence on Competition entry
- Table 5, Col (1), row Self-esteem: Effect of Self-esteem on Underconfidence

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "lab_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 7 ✓) |
| experimental_design | "across_person" (p. 7 ✓) |
| unit_of_analysis | "individual" (p. 6 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 249 (p. 7 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 6 ✓) |
| focus_topic | "inequality" (p. 3 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 5 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study examines gender differences in willingness to compete and whether generative AI mitigates this gap using a creative writing task." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Creative writing and competition entry" |
| task_label | "writing_editing" (p. 6 ✓) |
| soc_major_group | "27" (p. 6 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Participants wrote a short creative text on a given prompt and then chose their payment scheme (piece-rate or tournament) for it." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Piece Rate" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "primarily university students enrolled in economics-related programs" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Italy"] (p. 7 ✓) |
| n_arm | 52 (p. 10 ✓) |
| arm_description | "Participants completed the task without AI and were compensated via a piece-rate scheme based on their creativity score." (p. 6 ✓) |
| arm_notes | "" |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Tournament" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "primarily university students enrolled in economics-related programs" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Italy"] (p. 7 ✓) |
| n_arm | 47 (p. 10 ✓) |
| arm_description | "Participants completed the task without AI and were assigned to a gender-balanced competitive tournament scheme." (p. 6 ✓) |
| arm_notes | "" |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "No AI (pooled PR and T)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "primarily university students enrolled in economics-related programs" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Italy"] (p. 7 ✓) |
| n_arm | 99 (p. 13 ✓) |
| arm_description | "Participants completed the task without access to the generative AI assistant (pooled across incentive schemes)." (p. 6 ✓) |
| arm_notes | "" |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Piece Rate & AI" |
| is_baseline | false |
| control_type | null (p. 6 ✗) |
| sample_population | "primarily university students enrolled in economics-related programs" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Italy"] (p. 7 ✓) |
| n_arm | 88 (p. 10 ✓) |
| arm_description | "Participants completed the task with access to the AI assistant and were compensated via a piece-rate scheme." (p. 6 ✗) |
| arm_notes | "" |
| ai_model | "GPT-4.2 API" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Tournament & AI" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "primarily university students enrolled in economics-related programs" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Italy"] (p. 7 ✓) |
| n_arm | 62 (p. 10 ✓) |
| arm_description | "Participants completed the task with access to the AI assistant and were assigned to a competitive tournament scheme." (p. 6 ✓) |
| arm_notes | "" |
| ai_model | "GPT-4.2 API" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI (pooled PR&AI and T&AI)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "primarily university students enrolled in economics-related programs" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Italy"] (p. 7 ✓) |
| n_arm | 150 (p. 13 ✓) |
| arm_description | "Participants completed the task with access to the generative AI assistant (pooled across incentive schemes)." (p. 6 ✓) |
| arm_notes | "" |
| ai_model | "GPT-4.2 API" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 66 result row(s) (22 reference-arm rows, 50 marked main). Quotes found: 194/196.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Creative performance | full sample |  | reference |  | 52 | 5.615 | 1.317 |  |  |  | Table 1, row Creative performance |
| T1 | C2 | C | Creative performance | full sample |  | supporting |  | 47 | 5.681 | 1.089 |  |  |  | Table 1, row Creative performance |
| T1 | C2 | C | Creative performance | full sample |  | main | ✓ |  |  |  | 0.017 | 0.25 |  | Table 2, panel Full sample, col (2) |
| T1 | C2 | C | Creative performance | full sample |  | robustness |  |  |  |  | 0.069 | 0.242 |  | Table 1, panel Full sample, col (2) |
| T1 | C |  | Creative performance | Women |  | reference |  |  | 5.865 | 1.281 |  |  |  | Table 1, row Female |
| T1 | C2 | C | Creative performance | Women |  | supporting |  |  | 5.617 | 1.102 |  |  |  | Table 1, row Female |
| T1 | C2 | C | Creative performance | Women |  | main | ✓ |  |  |  | -0.223 | 0.336 |  | Table 2, panel Full sample, col (3) |
| T1 | C2 | C | Creative performance | Women |  | robustness |  |  |  |  | -0.185 | 0.334 |  | Table 1, panel Full sample, col (3) |
| T1 | C |  | Creative performance | Men |  | reference | ✓ |  | 5.365 | 1.329 |  |  |  | Table 1, row Male |
| T1 | C2 | C | Creative performance | Men |  | main | ✓ |  | 5.794 | 1.091 |  |  |  | Table 1, row Male |
| T1 | C |  | Creative performance | Men vs Women |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Full sample, col (3), row Male |
| T1 | C2 | C | Creative performance | Men vs Women |  | main | ✓ |  |  |  | 0.573 | 0.479 |  | Table 2, panel Full sample, col (3), row Male |
| T1 | C2 | C | Creative performance | Men vs Women |  | robustness |  |  |  |  | 0.582 | 0.472 |  | Table 1, panel Full sample, col (3), row Male |
| T1 | C3 |  | Creative performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Full sample, col (4) |
| T1 | T3 | C3 | Creative performance | full sample |  | main | ✓ |  |  |  | 0.484*** | 0.161 |  | Table 2, panel Full sample, col (4) |
| T1 | T3 | C3 | Creative performance | full sample |  | robustness |  |  |  |  | 0.504*** | 0.16 |  | Table 1, panel Full sample, col (4) |
| T1 | C2 |  | Creative performance | full sample |  | reference | ✓ |  | 5.681 |  |  |  |  | Table 2, panel Full sample, col (5) |
| T1 | C | C2 | Creative performance | full sample |  | main | ✓ |  |  |  | 0.042 | 0.239 |  | Table 2, panel Full sample, col (5) |
| T1 | T1 | C2 | Creative performance | full sample |  | main | ✓ |  |  |  | 0.618*** | 0.222 |  | Table 2, panel Full sample, col (5) |
| T1 | T1 | C2 | Creative performance | full sample |  | robustness |  |  |  |  | 0.657*** | 0.219 |  | Table 1, panel Full sample, col (5) |
| T1 | T2 | C2 | Creative performance | full sample |  | main | ✓ |  |  |  | 0.343 | 0.241 |  | Table 2, panel Full sample, col (5) |
| T1 | T2 | C2 | Creative performance | full sample |  | robustness |  |  |  |  | 0.371 | 0.24 |  | Table 1, panel Full sample, col (5) |
| T1 | C2 |  | Creative performance | Women |  | reference | ✓ |  | 5.617 |  |  |  |  | Table 2, panel Full sample, col (6) |
| T1 | C | C2 | Creative performance | Women |  | main | ✓ |  |  |  | -0.220 | 0.331 |  | Table 2, panel Full sample, col (6) |
| T1 | T1 | C2 | Creative performance | Women |  | main | ✓ |  |  |  | 0.457 | 0.326 |  | Table 2, panel Full sample, col (6) |
| T1 | T1 | C2 | Creative performance | Women |  | robustness |  |  |  |  | 0.531* | 0.321 |  | Table 1, panel Full sample, col (6) |
| T1 | T2 | C2 | Creative performance | Women |  | main | ✓ |  |  |  | 0.069 | 0.336 |  | Table 2, panel Full sample, col (6) |
| T1 | T2 | C2 | Creative performance | Women |  | robustness |  |  |  |  | 0.073 | 0.341 |  | Table 1, panel Full sample, col (6) |
| T1 | C2 |  | Creative performance | Men |  | reference | ✓ |  | 5.794 | 1.091 |  |  |  | Table 1, row Male |
| T1 | C | C2 | Creative performance | Men |  | main | ✓ |  | 5.365 | 1.329 |  |  |  | Table 1, row Male |
| T1 | T1 | C2 | Creative performance | Men |  | main | ✓ |  | 6.261 | 1.468 |  |  |  | Table 1, row Male |
| T1 | T2 | C2 | Creative performance | Men |  | main | ✓ |  | 6.104 | 1.461 |  |  |  | Table 1, row Male |
| T1 | C2 |  | Creative performance | Men vs Women |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Full sample, col (6), row Male |
| T1 | C | C2 | Creative performance | Men vs Women |  | main | ✓ |  |  |  | 0.592 | 0.475 |  | Table 2, panel Full sample, col (6), row Male |
| T1 | T1 | C2 | Creative performance | Men vs Women |  | main | ✓ |  |  |  | 0.331 | 0.44 |  | Table 2, panel Full sample, col (6), row Male |
| T1 | T1 | C2 | Creative performance | Men vs Women |  | robustness |  |  |  |  | 0.263 | 0.431 |  | Table 1, panel Full sample, col (6), row Male |
| T1 | T2 | C2 | Creative performance | Men vs Women |  | main | ✓ |  |  |  | 0.604 | 0.483 |  | Table 2, panel Full sample, col (6), row Male |
| T1 | T2 | C2 | Creative performance | Men vs Women |  | robustness |  |  |  |  | 0.665 | 0.49 |  | Table 1, panel Full sample, col (6), row Male |
| T1 | C3 |  | Creative performance | Active AI users |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Full sample, col (7), row AI use |
| T1 | T3 | C3 | Creative performance | Active AI users |  | main | ✓ |  |  |  | 0.641*** | 0.168 |  | Table 2, panel Full sample, col (7), row AI use |
| T1 | T3 | C3 | Creative performance | Active AI users |  | robustness |  |  |  |  | 0.678*** | 0.166 |  | Table 1, panel Full sample, col (4), row AI use |
| T1 | C3 |  | Creative performance | AI non-users |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Full sample, col (7), row AI no-use |
| T1 | T3 | C3 | Creative performance | AI non-users |  | main | ✓ |  |  |  | -0.007 | 0.273 |  | Table 2, panel Full sample, col (7), row AI no-use |
| T1 | T3 | C3 | Creative performance | AI non-users |  | robustness |  |  |  |  | -0.018 | 0.274 |  | Table 1, panel Full sample, col (4), row AI no-use |
| T1 | C2 |  | Creative performance | Women competitors |  | reference | ✓ | 6 | 6.0 | 1.351 |  |  |  | Table 6, panel Panel A: Creative performance score, col Compete T, row Women |
| T1 | T2 | C2 | Creative performance | Women competitors |  | main | ✓ | 16 | 6.188 | 1.324 |  |  |  | Table 6, panel Panel A: Creative performance score, col Compete T, row Women |
| T1 | C2 |  | Creative performance | Men competitors |  | reference | ✓ | 15 | 5.5 | 1.575 |  |  |  | Table 6, panel Panel A: Creative performance score, col Compete T, row Men |
| T1 | T2 | C2 | Creative performance | Men competitors |  | main | ✓ | 26 | 6.433 | 1.405 |  |  |  | Table 6, panel Panel A: Creative performance score, col Compete T, row Men |
| T1 | C2 |  | Creative performance | Women non-competitors |  | reference | ✓ | 20 | 5.825 | 1.293 |  |  |  | Table 6, panel Panel A: Creative performance score, col Do not compete T, row Women |
| T1 | T2 | C2 | Creative performance | Women non-competitors |  | main | ✓ | 28 | 6.366 | 1.252 |  |  |  | Table 6, panel Panel A: Creative performance score, col Do not compete T, row Women |
| T1 | C2 |  | Creative performance | Men non-competitors |  | reference | ✓ | 11 | 5.182 | 0.936 |  |  |  | Table 6, panel Panel A: Creative performance score, col Do not compete T, row Men |
| T1 | T2 | C2 | Creative performance | Men non-competitors |  | main | ✓ | 18 | 6.014 | 1.561 |  |  |  | Table 6, panel Panel A: Creative performance score, col Do not compete T, row Men |
| T1 | C2 |  | Competition entry | Women |  | reference | ✓ |  | 0.333 |  |  |  |  | Table 1, row Female |
| T1 | T2 | C2 | Competition entry | Women |  | main | ✓ |  | 0.342 |  |  |  |  | Table 1, row Female |
| T1 | C2 |  | Competition entry | Men |  | reference | ✓ |  | 0.588 |  |  |  |  | Table 1, row Male |
| T1 | T2 | C2 | Competition entry | Men |  | main | ✓ |  | 0.458 |  |  |  |  | Table 1, row Male |
| T1 | C |  | Competition entry | Women |  | reference | ✓ |  | 0.231 |  |  |  |  | Table 1, row Female |
| T1 | T1 | C | Competition entry | Women |  | main | ✓ |  | 0.364 |  |  |  |  | Table 1, row Female |
| T1 | C |  | Competition entry | Men |  | reference | ✓ |  | 0.577 |  |  |  |  | Table 1, row Male |
| T1 | T1 | C | Competition entry | Men |  | main | ✓ |  | 0.591 |  |  |  |  | Table 1, row Male |
| T1 | C3 |  | Underconfidence | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1), row AI |
| T1 | T3 | C3 | Underconfidence | full sample |  | main | ✓ |  |  |  | -0.381** | 0.167 |  | Table 5, col (1), row AI |
| T1 | C3 |  | Underconfidence | Women |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2), row AI (women) |
| T1 | T3 | C3 | Underconfidence | Women |  | main | ✓ |  |  |  | -0.407** | 0.195 |  | Table 5, col (2), row AI (women) |
| T1 | C3 |  | Underconfidence | Men |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2), row AI (men) |
| T1 | T3 | C3 | Underconfidence | Men |  | main | ✓ |  |  |  | -0.347 | 0.241 |  | Table 5, col (2), row AI (men) |

### Checks: 37 failing, 207 warnings

- **fail** `tasks[0].arms[3].control_type` quote_not_found: quote not found in the PDF text (p. 6): "participants in treatments PR and PR&AI were informed that, should they choose the tournament scheme, they would be matc"
- **fail** `tasks[0].arms[3].arm_description` quote_not_found: quote not found in the PDF text (p. 6): "participants in treatments PR and PR&AI were informed that, should they choose the tournament scheme, they would be matc"
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 1.317 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 1.089 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 1.281 does not appear in its quote
- **fail** `tasks[0].results[5].stats:sd` number_not_in_quote: sd = 1.102 does not appear in its quote
- **fail** `tasks[0].results[8].stats:sd` number_not_in_quote: sd = 1.329 does not appear in its quote
- **fail** `tasks[0].results[9].stats:sd` number_not_in_quote: sd = 1.091 does not appear in its quote
- **fail** `tasks[0].results[28].stats:sd` number_not_in_quote: sd = 1.091 does not appear in its quote
- **fail** `tasks[0].results[29].stats:sd` number_not_in_quote: sd = 1.329 does not appear in its quote
- **fail** `tasks[0].results[30].stats:sd` number_not_in_quote: sd = 1.468 does not appear in its quote
- **fail** `tasks[0].results[31].stats:sd` number_not_in_quote: sd = 1.461 does not appear in its quote
- **fail** `tasks[0].results[44].stats:sd` number_not_in_quote: sd = 1.351 does not appear in its quote
- **fail** `tasks[0].results[45].stats:sd` number_not_in_quote: sd = 1.324 does not appear in its quote
- **fail** `tasks[0].results[46].stats:sd` number_not_in_quote: sd = 1.575 does not appear in its quote
- **fail** `tasks[0].results[47].stats:sd` number_not_in_quote: sd = 1.405 does not appear in its quote
- **fail** `tasks[0].results[48].stats:sd` number_not_in_quote: sd = 1.293 does not appear in its quote
- **fail** `tasks[0].results[49].stats:sd` number_not_in_quote: sd = 1.252 does not appear in its quote
- **fail** `tasks[0].results[50].stats:sd` number_not_in_quote: sd = 0.936 does not appear in its quote
- **fail** `tasks[0].results[51].stats:sd` number_not_in_quote: sd = 1.561 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 498 exceeds sample_size 249
- **fail** `estimates[est_8]` source_cell_mismatch: effect 0.573 is not printed in the cited cell “-0.355” (Table 2, row “Male”, column “(3)”)
- **fail** `estimates[est_9]` source_cell_mismatch: effect 0.582 is not printed in the cited cell “-0.398” (Table 1, row “Male”, column “(3)”)
- **fail** `estimates[est_25]` source_cell_mismatch: effect 0.592 is not printed in the cited cell “-0.385” (Table 2, row “Male”, column “(6)”)
- **fail** `estimates[est_26]` source_cell_mismatch: effect 0.331 is not printed in the cited cell “-0.385” (Table 2, row “Male”, column “(6)”)
- **fail** `estimates[est_27]` source_cell_mismatch: effect 0.263 is not printed in the cited cell “0.057” (Table 1, row “Male”, column “(6)”)
- **fail** `estimates[est_28]` source_cell_mismatch: effect 0.604 is not printed in the cited cell “-0.385” (Table 2, row “Male”, column “(6)”)
- **fail** `estimates[est_29]` source_cell_mismatch: effect 0.665 is not printed in the cited cell “0.057” (Table 1, row “Male”, column “(6)”)
- **fail** `estimates[est_25]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 0, column 6): est_25, est_26, est_28
- **fail** `estimates[est_27]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 0, column 6): est_27, est_29
- **fail** `estimates[est_8]` se_differs_from_table: se 0.479 but the table prints “(0.330)”
- **fail** `estimates[est_9]` se_differs_from_table: se 0.472 but the table prints “(0.335)”
- **fail** `estimates[est_25]` se_differs_from_table: se 0.475 but the table prints “(0.328)”
- **fail** `estimates[est_26]` se_differs_from_table: se 0.44 but the table prints “(0.328)”
- **fail** `estimates[est_27]` se_differs_from_table: se 0.431 but the table prints “(0.243)”
- **fail** `estimates[est_28]` se_differs_from_table: se 0.483 but the table prints “(0.328)”
- **fail** `estimates[est_29]` se_differs_from_table: se 0.49 but the table prints “(0.243)”
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 52 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 47 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 99 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.25 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 249 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.242 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 99 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.336 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 249 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.334 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 99 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.479 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` n_not_in_quote: n_obs = 249 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.472 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 249 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.161 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` n_not_in_quote: n_obs = 249 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 249 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.239 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 249 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.222 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` n_not_in_quote: n_obs = 249 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.219 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 249 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.241 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 249 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 249 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.331 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 249 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.326 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` n_not_in_quote: n_obs = 249 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.321 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 249 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.336 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 249 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.341 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 249 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.475 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 249 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.44 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` n_not_in_quote: n_obs = 249 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.431 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 249 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.483 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` n_not_in_quote: n_obs = 249 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.49 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 249 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.168 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` n_not_in_quote: n_obs = 249 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.166 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 249 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.273 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` n_not_in_quote: n_obs = 249 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.274 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 16 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 15 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 26 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].stats:n` number_on_page_not_in_quote: n = 20 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 6 of 6; outcomes 3 of 3
- estimands: 33 in both runs, 0 only here, 0 only in r2
- estimates: 44 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 2/4, arms 48/48
- design cells over 0 runs and the primary: 57 agree, 8 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: 3 readings, no majority: ('substitute_complement',) (1), ('productivity',) (1), () (1)
- `tasks[0].task_label`: 'thinking_creatively' by 2 of 3 readings; also writing_editing (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 27 (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[2].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[3].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[4].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[5].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
