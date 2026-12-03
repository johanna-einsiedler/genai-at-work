# Split extraction, a trial — Boosting Beliefs How Chatbot Use Shapes Task-Specific Self-Efficacy (nde0fb8a0d5a)

Four passes run 2026-12-03 01:06 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 136,416 input and 103,837 output tokens, about $1.52. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Argumentative Essay | Participants wrote a short argumentative essay on the topic of human happiness, either after consulting an AI chatbot or independently. | Native English speakers living in the US recruited via Prolific | p. 9 ✓ “They were asked to write a 200–250 word argumentative essay on whether human happiness depends more on individual achievement or on meaningful relationships with others.” |
| T2 | Self-reported writing and decision-making tasks | Participants indicated their frequency of chatbot use for their regular writing, decision-making, and problem-solving tasks in a survey. | Residents of Switzerland aged 18 and older | p. 15 ✓ “The study was embedded within a larger cross-sectional, representative survey on the attitudes toward and usage of smart products and chatbots” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No Chatbot | Proceeded directly to the writing task without any AI assistance. | Native English speakers living in the US | 104 | p. 10 ✓ “The final sample consisted of 200 participants: 104 in the ‘no chatbot’ condition and 96 in the chatbot condition.” | p. 9 ✓ “Participants in the ‘no chatbot’ condition proceeded directly to the writing task without any possibility to interact with a chatbot.” |
| T1 | T1 |  |  | Chatbot | Engaged in a three-round conversation with an advanced AI chatbot to support their writing process. | Native English speakers living in the US | 96 | p. 10 ✓ “The final sample consisted of 200 participants: 104 in the ‘no chatbot’ condition and 96 in the chatbot condition.” | p. 9 ✓ “Participants in the chatbot condition were informed that for the purpose of the writing task, they should engage in a conversation with an advanced AI chatbot.” |
| C2 | T2 | yes | none | Lower frequency of chatbot use | Baseline comparison representing lower self-reported frequency of chatbot use. | Residents of Switzerland aged 18 and older | 976 | p. 15 ✓ “resulting in a final sample of N = 976.” | p. 16 ✓ “participants indicated how often they use chatbots such as ChatGPT, Claude, or Google Gemini for writing tasks” |
| T2 | T2 |  |  | Higher frequency of chatbot use | A higher self-reported frequency of using chatbots for daily tasks. | Residents of Switzerland aged 18 and older | 976 | p. 15 ✓ “resulting in a final sample of N = 976.” | p. 16 ✓ “Participants were also asked to indicate their chatbot usage for decision-making and problem-solving tasks” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Post-task writing self-efficacy | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported rating of confidence in ability to write clearly and effectively. | p. 9 ✓ “After completing the essay, all participants again rated their agreement with statements about their post-task writing self-efficacy” |
| O2 | Post-task decision-making and problem-solving self-efficacy | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported rating of confidence in decision-making and problem-solving ability. | p. 34 ✓ “Thinking about the writing task you just completed, how much do you agree with the following statement about your decision-making and problem-solving ability?” |
| O3 | Outcome attribution (Experiment) | 7-point scale | neutral | subjective |  | secondary_outcome | worker | Self-reported rating of whether the produced text was mainly due to their own abilities. | p. 9 ✓ “outcome attribution, that is, the extent to which participants saw the produced text as” |
| O4 | Lexical diversity (TTR) | Ratio | up | performance | other | productivity_quality | output | Number of unique words divided by the total number of words in each essay. | p. 14 ✓ “The type-token ratio (TTR) served as a measure of lexical diversity” |
| O5 | Word count | Words | up | performance | output_count | productivity_time | output | Count of total words in the completed essay. | p. 14 ✓ “Word count captured the overall length of each essay.” |
| O6 | Perceived own performance | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported rating indicating agreement that the participant performed very well. | p. 34 ✓ “o I think I performed very well in the writing exercise. o I experienced inspiration during the writing exercise.” |
| O7 | Inspiration | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported rating of experiencing inspiration during the writing exercise. | p. 10 ✓ “enjoyment of the exercise, perceived own performance, and experienced inspiration during the writing task were measured.” |
| O8 | Perceived control | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported rating of feeling in control during the writing task. | p. 34 ✓ “I felt in control while taking part in the writing exercise.” |
| O9 | Writing self-efficacy | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported rating of writing self-efficacy in a cross-sectional survey. | p. 16 ✓ “How much do you agree with the following statement about your writing abilities? I am confident in my ability to write clearly and effectively, even if the task is challenging” |
| O10 | Decision-making self-efficacy | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported rating of decision-making and problem-solving self-efficacy in a cross-sectional survey. | p. 16 ✓ “How much do you agree with the following statement about your decision-making and problem-solving ability? I am confident in my ability to solve problems or decide on a given issue” |
| O11 | Outcome attribution (Writing) | 7-point scale | neutral | subjective |  | secondary_outcome | worker | Semantic differential self-report of whether produced texts are mainly due to the chatbot or own abilities. | p. 16 ✓ “outcome attribution for writing and decision-making, respectively (“The produced text was mainly due to…”; “The produced solution was mainly due to…”)” |
| O12 | Outcome attribution (Decision-making) | 7-point scale | neutral | subjective |  | secondary_outcome | worker | Semantic differential self-report of whether produced solutions are mainly due to the chatbot or own abilities. | p. 16 ✓ “assessed the extent to which participants attributed a successfully produced text or solution to the chatbot versus to their own ability.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Table 5, Figure 1 | In T1, T1-A versus T1-C on Post-task writing self-efficacy, for full sample. | p. 11 ✓ “Controlling for baseline self-efficacy and the other covariates, chatbot use significantly predicted post-task self-efficacy” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 2 | In T1, T1-A versus T1-C on Post-task decision-making and problem-solving self-efficacy, for full sample. | p. 12 ✓ “Controlling for covariates, condition significantly predicted post-task decision-making self-efficacy” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, T1-A versus T1-C on Outcome attribution (Experiment), for full sample. | p. 13 ✓ “Chatbot use significantly predicted outcome attribution (b = −0.56, SE = 0.16, t = −3.39, p < .001)” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 9 | In T1, T1-A versus T1-C on Lexical diversity (TTR), for full sample. | p. 14 ✓ “Lexical diversity did not differ significantly between conditions, t(198) = 0.42, p = .676, d = −0.06.” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 9 | In T1, T1-A versus T1-C on Word count, for full sample. | p. 14 ✓ “Word count also did not differ significantly between conditions, W = 4508.5, p = .238” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 10 | In T1, T1-A versus T1-C on Perceived own performance, for full sample. | p. 14 ✓ “Perceived own performance did not differ significantly between conditions, W = 5191.0, p = .615” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 10 | In T1, T1-A versus T1-C on Inspiration, for full sample. | p. 14 ✗ “Likewise, inspiration during the writing task also did not differ significantly between conditions” |
| E8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In T1, T1-A versus T1-C on Perceived control, for full sample. | p. 15 ✓ “Perceived control differed significantly, W = 5700.0, p < .05, with higher perceived control in the ‘no chatbot’ condition” |
| E9 | T1 | T1 vs C | O1 | participants answering the attention check correctly |  | ai_vs_no_ai |  | Table 6, Table 8 | In T1, T1-A versus T1-C on Post-task writing self-efficacy, for participants answering the attention check correctly. | p. 10 ✓ “all analyses reported on the full sample were likewise conducted on the subset only including participants answering the attention check correctly” |
| E10 | T1 | T1 vs C | O2 | participants answering the attention check correctly |  | ai_vs_no_ai |  | Table 7 | In T1, T1-A versus T1-C on Post-task decision-making and problem-solving self-efficacy, for participants answering the attention check correctly. | p. 40 ✓ “Table 7 ANCOVA for Post-Task Decision-Making Self-Efficacy (Subset of Data)” |
| E11 | T1 | T1 vs C | O3 | participants answering the attention check correctly |  | ai_vs_no_ai |  | Table 8 | In T1, T1-A versus T1-C on Outcome attribution (Experiment), for participants answering the attention check correctly. | p. 40 ✓ “Table 8 Mediation via Outcome Attribution (Subset of Data” |
| E12 | T2 | T2 vs C2 | O9 | full sample |  | dose |  | Table 13 | In T2, T2-A versus T2-C on Writing self-efficacy, for full sample. | p. 17 ✓ “Frequency of chatbot use for writing tasks was positively associated with writing self-efficacy” |
| E13 | T2 | T2 vs C2 | O10 | full sample |  | dose |  | Table 14 | In T2, T2-A versus T2-C on Decision-making self-efficacy, for full sample. | p. 17 ✓ “Frequency of chatbot use for decision-making tasks was a significant positive predictor of decision-making self-efficacy” |
| E14 | T2 | T2 vs C2 | O11 | participants who reported having already used a chatbot for the respective tasks |  | dose |  | Table 15 | In T2, T2-A versus T2-C on Outcome attribution (Writing), for participants who reported having already used a chatbot for the respective tasks. | p. 18 ✓ “For writing self-efficacy, chatbot use significantly predicted outcome attribution after controlling for covariates” |
| E15 | T2 | T2 vs C2 | O12 | participants who reported having already used a chatbot for the respective tasks |  | dose |  | Table 16 | In T2, T2-A versus T2-C on Outcome attribution (Decision-making), for participants who reported having already used a chatbot for the respective tasks. | p. 18 ✓ “Frequency of chatbot use significantly predicted outcome attribution, b = 0.100, SE = 0.035, t = 2.90, p = .004” |
| E16 | T2 | T2 vs C2 | O9 | participants who reported having already used a chatbot for the respective tasks |  | dose |  | Table 15 | In T2, T2-A versus T2-C on Writing self-efficacy, for participants who reported having already used a chatbot for the respective tasks. | p. 18 ✓ “The indirect effect of frequency of chatbot use on writing self-efficacy through outcome attribution was also positive and significant” |
| E17 | T2 | T2 vs C2 | O10 | participants who reported having already used a chatbot for the respective tasks |  | dose |  | Table 16 | In T2, T2-A versus T2-C on Decision-making self-efficacy, for participants who reported having already used a chatbot for the respective tasks. | p. 18 ✓ “The indirect effect was positive and significant (a × b = 0.014, BootSE = 0.007, 95% CI [0.003, 0.028]).” |

## b. The exhibits as printed

### Table 1 (p. 36) — Descriptive Statistics

Cells found on the page: 53/60 (table_cells).

|  | N | Mean | SD | Min | Max |
|---|---|---|---|---|---|
| Age | 200 | 39.14 | 13.68 | 19 | 76 |
| Dichotomous thinking | 200 | 4.05 | 1.34 | 1.00 | 7.00 |
| Pre-task writing self-efficacy | 200 | 5.44 | 1.23 | 2.00 | 7.00 |
| Pre-task decision-making self-efficacy | 200 | 5.45 | 1.10 | 2.00 | 7.00 |
| Anagram 1 (Hospital) | 200 | 0.78 | 0.42 | 0 | 1 |
| Anagram 2 (Integral/Triangle/Alerting/Altering) | 200 | 0.33 | 0.47 | 0 | 1 |
| Cognitive Flexibility | 200 | 5.68 | 0.91 | 2.00 | 7.00 |
| Post-task writing self-efficacy | 200 | 5.64 | 1.18 | 1.00 | 7.00 |
| Post-task decision-making self-efficacy | 200 | 5.72 | 1.01 | 2.00 | 7.00 |
| Attribution | 200 | 6.14 | 1.25 | 1.00 | 7.00 |
| Perceived Control | 200 | 6.31 | 1.02 | 1.00 | 7.00 |
| Enjoyment | 200 | 5.37 | 1.52 | 1.00 | 7.00 |
| Perceived performance | 200 | 5.53 | 1.33 | 1.00 | 7.00 |
| Inspiration | 200 | 5.41 | 1.62 | 1.00 | 7.00 |
| Meaningfulness (Attention Check) | 200 | 5.96 | 1.39 | 1.00 | 7.00 |
| Chatbot Frequency | 200 | 2.66 | 1.66 | 1.00 | 7.00 |
| Chatbot Performance | 96 | 6.35 | 0.95 | 1.00 | 7.00 |
| Anthropomorphism | 96 | 3.08 | 1.89 | 1.00 | 7.00 |

### Table 2 (p. 37) — Descriptive Statistics Categorical Variables

Cells found on the page: 35/38 (table_cells).

|  | N | Percent |
|---|---|---|
| Gender |  |  |
| Female | 111 | 55.5% |
| Male | 85 | 42.5% |
| Non-binary / other | 4 | 2.0% |
| Education |  |  |
| High school, GED or less | 26 | 13.0% |
| College, but no degree | 32 | 16.0% |
| Associate's or technical degree | 12 | 6.0% |
| Bachelor's degree | 87 | 43.5% |
| Graduate or professional degree | 38 | 19.0% |
| Other | 5 | 2.5% |
| Employment |  |  |
| Working full-time | 82 | 41.0% |
| Working part-time | 35 | 17.5% |
| Unemployed and looking for work | 14 | 7.0% |
| A homemaker or stay-at-home parent | 15 | 7.5% |
| Self-employed | 29 | 14.5% |
| Student | 10 | 5.0% |
| Retired | 8 | 4.0% |
| Other | 7 | 3.5% |
| Condition |  |  |
| No Chatbot | 104 | 52.0% |
| Chatbot | 96 | 48.0% |

### Table 3 (p. 38) — ANCOVA for Post-Task Writing Self-Efficacy

Cells found on the page: 26/33 (table_cells).

| Predictor | Sum of Squares | df | Mean Square | F | p | partial η² |
|---|---|---|---|---|---|---|
| Condition (Chatbot vs. No Chatbot) | 3.83 | 1 | 3.83 | 6.88 | .009 | .034 |
| Pre-task writing self-efficacy | 61.94 | 1 | 61.94 | 111.34 | <.001 | .365 |
| Perceived Control | 8.95 | 1 | 8.95 | 16.10 | <.001 | .077 |
| Chatbot Use Frequency | 0.26 | 1 | 0.26 | 0.46 | .499 | .002 |
| Enjoyment | 13.41 | 1 | 13.41 | 24.10 | <.001 | .110 |
| Residuals | 107.93 | 194 | 0.56 |  |  |  |

### Table 4 (p. 38) — ANCOVA for Post-Task Decision-Making Self-Efficacy

Cells found on the page: 28/33 (table_cells).

| Predictor | Sum of Squares | df | Mean Square | F | p | partial η² |
|---|---|---|---|---|---|---|
| Condition (Chatbot vs. No Chatbot) | 2.22 | 1 | 2.22 | 5.15 | .024 | .026 |
| Pre-task decision-making self-efficacy | 64.12 | 1 | 64.12 | 148.73 | <.001 | .434 |
| Perceived Control | 6.19 | 1 | 6.19 | 14.36 | <.001 | .069 |
| Chatbot Use Frequency | 4.22 | 1 | 4.22 | 9.79 | .002 | .048 |
| Enjoyment | 3.14 | 1 | 3.14 | 7.28 | .008 | .036 |
| Residuals | 83.64 | 194 | 0.43 |  |  |  |

### Table 5 (p. 39) — Mediation via Outcome Attribution

Cells found on the page: 28/28 (table_cells).

| Effect | Estimate | SE | t | p | 95% CI Lower | 95% CI Upper |
|---|---|---|---|---|---|---|
| Direct Effect (c') | 0.32 | 0.13 | 2.42 | .017 | 0.06 | 0.58 |
| Indirect Effect (a × b) | -0.08 | 0.05 |  |  | -0.18 | -0.0004 |
| Total Effect (c) | 0.24 | 0.13 | 1.79 | .075 | -0.02 | 0.51 |
| a path (Condition → Attribution) | -0.56 | 0.16 | -3.39 | <.001 | -0.88 | -0.23 |
| b path (Attribution → Self-Efficacy) | 0.14 | 0.06 | 2.47 | .015 | 0.03 | 0.26 |

### Table 6 (p. 39) — ANCOVA for Post-Task Writing Self-Efficacy (Subset of Data)

Cells found on the page: 22/33 (not_found).

| Predictor | Sum of Squares | df | Mean Square | F | p | partial η² |
|---|---|---|---|---|---|---|
| Condition (Chatbot vs. No Chatbot) | 2.68 | 1 | 2.68 | 7.25 | .008 | .066 |
| Pre-task writing self-efficacy | 23.47 | 1 | 23.47 | 63.36 | <.001 | .383 |
| Perceived Control | 3.15 | 1 | 3.15 | 8.51 | .004 | .077 |
| Chatbot Use Frequency | 1.16 | 1 | 1.16 | 3.12 | .080 | .030 |
| Enjoyment | 10.02 | 1 | 10.02 | 27.06 | <.001 | .210 |
| Residuals | 37.78 | 102 | 0.37 |  |  |  |

### Table 7 (p. 40) — ANCOVA for Post-Task Decision-Making Self-Efficacy (Subset of Data)

Cells found on the page: 23/33 (not_found).

| Predictor | Sum of Squares | df | Mean Square | F | p | partial η² |
|---|---|---|---|---|---|---|
| Condition (Chatbot vs. No Chatbot) | 0.93 | 1 | 0.93 | 3.55 | .062 | .034 |
| Pre-task decision-making self-efficacy | 24.96 | 1 | 24.96 | 95.53 | <.001 | .484 |
| Perceived Control | 0.19 | 1 | 0.19 | 0.72 | .397 | .007 |
| Chatbot Use Frequency | 1.52 | 1 | 1.52 | 5.83 | .017 | .054 |
| Enjoyment | 1.11 | 1 | 1.11 | 4.26 | .041 | .040 |
| Residuals | 26.65 | 102 | 0.26 |  |  |  |

### Table 8 (p. 40) — Mediation via Outcome Attribution (Subset of Data)

Cells found on the page: 26/28 (table_cells).

| Effect | Estimate | SE | t | p | 95% CI Lower | 95% CI Upper |
|---|---|---|---|---|---|---|
| Direct Effect (c') | 0.33 | 0.13 | 2.61 | .010 | 0.08 | 0.58 |
| Indirect Effect (a × b) | -0.09 | 0.04 |  |  | -0.20 | -0.02 |
| Total Effect (c) | 0.24 | 0.12 | 1.97 | .051 | -0.002 | 0.49 |
| a path (Condition → Attribution) | -0.54 | 0.18 | -3.03 | .003 | -0.90 | -0.19 |
| b path (Attribution → Self-Efficacy) | 0.16 | 0.06 | 2.51 | .014 | 0.03 | 0.29 |

### Table 9 (p. 41) — Lexical Diversity and Word Count

Cells found on the page: 10/12 (table_cells).

| Measure | Condition | Mean | SD | t / W | p |
|---|---|---|---|---|---|
| Lexical Diversity (TTR) | No Chatbot | 0.57 | 0.07 | 0.42 | .676 |
|  | Chatbot | 0.56 | 0.08 |  |  |
| Word Count | No Chatbot | 210.86 | 72.48 | 4508.5 | .238 |
|  | Chatbot | 248.52 | 272.78 |  |  |

### Table 10 (p. 41) — Wilcoxon Rank-Sum Test for Post-Task Outcomes

Cells found on the page: 18/18 (table_cells).

| Measure | Condition | Mean | SD | W | p |
|---|---|---|---|---|---|
| Perceived Own Performance | No Chatbot | 5.60 | 1.26 | 5191.0 | .615 |
|  | Chatbot | 5.46 | 1.41 |  |  |
| Inspiration | No Chatbot | 5.37 | 1.69 | 4921.0 | .859 |
|  | Chatbot | 5.46 | 1.56 |  |  |
| Perceived Control | No Chatbot | 6.48 | 0.80 | 5700.0 | .019 |
|  | Chatbot | 6.12 | 1.19 |  |  |

### Table 11 (p. 46) — Descriptive Statistics Categorical Variables

Cells found on the page: 22/24 (table_cells).

|  | N | Percent |
|---|---|---|
| Gender |  |  |
| Female | 482 | 49.1% |
| Male | 494 | 50.3% |
| Non-binary / other | 6 | 0.6% |
| Language Region |  |  |
| German-speaking | 693 | 70.6% |
| French-speaking | 242 | 24.6% |
| Italian-speaking | 47 | 4.8% |
| Professional Activity |  |  |
| Employed | 625 | 63.6% |
| Self-employed / entrepreneur | 78 | 7.9% |
| Pupil | 10 | 1.0% |
| University student | 16 | 1.6% |
| Unemployed | 68 | 6.9% |
| Other | 185 | 18.8% |

### Table 12 (p. 47) — Descriptive Statistics

Cells found on the page: 54/60 (table_cells).

|  | N | Mean | SD | Min | Max |
|---|---|---|---|---|---|
| Age | 982 | 46.81 | 14.25 | 18 | 75 |
| Attitude towards smart products | 982 | 4.67 | 1.23 | 1.00 | 7.00 |
| GenAI Frequency | 982 | 1.97 | 1.06 | 1.00 | 5.00 |
| Chatbot Use (Writing) | 982 | 2.16 | 1.49 | 1.00 | 7.00 |
| Chatbot Use (Decision-Making) | 982 | 2.09 | 1.43 | 1.00 | 7.00 |
| Trust in new tech | 982 | 4.45 | 1.37 | 1.00 | 7.00 |
| Trust in AI | 982 | 3.90 | 1.45 | 1.00 | 7.00 |
| Writing self-efficacy | 982 | 5.11 | 1.43 | 1.00 | 7.00 |
| Decision-making self-efficacy | 982 | 5.21 | 1.22 | 1.00 | 7.00 |
| Outcome attribution (Writing) | 788 | 5.10 | 1.52 | 1.00 | 7.00 |
| Outcome attribution (Decision-making) | 790 | 4.96 | 1.48 | 1.00 | 7.00 |
| Stress Level | 982 | 3.98 | 1.60 | 1.00 | 7.00 |

### Table 13 (p. 48) — Regression Predicting Writing Self-Efficacy

Cells found on the page: 53/60 (table_cells).

| Predictor | Estimate (B) | SE | t | p | Standardized β |
|---|---|---|---|---|---|
| (Intercept) | 4.86 | 0.47 | 10.43 | <.001 |  |
| Chatbot Use (Writing) | 0.12 | 0.03 | 4.11 | <.001 | 0.16 |
| Age | -0.003 | 0.004 | -0.87 | .387 | -0.03 |
| Gender (Ref: Female) |  |  |  |  |  |
| Male | 0.09 | 0.10 | 0.96 | .337 | 0.03 |
| Language (Ref: German) |  |  |  |  |  |
| French | 0.06 | 0.11 | 0.58 | .562 | 0.02 |
| Italian | 0.16 | 0.22 | 0.71 | .481 | 0.02 |
| Trust in AI | -0.04 | 0.04 | -1.01 | .313 | -0.04 |
| Prof. Activity (Ref: Employed) |  |  |  |  |  |
| Self-employed | 0.25 | 0.17 | 1.45 | .146 | 0.05 |
| Pupil | 0.62 | 0.46 | 1.34 | .180 | 0.04 |
| University student | -0.26 | 0.37 | -0.69 | .490 | -0.02 |
| Unemployed | -0.02 | 0.18 | -0.08 | .933 | -0.003 |
| Other | -0.16 | 0.13 | -1.26 | .207 | -0.04 |
| Stress Level | 0.05 | 0.03 | 1.69 | .090 | 0.06 |

### Table 14 (p. 48) — Regression Predicting Decision-Making Self-Efficacy

Cells found on the page: 50/60 (table_cells).

| Predictor | Estimate (B) | SE | t | p | Standardized β |
|---|---|---|---|---|---|
| (Intercept) | 5.19 | 0.40 | 13.06 | <.001 |  |
| Chatbot Use (Decision-Making) | 0.08 | 0.03 | 2.95 | .003 | 0.11 |
| Age | -0.003 | 0.003 | -0.97 | .330 | -0.03 |
| Gender (Ref: Female) |  |  |  |  |  |
| Male | 0.06 | 0.08 | 0.71 | .476 | 0.02 |
| Language (Ref: German) |  |  |  |  |  |
| French | 0.01 | 0.09 | 0.09 | .931 | 0.003 |
| Italian | 0.04 | 0.19 | 0.23 | .820 | 0.01 |
| Trust in AI | -0.03 | 0.03 | -1.01 | .314 | -0.04 |
| Prof. Activity (Ref: Employed) |  |  |  |  |  |
| Self-employed | 0.24 | 0.15 | 1.67 | .095 | 0.05 |
| Pupil | -0.32 | 0.39 | -0.81 | .417 | -0.03 |
| University student | -0.10 | 0.32 | -0.32 | .751 | -0.01 |
| Unemployed | -0.18 | 0.15 | -1.18 | .239 | -0.04 |
| Other | 0.002 | 0.11 | 0.02 | .987 | 0.001 |
| Stress Level | 0.01 | 0.02 | 0.22 | .827 | 0.01 |

### Table 15 (p. 49) — Mediation of Chatbot Use on Writing Self-Efficacy via Outcome Attribution

Cells found on the page: 28/28 (table_cells).

| Effect | Estimate | SE | t | p | 95% CI Lower | 95% CI Upper |
|---|---|---|---|---|---|---|
| Direct Effect (c') | 0.23 | 0.03 | 7.06 | <.001 | 0.17 | 0.30 |
| Indirect Effect (a × b) | 0.01 | 0.01 |  |  | 0.003 | 0.03 |
| Total Effect (c) | 0.25 | 0.03 | 7.45 | <.001 | 0.18 | 0.31 |
| a path (Freq → Attribution) | 0.12 | 0.04 | 3.43 | .001 | 0.05 | 0.19 |
| b path (Attribution → Self-Efficacy) | 0.11 | 0.03 | 3.16 | .002 | 0.04 | 0.17 |

### Table 16 (p. 49) — Mediation of Chatbot Use on Decision-Making Self-Efficacy via Outcome Attribution

Cells found on the page: 28/28 (table_cells).

| Effect | Estimate | SE | t | p | 95% CI Lower | 95% CI Upper |
|---|---|---|---|---|---|---|
| Direct Effect (c') | 0.18 | 0.03 | 5.68 | <.001 | 0.12 | 0.24 |
| Indirect Effect (a × b) | 0.01 | 0.01 |  |  | 0.003 | 0.03 |
| Total Effect (c) | 0.19 | 0.03 | 6.12 | <.001 | 0.13 | 0.25 |
| a path (Freq → Attribution) | 0.10 | 0.03 | 2.90 | .004 | 0.03 | 0.17 |
| b path (Attribution → Self-Efficacy) | 0.14 | 0.03 | 4.26 | <.001 | 0.07 | 0.20 |

### Figure 1 (p. 11) — Density Plot of Post-Task Writing Self-Efficacy by Condition

The black dots represent the estimated marginal means from the ANCOVA, and error bars indicate its 95% confidence interval. Individual data points and the interquartile range (box) with the median (horizontal line within the box) are based on the raw data.

### Figure 2 (p. 13) — Density Plot of Post-Task Decision-Making and Problem-Solving Self-Efficacy by Condition

The black dots represent the estimated marginal means from the ANCOVA, and error bars indicate its 95% confidence interval. Individual data points and the interquartile range (box) with the median (horizontal line within the box) are based on the raw data.

### Numbers stated in the text

- p. 2 ✓ “With OpenAI reporting 800 million weekly users of ChatGPT in 2025 (De Vynck & Merrill, 2025) and 2.5 billion messages (Chatterji et al., 2025), the scale of adoption is difficult to ignore and organizations from various sectors have begun integrating these tools into their workflows.” — sample and scale of ChatGPT adoption
- p. 2 ✓ “In a recent study on the use cases of ChatGPT 2.5 billion daily messages sent to ChatGPT by consumers were analyzed.” — sample size of messages analyzed
- p. 2 ✓ “While a smaller share (4.2% of messages) were related to programming or coding-tasks (Chatterji et al., 2025)1, the larger share of messages were either related to practical guidance (e.g. tutoring, how-to advice), writing (e.g. drafting, editing, and translating texts), and seeking information (e.g. searching for current events, products, or recipes), collectively accounting for nearly 78% of all messages (Chatterji et al., 2025).” — percentages of ChatGPT use cases
- p. 2 ✓ “For other chatbots the share of coding or programming related messages is arguably larger (33% with Claude; Handa et al., 2025).” — percentage of programming messages for Claude
- p. 8 ✓ “Eligibility was restricted to native English speakers living in the US. The final sample consisted of N = 200 participants.” — sample size of Study 1
- p. 8 ✓ “Participants were on average 39.1 years old (SD = 13.7 years).” — average age of sample in Study 1
- p. 8 ✓ “The sample consisted of 85 men (42.5%), and 111 women (55.5%) and four ‘diverse / non-binary’ gender identities (2.0%).” — gender demographics of the sample
- p. 8 ✓ “Further, the largest share of participants held a bachelor’s degree (n = 87, 43.5%), or a graduate or professional degree (n = 38, 19.0%).” — education demographics of the sample
- p. 8 ✓ “Most participants were working full-time (n = 82, 41.0%) or part-time (n = 35, 17.5%), or were self-employed (n = 29, 14.5%; see section 6.1 for a complete overview of variables).” — employment demographics of the sample
- p. 10 ✓ “The final sample consisted of 200 participants: 104 in the ‘no chatbot’ condition and 96 in the chatbot condition.” — arm sizes in Study 1
- p. 10 ✓ “108 participants (54%) answered the attention check correctly, while 92 participants (46%) failed the attention check.” — attention check outcomes in the sample
- p. 10 ✓ “Excluding participants who failed the attention check would have resulted in an underpowered sample (n = 108) for the models employed.” — reduced sample size if failing participants were excluded
- p. 10 ✓ “Participants spent approximately 99 seconds on the first round (SD = 92.91), 131 seconds on the second round (SD = 139.94), and 678 seconds on the third round (SD = 555.35), indicating active engagement with the chatbot manipulation.” — time spent on conversational rounds
- p. 11 ✓ “The overall model was significant, F(5, 194) = 54.52, p < .001, R² = .58, adjusted R² = .57.” — overall ANCOVA model fit for writing self-efficacy
- p. 11 ✓ “Controlling for baseline self-efficacy and the other covariates, chatbot use significantly predicted post-task self-efficacy, F(1, 194) = 6.88, p = .009, ηp² = .034.” — effect of chatbot use on writing self-efficacy
- p. 11 ✓ “Participants in the chatbot condition (Estimated Marginal Mean: Mchatbot = 5.82, SEchatbot = 0.09) indicated a significantly higher post-task self-efficacy than participants in the ‘no chatbot’ condition (Estimated Marginal Mean: Mno chatbot = 5.48, SEno chatbot = 0.09).” — estimated marginal means for post-task writing self-efficacy by condition
- p. 11 ✓ “Pre-task self-efficacy, F(1, 194) = 111.34, p < .001, ηp² = .365, perceived control, F(1, 194) = 16.10, p < .001, ηp² = .077, and task enjoyment, F(1, 194) = 24.10, p < .001, ηp² = .110, were significant positive predictors of post-task self-efficacy.” — effects of covariates on post-task writing self-efficacy
- p. 11 ✓ “Chatbot use frequency was not a significant predictor, F(1, 194) = 0.46, p = .499, ηp² = .002.” — effect of chatbot use frequency as a covariate
- p. 12 ✓ “The overall model was significant, F(5, 194) = 55.54, p < .001, R² = .59, adjusted R² = .58.” — overall ANCOVA model fit for decision-making self-efficacy
- p. 12 ✓ “Controlling for covariates, condition significantly predicted post-task decision-making self-efficacy, F(1, 194) = 5.15, p = .024, ηp² = .026.” — effect of condition on post-task decision-making self-efficacy
- p. 12 ✓ “Based on estimated marginal means, participants in the chatbot condition (M = 5.86, SE = 0.09) scored significantly higher on post-task decision-making self-efficacy than participants in the ‘no chatbot’ condition (M = 5.59, SE = 0.08).” — estimated marginal means for post-task decision-making self-efficacy by condition
- p. 12 ✓ “Pre-task decision-making self-efficacy was the strongest predictor, F(1, 194) = 148.73, p < .001, ηp² = .434.” — effect of pre-task decision-making self-efficacy as predictor
- p. 12 ✓ “Perceived control, F(1, 194) = 14.36, p < .001, ηp² = .069, enjoyment, F(1, 194) = 7.28, p = .008, ηp² = .036, and chatbot use frequency, F(1, 194) = 9.79, p = .002, ηp² = .048, were also significant predictors.” — effects of covariates on decision-making self-efficacy
- p. 13 ✓ “Outcome attribution was tested as a potential mediator, given that it differed significantly between conditions, with participants in the ‘no chatbot’ condition attributing the outcome more to their own abilities (M = 6.43, SD = 0.99) than those in the chatbot condition (M = 5.81, SD = 1.42), t(168.7) = 3.56, p = <.001.” — differences in outcome attribution between conditions
- p. 13 ✓ “Chatbot use significantly predicted outcome attribution (b = −0.56, SE = 0.16, t = −3.39, p < .001), such that participants in the chatbot condition attributed the produced text less to their own abilities.” — effect of chatbot use on outcome attribution
- p. 13 ✓ “Outcome attribution, in turn, positively predicted post-task writing self-efficacy (b = 0.14, SE = 0.06, t = 2.47, p = .015).” — effect of outcome attribution on post-task writing self-efficacy
- p. 13 ✓ “The indirect effect of chatbot use on post-task writing self-efficacy through outcome attribution was negative and significant (a × b = −0.08, SE = 0.05, 95% bootstrap CI [−0.18, −0.0004]).” — indirect effect of chatbot use through outcome attribution
- p. 14 ✓ “The direct effect remained significant (b = 0.32, SE = 0.13, t = 2.42, p = .017, 95% CI [0.06, 0.58]).” — direct effect of chatbot use on self-efficacy
- p. 14 ✓ “For TTR, Shapiro-Wilk tests indicated no significant deviation from normality in either the ‘no chatbot’ (W = 0.99, p = .318) or chatbot condition (W = 0.98, p = .134), and Levene’s test confirmed equal variances, F(1, 198) = 2.84, p = .093.” — tests for normality and homogeneity of variances for TTR
- p. 14 ✓ “For word count, Shapiro-Wilk tests revealed significant departures from normality in both the ‘no chatbot’ (W = 0.77, p < .001) and chatbot condition (W = 0.74, p < .001), and Levene’s test indicated significantly unequal variances, F(1, 198) = 22.28, p < .001.” — tests for normality and homogeneity of variances for word count
- p. 14 ✓ “Lexical diversity did not differ significantly between conditions, t(198) = 0.42, p = .676, d = −0.06.” — effect of condition on lexical diversity
- p. 14 ✓ “Word count also did not differ significantly between conditions, W = 4508.5, p = .238, although the chatbot condition had a descriptively higher mean word count (M = 248.52) than the ‘no chatbot’ condition (M = 210.86).” — effect of condition on word count
- p. 14 ✓ “Perceived own performance did not differ significantly between conditions, W = 5191.0, p = .615 (‘no chatbot’ M = 5.60, SD = 1.26; chatbot M = 5.46, SD = 1.41).” — effect of condition on perceived own performance
- p. 15 ✓ “also did not differ significantly between conditions, W = 4921.0, p = .859 (‘no chatbot’ M = 5.37, SD = 1.69; chatbot M = 5.46, SD = 1.56” — effect of condition on inspiration during the task
- p. 15 ✓ “Perceived control differed significantly, W = 5700.0, p < .05, with higher perceived control in the ‘no chatbot’ condition (M = 6.48, SD = 0.80) than in the chatbot condition (M = 6.12, SD = 1.19).” — effect of condition on perceived control
- p. 15 ✓ “The initial sample consisted of 1,004 respondents; 22 participants were excluded due to incomplete data on key variables, resulting in a sample of N = 982.” — sample size and exclusions for Study 2
- p. 15 ✓ “Participants were on average 46.81 years old (SD = 14.25, range 18–75).” — average age of sample in Study 2
- p. 15 ✓ “The sample consisted of 494 men (50.3%), 482 women (49.1%), and 6 participants identifying as non-binary or other gender identities (0.6%).” — gender demographics of Study 2 sample
- p. 15 ✓ “Six participants identifying as non-binary/other gender were excluded from analysis due to the small cell size, resulting in a final sample of N = 976.” — exclusion of non-binary/other gender participants
- p. 15 ✓ “Regarding language region, the majority resided in the German-speaking region (n = 693, 71.0%), followed by the French-speaking region (n = 242, 24.8%) and the Italian-speaking region (n = 41, 4.2%).” — language region demographics of the sample
- p. 15 ✓ “Most participants were employed full- or part-time (n = 625, 64%) or had other occupations such as parenting, retired (n = 179, 18.3%), while smaller shares were self-employed (n = 78, 8%), unemployed (n = 68, 7%), university students (n = 16, 1.6%) or compulsory school students (n = 10, 1.1%).” — employment demographics of Study 2 sample
- p. 17 ✓ “Participants identifying as non-binary/other gender (n = 6) were excluded from the regression models due to the small cell size, yielding n = 976.” — sample size utilized for regression models
- p. 17 ✓ “Frequency of chatbot use for writing tasks was positively associated with writing self-efficacy, B = 0.07, SE = 0.02, β = .10, t(974) = 3.07, p = .002, R² = .010, adjusted R² = .009, F(1, 974) = 9.44, p = .002.” — effect of chatbot use frequency on writing self-efficacy
- p. 17 ✓ “The model explained a small proportion of variance, R² = .010, adjusted R² = .009, F(1, 974) = 9.44, p = .002.” — variance explained by the writing self-efficacy model
- p. 17 ✓ “When controlling for gender, age, language region, trust in AI, professional activity, and stress level, frequency of chatbot use for writing remained a significant positive predictor, B = 0.12, SE = 0.03, β = .16, t(963) = 4.11, p < .001.” — effect of chatbot use frequency when adjusting for covariates
- p. 17 ✓ “The full model explained a modest proportion of variance, R² = .023, adjusted R² = .011, F(12, 963) = 1.93, p = .028.” — variance explained by the full writing self-efficacy model
- p. 17 ✓ “Frequency of chatbot use for decision-making tasks was a significant positive predictor of decision-making self-efficacy, B = 0.07, SE = 0.02, β = .09, t(974) = 2.87, p = .004.” — effect of chatbot use frequency on decision-making self-efficacy
- p. 17 ✓ “The model explained a small proportion of variance, R² = .008, adjusted R² = .007, F(1, 974) = 8.22, p = .004.” — variance explained by the decision-making model
- p. 17 ✓ “When controlling for the same covariates, chatbot use for decision-making remained a significant positive predictor, B = 0.08, SE = 0.03, β = .11, t(963) = 2.95, p = .003.” — effect of chatbot use frequency with covariates for decision-making
- p. 17 ✓ “Unlike the writing model, the full covariate model for decision-making self-efficacy did not reach overall significance, R² = .018, adjusted R² = .005, F(12, 963) = 1.43, p = .146.” — variance and significance for the full decision-making covariate model
- p. 18 ✓ “The sample size used for the mediation analysis was n = 784 for writing self-efficacy and n = 786 for decision-making self-efficacy.” — sample sizes for mediation analysis
- p. 18 ✓ “For writing self-efficacy, chatbot use significantly predicted outcome attribution after controlling for covariates, b = 0.123, SE = 0.036, t = 3.43, p = .001, such that more frequent chatbot use for writing was associated with participants attributing the outcome more strongly to their own ability.” — effect of chatbot use on outcome attribution for writing
- p. 18 ✓ “Outcome attribution, in turn, was a significant positive predictor of writing self-efficacy, b = 0.105, SE = 0.033, t = 3.16, p = .002.” — effect of outcome attribution on writing self-efficacy
- p. 18 ✓ “The indirect effect of frequency of chatbot use on writing self-efficacy through outcome attribution was also positive and significant (a × b = 0.013, BootSE = 0.006, 95% CI [0.003, 0.026]).” — indirect effect on writing self-efficacy through outcome attribution
- p. 18 ✓ “The direct effect was significant, b = 0.234, SE = 0.033, t = 7.06, p < .001, 95% CI [0.169, 0.299].” — direct effect of chatbot use frequency on writing self-efficacy
- p. 18 ✓ “Frequency of chatbot use significantly predicted outcome attribution, b = 0.100, SE = 0.035, t = 2.90, p = .004, and outcome attribution significantly predicted decision-making self-efficacy, b = 0.137, SE = 0.032, t = 4.26, p < .001.” — effect paths in the mediation model for decision-making
- p. 18 ✓ “The indirect effect was positive and significant (a × b = 0.014, BootSE = 0.007, 95% CI [0.003, 0.028]).” — indirect effect of chatbot use on decision-making self-efficacy
- p. 18 ✓ “The direct effect was also significant, b = 0.176, SE = 0.031, t = 5.68, p < .001, 95% CI [0.115, 0.237].” — direct effect of chatbot use on decision-making self-efficacy
- p. 18 ✓ “Language region significantly predicted outcome attribution, b = 0.245, SE = 0.123, t = 2.00, p = .046; no other covariates were significant predictors of outcome attribution or decision-making self-efficacy (all other p > .05).” — effect of language region on outcome attribution
- p. 41 ✓ “Perceived anthropomorphism was not significantly correlated with post-task self-efficacy, r(94) = .17, p = .096, nor with outcome attribution, r(94) = −.01, p = .955.” — correlation between perceived anthropomorphism and self-efficacy or attribution
- p. 41 ✓ “Perceived chatbot performance was not significantly correlated with post-task self-efficacy, r(94) = .11, p = .293, nor with outcome attribution, r(94) = −.01, p = .953, essentially no relationship at all with the latter one.” — correlation between perceived chatbot performance and self-efficacy or attribution
- p. 42 ✓ “However, outcome attribution was not independent of condition: participants in the ‘no chatbot’ condition attributed the produced text significantly more to their own abilities (M = 6.43, SD = 0.99) than those in the chatbot condition (M = 5.81, SD = 1.42), t(168.7) = 3.56, p < .001, d = −0.51 and the two variables were significantly correlated, r(198) = −.25, p < .001.” — differences in outcome attribution between conditions and correlations
- p. 42 ✓ “When the moderation model (with control, chatbot use frequency and enjoyment as covariates) was nevertheless estimated using sum-to-zero contrasts and Type III sums of squares, the interaction of condition and attribution was not significant, F(1, 192) = 1.11, p = .293, ηp² = .006.” — moderation interaction effect of condition and attribution
- p. 42 ✓ “Given evidence of non-normal residuals (Shapiro-Wilk: W = .945, p < .001) and heteroscedasticity (Breusch-Pagan: BP(5) = 12.59, p = .028) in the initial ANCOVA reported in section 3.3.2, an ANCOVA predicting post-task writing self-efficacy from chatbot use, controlling for pre-task self-efficacy, perceived control, chatbot use frequency, and task enjoyment was re-estimated using heteroscedasticity-consistent standard errors.” — robustness checks utilizing heteroscedasticity-consistent standard errors
- p. 42 ✓ “Chatbot use remained a significant predictor of post-task self-efficacy, F(1, 194) = 6.47, p = .012, ηp² = .034, with participants in the chatbot condition scoring higher on post-task self-efficacy than participants in the ‘no chatbot’ condition.” — effect of chatbot use on post-task self-efficacy with robust standard errors
- p. 42 ✓ “The same procedure was applied to the ANCOVA predicting post-task decision-making self-efficacy, which showed a similar pattern of non-normal residuals (Shapiro-Wilk: W = .954, p < .001) and heteroscedasticity (Breusch-Pagan: BP(5) = 16.64, p = .005).” — normality and heteroscedasticity test values for decision-making model
- p. 42 ✓ “Re-estimated with heteroscedasticity-consistent standard errors, results were again unchanged: chatbot use remained a significant predictor of decision-making self-efficacy, F(1, 194) = 5.09, p = .025, ηp² = .026, with participants in the chatbot condition reporting higher decision-making self-efficacy than participants in the ‘no chatbot’ condition.” — effect of condition on decision-making self-efficacy with robust standard errors

## c. The estimates mapped to the estimands

### E1 — In T1, T1-A versus T1-C on Post-task writing self-efficacy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_est1 | main | Table 3, col F, row Condition (Chatbot vs. No Chatbot) | ANCOVA controlling for pre-task self-efficacy, perceived control, chatbot frequency, and enjoyment |  | 5.48 |  |  | 5.82 |  |  |  |  |  |  |  |  | 0.009 | .009 | 6.88 |  | p. 38 ✗ “Condition (Chatbot vs. No Chatbot) \| 3.83 \| 1 \| 3.83 \| 6.88 \| .009 \| .034” | p. 11 ✓ “Controlling for baseline self-efficacy and the other covariates, chatbot use significantly predicted post-task self-efficacy, F(1, 194) = 6.88, p = .009, ηp² = .034.” |
| E1_est2 | supporting | Table 5, col Estimate, row Total Effect (c) | Regression controlling for pre-task self-efficacy, chatbot use frequency, and enjoyment (total effect without mediator) |  |  |  |  |  |  |  | 0.24 | 0.24 | regression_coefficient | points | 0.13 | [-0.02, 0.51] | 0.075 | .075 | 1.79 |  | p. 39 ✗ “Total Effect (c) \| 0.24 \| 0.13 \| 1.79 \| .075 \| -0.02 \| 0.51” |  |
| E1_est3 | supporting | Table 5, col Estimate, row Direct Effect (c') | Regression controlling for the mediator outcome attribution and covariates (direct effect) |  |  |  |  |  |  |  | 0.32 | 0.32 | regression_coefficient | points | 0.13 | [0.06, 0.58] | 0.017 | .017 | 2.42 |  | p. 14 ✓ “Direct Effect (c') \| 0.32 \| 0.13 \| 2.42 \| .017 \| 0.06 \| 0.58” | p. 14 ✓ “The direct effect remained significant (b = 0.32, SE = 0.13, t = 2.42, p = .017, 95% CI [0.06, 0.58]).” |
| E1_est4 | robustness | text | ANCOVA with heteroscedasticity-consistent standard errors |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.012 | .012 | 6.47 |  | p. 42 ✓ “Chatbot use remained a significant predictor of post-task self-efficacy, F(1, 194) = 6.47, p = .012, ηp² = .034” |  |

*Why E1_est1 is the main estimate:* The ANCOVA main effect is the primary hypothesis test for Study 1 as presented in the text.

### E2 — In T1, T1-A versus T1-C on Post-task decision-making and problem-solving self-efficacy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_est1 | main | Table 4, col F, row Condition (Chatbot vs. No Chatbot) | ANCOVA controlling for pre-task decision-making self-efficacy, perceived control, chatbot frequency, and enjoyment |  | 5.59 |  |  | 5.86 |  |  |  |  |  |  |  |  | 0.024 | .024 | 5.15 |  | p. 38 ✗ “Condition (Chatbot vs. No Chatbot) \| 2.22 \| 1 \| 2.22 \| 5.15 \| .024 \| .026” | p. 12 ✓ “Controlling for covariates, condition significantly predicted post-task decision-making self-efficacy, F(1, 194) = 5.15, p = .024, ηp² = .026.” |
| E2_est2 | robustness | text | ANCOVA with heteroscedasticity-consistent standard errors |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.025 | .025 | 5.09 |  | p. 42 ✓ “chatbot use remained a significant predictor of decision-making self-efficacy, F(1, 194) = 5.09, p = .025, ηp² = .026” |  |

*Why E2_est1 is the main estimate:* The ANCOVA main effect is the primary test for decision-making self-efficacy.

### E3 — In T1, T1-A versus T1-C on Outcome attribution (Experiment), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_est1 | main | Table 5, col Estimate, row a path (Condition → Attribution) | Regression predicting outcome attribution from condition, controlling for covariates |  | 6.43 |  |  | 5.81 |  |  | -0.56 | -0.56 | regression_coefficient | points | 0.16 | [-0.88, -0.23] | 0.001 | <.001 | -3.39 |  | p. 39 ✗ “a path (Condition → Attribution) \| -0.56 \| 0.16 \| -3.39 \| <.001 \| -0.88 \| -0.23” | p. 13 ✓ “Chatbot use significantly predicted outcome attribution (b = −0.56, SE = 0.16, t = −3.39, p < .001), such that participants in the chatbot condition attributed the produced text less to their own abilities.” |

*Why E3_est1 is the main estimate:* Main estimate of condition on attribution from the mediation model.

### E4 — In T1, T1-A versus T1-C on Lexical diversity (TTR), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_est1 | main | Table 9, col t / W, row Lexical Diversity (TTR) / No Chatbot | Independent samples t-test for lexical diversity |  | 0.57 | 0.07 |  | 0.56 | 0.08 |  |  |  |  |  |  |  | 0.676 | .676 | 0.42 |  | p. 41 ✗ “Lexical Diversity (TTR) \| No Chatbot \| 0.57 \| 0.07 \| 0.42 \| .676” |  |
| E4_est2 | supporting | text | Standardized mean difference (Cohen's d) for lexical diversity |  |  |  |  |  |  |  | -0.06 | -0.06 | standardized_difference | SDs |  |  | 0.676 | .676 | 0.42 |  | p. 14 ✓ “Lexical diversity did not differ significantly between conditions, t(198) = 0.42, p = .676, d = −0.06.” |  |

*Why E4_est1 is the main estimate:* Main non-parametric test result for lexical diversity as presented in the exhibit.

### E5 — In T1, T1-A versus T1-C on Word count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_est1 | main | Table 9, col t / W, row Word Count / No Chatbot | Wilcoxon rank-sum test for word count |  | 210.86 | 72.48 |  | 248.52 | 272.78 |  |  |  |  |  |  |  | 0.238 | .238 | 4508.5 |  | p. 41 ✗ “Word Count \| No Chatbot \| 210.86 \| 72.48 \| 4508.5 \| .238” | p. 14 ✓ “Word count also did not differ significantly between conditions, W = 4508.5, p = .238, although the chatbot condition had a descriptively higher mean word count (M = 248.52) than the ‘no chatbot’ condition (M = 210.86).” |

*Why E5_est1 is the main estimate:* Main non-parametric test result for word count.

### E6 — In T1, T1-A versus T1-C on Perceived own performance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_est1 | main | Table 10, col W, row Perceived Own Performance / No Chatbot | Wilcoxon rank-sum test for perceived own performance |  | 5.6 | 1.26 |  | 5.46 | 1.41 |  |  |  |  |  |  |  | 0.615 | .615 | 5191.0 |  | p. 14 ✓ “Perceived Own Performance \| No Chatbot \| 5.60 \| 1.26 \| 5191.0 \| .615” | p. 14 ✓ “Perceived own performance did not differ significantly between conditions, W = 5191.0, p = .615 (‘no chatbot’ M = 5.60, SD = 1.26; chatbot M = 5.46, SD = 1.41).” |

*Why E6_est1 is the main estimate:* Main non-parametric test result for perceived own performance.

### E7 — In T1, T1-A versus T1-C on Inspiration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_est1 | main | Table 10, col W, row Inspiration / No Chatbot | Wilcoxon rank-sum test for inspiration |  | 5.37 | 1.69 |  | 5.46 | 1.56 |  |  |  |  |  |  |  | 0.859 | .859 | 4921.0 |  | p. 41 ✗ “Inspiration \| No Chatbot \| 5.37 \| 1.69 \| 4921.0 \| .859” | p. 15 ✓ “also did not differ significantly between conditions, W = 4921.0, p = .859 (‘no chatbot’ M = 5.37, SD = 1.69; chatbot M = 5.46, SD = 1.56” |

*Why E7_est1 is the main estimate:* Main non-parametric test result for inspiration.

### E8 — In T1, T1-A versus T1-C on Perceived control, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_est1 | main | Table 10, col W, row Perceived Control / No Chatbot | Wilcoxon rank-sum test for perceived control |  | 6.48 | 0.8 |  | 6.12 | 1.19 |  |  |  |  |  |  |  | 0.019 | .019 | 5700.0 |  | p. 41 ✗ “Perceived Control \| No Chatbot \| 6.48 \| 0.80 \| 5700.0 \| .019” | p. 15 ✓ “Perceived control differed significantly, W = 5700.0, p < .05, with higher perceived control in the ‘no chatbot’ condition (M = 6.48, SD = 0.80) than in the chatbot condition (M = 6.12, SD = 1.19).” |

*Why E8_est1 is the main estimate:* Main non-parametric test result for perceived control.

### E9 — In T1, T1-A versus T1-C on Post-task writing self-efficacy, for participants answering the attention check correctly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_est1 | robustness | Table 6, col F, row Condition (Chatbot vs. No Chatbot) | ANCOVA on attention check correct subset |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.008 | .008 | 7.25 |  | p. 39 ✗ “Condition (Chatbot vs. No Chatbot) \| 2.68 \| 1 \| 2.68 \| 7.25 \| .008 \| .066” |  |
| E9_est2 | robustness | Table 8, col Estimate, row Total Effect (c) | Regression controlling for covariates on attention check correct subset (total effect) |  |  |  |  |  |  |  | 0.24 | 0.24 | regression_coefficient | points | 0.12 | [-0.002, 0.49] | 0.051 | .051 | 1.97 |  | p. 40 ✗ “Total Effect (c) \| 0.24 \| 0.12 \| 1.97 \| .051 \| -0.002 \| 0.49” |  |
| E9_est3 | robustness | Table 8, col Estimate, row Direct Effect (c') | Regression controlling for mediator and covariates on attention check correct subset (direct effect) |  |  |  |  |  |  |  | 0.33 | 0.33 | regression_coefficient | points | 0.13 | [0.08, 0.58] | 0.01 | .010 | 2.61 |  | p. 40 ✗ “Direct Effect (c') \| 0.33 \| 0.13 \| 2.61 \| .010 \| 0.08 \| 0.58” |  |

### E10 — In T1, T1-A versus T1-C on Post-task decision-making and problem-solving self-efficacy, for participants answering the attention check correctly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_est1 | main | Table 7, col F, row Condition (Chatbot vs. No Chatbot) | ANCOVA for Post-Task Decision-Making Self-Efficacy on attention check correct subset |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.062 | .062 | 3.55 |  | p. 40 ✗ “Condition (Chatbot vs. No Chatbot) \| 0.93 \| 1 \| 0.93 \| 3.55 \| .062 \| .034” |  |

*Why E10_est1 is the main estimate:* Check re-estimating the decision-making ANCOVA model on the subset passing the attention check.

### E11 — In T1, T1-A versus T1-C on Outcome attribution (Experiment), for participants answering the attention check correctly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_est1 | main | Table 8, col Estimate, row a path (Condition → Attribution) | Regression predicting outcome attribution from condition on attention check correct subset |  |  |  |  |  |  |  | -0.54 | -0.54 | regression_coefficient | points | 0.18 | [-0.9, -0.19] | 0.003 | .003 | -3.03 |  | p. 40 ✗ “a path (Condition → Attribution) \| -0.54 \| 0.18 \| -3.03 \| .003 \| -0.90 \| -0.19” |  |

*Why E11_est1 is the main estimate:* Path a from the mediation model re-estimated on the subset passing the attention check.

### E12 — In T2, T2-A versus T2-C on Writing self-efficacy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_est1 | main | Table 13, col Estimate (B), row Chatbot Use (Writing) | Regression controlling for demographic and attitudinal covariates |  | 5.11 | 1.43 |  |  |  | 976 | 0.12 | 0.12 | regression_coefficient | points | 0.03 |  | 0.001 | <.001 | 4.11 |  | p. 48 ✗ “Chatbot Use (Writing) \| 0.12 \| 0.03 \| 4.11 \| <.001 \| 0.16” | p. 17 ✓ “When controlling for gender, age, language region, trust in AI, professional activity, and stress level, frequency of chatbot use for writing remained a significant positive predictor, B = 0.12, SE = 0.03, β = .16, t(963) = 4.11, p < .001.” |
| E12_est2 | supporting | Table 13, col Standardized β, row Chatbot Use (Writing) | Standardized beta coefficient from the regression controlling for demographic and attitudinal covariates |  |  |  |  |  |  | 976 | 0.16 | 0.16 | regression_coefficient | SDs |  |  |  |  |  |  | p. 48 ✗ “Chatbot Use (Writing) \| 0.12 \| 0.03 \| 4.11 \| <.001 \| 0.16” |  |
| E12_est3 | supporting | text | Univariate linear regression predicting writing self-efficacy from frequency of chatbot use |  |  |  |  |  |  |  | 0.07 | 0.07 | regression_coefficient | points | 0.02 |  | 0.002 | .002 | 3.07 |  | p. 17 ✓ “Frequency of chatbot use for writing tasks was positively associated with writing self-efficacy, B = 0.07, SE = 0.02, β = .10, t(974) = 3.07, p = .002” |  |

*Why E12_est1 is the main estimate:* Main regression model predicting writing self-efficacy adjusting for covariates in Study 2.

### E13 — In T2, T2-A versus T2-C on Decision-making self-efficacy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_est1 | main | Table 14, col Estimate (B), row Chatbot Use (Decision-Making) | Regression controlling for demographic and attitudinal covariates |  | 5.21 |  |  |  |  | 976 | 0.08 | 0.08 | regression_coefficient | points | 0.03 |  | 0.003 | .003 | 2.95 |  | p. 17 ✓ “Chatbot Use (Decision-Making) \| 0.08 \| 0.03 \| 2.95 \| .003 \| 0.11” | p. 17 ✓ “When controlling for the same covariates, chatbot use for decision-making remained a significant positive predictor, B = 0.08, SE = 0.03, β = .11, t(963) = 2.95, p = .003.” |
| E13_est2 | supporting | Table 14, col Standardized β, row Chatbot Use (Decision-Making) | Standardized beta coefficient from the regression controlling for demographic and attitudinal covariates |  |  |  |  |  |  | 976 | 0.11 | 0.11 | regression_coefficient | SDs |  |  |  |  |  |  | p. 17 ✓ “Chatbot Use (Decision-Making) \| 0.08 \| 0.03 \| 2.95 \| .003 \| 0.11” |  |
| E13_est3 | supporting | text | Univariate linear regression predicting decision-making self-efficacy from frequency of chatbot use |  |  |  |  |  |  |  | 0.07 | 0.07 | regression_coefficient | points | 0.02 |  | 0.004 | .004 | 2.87 |  | p. 17 ✓ “Frequency of chatbot use for decision-making tasks was a significant positive predictor of decision-making self-efficacy, B = 0.07, SE = 0.02, β = .09, t(974) = 2.87, p = .004.” |  |

*Why E13_est1 is the main estimate:* Main regression model predicting decision-making self-efficacy adjusting for covariates in Study 2.

### E14 — In T2, T2-A versus T2-C on Outcome attribution (Writing), for participants who reported having already used a chatbot for the respective tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_est1 | main | Table 15, col Estimate, row a path (Freq → Attribution) | Regression predicting outcome attribution from frequency of chatbot use, controlling for covariates |  | 5.1 |  |  |  |  | 784 | 0.12 | 0.12 | regression_coefficient | points | 0.04 | [0.05, 0.19] | 0.001 | .001 | 3.43 |  | p. 49 ✗ “a path (Freq → Attribution) \| 0.12 \| 0.04 \| 3.43 \| .001 \| 0.05 \| 0.19” | p. 18 ✓ “For writing self-efficacy, chatbot use significantly predicted outcome attribution after controlling for covariates, b = 0.123, SE = 0.036, t = 3.43, p = .001” |

*Why E14_est1 is the main estimate:* Mediation path from the main mediation analysis for active users.

### E15 — In T2, T2-A versus T2-C on Outcome attribution (Decision-making), for participants who reported having already used a chatbot for the respective tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_est1 | main | Table 16, col Estimate, row a path (Freq → Attribution) | Regression predicting outcome attribution from frequency of chatbot use, controlling for covariates |  | 4.96 |  |  |  |  | 786 | 0.10 | 0.1 | regression_coefficient | points | 0.03 | [0.03, 0.17] | 0.004 | .004 | 2.90 |  | p. 49 ✗ “a path (Freq → Attribution) \| 0.10 \| 0.03 \| 2.90 \| .004 \| 0.03 \| 0.17” | p. 18 ✓ “Frequency of chatbot use significantly predicted outcome attribution, b = 0.100, SE = 0.035, t = 2.90, p = .004” |

*Why E15_est1 is the main estimate:* Mediation path from the main mediation analysis for active users on decision-making attribution.

### E16 — In T2, T2-A versus T2-C on Writing self-efficacy, for participants who reported having already used a chatbot for the respective tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_est1 | main | Table 15, col Estimate, row Total Effect (c) | Regression predicting writing self-efficacy from frequency of chatbot use on active users, controlling for covariates |  | 5.11 |  |  |  |  | 784 | 0.25 | 0.25 | regression_coefficient | points | 0.03 | [0.18, 0.31] | 0.001 | <.001 | 7.45 |  | p. 49 ✗ “Total Effect (c) \| 0.25 \| 0.03 \| 7.45 \| <.001 \| 0.18 \| 0.31” |  |
| E16_est2 | supporting | Table 15, col Estimate, row Direct Effect (c') | Regression predicting writing self-efficacy from frequency of chatbot use on active users, controlling for mediator and covariates |  |  |  |  |  |  | 784 | 0.23 | 0.23 | regression_coefficient | points | 0.03 | [0.17, 0.3] | 0.001 | <.001 | 7.06 |  | p. 18 ✓ “Direct Effect (c') \| 0.23 \| 0.03 \| 7.06 \| <.001 \| 0.17 \| 0.30” | p. 18 ✓ “The direct effect was significant, b = 0.234, SE = 0.033, t = 7.06, p < .001, 95% CI [0.169, 0.299].” |

*Why E16_est1 is the main estimate:* Total effect of chatbot use on writing self-efficacy for active users within the mediation model.

### E17 — In T2, T2-A versus T2-C on Decision-making self-efficacy, for participants who reported having already used a chatbot for the respective tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_est1 | main | Table 16, col Estimate, row Total Effect (c) | Regression predicting decision-making self-efficacy from frequency of chatbot use on active users, controlling for covariates |  | 5.21 |  |  |  |  | 786 | 0.19 | 0.19 | regression_coefficient | points | 0.03 | [0.13, 0.25] | 0.001 | <.001 | 6.12 |  | p. 49 ✗ “Total Effect (c) \| 0.19 \| 0.03 \| 6.12 \| <.001 \| 0.13 \| 0.25” |  |
| E17_est2 | supporting | Table 16, col Estimate, row Direct Effect (c') | Regression predicting decision-making self-efficacy from frequency of chatbot use on active users, controlling for mediator and covariates |  |  |  |  |  |  | 786 | 0.18 | 0.18 | regression_coefficient | points | 0.03 | [0.12, 0.24] | 0.001 | <.001 | 5.68 |  | p. 49 ✗ “Direct Effect (c') \| 0.18 \| 0.03 \| 5.68 \| <.001 \| 0.12 \| 0.24” | p. 18 ✓ “The direct effect was also significant, b = 0.176, SE = 0.031, t = 5.68, p < .001, 95% CI [0.115, 0.237].” |

*Why E17_est1 is the main estimate:* Total effect of chatbot use on decision-making self-efficacy for active users within the mediation model.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 8 ✓) |
| identification_strategy | "random_assignment" (p. 8 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 7 ✓) |
| data_source | ["experimental_data", "worker_household_survey"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 200 (p. 8 ✓) |
| preregistered | "yes" (p. 7 ✓) |
| preregistration_id | "https://aspredicted.org/7nh39b.pdf" (p. 7 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" (p. 8 ✓) |
| focus_topic | "other" [proposed: self-efficacy] (p. 3 ✓) |
| focus_topic_secondary | [] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper includes two studies: Study 1 is an online RCT (N=200) investigating the causal effect of chatbot use on self-efficacy, and Study 2 is an observational survey (N=976) exploring correlations. The study design variables are coded based on the RCT (main causal comparison)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Argumentative Essay" |
| task_label | "writing_editing" (p. 9 ✓) |
| soc_major_group | "not_applicable" (p. 9 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "In the chatbot condition, participants interacted with the AI for three rounds before writing the essay. The essay itself was written after the conversation." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No Chatbot" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "Native English speakers living in the US" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 104 (p. 10 ✓) |
| arm_description | "Proceeded directly to the writing task without any AI assistance." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null (p. 9 ✓) |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null (p. 9 ✓) |
| is_agentic | null (p. 9 ✓) |
| ai_measure | null (p. 9 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Chatbot" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "Native English speakers living in the US" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 96 (p. 10 ✓) |
| arm_description | "Engaged in a three-round conversation with an advanced AI chatbot to support their writing process." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o (ChatGPT) from OpenAI" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "required" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Self-reported writing and decision-making tasks" |
| task_label | null (p. 16 ✓) |
| soc_major_group | "not_applicable" (p. 16 ✓) |
| task_structure | null (p. 16 ✓) |
| task_embodiment | null (p. 16 ✓) |
| task_notes | "Study 2 measures regular daily activities (general work) as part of a cross-sectional survey, which is why task structure and label values are evaluated as null." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Lower frequency of chatbot use" |
| is_baseline | true |
| control_type | "none" (p. 16 ✓) |
| sample_population | "Residents of Switzerland aged 18 and older" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "representative_sample" (p. 15 ✓) |
| countries | ["Switzerland"] (p. 15 ✓) |
| n_arm | 976 (p. 15 ✓) |
| arm_description | "Baseline comparison representing lower self-reported frequency of chatbot use." (p. 16 ✓) |
| arm_notes | "Since this is an observational study utilizing a continuous measure for usage frequency, the full N applies to the regression estimates." |
| ai_model | null (p. 16 ✓) |
| ai_role | "none" (p. 16 ✓) |
| ai_use_required | null (p. 16 ✓) |
| is_agentic | null (p. 16 ✓) |
| ai_measure | null (p. 16 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Higher frequency of chatbot use" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "Residents of Switzerland aged 18 and older" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "representative_sample" (p. 15 ✓) |
| countries | ["Switzerland"] (p. 15 ✓) |
| n_arm | 976 (p. 15 ✓) |
| arm_description | "A higher self-reported frequency of using chatbots for daily tasks." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT, Claude, or Google Gemini" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| ai_use_required | "optional" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "observed_usage" (p. 16 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 46 result row(s) (16 reference-arm rows, 32 marked main). Quotes found: 122/157.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Post-task writing self-efficacy | full sample |  | reference | ✓ |  | 5.48 |  |  |  |  | Table 3, col F, row Condition (Chatbot vs. No Chatbot) |
| T1 | T1 | C | Post-task writing self-efficacy | full sample |  | main | ✓ |  | 5.82 |  |  |  | 0.009 | Table 3, col F, row Condition (Chatbot vs. No Chatbot) |
| T1 | T1 | C | Post-task writing self-efficacy | full sample |  | supporting |  |  |  |  | 0.24 | 0.13 | 0.075 | Table 5, col Estimate, row Total Effect (c) |
| T1 | T1 | C | Post-task writing self-efficacy | full sample |  | supporting |  |  |  |  | 0.32 | 0.13 | 0.017 | Table 5, col Estimate, row Direct Effect (c') |
| T1 | T1 | C | Post-task writing self-efficacy | full sample |  | robustness |  |  |  |  |  |  | 0.012 | text |
| T1 | C |  | Post-task decision-making and problem-solving self-efficacy | full sample |  | reference | ✓ |  | 5.59 |  |  |  |  | Table 4, col F, row Condition (Chatbot vs. No Chatbot) |
| T1 | T1 | C | Post-task decision-making and problem-solving self-efficacy | full sample |  | main | ✓ |  | 5.86 |  |  |  | 0.024 | Table 4, col F, row Condition (Chatbot vs. No Chatbot) |
| T1 | T1 | C | Post-task decision-making and problem-solving self-efficacy | full sample |  | robustness |  |  |  |  |  |  | 0.025 | text |
| T1 | C |  | Outcome attribution (Experiment) | full sample |  | reference | ✓ |  | 6.43 |  |  |  |  | Table 5, col Estimate, row a path (Condition → Attribution) |
| T1 | T1 | C | Outcome attribution (Experiment) | full sample |  | main | ✓ |  | 5.81 |  | -0.56 | 0.16 | <.001 | Table 5, col Estimate, row a path (Condition → Attribution) |
| T1 | C |  | Lexical diversity (TTR) | full sample |  | reference | ✓ |  | 0.57 | 0.07 |  |  |  | Table 9, col t / W, row Lexical Diversity (TTR) / No Chatbot |
| T1 | T1 | C | Lexical diversity (TTR) | full sample |  | main | ✓ |  | 0.56 | 0.08 |  |  | 0.676 | Table 9, col t / W, row Lexical Diversity (TTR) / No Chatbot |
| T1 | T1 | C | Lexical diversity (TTR) | full sample |  | supporting |  |  |  |  | -0.06 |  | 0.676 | text |
| T1 | C |  | Word count | full sample |  | reference | ✓ |  | 210.86 | 72.48 |  |  |  | Table 9, col t / W, row Word Count / No Chatbot |
| T1 | T1 | C | Word count | full sample |  | main | ✓ |  | 248.52 | 272.78 |  |  | 0.238 | Table 9, col t / W, row Word Count / No Chatbot |
| T1 | C |  | Perceived own performance | full sample |  | reference | ✓ |  | 5.6 | 1.26 |  |  |  | Table 10, col W, row Perceived Own Performance / No Chatbot |
| T1 | T1 | C | Perceived own performance | full sample |  | main | ✓ |  | 5.46 | 1.41 |  |  | 0.615 | Table 10, col W, row Perceived Own Performance / No Chatbot |
| T1 | C |  | Inspiration | full sample |  | reference | ✓ |  | 5.37 | 1.69 |  |  |  | Table 10, col W, row Inspiration / No Chatbot |
| T1 | T1 | C | Inspiration | full sample |  | main | ✓ |  | 5.46 | 1.56 |  |  | 0.859 | Table 10, col W, row Inspiration / No Chatbot |
| T1 | C |  | Perceived control | full sample |  | reference | ✓ |  | 6.48 | 0.8 |  |  |  | Table 10, col W, row Perceived Control / No Chatbot |
| T1 | T1 | C | Perceived control | full sample |  | main | ✓ |  | 6.12 | 1.19 |  |  | 0.019 | Table 10, col W, row Perceived Control / No Chatbot |
| T1 | T1 | C | Post-task writing self-efficacy | participants answering the attention check correctly |  | robustness |  |  |  |  |  |  | 0.008 | Table 6, col F, row Condition (Chatbot vs. No Chatbot) |
| T1 | T1 | C | Post-task writing self-efficacy | participants answering the attention check correctly |  | robustness |  |  |  |  | 0.24 | 0.12 | 0.051 | Table 8, col Estimate, row Total Effect (c) |
| T1 | T1 | C | Post-task writing self-efficacy | participants answering the attention check correctly |  | robustness |  |  |  |  | 0.33 | 0.13 | 0.01 | Table 8, col Estimate, row Direct Effect (c') |
| T1 | C |  | Post-task decision-making and problem-solving self-efficacy | participants answering the attention check correctly |  | reference | ✓ |  |  |  |  |  |  | Table 7, col F, row Condition (Chatbot vs. No Chatbot) |
| T1 | T1 | C | Post-task decision-making and problem-solving self-efficacy | participants answering the attention check correctly |  | main | ✓ |  |  |  |  |  | 0.062 | Table 7, col F, row Condition (Chatbot vs. No Chatbot) |
| T1 | C |  | Outcome attribution (Experiment) | participants answering the attention check correctly |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Estimate, row a path (Condition → Attribution) |
| T1 | T1 | C | Outcome attribution (Experiment) | participants answering the attention check correctly |  | main | ✓ |  |  |  | -0.54 | 0.18 | 0.003 | Table 8, col Estimate, row a path (Condition → Attribution) |
| T2 | C2 |  | Writing self-efficacy | full sample |  | reference | ✓ |  |  | 1.43 |  |  |  | Table 13, col Estimate (B), row Chatbot Use (Writing) |
| T2 | T2 | C2 | Writing self-efficacy | full sample |  | main | ✓ |  |  |  | 0.12 | 0.03 | <.001 | Table 13, col Estimate (B), row Chatbot Use (Writing) |
| T2 | T2 | C2 | Writing self-efficacy | full sample |  | supporting |  |  |  |  | 0.16 |  |  | Table 13, col Standardized β, row Chatbot Use (Writing) |
| T2 | T2 | C2 | Writing self-efficacy | full sample |  | supporting |  |  |  |  | 0.07 | 0.02 | 0.002 | text |
| T2 | C2 |  | Decision-making self-efficacy | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 14, col Estimate (B), row Chatbot Use (Decision-Making) |
| T2 | T2 | C2 | Decision-making self-efficacy | full sample |  | main | ✓ |  |  |  | 0.08 | 0.03 | 0.003 | Table 14, col Estimate (B), row Chatbot Use (Decision-Making) |
| T2 | T2 | C2 | Decision-making self-efficacy | full sample |  | supporting |  |  |  |  | 0.11 |  |  | Table 14, col Standardized β, row Chatbot Use (Decision-Making) |
| T2 | T2 | C2 | Decision-making self-efficacy | full sample |  | supporting |  |  |  |  | 0.07 | 0.02 | 0.004 | text |
| T2 | C2 |  | Outcome attribution (Writing) | participants who reported having already used a chatbot for the respective tasks |  | reference | ✓ |  |  |  |  |  |  | Table 15, col Estimate, row a path (Freq → Attribution) |
| T2 | T2 | C2 | Outcome attribution (Writing) | participants who reported having already used a chatbot for the respective tasks |  | main | ✓ |  |  |  | 0.12 | 0.04 | 0.001 | Table 15, col Estimate, row a path (Freq → Attribution) |
| T2 | C2 |  | Outcome attribution (Decision-making) | participants who reported having already used a chatbot for the respective tasks |  | reference | ✓ |  |  |  |  |  |  | Table 16, col Estimate, row a path (Freq → Attribution) |
| T2 | T2 | C2 | Outcome attribution (Decision-making) | participants who reported having already used a chatbot for the respective tasks |  | main | ✓ |  |  |  | 0.10 | 0.03 | 0.004 | Table 16, col Estimate, row a path (Freq → Attribution) |
| T2 | C2 |  | Writing self-efficacy | participants who reported having already used a chatbot for the respective tasks |  | reference | ✓ |  |  |  |  |  |  | Table 15, col Estimate, row Total Effect (c) |
| T2 | T2 | C2 | Writing self-efficacy | participants who reported having already used a chatbot for the respective tasks |  | main | ✓ |  |  |  | 0.25 | 0.03 | <.001 | Table 15, col Estimate, row Total Effect (c) |
| T2 | T2 | C2 | Writing self-efficacy | participants who reported having already used a chatbot for the respective tasks |  | supporting |  |  |  |  | 0.23 | 0.03 | <.001 | Table 15, col Estimate, row Direct Effect (c') |
| T2 | C2 |  | Decision-making self-efficacy | participants who reported having already used a chatbot for the respective tasks |  | reference | ✓ |  |  |  |  |  |  | Table 16, col Estimate, row Total Effect (c) |
| T2 | T2 | C2 | Decision-making self-efficacy | participants who reported having already used a chatbot for the respective tasks |  | main | ✓ |  |  |  | 0.19 | 0.03 | <.001 | Table 16, col Estimate, row Total Effect (c) |
| T2 | T2 | C2 | Decision-making self-efficacy | participants who reported having already used a chatbot for the respective tasks |  | supporting |  |  |  |  | 0.18 | 0.03 | <.001 | Table 16, col Estimate, row Direct Effect (c') |

### Checks: 40 failing, 92 warnings

- **fail** `tasks[0].results[2].stats` quote_not_found: quote not found in the PDF text (p. 39): "Total Effect (c) | 0.24 | 0.13 | 1.79 | .075 | -0.02 | 0.51"
- **fail** `tasks[0].results[2].effect` quote_not_found: quote not found in the PDF text (p. 39): "Total Effect (c) | 0.24 | 0.13 | 1.79 | .075 | -0.02 | 0.51"
- **fail** `tasks[0].results[6].stats` quote_not_found: quote not found in the PDF text (p. 38): "Condition (Chatbot vs. No Chatbot) | 2.22 | 1 | 2.22 | 5.15 | .024 | .026 | Controlling for covariates, condition signif"
- **fail** `tasks[0].results[6].effect` quote_not_found: quote not found in the PDF text (p. 38): "Condition (Chatbot vs. No Chatbot) | 2.22 | 1 | 2.22 | 5.15 | .024 | .026 | Controlling for covariates, condition signif"
- **fail** `tasks[0].results[9].effect` quote_not_found: quote not found in the PDF text (p. 39): "a path (Condition → Attribution) | -0.56 | 0.16 | -3.39 | <.001 | -0.88 | -0.23 | Chatbot use significantly predicted ou"
- **fail** `tasks[0].results[10].stats` quote_not_found: quote not found in the PDF text (p. 41): "Lexical Diversity (TTR) | No Chatbot | 0.57 | 0.07 | 0.42 | .676 | Chatbot 0.56 0.08"
- **fail** `tasks[0].results[11].stats` quote_not_found: quote not found in the PDF text (p. 41): "Lexical Diversity (TTR) | No Chatbot | 0.57 | 0.07 | 0.42 | .676 | Chatbot 0.56 0.08"
- **fail** `tasks[0].results[11].effect` quote_not_found: quote not found in the PDF text (p. 41): "Lexical Diversity (TTR) | No Chatbot | 0.57 | 0.07 | 0.42 | .676 | Chatbot 0.56 0.08"
- **fail** `tasks[0].results[13].stats` quote_not_found: quote not found in the PDF text (p. 41): "Word Count | No Chatbot | 210.86 | 72.48 | 4508.5 | .238 | Chatbot 248.52 272.78 | Word count also did not differ signif"
- **fail** `tasks[0].results[14].stats` quote_not_found: quote not found in the PDF text (p. 41): "Word Count | No Chatbot | 210.86 | 72.48 | 4508.5 | .238 | Chatbot 248.52 272.78 | Word count also did not differ signif"
- **fail** `tasks[0].results[17].stats` quote_not_found: quote not found in the PDF text (p. 41): "Inspiration | No Chatbot | 5.37 | 1.69 | 4921.0 | .859 | Chatbot 5.46 1.56 | also did not differ significantly between c"
- **fail** `tasks[0].results[18].stats` quote_not_found: quote not found in the PDF text (p. 41): "Inspiration | No Chatbot | 5.37 | 1.69 | 4921.0 | .859 | Chatbot 5.46 1.56 | also did not differ significantly between c"
- **fail** `tasks[0].results[18].effect` quote_not_found: quote not found in the PDF text (p. 41): "Inspiration | No Chatbot | 5.37 | 1.69 | 4921.0 | .859 | Chatbot 5.46 1.56 | also did not differ significantly between c"
- **fail** `tasks[0].results[20].effect` quote_not_found: quote not found in the PDF text (p. 41): "Perceived Control | No Chatbot | 6.48 | 0.80 | 5700.0 | .019 | Chatbot 6.12 1.19 | Perceived control differed significan"
- **fail** `tasks[0].results[21].stats` quote_not_found: quote not found in the PDF text (p. 39): "Condition (Chatbot vs. No Chatbot) | 2.68 | 1 | 2.68 | 7.25 | .008 | .066"
- **fail** `tasks[0].results[21].effect` quote_not_found: quote not found in the PDF text (p. 39): "Condition (Chatbot vs. No Chatbot) | 2.68 | 1 | 2.68 | 7.25 | .008 | .066"
- **fail** `tasks[0].results[22].stats` quote_not_found: quote not found in the PDF text (p. 40): "Total Effect (c) | 0.24 | 0.12 | 1.97 | .051 | -0.002 | 0.49"
- **fail** `tasks[0].results[22].effect` quote_not_found: quote not found in the PDF text (p. 40): "Total Effect (c) | 0.24 | 0.12 | 1.97 | .051 | -0.002 | 0.49"
- **fail** `tasks[0].results[23].stats` quote_not_found: quote not found in the PDF text (p. 40): "Direct Effect (c') | 0.33 | 0.13 | 2.61 | .010 | 0.08 | 0.58"
- **fail** `tasks[0].results[23].effect` quote_not_found: quote not found in the PDF text (p. 40): "Direct Effect (c') | 0.33 | 0.13 | 2.61 | .010 | 0.08 | 0.58"
- **fail** `tasks[0].results[25].stats` quote_not_found: quote not found in the PDF text (p. 40): "Condition (Chatbot vs. No Chatbot) | 0.93 | 1 | 0.93 | 3.55 | .062 | .034"
- **fail** `tasks[0].results[25].effect` quote_not_found: quote not found in the PDF text (p. 40): "Condition (Chatbot vs. No Chatbot) | 0.93 | 1 | 0.93 | 3.55 | .062 | .034"
- **fail** `tasks[0].results[27].stats` quote_not_found: quote not found in the PDF text (p. 40): "a path (Condition → Attribution) | -0.54 | 0.18 | -3.03 | .003 | -0.90 | -0.19"
- **fail** `tasks[0].results[27].effect` quote_not_found: quote not found in the PDF text (p. 40): "a path (Condition → Attribution) | -0.54 | 0.18 | -3.03 | .003 | -0.90 | -0.19"
- **fail** `tasks[1].results[2].stats` quote_not_found: quote not found in the PDF text (p. 48): "Chatbot Use (Writing) | 0.12 | 0.03 | 4.11 | <.001 | 0.16"
- **fail** `tasks[1].results[2].effect` quote_not_found: quote not found in the PDF text (p. 48): "Chatbot Use (Writing) | 0.12 | 0.03 | 4.11 | <.001 | 0.16"
- **fail** `tasks[1].results[9].effect` quote_not_found: quote not found in the PDF text (p. 49): "a path (Freq → Attribution) | 0.12 | 0.04 | 3.43 | .001 | 0.05 | 0.19 | For writing self-efficacy, chatbot use significa"
- **fail** `tasks[1].results[11].stats` quote_not_found: quote not found in the PDF text (p. 49): "a path (Freq → Attribution) | 0.10 | 0.03 | 2.90 | .004 | 0.03 | 0.17 | Frequency of chatbot use significantly predicted"
- **fail** `tasks[1].results[11].effect` quote_not_found: quote not found in the PDF text (p. 49): "a path (Freq → Attribution) | 0.10 | 0.03 | 2.90 | .004 | 0.03 | 0.17 | Frequency of chatbot use significantly predicted"
- **fail** `tasks[1].results[13].stats` quote_not_found: quote not found in the PDF text (p. 49): "Total Effect (c) | 0.25 | 0.03 | 7.45 | <.001 | 0.18 | 0.31"
- **fail** `tasks[1].results[13].effect` quote_not_found: quote not found in the PDF text (p. 49): "Total Effect (c) | 0.25 | 0.03 | 7.45 | <.001 | 0.18 | 0.31"
- **fail** `tasks[1].results[16].stats` quote_not_found: quote not found in the PDF text (p. 49): "Total Effect (c) | 0.19 | 0.03 | 6.12 | <.001 | 0.13 | 0.25"
- **fail** `tasks[1].results[16].effect` quote_not_found: quote not found in the PDF text (p. 49): "Total Effect (c) | 0.19 | 0.03 | 6.12 | <.001 | 0.13 | 0.25"
- **fail** `tasks[1].results[17].stats` quote_not_found: quote not found in the PDF text (p. 49): "Direct Effect (c') | 0.18 | 0.03 | 5.68 | <.001 | 0.12 | 0.24 | The direct effect was also significant, b = 0.176, SE = "
- **fail** `tasks[1].results[17].effect` quote_not_found: quote not found in the PDF text (p. 49): "Direct Effect (c') | 0.18 | 0.03 | 5.68 | <.001 | 0.12 | 0.24 | The direct effect was also significant, b = 0.176, SE = "
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 5.82 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 5.86 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 5.81 does not appear in its quote
- **fail** `tasks[1].results[0].stats:sd` number_not_in_quote: sd = 1.43 does not appear in its quote
- **fail** `tasks[1].arms` n_arm_exceeds_sample: sum of n_arm 1952 exceeds sample_size 200
- **warn** `tasks[1].results[1].effect:n_obs` n_not_in_quote: n_obs = 976 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[2].effect:n_obs` n_not_in_quote: n_obs = 976 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` n_not_in_quote: n_obs = 784 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[11].effect:n_obs` n_not_in_quote: n_obs = 786 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[13].effect:n_obs` n_not_in_quote: n_obs = 784 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 784 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:n_obs` n_not_in_quote: n_obs = 786 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[17].effect:n_obs` n_not_in_quote: n_obs = 786 is not in the quote (counts are often stated elsewhere)
- **warn** `estimates[E1_est1]` number_not_in_source_row: mean_ref = 5.48 is not in the cited row “Condition (Chatbot vs. No Chatbot)” nor its SE row
- **warn** `estimates[E1_est1]` number_not_in_source_row: mean_treat = 5.82 is not in the cited row “Condition (Chatbot vs. No Chatbot)” nor its SE row
- **warn** `estimates[E2_est1]` number_not_in_source_row: mean_ref = 5.59 is not in the cited row “Condition (Chatbot vs. No Chatbot)” nor its SE row
- **warn** `estimates[E2_est1]` number_not_in_source_row: mean_treat = 5.86 is not in the cited row “Condition (Chatbot vs. No Chatbot)” nor its SE row
- **warn** `estimates[E3_est1]` number_not_in_source_row: mean_ref = 6.43 is not in the cited row “a path (Condition → Attribution)” nor its SE row
- **warn** `estimates[E3_est1]` number_not_in_source_row: mean_treat = 5.81 is not in the cited row “a path (Condition → Attribution)” nor its SE row
- **warn** `estimates[E12_est1]` number_not_in_source_row: mean_ref = 5.11 is not in the cited row “Chatbot Use (Writing)” nor its SE row
- **warn** `estimates[E12_est1]` number_not_in_source_row: sd_ref = 1.43 is not in the cited row “Chatbot Use (Writing)” nor its SE row
- **warn** `estimates[E13_est1]` number_not_in_source_row: mean_ref = 5.21 is not in the cited row “Chatbot Use (Decision-Making)” nor its SE row
- **warn** `estimates[E14_est1]` number_not_in_source_row: mean_ref = 5.1 is not in the cited row “a path (Freq → Attribution)” nor its SE row
- **warn** `estimates[E15_est1]` number_not_in_source_row: mean_ref = 4.96 is not in the cited row “a path (Freq → Attribution)” nor its SE row
- **warn** `estimates[E16_est1]` number_not_in_source_row: mean_ref = 5.11 is not in the cited row “Total Effect (c)” nor its SE row
- **warn** `estimates[E17_est1]` number_not_in_source_row: mean_ref = 5.21 is not in the cited row “Total Effect (c)” nor its SE row
- **warn** `exhibits[Table 3].panels[0].rows[1]` exhibit_row_unreferenced: row “Pre-task writing self-efficacy” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[2]` exhibit_row_unreferenced: row “Perceived Control” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[3]` exhibit_row_unreferenced: row “Chatbot Use Frequency” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[4]` exhibit_row_unreferenced: row “Enjoyment” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[5]` exhibit_row_unreferenced: row “Residuals” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Sum of Squares” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[3]` exhibit_column_unreferenced: column “Mean Square” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[6]` exhibit_column_unreferenced: column “partial η²” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].rows[1]` exhibit_row_unreferenced: row “Pre-task decision-making self-efficacy” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[2]` exhibit_row_unreferenced: row “Perceived Control” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[3]` exhibit_row_unreferenced: row “Chatbot Use Frequency” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[4]` exhibit_row_unreferenced: row “Enjoyment” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[5]` exhibit_row_unreferenced: row “Residuals” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Sum of Squares” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “Mean Square” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[6]` exhibit_column_unreferenced: column “partial η²” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].rows[1]` exhibit_row_unreferenced: row “Indirect Effect (a × b)” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[4]` exhibit_row_unreferenced: row “b path (Attribution → Self-Efficacy)” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[1]` exhibit_row_unreferenced: row “Pre-task writing self-efficacy” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[2]` exhibit_row_unreferenced: row “Perceived Control” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[3]` exhibit_row_unreferenced: row “Chatbot Use Frequency” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[4]` exhibit_row_unreferenced: row “Enjoyment” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[5]` exhibit_row_unreferenced: row “Residuals” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].header[1]` exhibit_column_unreferenced: column “Sum of Squares” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[3]` exhibit_column_unreferenced: column “Mean Square” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[6]` exhibit_column_unreferenced: column “partial η²” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6]` exhibit_unverified: Table 6: 22 of 33 transcribed cells found on the page
- **warn** `exhibits[Table 7].panels[0].rows[1]` exhibit_row_unreferenced: row “Pre-task decision-making self-efficacy” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[2]` exhibit_row_unreferenced: row “Perceived Control” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[3]` exhibit_row_unreferenced: row “Chatbot Use Frequency” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[4]` exhibit_row_unreferenced: row “Enjoyment” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[5]` exhibit_row_unreferenced: row “Residuals” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].header[1]` exhibit_column_unreferenced: column “Sum of Squares” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[3]` exhibit_column_unreferenced: column “Mean Square” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[6]` exhibit_column_unreferenced: column “partial η²” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7]` exhibit_unverified: Table 7: 23 of 33 transcribed cells found on the page
- **warn** `exhibits[Table 8].panels[0].rows[1]` exhibit_row_unreferenced: row “Indirect Effect (a × b)” of Table 8 carries coefficients but no estimate cites it
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 12 of 12
- estimands: 17 in both runs, 0 only here, 0 only in r2
- estimates: 30 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 8/8, arms 29/32
- design cells over 0 runs and the primary: 51 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[1].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[0].ai_measure`: None by 2 of 3 readings; also observed_usage (1)
- `tasks[1].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
